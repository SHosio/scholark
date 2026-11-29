"""Flesch readability diagnostic for prose-tighten skill.

Strips markup and never-touch zones (citations, math, code, comments,
captions, quotes), then computes Flesch Reading Ease and Flesch-Kincaid Grade
Level using textstat. Outputs JSON. Files ending in .md or .markdown are
stripped as markdown, and every other file as LaTeX.

Usage: python3 flesch.py <path-to-paper>
Exit codes: 0 success, 1 usage/IO error, 2 textstat not installed.
"""

import json
import re
import sys


def strip_latex(text):
    """Strip LaTeX commands and never-touch zones, return plain prose."""
    # Remove line comments (% to end of line) but not escaped \%
    text = re.sub(r'(?<!\\)%[^\n]*', '', text)
    # Remove display math
    text = re.sub(r'\$\$[\s\S]*?\$\$', '', text)
    text = re.sub(r'\\\[[\s\S]*?\\\]', '', text)
    # Remove inline math
    text = re.sub(r'\$[^$\n]*\$', '', text)
    text = re.sub(r'\\\([\s\S]*?\\\)', '', text)
    # Remove math/code/verbatim environments
    for env in ('equation', 'align', 'eqnarray', 'gather',
                'verbatim', 'lstlisting', 'minted'):
        text = re.sub(
            rf'\\begin\{{{env}\*?\}}[\s\S]*?\\end\{{{env}\*?\}}',
            '', text
        )
    # Remove \verb||
    text = re.sub(r'\\verb\|[^|]*\|', '', text)
    # Remove \caption{...} contents
    text = re.sub(r'\\caption\*?\{[^}]*\}', '', text)
    # Remove citations and refs entirely
    text = re.sub(
        r'\\(cite|citep|citet|autocite|textcite|parencite|ref|autoref|label|cref|Cref)\*?\{[^}]*\}',
        '', text
    )
    # Keep content of formatting wrappers. [^}] does not match nested braces,
    # so e.g. \textbf{outer \emph{inner}} drops the inner content. Acceptable
    # for the diagnostic since Flesch is reported as directional, not authoritative.
    text = re.sub(
        r'\\(emph|textbf|textit|underline|textsc|textsf|texttt)\{([^}]*)\}',
        r'\2', text
    )
    # Remove section headers (we want body prose)
    text = re.sub(
        r'\\(section|subsection|subsubsection|paragraph|subparagraph|chapter|part)\*?\{[^}]*\}',
        '', text
    )
    # Remove other \cmd{arg}
    text = re.sub(r'\\\w+\*?\{[^}]*\}', '', text)
    # Replace escaped percent with literal
    text = text.replace(r'\%', '%')
    # Remove standalone commands
    text = re.sub(r'\\\w+\*?', '', text)
    # Remove leftover braces
    text = re.sub(r'[{}]', '', text)
    # Collapse whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def strip_markdown(text):
    """Strip markdown markup and never-touch zones, return plain prose."""
    # YAML front matter, only at the very top of the file
    text = re.sub(r'\A\ufeff?---[ \t]*\n[\s\S]*?\n(?:---|\.\.\.)[ \t]*(?:\n|\Z)', '', text)
    # HTML comments
    text = re.sub(r'<!--[\s\S]*?-->', '', text)
    # Fenced code blocks (``` or ~~~)
    text = re.sub(r'(?m)^[ \t]*(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t]*\1[ \t]*$', '', text)
    # Display math, then inline math
    text = re.sub(r'\$\$[\s\S]*?\$\$', '', text)
    # (pandoc's rule, so prices such as $5 and $10 stay)
    text = re.sub(r'(?<![\\$])\$(?=\S)[^$\n]*?(?<=\S)\$(?!\d)', '', text)
    # Inline code
    text = re.sub(r'(`+)[\s\S]*?\1', '', text)
    # Block quotes (every line starting with >)
    text = re.sub(r'(?m)^[ \t]*>[^\n]*$', '', text)
    # Headings (ATX style)
    text = re.sub(r'(?m)^[ \t]*#{1,6}[ \t][^\n]*$', '', text)
    text = re.sub(r'(?m)^[ \t]*#{1,6}[ \t]*$', '', text)
    # Images, before links
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    text = re.sub(r'!\[[^\]]*\]\[[^\]]*\]', '', text)
    # Citations: bracketed groups with @keys, then bare @key
    text = re.sub(r'\[[^\]\n]*@[\w:.#$%&+?<>~/-]+[^\]\n]*\]', '', text)
    text = re.sub(r'(?<![\w@])-?@[\w][\w:.#$%&+?<>~/-]*', '', text)
    # Links keep their visible text
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'\[([^\]]*)\]\[[^\]]*\]', r'\1', text)
    # Link reference definitions and bare URLs
    text = re.sub(r'(?m)^[ \t]*\[[^\]]+\]:[^\n]*$', '', text)
    text = re.sub(r'<https?://[^>]*>', '', text)
    # HTML tags
    text = re.sub(r'</?[A-Za-z][^>]*>', '', text)
    # Horizontal rules and table separator rows
    text = re.sub(r'(?m)^[ \t]*([-*_])([ \t]*\1){2,}[ \t]*$', '', text)
    text = re.sub(r'(?m)^[ \t]*\|?[ \t:|-]+\|[ \t:|-]*$', '', text)
    # List markers
    text = re.sub(r'(?m)^[ \t]*(?:[-*+]|\d+[.)])[ \t]+', '', text)
    # Emphasis keeps its text
    text = re.sub(r'(\*\*|__)(.+?)\1', r'\2', text)
    text = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'\1', text)
    text = re.sub(r'(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])', r'\1', text)
    text = re.sub(r'~~(.+?)~~', r'\1', text)
    # Table pipes
    text = text.replace('|', ' ')
    # Collapse whitespace, and tidy space left before punctuation
    text = re.sub(r'\s+', ' ', text).strip()
    text = re.sub(r' +([.,;:!?])', r'\1', text)
    return text


def _is_markdown(path):
    return path.lower().endswith(('.md', '.markdown'))


def compute(path):
    """Read a paper file, strip it by its extension, compute Flesch metrics."""
    with open(path, 'r', encoding='utf-8') as f:
        source = f.read()
    if _is_markdown(path):
        plain, kind = strip_markdown(source), 'markdown'
    else:
        plain, kind = strip_latex(source), 'LaTeX'
    if not plain:
        return {
            'fre': None,
            'fkgl': None,
            'words': 0,
            'sentences': 0,
            'error': f'No prose found after {kind} stripping',
        }
    import textstat
    return {
        'fre': round(textstat.flesch_reading_ease(plain), 2),
        'fkgl': round(textstat.flesch_kincaid_grade(plain), 2),
        'words': textstat.lexicon_count(plain),
        'sentences': textstat.sentence_count(plain),
    }


def main(argv):
    if len(argv) != 2:
        print(json.dumps({'error': 'usage: flesch.py <path-to-paper>'}))
        return 1
    try:
        result = compute(argv[1])
    except FileNotFoundError:
        print(json.dumps({'error': f'file not found: {argv[1]}'}))
        return 1
    except ImportError:
        print(json.dumps({'error': 'textstat not installed'}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

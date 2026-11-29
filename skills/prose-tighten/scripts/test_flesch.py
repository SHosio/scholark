"""Tests for flesch.py — LaTeX stripping and metric computation."""

import json
import os
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import flesch

SCRIPT = os.path.join(HERE, 'flesch.py')


# --- strip_latex: basic ---

def test_strip_plain_text():
    assert flesch.strip_latex("Hello world.") == "Hello world."


def test_strip_section_header():
    text = "\\section{Introduction} The body text follows."
    assert flesch.strip_latex(text) == "The body text follows."


def test_strip_subsection_header():
    text = "\\subsection*{Methods} We did things."
    assert flesch.strip_latex(text) == "We did things."


def test_strip_citation():
    text = "Prior work \\cite{smith2020} showed this."
    assert flesch.strip_latex(text) == "Prior work showed this."


def test_strip_multiple_citation_styles():
    text = "Per \\citet{a} and \\citep{b} and \\autocite{c}, things matter."
    result = flesch.strip_latex(text)
    assert "things matter" in result
    assert "smith2020" not in result
    assert "{" not in result and "}" not in result


def test_emph_keeps_content():
    text = "This is \\emph{important} for our argument."
    assert flesch.strip_latex(text) == "This is important for our argument."


def test_textbf_keeps_content():
    text = "We define \\textbf{microservices} carefully."
    assert flesch.strip_latex(text) == "We define microservices carefully."


def test_strip_unknown_command_with_arg():
    text = "Use \\customcmd{xyz} now."
    assert flesch.strip_latex(text) == "Use now."


def test_collapse_whitespace():
    text = "Lots\n\nof\t  white   space."
    assert flesch.strip_latex(text) == "Lots of white space."


# --- strip_latex: math, environments, comments ---

def test_strip_inline_math_dollar():
    text = "The value $x = 5$ is interesting."
    assert flesch.strip_latex(text) == "The value is interesting."


def test_strip_display_math_dollar():
    text = "Then $$y = mx + b$$ holds."
    assert flesch.strip_latex(text) == "Then holds."


def test_strip_display_math_bracket():
    text = "Then \\[y = mx + b\\] holds."
    assert flesch.strip_latex(text) == "Then holds."


def test_strip_inline_math_paren():
    text = "Note \\(x = 5\\) clearly."
    assert flesch.strip_latex(text) == "Note clearly."


def test_strip_equation_environment():
    text = "Result: \\begin{equation} a^2 + b^2 = c^2 \\end{equation} thus."
    assert flesch.strip_latex(text) == "Result: thus."


def test_strip_align_environment():
    text = "We have \\begin{align} x &= 1 \\\\ y &= 2 \\end{align} as expected."
    assert flesch.strip_latex(text) == "We have as expected."


def test_strip_verbatim_environment():
    text = 'Code:\n\\begin{verbatim}\nprint("hi")\n\\end{verbatim}\nDone.'
    assert flesch.strip_latex(text) == "Code: Done."


def test_strip_lstlisting_environment():
    text = "Code:\n\\begin{lstlisting}\nx = 1\n\\end{lstlisting}\nDone."
    assert flesch.strip_latex(text) == "Code: Done."


def test_strip_minted_environment():
    text = "Code:\n\\begin{minted}{python}\nx = 1\n\\end{minted}\nDone."
    assert flesch.strip_latex(text) == "Code: Done."


def test_strip_verb_inline():
    text = "Run \\verb|grep foo| to search."
    assert flesch.strip_latex(text) == "Run to search."


def test_strip_comments():
    text = "Real text. % this is a comment\nMore text."
    assert flesch.strip_latex(text) == "Real text. More text."


def test_preserve_escaped_percent():
    text = "Growth was 50\\% last year."
    result = flesch.strip_latex(text)
    assert "Growth was 50" in result
    assert "last year" in result


def test_strip_caption():
    text = "See figure. \\caption{A nice plot of results.} The plot shows facts."
    assert flesch.strip_latex(text) == "See figure. The plot shows facts."


# --- compute() ---

def test_compute_basic_prose():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.tex', delete=False) as f:
        f.write("This is a simple sentence. It has two parts. Three sentences total.")
        path = f.name
    try:
        result = flesch.compute(path)
        assert 'fre' in result
        assert 'fkgl' in result
        assert 'words' in result
        assert 'sentences' in result
        assert isinstance(result['fre'], (int, float))
        assert isinstance(result['fkgl'], (int, float))
        assert result['words'] > 0
        assert result['sentences'] >= 1
    finally:
        os.unlink(path)


def test_compute_strips_latex_before_scoring():
    """Flesch numbers should reflect prose only, not LaTeX commands."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.tex', delete=False) as f:
        f.write("\\section{Intro} The cat sat on the mat. It was a fine cat.")
        path = f.name
    try:
        result = flesch.compute(path)
        # 'Intro' and 'section' should not be counted as words
        # 11 prose words: The cat sat on the mat It was a fine cat
        assert result['words'] == 11
        assert result['sentences'] == 2
    finally:
        os.unlink(path)


def test_compute_empty_file():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.tex', delete=False) as f:
        f.write("")
        path = f.name
    try:
        result = flesch.compute(path)
        assert result['words'] == 0
        assert result.get('fre') is None
        assert 'error' in result
    finally:
        os.unlink(path)


def test_compute_only_latex_no_prose():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.tex', delete=False) as f:
        f.write("\\documentclass{article}\n\\begin{document}\n\\end{document}")
        path = f.name
    try:
        result = flesch.compute(path)
        assert result['words'] == 0
        assert 'error' in result
    finally:
        os.unlink(path)


# --- CLI ---

def test_cli_no_args():
    proc = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True, text=True
    )
    assert proc.returncode == 1
    out = json.loads(proc.stdout)
    assert 'error' in out
    assert 'usage' in out['error'].lower()


def test_cli_missing_file():
    proc = subprocess.run(
        [sys.executable, SCRIPT, '/nonexistent/path-that-does-not-exist.tex'],
        capture_output=True, text=True
    )
    assert proc.returncode == 1
    out = json.loads(proc.stdout)
    assert 'error' in out
    assert 'not found' in out['error'].lower()


def test_cli_valid_file_returns_json():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.tex', delete=False) as f:
        f.write("Quick brown fox jumps. Lazy dog runs fast.")
        path = f.name
    try:
        proc = subprocess.run(
            [sys.executable, SCRIPT, path],
            capture_output=True, text=True
        )
        assert proc.returncode == 0, f"stderr: {proc.stderr}, stdout: {proc.stdout}"
        out = json.loads(proc.stdout)
        assert 'fre' in out
        assert isinstance(out['fre'], (int, float))
        assert out['words'] > 0
    finally:
        os.unlink(path)


# --- strip_markdown ---

def test_strip_markdown_drops_code_citations_and_markup():
    text = "# Title\n\nTrust **matters** [@smith2020].\n\n```\ncode here\n```\n\nSee `x = 1` and [a link](http://e.org)."
    out = flesch.strip_markdown(text)
    assert "code here" not in out and "smith2020" not in out and "x = 1" not in out
    assert "Title" not in out
    assert "Trust matters" in out and "a link" in out and "http" not in out


def test_compute_picks_markdown_by_extension(tmp_path):
    p = tmp_path / "paper.md"
    p.write_text("The cat sat on the mat. The dog ran.\n\n```\nignored words here\n```\n")
    # The two sentences hold 9 words. The code block adds none.
    assert flesch.compute(str(p))["words"] == 9


def test_compute_picks_markdown_for_markdown_extension(tmp_path):
    p = tmp_path / "paper.markdown"
    p.write_text("The cat sat. `ignored code`\n")
    assert flesch.compute(str(p))["words"] == 3


def test_compute_keeps_latex_stripping_for_tex(tmp_path):
    p = tmp_path / "paper.tex"
    p.write_text("The cat sat. \\cite{smith2020} `kept`\n")
    out = flesch.compute(str(p))
    assert out["words"] == 4


def test_strip_markdown_drops_front_matter():
    text = "---\ntitle: A long paper title\nauthor: Someone\n---\n\nThe body starts here."
    assert flesch.strip_markdown(text) == "The body starts here."


def test_strip_markdown_keeps_later_horizontal_rule_text():
    text = "First part.\n\n---\n\nSecond part."
    assert flesch.strip_markdown(text) == "First part. Second part."


def test_strip_markdown_drops_html_comments():
    text = "Real text. <!-- a note to self\nover two lines --> More text."
    assert flesch.strip_markdown(text) == "Real text. More text."


def test_strip_markdown_drops_block_quotes():
    text = "We asked them.\n\n> I never trust the app.\n> It lies to me.\n\nThey disagreed."
    assert flesch.strip_markdown(text) == "We asked them. They disagreed."


def test_strip_markdown_drops_images():
    text = "See the plot. ![Results of the second study](fig/results.png) It rises."
    assert flesch.strip_markdown(text) == "See the plot. It rises."


def test_strip_markdown_drops_math():
    text = "The value $x = 5$ holds and\n\n$$\ny = mx + b\n$$\n\nso it ends."
    assert flesch.strip_markdown(text) == "The value holds and so it ends."


def test_strip_markdown_keeps_link_and_emphasis_text():
    text = "Read *the* __guide__ and [the full report](https://e.org/r \"Title\")."
    assert flesch.strip_markdown(text) == "Read the guide and the full report."


def test_strip_markdown_drops_citation_groups():
    text = "Trust matters [@smith2020; @lee2021, p. 4] and @doe2019 agrees."
    out = flesch.strip_markdown(text)
    assert "smith2020" not in out and "lee2021" not in out and "doe2019" not in out
    assert out.startswith("Trust matters")


def test_strip_markdown_drops_tilde_fences_and_html_tags():
    text = "Before.\n\n~~~python\nx = 1\n~~~\n\nAfter <br> end."
    assert flesch.strip_markdown(text) == "Before. After end."


def test_strip_markdown_keeps_list_item_text():
    text = "Items:\n\n- First item.\n- Second item.\n1. Third item."
    assert flesch.strip_markdown(text) == "Items: First item. Second item. Third item."


def test_strip_markdown_keeps_prices_that_are_not_math():
    text = "It cost $5 and later $10 to run."
    assert flesch.strip_markdown(text) == "It cost $5 and later $10 to run."

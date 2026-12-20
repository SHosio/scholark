#!/usr/bin/env python3
"""
Extract every active inline citation from a LaTeX or Pandoc-Markdown manuscript.

For each citation occurrence, returns the citekey, the file line number,
the surrounding claim sentence, and the sentences that follow it in the same
paragraph up to the next cite. Those often keep describing the cited paper.

Usage:
    python3 extract_citations.py <manuscript.tex>
    python3 extract_citations.py <manuscript.md> --format markdown
    python3 extract_citations.py <manuscript.tex> --keys Smith2020,Lee2019

Output: JSON list on stdout. One record per (citekey, occurrence) pair, with
`file` the file that holds the cite and `line` the line where the cite starts.
Multi-citekey commands like \\cite{A, B, C} become three rows. With --keys,
only the named citekeys are returned, and a named key the manuscript never
cites gets one warning line on stderr.

LaTeX: everything after an unescaped % is a comment and is ignored. A cite may
wrap across lines within a paragraph. \\input, \\include and \\subfile are
followed. A missing include, a circular include, or an include outside the
entry file's folder tree is skipped with one warning line on stderr.

Markdown: cites are matched per paragraph, and fenced code blocks are ignored.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# LaTeX cite commands. Covers \cite, \citep, \citet, \citeauthor, \citeyear,
# \autocite, \parencite, \textcite, \footcite (biblatex), starred forms, and optional [prenote][postnote] arguments.
LATEX_CITE_RE = re.compile(
    r"\\(?:cite[a-zA-Z]*|autocite[a-zA-Z]*|parencite[a-zA-Z]*|textcite[a-zA-Z]*|footcite[a-zA-Z]*)\*?"  # command name
    r"(?:\s*\[[^\]]*\]){0,2}"                    # optional [pre][post]
    r"\s*\{([^}]+)\}"                            # the {citekeys} group
)

# Pandoc-Markdown citation forms: [@key], [@key1; @key2], [-@key], [@key, p. 5]
PANDOC_CITE_RE = re.compile(r"\[(-?@[^\]]+)\]")

# LaTeX include commands. The {name} group is the included file.
LATEX_INCLUDE_RE = re.compile(r"\\(?:input|include|subfile)\s*\{([^}]+)\}")

# A % that is not escaped by a backslash starts a comment. An even run of
# backslashes before it (as in \\%) is a line break followed by a comment.
LATEX_COMMENT_RE = re.compile(r"(?<!\\)((?:\\\\)*)%.*")

FENCE_RE = re.compile(r"^\s*(```|~~~)")


def split_into_sentences(text: str) -> list[str]:
    """Cheap sentence splitter. Good enough for picking out the sentence
    containing a citation. Splits on '. ', '! ', '? ' that follow a non-digit."""
    parts = re.split(r"(?<=[^\d])(?<=[.!?])\s+(?=[A-Z\\])", text)
    return [p.strip() for p in parts if p.strip()]


def claim_and_following(text: str, match_start: int, cite_re: re.Pattern) -> tuple[str, list[str]]:
    """Return the sentence of `text` that holds the character offset `match_start`,
    and the sentences after it up to the next one that holds a cite."""
    sentences = split_into_sentences(text)
    index = len(sentences) - 1  # fallback
    # Reconstruct character offsets per sentence to find the one containing match_start.
    offset = 0
    for i, sent in enumerate(sentences):
        idx = text.find(sent, offset)
        if idx == -1:
            continue
        end = idx + len(sent)
        if idx <= match_start < end + 2:  # +2 for the splitting whitespace
            index = i
            break
        offset = end

    following = []
    for sent in sentences[index + 1:]:
        if cite_re.search(sent):
            break
        following.append(sent)
    return sentences[index], following


def claim_sentence_around(text: str, match_start: int) -> str:
    """Return the sentence of `text` that holds the character offset `match_start`."""
    return claim_and_following(text, match_start, LATEX_CITE_RE)[0]


def strip_comments(text: str) -> str:
    """Remove each unescaped % to the end of its line. Every newline is kept,
    so line numbers in the result match the source."""
    return "\n".join(LATEX_COMMENT_RE.sub(r"\1", line) for line in text.split("\n"))


def _paragraphs(lines: list[str], blank: list[bool]) -> list[tuple[str, list[tuple[int, int]]]]:
    """Group lines into paragraphs (runs of lines not marked blank).

    Returns (text, spans) per paragraph. The text joins the lines with single
    spaces, with runs of whitespace collapsed. spans holds (offset, line_no)
    for each line, where offset is where that line begins in the text.
    """
    paragraphs = []
    parts: list[str] = []
    spans: list[tuple[int, int]] = []
    length = 0

    def flush():
        nonlocal parts, spans, length
        if parts:
            paragraphs.append((" ".join(parts), spans))
        parts, spans, length = [], [], 0

    for i, line in enumerate(lines):
        if blank[i]:
            flush()
            continue
        piece = re.sub(r"\s+", " ", line).strip()
        if not piece:
            continue
        if parts:
            length += 1  # the joining space
        spans.append((length, i + 1))
        parts.append(piece)
        length += len(piece)
    flush()
    return paragraphs


def _line_at(spans: list[tuple[int, int]], pos: int) -> int:
    line_no = spans[0][1]
    for offset, n in spans:
        if offset > pos:
            break
        line_no = n
    return line_no


def _warn(msg: str) -> None:
    print(f"warning: {msg}", file=sys.stderr)


def _resolve_include(name: str, entry_dir: Path, current_dir: Path) -> Path | None:
    rel = Path(name.strip())
    if not rel.suffix:
        rel = rel.with_suffix(".tex")
    for base in (entry_dir, current_dir):
        candidate = base / rel
        if candidate.is_file():
            return candidate
    return None


def _inside(path: Path, folder: Path) -> bool:
    try:
        path.relative_to(folder)
    except ValueError:
        return False
    return True


def _walk_latex(path: Path, entry_dir: Path, stack: list[Path], records: list[dict]) -> None:
    raw = path.read_text(encoding="utf-8")
    raw_lines = raw.split("\n")
    lines = strip_comments(raw).split("\n")
    # Blankness comes from the source, so a comment-only line keeps its paragraph together.
    blank = [not l.strip() for l in raw_lines]

    for text, spans in _paragraphs(lines, blank):
        events = [(m.start(), "cite", m) for m in LATEX_CITE_RE.finditer(text)]
        events += [(m.start(), "include", m) for m in LATEX_INCLUDE_RE.finditer(text)]
        events.sort(key=lambda e: e[0])
        for pos, kind, m in events:
            line_no = _line_at(spans, pos)
            if kind == "cite":
                claim, following = claim_and_following(text, pos, LATEX_CITE_RE)
                for raw_key in m.group(1).split(","):
                    key = raw_key.strip()
                    if key:
                        records.append({
                            "citekey": key,
                            "file": str(path),
                            "line": line_no,
                            "claim_sentence": claim,
                            "following_sentences": following,
                        })
                continue

            name = m.group(1).strip()
            where = f"{path}:{line_no}"
            target = _resolve_include(name, entry_dir, path.parent)
            if target is None:
                _warn(f"skipped include {name} at {where}, file not found")
                continue
            resolved = target.resolve()
            if not _inside(resolved, entry_dir.resolve()):
                _warn(f"skipped include {name} at {where}, outside the folder of the main file")
                continue
            if resolved in stack:
                _warn(f"skipped include {name} at {where}, circular include")
                continue
            _walk_latex(target, entry_dir, stack + [resolved], records)


def parse_latex(path: Path) -> list[dict]:
    """Walk a LaTeX file and the files it includes, in document order."""
    path = Path(path)
    records: list[dict] = []
    _walk_latex(path, path.parent, [path.resolve()], records)
    return records


def parse_pandoc_markdown(path: Path) -> list[dict]:
    """Walk a Pandoc-Markdown file by paragraph. Citations look like [@key]
    or [@k1; @k2]. Fenced code blocks are ignored."""
    path = Path(path)
    lines = path.read_text(encoding="utf-8").split("\n")
    blank = []
    in_fence = False
    for line in lines:
        if FENCE_RE.match(line):
            in_fence = not in_fence
            blank.append(True)
        else:
            blank.append(in_fence or not line.strip())

    records: list[dict] = []
    for text, spans in _paragraphs(lines, blank):
        for m in PANDOC_CITE_RE.finditer(text):
            inner = m.group(1)  # e.g. "@key1; @key2, p. 5"
            # Extract every @citekey token (strip locator tail after first comma).
            key_tokens = re.findall(r"-?@([A-Za-z0-9_:\-]+)", inner)
            if not key_tokens:
                continue
            claim, following = claim_and_following(text, m.start(), PANDOC_CITE_RE)
            line_no = _line_at(spans, m.start())
            for key in key_tokens:
                records.append({
                    "citekey": key,
                    "file": str(path),
                    "line": line_no,
                    "claim_sentence": claim,
                    "following_sentences": following,
                })
    return records


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manuscript", type=Path, help="Path to .tex or .md manuscript")
    ap.add_argument(
        "--format",
        choices=("auto", "latex", "markdown"),
        default="auto",
        help="Manuscript format. Default: auto from extension.",
    )
    ap.add_argument(
        "--keys",
        default=None,
        help="Comma-separated citekeys. Return only their occurrences.",
    )
    args = ap.parse_args()

    if not args.manuscript.exists():
        print(f"manuscript not found: {args.manuscript}", file=sys.stderr)
        return 2

    fmt = args.format
    if fmt == "auto":
        suffix = args.manuscript.suffix.lower()
        fmt = "latex" if suffix in {".tex", ".ltx"} else "markdown"

    records = parse_latex(args.manuscript) if fmt == "latex" else parse_pandoc_markdown(args.manuscript)
    if args.keys is not None:
        wanted = [k.strip() for k in args.keys.split(",") if k.strip()]
        cited = {r["citekey"] for r in records}
        for key in wanted:
            if key not in cited:
                _warn(f"{key} is not cited in the manuscript")
        records = [r for r in records if r["citekey"] in wanted]
    json.dump(records, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""
Cross-check that every citekey in a citation inventory has a source in the
context folder, as `<citekey>.md` or `<citekey>.pdf`. When both exist the
markdown is used. A file named `<citekey> <anything>`, such as
`<citekey> - <Title>.md`, counts when no file has the exact name. Two such
files of one type for one citekey are reported as ambiguous.

Usage:
    python3 check_coverage.py <citation-inventory.json> <context-folder> [--bib references.bib]

Output: JSON on stdout with three lists:
    {
      "covered":   [{"citekey": "...", "occurrences": N,
                     "source_path": "...", "source_type": "md" | "pdf"}, ...],
      "missing":   [{"citekey": "...", "occurrences": N, "bib_title": "..." | null}, ...],
      "ambiguous": [{"citekey": "...", "occurrences": N, "candidates": ["...", ...]}, ...]
    }

Exit code: 0 if every citekey is covered, 1 otherwise. Useful for shell gating.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


BIB_ENTRY_RE = re.compile(
    r"^@[A-Za-z]+\{\s*([^,\s]+)\s*,",
    re.MULTILINE,
)
BIB_TITLE_RE = re.compile(
    r"title\s*=\s*[{\"]([^{}\"]*(?:\{[^{}]*\}[^{}\"]*)*)[}\"]",
    re.IGNORECASE,
)


def load_bib_titles(bib_path: Path) -> dict[str, str]:
    """Return a {citekey: title} map. Best effort parser; survives nested braces in title."""
    titles: dict[str, str] = {}
    text = bib_path.read_text(encoding="utf-8", errors="replace")
    # Split on @entry boundaries, then for each chunk pull citekey + title.
    chunks = re.split(r"(?=^@[A-Za-z]+\{)", text, flags=re.MULTILINE)
    for chunk in chunks:
        key_match = BIB_ENTRY_RE.match(chunk)
        if not key_match:
            continue
        citekey = key_match.group(1)
        title_match = BIB_TITLE_RE.search(chunk)
        title = title_match.group(1).strip() if title_match else ""
        titles[citekey] = re.sub(r"\s+", " ", title)
    return titles


def find_source(citekey: str, folder: Path) -> tuple[Path | None, list[Path]]:
    """Return (source, candidates). The exact name wins, markdown before PDF.
    Otherwise a single file named `<citekey> <anything>` is the source, again
    markdown before PDF. Several such files of one type come back as candidates."""
    for ext in ("md", "pdf"):
        exact = folder / f"{citekey}.{ext}"
        if exact.is_file():
            return exact, []
    for ext in ("md", "pdf"):
        titled = sorted(p for p in folder.glob(f"*.{ext}") if p.name.startswith(citekey + " "))
        if len(titled) == 1:
            return titled[0], []
        if titled:
            return None, titled
    return None, []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("inventory", type=Path, help="JSON from extract_citations.py")
    ap.add_argument("context_folder", type=Path, help="Directory of <citekey>.md or <citekey>.pdf files")
    ap.add_argument("--bib", type=Path, default=None, help="Optional bibtex file for titles")
    args = ap.parse_args()

    if not args.inventory.exists():
        print(f"inventory not found: {args.inventory}", file=sys.stderr)
        return 2
    if not args.context_folder.is_dir():
        print(f"context folder not a directory: {args.context_folder}", file=sys.stderr)
        return 2

    records = json.loads(args.inventory.read_text(encoding="utf-8"))
    counts = Counter(r["citekey"] for r in records)

    bib_titles = load_bib_titles(args.bib) if args.bib and args.bib.exists() else {}

    covered: list[dict] = []
    missing: list[dict] = []
    ambiguous: list[dict] = []
    for citekey, n in sorted(counts.items()):
        source, candidates = find_source(citekey, args.context_folder)
        if source:
            covered.append({
                "citekey": citekey,
                "occurrences": n,
                "source_path": str(source),
                "source_type": source.suffix[1:],
            })
        elif candidates:
            ambiguous.append({
                "citekey": citekey,
                "occurrences": n,
                "candidates": [str(c) for c in candidates],
            })
        else:
            missing.append({
                "citekey": citekey,
                "occurrences": n,
                "bib_title": bib_titles.get(citekey),
            })

    json.dump({"covered": covered, "missing": missing, "ambiguous": ambiguous},
              sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0 if not (missing or ambiguous) else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Check a paper-explainer page against its manuscript, and embed its figures.

    python3 build_page.py <page.html> <manuscript>           # check only
    python3 build_page.py <page.html> <manuscript> --embed   # check, then embed figures in place

The check lists
  - numbers on the page that the manuscript does not hold,
  - quotes on the page that the manuscript does not hold word for word,
  - anything the page would fetch from the network,
  - places where the page's own prose breaks a default writing rule
    (em-dashes, colons in running text, sentences shaped as an antithesis,
    headings built as a question clause). Quotes are left out of this.

Text inside an element with the class `background`, `worked`, `src` or `meta`
is not checked, since it does not claim to be printed in the paper. Neither is
a `<nav>` element or the number that opens a heading.

`--embed` replaces each local image reference with a data URI, so the page is
one file. A PDF figure is swapped for a PNG or JPG of the same name when one
lies beside it, and is converted otherwise (pdftoppm, sips or magick).

Standard library only. Exit code 0 when the check is clean, 1 when it lists a
number, a quote, a fetch or a figure, 2 on a usage error. Style lines are
prompts for the writer and leave the exit code alone.
"""
from __future__ import annotations

import argparse
import base64
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

UNCHECKED_CLASSES = {"background", "worked", "src", "meta"}
NO_STYLE_CLASSES = {"quote", "src", "meta"}
BLOCK_TAGS = {
    "p", "div", "li", "td", "th", "tr", "dt", "dd", "section", "figcaption",
    "blockquote", "summary", "details", "text", "h1", "h2", "h3", "h4", "h5", "h6",
}
HEADING_LIKE = {"h1", "h2", "h3", "h4", "h5", "h6", "summary"}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "source", "track", "wbr",
}
FETCHING_TAGS = {
    "link", "script", "img", "iframe", "source", "video", "audio", "image",
    "embed", "object", "use", "track",
}
HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
IMAGE_EXTENSIONS = [".png", ".jpg", ".jpeg", ".svg", ".gif", ".webp", ".pdf"]


# ---------------------------------------------------------------- manuscript

def strip_tex_comments(text: str) -> str:
    """Drop everything from an unescaped % to the end of its line."""
    return re.sub(r"(?<!\\)%.*", "", text)


def read_manuscript(main: Path) -> str:
    """Return the manuscript text, with the files it pulls in and its .bib files."""
    seen: set[Path] = set()
    parts: list[str] = []

    def visit(path: Path) -> None:
        path = path.resolve()
        if path in seen or not path.is_file():
            return
        seen.add(path)
        raw = path.read_text(encoding="utf-8", errors="replace")
        text = strip_tex_comments(raw) if path.suffix in {".tex", ".bib"} else raw
        parts.append(text)
        if path.suffix != ".tex":
            return
        for name in re.findall(r"\\(?:input|include|subfile)\s*\{([^}]+)\}", text):
            name = name.strip()
            for base in (main.parent, path.parent):  # LaTeX resolves against the main file
                visit(base / name)
                visit(base / (name + ".tex"))
        for group in re.findall(r"\\(?:bibliography|addbibresource)\s*\{([^}]+)\}", text):
            for name in group.split(","):
                bib = main.parent / name.strip()
                visit(bib if bib.suffix else bib.with_suffix(".bib"))

    visit(main)
    return "\n".join(parts)


# ------------------------------------------------------------------- numbers

_PAGE_NUMBER = re.compile(
    r"(?<![A-Za-z\d.])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|(?<![A-Za-z\d.])\.\d+"
)
_SOURCE_NUMBER = re.compile(r"\d+(?:\.\d+)?|\.\d+")


def normalize_number(token: str) -> str:
    token = token.replace(",", "")
    if "." in token:
        whole, frac = token.split(".", 1)
        whole = whole.lstrip("0")
        return f"{whole}.{frac}"
    return token.lstrip("0") or "0"


def manuscript_numbers(text: str) -> set[str]:
    text = text.replace("{,}", ",")
    text = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", text)
    return {normalize_number(t) for t in _SOURCE_NUMBER.findall(text)}


def is_small_integer(token: str) -> bool:
    """Counts and ordinals below ten, which prose often writes as words."""
    return token.isdigit() and int(token) < 10


def missing_numbers(page_text: str, source_numbers: set[str]) -> list[tuple[str, str]]:
    """Numbers in the page text that the manuscript lacks, each with its context."""
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for match in _PAGE_NUMBER.finditer(page_text):
        raw = match.group(0)
        token = normalize_number(raw)
        if is_small_integer(token) or token in source_numbers or token in seen:
            continue
        seen.add(token)
        start, end = max(0, match.start() - 45), min(len(page_text), match.end() + 45)
        context = " ".join(page_text[start:end].split())
        out.append((raw, context))
    return out


# -------------------------------------------------------------------- quotes

def words(text: str) -> list[str]:
    """Lower-case words and numbers, with LaTeX markup and punctuation removed."""
    text = re.sub(r"\\(?:cite\w*|ref|autoref|cref|Cref|label|footnote)\s*(?:\[[^\]]*\])*\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    text = text.replace("~", " ")
    return re.findall(r"[a-z0-9]+", text.lower())


def contains_run(haystack: list[str], needle: list[str]) -> bool:
    if not needle:
        return True
    first, n = needle[0], len(needle)
    for i, word in enumerate(haystack):
        if word == first and haystack[i:i + n] == needle:
            return True
    return False


def missing_quotes(quotes: list[str], source_text: str) -> list[str]:
    """Quotes that are not in the manuscript word for word. An ellipsis splits a quote."""
    source_words = words(source_text)
    out: list[str] = []
    for quote in quotes:
        pieces = re.split(r"\[?(?:\.\.\.|…)\]?", quote)
        if not all(contains_run(source_words, words(piece)) for piece in pieces):
            out.append(" ".join(quote.split()))
    return out


# ---------------------------------------------------------------------- page

class PageReader(HTMLParser):
    """Collects the checked text, the quotes and the network references of a page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool, bool, bool]] = []  # tag, unchecked, quote, no style
        self.prose: list[str] = []
        self.headings: list[str] = []
        self._heading: list[str] | None = None
        self.text: list[str] = []
        self.quotes: list[str] = []
        self._quote: list[str] | None = None
        self._heading_start = False
        self.remote: list[str] = []

    def _unchecked(self) -> bool:
        return any(entry[1] for entry in self.stack)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = set((attrs.get("class") or "").split())
        if tag in FETCHING_TAGS:
            for key in ("src", "href", "xlink:href", "data", "srcset", "poster"):
                value = (attrs.get(key) or "").strip()
                if re.match(r"(?:https?:)?//", value):
                    self.remote.append(f"<{tag} {key}=\"{value[:80]}\">")
        if tag in VOID_TAGS:
            if tag in {"br", "hr"}:
                self.prose.append("\n")
            return
        if tag in BLOCK_TAGS:
            self.prose.append("\n")
        if tag in HEADING_LIKE and self._heading is None:
            self._heading = []
        unchecked = bool(classes & UNCHECKED_CLASSES) or tag in {"script", "style", "nav"}
        if tag in HEADING_TAGS:
            self._heading_start = True
        quote = "quote" in classes
        if quote and self._quote is None and not self._unchecked():
            self._quote = []
        no_style = bool(classes & NO_STYLE_CLASSES) or tag in {"script", "style"}
        self.stack.append((tag, unchecked, quote, no_style))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                closed = self.stack[i:]
                del self.stack[i:]
                if self._quote is not None and any(e[2] for e in closed) \
                        and not any(e[2] for e in self.stack):
                    self.quotes.append("".join(self._quote))
                    self._quote = None
                break
        self.text.append(" ")
        self.prose.append("\n" if tag in BLOCK_TAGS else " ")
        if tag in HEADING_LIKE and self._heading is not None \
                and not any(e[0] in HEADING_LIKE for e in self.stack):
            heading = " ".join("".join(self._heading).split())
            if heading:
                self.headings.append(heading)
            self._heading = None

    def handle_data(self, data):
        if self.stack and self.stack[-1][0] == "style":
            if re.search(r"@import|url\(\s*['\"]?(?:https?:)?//", data):
                self.remote.append("a stylesheet rule that fetches from the network")
            return
        if not any(entry[3] for entry in self.stack):
            self.prose.append(data)
            if self._heading is not None:
                self._heading.append(data)
        if self._unchecked():
            return
        if self._heading_start and data.strip():
            # "7. The analysis" numbers a part of the page, it claims nothing
            data = re.sub(r"^\s*\d+[.)]?(?=\s|$)", " ", data)
            self._heading_start = False
        self.text.append(data)
        if self._quote is not None:
            self._quote.append(data)


def read_page(html: str) -> PageReader:
    reader = PageReader()
    reader.feed(html)
    reader.close()
    return reader


# --------------------------------------------------------------------- style

_COLON = re.compile(r"[A-Za-z)\"\u201d]:\s+[A-Za-z\"\u201c(]")
_ANTITHESIS = re.compile(
    r",\s+not\b"
    r"|\bnot\b[^.;]{0,70},\s+but\b"
    r"|\b(?:is|are|was|were|does|do|did)(?:n[\u2019']t| not)\b[^.]{0,70}\.\s+(?:It|They|This|That)(?:[\u2019']s| is| are| was)\b"
    r"|\bnot (?:just|only|merely|simply)\b"
    r"|\brather than\b",
    re.IGNORECASE,
)
_QUESTION_HEADING = re.compile(r"^(?:\d+[.)]?\s+)?(?:What|Why|How|Where|When|Which|Who)\b")


def style_findings(reader: PageReader) -> dict[str, list[str]]:
    """Places where the page's own prose breaks a default writing rule."""
    found: dict[str, list[str]] = {"em-dashes": [], "colons": [], "antithesis": []}
    for line in "".join(reader.prose).split("\n"):
        line = " ".join(line.split())
        if not line:
            continue
        if _ANTITHESIS.search(line):
            found["antithesis"].append(line)
        for sentence in re.split(r"(?<=[.?!])\s+", line):
            if "\u2014" in sentence:
                found["em-dashes"].append(sentence)
            if _COLON.search(sentence):
                found["colons"].append(sentence)
    found["question headings"] = [h for h in reader.headings if _QUESTION_HEADING.match(h)]
    return found


# ------------------------------------------------------------------- figures

def find_image(ref: str, paper_dir: Path, page_dir: Path) -> Path | None:
    """Resolve a figure reference against the paper folder, then the page's folder."""
    for base in (paper_dir, page_dir):
        candidate = (base / ref)
        if candidate.is_file():
            return candidate
        if candidate.suffix == "":
            for ext in IMAGE_EXTENSIONS:
                with_ext = candidate.with_name(candidate.name + ext)
                if with_ext.is_file():
                    return with_ext
    return None


def pdf_to_png(pdf: Path) -> bytes | None:
    """First page of a PDF as PNG bytes, or None when no converter is at hand."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "figure.png"
        commands = []
        if shutil.which("pdftoppm"):
            commands.append(["pdftoppm", "-png", "-r", "200", "-singlefile", "-f", "1",
                             str(pdf), str(out.with_suffix(""))])
        if shutil.which("sips"):
            commands.append(["sips", "-s", "format", "png", str(pdf), "--out", str(out)])
        if shutil.which("magick"):
            commands.append(["magick", "-density", "200", f"{pdf}[0]", str(out)])
        for command in commands:
            try:
                subprocess.run(command, check=True, capture_output=True, timeout=120)
            except (subprocess.SubprocessError, OSError):
                continue
            if out.is_file() and out.stat().st_size:
                return out.read_bytes()
    return None


def image_data_uri(path: Path) -> str | None:
    if path.suffix.lower() == ".pdf":
        for ext in (".png", ".jpg", ".jpeg"):
            sibling = path.with_suffix(ext)
            if sibling.is_file():
                return image_data_uri(sibling)
        data = pdf_to_png(path)
        if data is None:
            return None
        mime = "image/png"
    else:
        data = path.read_bytes()
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


_IMAGE_REF = re.compile(
    r"(<(?:img|image)\b[^>]*?\s(?:src|href|xlink:href)\s*=\s*)([\"'])(.*?)\2",
    re.IGNORECASE | re.DOTALL,
)


def local_image_refs(html: str) -> list[str]:
    return [m.group(3) for m in _IMAGE_REF.finditer(html)
            if not re.match(r"(?:data:|#|(?:https?:)?//)", m.group(3).strip())]


def embed_images(html: str, paper_dir: Path, page_dir: Path) -> tuple[str, list[str], list[str]]:
    """Return the page with local images embedded, the ones embedded, and the ones that failed."""
    embedded: list[str] = []
    failed: list[str] = []

    def swap(match: re.Match) -> str:
        ref = match.group(3).strip()
        if re.match(r"(?:data:|#|(?:https?:)?//)", ref):
            return match.group(0)
        path = find_image(ref, paper_dir, page_dir)
        uri = image_data_uri(path) if path else None
        if uri is None:
            failed.append(ref + ("" if path else " (file not found)"))
            return match.group(0)
        embedded.append(ref)
        return f"{match.group(1)}{match.group(2)}{uri}{match.group(2)}"

    return _IMAGE_REF.sub(swap, html), embedded, failed


# ---------------------------------------------------------------------- main

def check(html: str, source_text: str) -> dict[str, list]:
    reader = read_page(html)
    return {
        "numbers": missing_numbers("".join(reader.text), manuscript_numbers(source_text)),
        "quotes": missing_quotes(reader.quotes, source_text),
        "remote": reader.remote,
        "style": style_findings(reader),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("page", type=Path)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("--embed", action="store_true",
                        help="embed the figures into the page, in place")
    args = parser.parse_args(argv)
    if not args.page.is_file() or not args.manuscript.is_file():
        print("Both the page and the manuscript must be files that exist.", file=sys.stderr)
        return 2

    html = args.page.read_text(encoding="utf-8")
    source_text = read_manuscript(args.manuscript)
    found = check(html, source_text)
    paper_dir, page_dir = args.manuscript.resolve().parent, args.page.resolve().parent

    missing_files = [ref for ref in local_image_refs(html)
                     if find_image(ref.strip(), paper_dir, page_dir) is None]

    print(f"Numbers not in the manuscript: {len(found['numbers'])}")
    for raw, context in found["numbers"]:
        print(f"  {raw:<10} ...{context}...")
    print(f"Quotes not in the manuscript word for word: {len(found['quotes'])}")
    for quote in found["quotes"]:
        print(f"  \"{quote[:160]}{'...' if len(quote) > 160 else ''}\"")
    print(f"Network fetches: {len(found['remote'])}")
    for item in found["remote"]:
        print(f"  {item}")
    print(f"Figure files not found: {len(missing_files)}")
    for ref in missing_files:
        print(f"  {ref}")

    style = found["style"]
    print(f"Style, outside quotes: {sum(len(v) for v in style.values())}")
    for kind, items in style.items():
        for item in items:
            print(f"  [{kind}] {item[:150]}{'...' if len(item) > 150 else ''}")

    failed: list[str] = []
    if args.embed:
        html, embedded, failed = embed_images(html, paper_dir, page_dir)
        args.page.write_text(html, encoding="utf-8")
        print(f"Figures embedded: {len(embedded)}")
        if failed:
            print(f"Figures left as links: {len(failed)}")
            for ref in failed:
                print(f"  {ref}")
        print(f"Wrote {args.page} ({len(html.encode('utf-8')) // 1024} KB)")

    clean = not (found["numbers"] or found["quotes"] or found["remote"]
                 or missing_files or failed)
    return 0 if clean else 1


if __name__ == "__main__":
    sys.exit(main())

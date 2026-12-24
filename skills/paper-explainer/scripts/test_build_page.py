"""Tests for build_page.py. Run from this folder with
    uv run --with pytest python -m pytest -q
"""
import base64
from pathlib import Path

import build_page as bp

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
)

TEX = r"""
\section{Results}
% a comment with 999 that is no part of the paper
We recruited 128 adults~\cite{Locke2002}. The interaction was significant,
$F(1, 124) = 5.35$, $p = .022$, $\eta^2_p = .041$. The mean rose by $+0.14$
on a 1--5 scale, and 95\% of sessions ran under 1{,}200 seconds.
\input{sections/method}
\bibliography{refs}
"""


def paper(tmp_path: Path) -> Path:
    (tmp_path / "sections").mkdir()
    (tmp_path / "sections" / "method.tex").write_text("Each cell held 32 participants.")
    (tmp_path / "refs.bib").write_text("@article{Locke2002, year = {2002}, pages = {705--717}}")
    main = tmp_path / "paper.tex"
    main.write_text(TEX)
    return main


def numbers_missing(html: str, main: Path) -> list[str]:
    return [raw for raw, _ in bp.check(html, bp.read_manuscript(main))["numbers"]]


def test_numbers_the_manuscript_holds_pass(tmp_path):
    main = paper(tmp_path)
    html = "<p>128 adults, F(1, 124) = 5.35, p = 0.022, +0.14, 95%, 1,200 seconds, 32 per cell, 2002.</p>"
    assert numbers_missing(html, main) == []


def test_a_number_the_manuscript_lacks_is_listed(tmp_path):
    main = paper(tmp_path)
    assert numbers_missing("<p>We recruited 130 adults (d = 0.97).</p>", main) == ["130", "0.97"]


def test_a_changed_decimal_is_listed(tmp_path):
    main = paper(tmp_path)
    assert numbers_missing("<p>F = 5.4 and p = .0220</p>", main) == ["5.4", ".0220"]


def test_a_number_in_a_comment_is_not_part_of_the_manuscript(tmp_path):
    main = paper(tmp_path)
    assert numbers_missing("<p>999 people</p>", main) == ["999"]


def test_small_counts_and_labels_are_skipped(tmp_path):
    main = paper(tmp_path)
    assert numbers_missing("<p>The 4 conditions of the 2x2 design test H1 and RQ2.</p>", main) == []


def test_background_pointer_and_meta_text_is_not_checked(tmp_path):
    main = paper(tmp_path)
    html = (
        '<div class="background"><p>A test at alpha = 0.05 with 80 cases.</p></div>'
        '<span class="src">Results, lines 410-415</span>'
        '<p class="worked">0.28 minus 0.14 is 0.141, worked out here.</p>'
        '<p class="meta">Built 2026-12-24 14:31</p>'
        "<style>.a{width:640px}</style><script>var x = 4711;</script>"
        "<p>But 77 is checked.</p>"
    )
    assert numbers_missing(html, main) == ["77"]


def test_part_numbers_in_headings_and_the_contents_list_are_skipped(tmp_path):
    main = paper(tmp_path)
    html = (
        '<nav><ol><li><a href="#p11">11. Related work</a></li></ol></nav>'
        '<h2 id="p11">11. Related work</h2><h3><span>12</span> Questions</h3>'
        "<h2>The 77 raters</h2>"
    )
    assert numbers_missing(html, main) == ["77"]


def test_numbers_in_a_diagram_are_checked(tmp_path):
    main = paper(tmp_path)
    assert numbers_missing('<svg><text x="10" y="20">n = 31</text></svg>', main) == ["31"]


def test_a_quote_is_matched_through_latex_markup(tmp_path):
    main = paper(tmp_path)
    html = '<blockquote class="quote">We recruited 128 adults. The interaction was significant</blockquote>'
    assert bp.check(html, bp.read_manuscript(main))["quotes"] == []


def test_an_ellipsis_splits_a_quote(tmp_path):
    main = paper(tmp_path)
    html = '<p class="quote">We recruited 128 adults [...] on a 1–5 scale</p>'
    assert bp.check(html, bp.read_manuscript(main))["quotes"] == []


def test_a_reworded_quote_is_listed(tmp_path):
    main = paper(tmp_path)
    html = '<blockquote class="quote">We recruited 128 <em>grown</em> adults.</blockquote>'
    assert bp.check(html, bp.read_manuscript(main))["quotes"] == ["We recruited 128 grown adults."]


def test_network_fetches_are_listed(tmp_path):
    main = paper(tmp_path)
    html = (
        '<link rel="stylesheet" href="https://fonts.example/css">'
        '<script src="//cdn.example/x.js"></script>'
        "<style>@import url(a.css);</style>"
        '<a href="https://doi.org/10.1/x">a plain link is fine</a>'
    )
    assert len(bp.check(html, bp.read_manuscript(main))["remote"]) == 3


def test_embed_resolves_a_latex_style_reference_and_prefers_a_png_beside_a_pdf(tmp_path):
    main = paper(tmp_path)
    (tmp_path / "figures").mkdir()
    (tmp_path / "figures" / "fig_a.pdf").write_bytes(b"%PDF-1.4 not a real pdf")
    (tmp_path / "figures" / "fig_a.png").write_bytes(PNG)
    page_dir = tmp_path / ".scholark" / "reports" / "paper-explainer"
    page_dir.mkdir(parents=True)
    html = '<img alt="A" src="figures/fig_a.pdf"><img src=\'figures/fig_a\'><img src="data:image/png;base64,AAAA">'
    out, embedded, failed = bp.embed_images(html, tmp_path, page_dir)
    assert embedded == ["figures/fig_a.pdf", "figures/fig_a"] and failed == []
    assert out.count("data:image/png;base64," + base64.b64encode(PNG).decode()) == 2
    assert "figures/fig_a" not in out


def test_embed_reports_a_file_it_cannot_find(tmp_path):
    main = paper(tmp_path)
    out, embedded, failed = bp.embed_images('<img src="figures/none.png">', tmp_path, tmp_path)
    assert embedded == [] and failed == ["figures/none.png (file not found)"]
    assert out == '<img src="figures/none.png">'


def test_main_embeds_in_place_and_returns_one_when_the_check_lists_something(tmp_path, capsys):
    main = paper(tmp_path)
    (tmp_path / "fig.png").write_bytes(PNG)
    page = tmp_path / "page.html"
    page.write_text('<p>128 adults</p><img src="fig.png">')
    assert bp.main([str(page), str(main)]) == 0
    assert 'src="fig.png"' in page.read_text()
    assert bp.main([str(page), str(main), "--embed"]) == 0
    assert "data:image/png;base64," in page.read_text()
    page.write_text("<p>131 adults</p>")
    assert bp.main([str(page), str(main)]) == 1
    assert "131" in capsys.readouterr().out
    page.write_text("<h2>Why it matters</h2><p>128 adults</p>")
    assert bp.main([str(page), str(main)]) == 0
    assert "[question headings] Why it matters" in capsys.readouterr().out


def style(html: str, tmp_path: Path) -> dict:
    return bp.check(html, bp.read_manuscript(paper(tmp_path)))["style"]


def test_style_lists_em_dashes_colons_antithesis_and_question_headings(tmp_path):
    html = (
        "<h2>3. Why it matters</h2><h3>The interaction test</h3>"
        "<p>The coach helped \u2014 a lot.</p>"
        "<p><b>Plain words:</b> the two supports add up.</p>"
        "<p>This is a rating by people, not the coach's own score.</p>"
        "<p>The test isn't about means. It's about ranks.</p>"
        "<p>Sessions began at 9:30 and the ratio was 3:1.</p>"
    )
    found = style(html, tmp_path)
    assert found["question headings"] == ["3. Why it matters"]
    assert found["em-dashes"] == ["The coach helped \u2014 a lot."]
    assert found["colons"] == ["Plain words: the two supports add up."]
    assert len(found["antithesis"]) == 2


def test_style_leaves_quotes_pointers_and_meta_alone_and_reads_background(tmp_path):
    html = (
        '<blockquote class="quote">We recruited 128 adults \u2014 not students: all of them.</blockquote>'
        '<span class="src">Source: Results, lines 2 to 4</span><p class="meta">Built: today</p>'
        '<div class="background"><p>Remember: ranks ignore distance.</p></div>'
    )
    found = style(html, tmp_path)
    assert found["em-dashes"] == [] and found["antithesis"] == []
    assert found["colons"] == ["Remember: ranks ignore distance."]


def test_clean_prose_lists_no_style_lines(tmp_path):
    html = "<h2>The interaction test</h2><p>The paper does not report a pilot result. It ran one session.</p>"
    assert not any(style(html, tmp_path).values())

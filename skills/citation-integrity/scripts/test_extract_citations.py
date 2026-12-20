"""Tests for extract_citations.py: wrapped cites, comments, includes and code fences."""

import os
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import extract_citations as ec


WRAPPED = (
    "Prior work shows that trust in AI depends on\n"
    "transparency \\cite{smith2020,\n"
    "jones2021} and on prior experience \\parencite{lee2019}. % old \\cite{dead2001}\n"
    "\\nocite{*}\n"
)


def test_wrapped_cite_and_trailing_comment(tmp_path):
    p = tmp_path / "main.tex"; p.write_text(WRAPPED)
    recs = ec.parse_latex(p)
    assert [r["citekey"] for r in recs] == ["smith2020", "jones2021", "lee2019"]
    assert recs[0]["line"] == 2
    assert recs[0]["claim_sentence"] == (
        "Prior work shows that trust in AI depends on transparency "
        "\\cite{smith2020, jones2021} and on prior experience \\parencite{lee2019}."
    )


def test_escaped_percent_is_no_comment(tmp_path):
    p = tmp_path / "main.tex"; p.write_text("Accuracy rose by 20\\% \\cite{k1}.\n")
    recs = ec.parse_latex(p)
    assert recs[0]["citekey"] == "k1" and "20\\%" in recs[0]["claim_sentence"]


def test_follows_nested_input_and_names_missing(tmp_path, capsys):
    (tmp_path / "sections").mkdir()
    (tmp_path / "main.tex").write_text("\\input{sections/rw}\n\\input{gone}\n")
    (tmp_path / "sections" / "rw.tex").write_text("See \\cite{a1}.\n\\input{sections/deep}\n")
    (tmp_path / "sections" / "deep.tex").write_text("And \\citet{b2} agree.\n")
    recs = ec.parse_latex(tmp_path / "main.tex")
    assert [(r["citekey"], Path(r["file"]).name) for r in recs] == [("a1", "rw.tex"), ("b2", "deep.tex")]
    assert "gone" in capsys.readouterr().err


def test_circular_include_ends(tmp_path):
    (tmp_path / "a.tex").write_text("\\cite{k}\n\\input{b}\n")
    (tmp_path / "b.tex").write_text("\\input{a}\n")
    assert [r["citekey"] for r in ec.parse_latex(tmp_path / "a.tex")] == ["k"]


def test_commented_input_is_skipped(tmp_path):
    (tmp_path / "main.tex").write_text("% \\input{old}\nText \\cite{k}.\n")
    (tmp_path / "old.tex").write_text("\\cite{dead}\n")
    assert [r["citekey"] for r in ec.parse_latex(tmp_path / "main.tex")] == ["k"]


def test_markdown_paragraph_and_code_fence(tmp_path):
    p = tmp_path / "paper.md"
    p.write_text("Trust depends on\ntransparency [@a1; @b2, p. 5].\n\n```\n[@dead]\n```\n")
    recs = ec.parse_pandoc_markdown(p)
    assert [r["citekey"] for r in recs] == ["a1", "b2"]
    assert recs[0]["claim_sentence"] == "Trust depends on transparency [@a1; @b2, p. 5]."


FOLLOW = (
    "Smith found that trust rises with transparency \\cite{a1}. They also found\n"
    "that the effect fades after a week. It held for novices only. Other work\n"
    "disagrees \\cite{b2}. We build on both.\n"
)


def test_following_sentences_run_to_the_next_cite(tmp_path):
    p = tmp_path / "main.tex"; p.write_text(FOLLOW)
    recs = {r["citekey"]: r for r in ec.parse_latex(p)}
    assert recs["a1"]["following_sentences"] == [
        "They also found that the effect fades after a week.",
        "It held for novices only.",
    ]
    assert recs["b2"]["following_sentences"] == ["We build on both."]


def test_following_sentences_stop_at_the_paragraph(tmp_path):
    p = tmp_path / "paper.md"
    p.write_text("Trust depends on transparency [@a1]. It fades fast.\n\nA new paragraph.\n")
    recs = ec.parse_pandoc_markdown(p)
    assert recs[0]["following_sentences"] == ["It fades fast."]


def test_keys_option_keeps_only_the_named_keys(tmp_path):
    import json, subprocess
    p = tmp_path / "main.tex"; p.write_text(FOLLOW)
    script = os.path.join(HERE, "extract_citations.py")
    proc = subprocess.run([sys.executable, script, str(p), "--keys", "b2, gone9"],
                          capture_output=True, text=True)
    assert [r["citekey"] for r in json.loads(proc.stdout)] == ["b2"]
    assert "gone9" in proc.stderr

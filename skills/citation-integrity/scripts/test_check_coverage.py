"""Tests for check_coverage.py: a context folder may hold a PDF or a markdown per citekey."""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, 'check_coverage.py')

BIB = """@article{k4,
  title = {A Paper Nobody Has},
  year = {2020},
}
"""


def run(tmp_path):
    ctx = tmp_path / 'context'
    ctx.mkdir()
    (ctx / 'k1.md').write_text('# k1\n')
    (ctx / 'k2.pdf').write_bytes(b'%PDF-1.4\n')
    (ctx / 'k3.md').write_text('# k3\n')
    (ctx / 'k3.pdf').write_bytes(b'%PDF-1.4\n')
    inv = tmp_path / 'inventory.json'
    inv.write_text(json.dumps([
        {'citekey': k, 'file': 'main.tex', 'line': 1, 'claim_sentence': 's'}
        for k in ('k1', 'k2', 'k3', 'k4', 'k1')
    ]))
    bib = tmp_path / 'refs.bib'
    bib.write_text(BIB)
    proc = subprocess.run([sys.executable, SCRIPT, str(inv), str(ctx), '--bib', str(bib)],
                          capture_output=True, text=True)
    return proc.returncode, json.loads(proc.stdout), ctx


def test_source_type_per_citekey(tmp_path):
    code, out, ctx = run(tmp_path)
    covered = {c['citekey']: c for c in out['covered']}
    assert covered['k1'] == {'citekey': 'k1', 'occurrences': 2,
                             'source_path': str(ctx / 'k1.md'), 'source_type': 'md'}
    assert covered['k2']['source_type'] == 'pdf'
    assert covered['k2']['source_path'] == str(ctx / 'k2.pdf')
    assert covered['k3']['source_type'] == 'md'
    assert covered['k3']['source_path'] == str(ctx / 'k3.md')
    assert all('md_path' not in c for c in out['covered'])


def test_missing_source_lists_bib_title_and_exits_1(tmp_path):
    code, out, _ = run(tmp_path)
    assert code == 1
    assert out['missing'] == [{'citekey': 'k4', 'occurrences': 1,
                               'bib_title': 'A Paper Nobody Has'}]

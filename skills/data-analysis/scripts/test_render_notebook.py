"""Tests for render_notebook.py, which renders a Quarto notebook through a kernel on unix sockets.

The argument checks run anywhere. The end-to-end renders need Quarto on the PATH and are skipped
without it.
"""

import os
import shutil
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render_notebook

SCRIPT = os.path.join(HERE, 'render_notebook.py')

needs_quarto = pytest.mark.skipif(shutil.which('quarto') is None,
                                  reason='Quarto is not on the PATH')

FRONT_MATTER = """---
title: Test
format:
  html:
    embed-resources: true
jupyter: python3
---

"""


def write_notebook(folder, name, cells):
    path = folder / name
    body = ''.join(f"```{{python}}\n{cell}\n```\n\n" for cell in cells)
    path.write_text(FRONT_MATTER + body)
    return path


# --- arguments ---

def test_no_argument_fails():
    assert render_notebook.main([SCRIPT]) == 1


def test_two_arguments_fail(tmp_path):
    a = write_notebook(tmp_path, 'a.qmd', ['1'])
    b = write_notebook(tmp_path, 'b.qmd', ['1'])
    assert render_notebook.main([SCRIPT, str(a), str(b)]) == 1


def test_file_that_is_no_qmd_fails(tmp_path):
    path = tmp_path / 'notes.txt'
    path.write_text('hello')
    assert render_notebook.main([SCRIPT, str(path)]) == 1


def test_missing_qmd_fails(tmp_path):
    assert render_notebook.main([SCRIPT, str(tmp_path / 'absent.qmd')]) == 1


def test_missing_quarto_fails(tmp_path, monkeypatch):
    path = write_notebook(tmp_path, 'results.qmd', ['1'])
    monkeypatch.setattr(render_notebook.shutil, 'which', lambda name: None)
    assert render_notebook.main([SCRIPT, str(path)]) == 1
    assert not path.with_suffix('.html').exists()


# --- end to end ---

@needs_quarto
def test_renders_notebook_beside_itself(tmp_path):
    path = write_notebook(tmp_path, 'results.qmd', [
        'import os',
        "open('written.txt', 'w').write(os.getcwd())",
        'print(2 + 2)',
    ])
    assert render_notebook.main([SCRIPT, str(path)]) == 0
    assert path.with_suffix('.html').is_file()
    # The code ran from the notebook's own folder.
    written = tmp_path / 'written.txt'
    assert os.path.realpath(written.read_text()) == os.path.realpath(tmp_path)
    assert not (tmp_path / 'results.run.ipynb').exists()
    assert not (tmp_path / 'results.run_files').exists()


@needs_quarto
def test_failing_cell_writes_no_report(tmp_path):
    path = write_notebook(tmp_path, 'results.qmd', [
        'x = 1',
        "raise ValueError('broken on purpose')",
    ])
    assert render_notebook.main([SCRIPT, str(path)]) == 1
    assert not path.with_suffix('.html').exists()
    assert not (tmp_path / 'results.run.ipynb').exists()
    assert not (tmp_path / 'results.run_files').exists()

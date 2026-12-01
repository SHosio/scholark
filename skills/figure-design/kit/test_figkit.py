"""Tests for figkit.py, the figure kit for HCI papers.

They check page sizes against the ACM templates, the caption sentences the
skill relies on, edge cases in real study data, and that the palette stays
readable in greyscale and under colour vision deficiency.
"""

import itertools
import os
import sys
import warnings

import matplotlib
matplotlib.use('Agg')
import matplotlib as mpl
import numpy as np
import pandas as pd
import pytest
from matplotlib.container import BarContainer, ErrorbarContainer
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figkit


@pytest.fixture
def tidy():
    rng = np.random.default_rng(42)
    rows = []
    for cond, mu in [('A', 3.0), ('B', 4.0), ('C', 5.0)]:
        for p in range(12):
            rows.append({'condition': cond,
                         'measure': rng.normal(mu, 1.0),
                         'participant': f'P{p + 1}'})
    return pd.DataFrame(rows)


@pytest.fixture
def likert():
    levels = ['Strongly disagree', 'Disagree', 'Neutral', 'Agree',
              'Strongly agree']
    rows = []
    for grp, answers in [('Tool', ['Agree', 'Agree', 'Strongly agree',
                                   'Neutral', 'Disagree']),
                         ('Baseline', ['Disagree', 'Neutral', 'Neutral',
                                       'Agree', 'Disagree', 'Agree'])]:
        for a in answers:
            rows.append({'group': grp, 'answer': a})
    return pd.DataFrame(rows), levels


def _main_ax(fig):
    return fig.axes[0]


def _bar_heights(fig):
    return [p.get_height() for p in _main_ax(fig).patches
            if isinstance(p, Rectangle)]


def _marker_lines(fig):
    return [ln for ln in _main_ax(fig).lines
            if ln.get_marker() in figkit.MARKERS]


def _drawn_points(fig, chart):
    if chart == 'bar_ci':
        return len(_bar_heights(fig))
    return sum(len(ln.get_xdata()) for ln in _marker_lines(fig))


def _with_levels(tidy, k):
    data = tidy.copy()
    data['version'] = [f'v{i % k:02d}' for i in range(len(data))]
    return data


def _bar_cues(fig):
    return [(tuple(c.patches[0].get_facecolor()), c.patches[0].get_hatch()
             or '') for c in _main_ax(fig).containers
            if isinstance(c, BarContainer)]


def _box_cues(fig):
    return {(tuple(p.get_facecolor()), p.get_hatch() or '')
            for p in _main_ax(fig).patches}


def _line_cues(fig):
    return [(ln.get_color(), ln.get_marker()) for ln in _marker_lines(fig)]


def _errorbar_segments(fig):
    n = 0
    for c in _main_ax(fig).containers:
        if isinstance(c, ErrorbarContainer):
            for coll in c.lines[2]:
                n += len(coll.get_segments())
    return n


# --- every chart function returns a figure ---

def test_bar_ci_returns_figure(tidy):
    assert isinstance(figkit.bar_ci(tidy, 'condition', 'measure'), Figure)


def test_dot_ci_returns_figure(tidy):
    assert isinstance(figkit.dot_ci(tidy, 'condition', 'measure'), Figure)


def test_line_ci_returns_figure(tidy):
    assert isinstance(figkit.line_ci(tidy, 'condition', 'measure'), Figure)


def test_box_returns_figure(tidy):
    assert isinstance(figkit.box(tidy, 'condition', 'measure'), Figure)


def test_likert_stacked_returns_figure(likert):
    data, levels = likert
    fig = figkit.likert_stacked(data, 'answer', 'group', levels=levels)
    assert isinstance(fig, Figure)


def test_heatmap_annotated_returns_figure():
    m = pd.DataFrame([[1.0, 0.3], [0.3, 1.0]], index=['a', 'b'],
                     columns=['a', 'b'])
    assert isinstance(figkit.heatmap_annotated(m), Figure)


# --- saving ---

def test_save_pdf_width_matches_sigconf_column(tidy, tmp_path):
    fig = figkit.bar_ci(tidy, 'condition', 'measure')
    out = figkit.save(fig, tmp_path / 'fig.pdf')
    width = float(PdfReader(out['pdf']).pages[0].mediabox.width)
    assert abs(width - figkit.WIDTHS_IN[('sigconf', 'column')] * 72) <= 1
    assert os.path.exists(out['png'])
    assert out['png'] == str(tmp_path / 'fig.png')


def test_save_pdf_has_no_type3_font(tidy, tmp_path):
    fig = figkit.bar_ci(tidy, 'condition', 'measure')
    out = figkit.save(fig, tmp_path / 'fig.pdf')
    page = PdfReader(out['pdf']).pages[0]
    fonts = page['/Resources']['/Font']
    subtypes = [fonts[k].get_object()['/Subtype'] for k in fonts]
    assert subtypes
    assert '/Type3' not in subtypes


def test_save_preview_dir_is_created(tidy, tmp_path):
    fig = figkit.bar_ci(tidy, 'condition', 'measure')
    out = figkit.save(fig, tmp_path / 'figs' / 'fig.pdf',
                      preview_dir=tmp_path / 'previews')
    assert out['png'] == str(tmp_path / 'previews' / 'fig.png')
    assert os.path.exists(out['png'])
    assert os.path.exists(out['pdf'])


def test_save_returns_caption_note(tidy, tmp_path):
    fig = figkit.bar_ci(tidy, 'condition', 'measure')
    out = figkit.save(fig, tmp_path / 'fig.pdf')
    assert out['caption_note'] == fig.caption_note


def test_save_ignores_tight_bbox_in_global_rc(tidy, tmp_path):
    fig = figkit.bar_ci(tidy, 'condition', 'measure')
    with mpl.rc_context({'savefig.bbox': 'tight'}):
        out = figkit.save(fig, tmp_path / 'fig.pdf')
    width = float(PdfReader(out['pdf']).pages[0].mediabox.width)
    assert abs(width - figkit.WIDTHS_IN[('sigconf', 'column')] * 72) <= 1


# --- caption sentences ---

def test_caption_bar_ci(tidy):
    fig = figkit.bar_ci(tidy, 'condition', 'measure')
    assert fig.caption_note == ('Error bars show 95% confidence intervals '
                                'of the mean.')


def test_caption_dot_ci_follows_ci(tidy):
    fig = figkit.dot_ci(tidy, 'condition', 'measure', ci=0.90)
    assert fig.caption_note == ('Error bars show 90% confidence intervals '
                                'of the mean.')


def test_caption_line_ci_band(tidy):
    fig = figkit.line_ci(tidy, 'condition', 'measure')
    assert fig.caption_note == ('Shaded bands show 95% confidence intervals '
                                'of the mean.')


def test_caption_line_ci_error_bars(tidy):
    fig = figkit.line_ci(tidy, 'condition', 'measure', band=False)
    assert fig.caption_note == ('Error bars show 95% confidence intervals '
                                'of the mean.')


def test_caption_box(tidy):
    fig = figkit.box(tidy, 'condition', 'measure')
    assert fig.caption_note == ('Boxes show the median and quartiles, and '
                                'whiskers reach 1.5 times the interquartile '
                                'range.')


def test_caption_likert_and_heatmap_empty(likert):
    data, levels = likert
    assert figkit.likert_stacked(data, 'answer', 'group',
                                 levels=levels).caption_note == ''
    m = pd.DataFrame([[1.0, 2.0]], index=['r'], columns=['a', 'b'])
    assert figkit.heatmap_annotated(m).caption_note == ''


# --- supplied bounds ---

@pytest.fixture
def summary():
    return pd.DataFrame({'condition': ['A', 'B', 'C'],
                         'mean': [3.0, 4.0, 5.0],
                         'lo': [2.5, 3.4, 4.6],
                         'hi': [3.5, 4.6, 5.4]})


def test_supplied_bounds_need_label(summary):
    with pytest.raises(ValueError):
        figkit.bar_ci(summary, 'condition', 'mean', lower='lo', upper='hi')


def test_supplied_bounds_caption(summary):
    fig = figkit.bar_ci(summary, 'condition', 'mean', lower='lo', upper='hi',
                        interval_label='95% within-subject confidence '
                                       'intervals')
    assert fig.caption_note == ('Error bars show 95% within-subject '
                                'confidence intervals.')


def test_supplied_bounds_caption_band(summary):
    fig = figkit.line_ci(summary, 'condition', 'mean', lower='lo',
                         upper='hi', interval_label='bootstrapped 95% '
                                                    'intervals')
    assert fig.caption_note == 'Shaded bands show bootstrapped 95% intervals.'


# --- awkward data ---

@pytest.mark.parametrize('chart', ['bar_ci', 'dot_ci'])
def test_single_row_group_has_no_error_bar(tidy, chart):
    one = pd.concat([tidy[tidy.condition != 'C'],
                     tidy[tidy.condition == 'C'].head(1)])
    with warnings.catch_warnings():
        warnings.simplefilter('error')
        fig = getattr(figkit, chart)(one, 'condition', 'measure')
    assert _errorbar_segments(fig) == 2
    assert _drawn_points(fig, chart) == 3


@pytest.mark.parametrize('chart', ['bar_ci', 'dot_ci'])
def test_single_row_group_with_hue_has_no_error_bar(tidy, chart):
    two = tidy.copy()
    two['device'] = ['phone', 'laptop'] * (len(two) // 2)
    lone = (two.condition == 'C') & (two.device == 'phone')
    one = pd.concat([two[~lone], two[lone].head(1)])
    with warnings.catch_warnings():
        warnings.simplefilter('error')
        fig = getattr(figkit, chart)(one, 'condition', 'measure',
                                     hue='device')
    assert _errorbar_segments(fig) == 5
    assert _drawn_points(fig, chart) == 6


@pytest.mark.parametrize('chart', ['bar_ci', 'dot_ci'])
def test_constant_group_has_no_error_bar(tidy, chart):
    const = tidy.copy()
    # 0.1 leaves a float-noise standard deviation of about 1e-17.
    const.loc[const.condition == 'C', 'measure'] = 0.1
    with warnings.catch_warnings():
        warnings.simplefilter('error')
        fig = getattr(figkit, chart)(const, 'condition', 'measure')
    assert _errorbar_segments(fig) == 2
    assert _drawn_points(fig, chart) == 3


def test_nan_rows_are_dropped(tidy):
    holes = tidy.copy()
    holes.loc[[0, 13, 30], 'measure'] = np.nan
    a = _bar_heights(figkit.bar_ci(holes, 'condition', 'measure'))
    b = _bar_heights(figkit.bar_ci(holes.dropna(), 'condition', 'measure'))
    assert a == pytest.approx(b)


def test_eight_hue_levels_warn_about_panels(tidy):
    many = tidy.copy()
    many['version'] = [f'v{i % 8}' for i in range(len(many))]
    with pytest.warns(UserWarning, match='panels'):
        fig = figkit.bar_ci(many, 'condition', 'measure', hue='version')
    assert isinstance(fig, Figure)


@pytest.mark.parametrize('k', [1, 2, 3])
def test_up_to_three_levels_have_no_hatch(tidy, k):
    data = _with_levels(tidy, k)
    bars = figkit.bar_ci(data, 'condition', 'measure', hue='version')
    boxes = figkit.box(data, 'condition', 'measure', hue='version')
    assert all(h == '' for _, h in _bar_cues(bars))
    assert all(h == '' for _, h in _box_cues(boxes))
    assert all(not h.get_hatch() for h in boxes.legends[0].legend_handles)


def test_fourth_level_on_has_hatch(tidy):
    data = _with_levels(tidy, 5)
    with pytest.warns(UserWarning, match='panels'):
        bars = figkit.bar_ci(data, 'condition', 'measure', hue='version')
        boxes = figkit.box(data, 'condition', 'measure', hue='version')
    hatches = [h for _, h in _bar_cues(bars)]
    assert hatches[:3] == ['', '', '']
    assert all(hatches[3:])
    box_hatches = [p.get_hatch() or '' for p in _main_ax(boxes).patches]
    assert sum(1 for h in box_hatches if h) == 2 * 3
    leg = boxes.legends[0]
    by_label = dict(zip([t.get_text() for t in leg.get_texts()],
                        [h.get_hatch() or '' for h in leg.legend_handles]))
    legend = [by_label[f'v{i:02d}'] for i in range(5)]
    assert legend[:3] == ['', '', ''] and all(legend[3:])


@pytest.mark.parametrize('chart', ['bar_ci', 'box', 'dot_ci', 'line_ci'])
@pytest.mark.parametrize('k', [2, 4, 7, 12])
def test_every_level_has_its_own_cue(tidy, chart, k):
    data = _with_levels(tidy, k)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', UserWarning)
        fig = getattr(figkit, chart)(data, 'condition', 'measure',
                                     hue='version')
    if chart == 'bar_ci':
        cues = _bar_cues(fig)
    elif chart == 'box':
        cues = list(_box_cues(fig))
    else:
        cues = _line_cues(fig)
    assert len(cues) == k
    assert len(set(cues)) == k


# --- repeated measures ---

@pytest.fixture
def trials():
    rng = np.random.default_rng(3)
    rows = []
    for p in range(10):
        offset = rng.normal(0, 1.5)
        for cond, mu in [('A', 3.0), ('B', 4.0), ('C', 5.0)]:
            for t in range(20):
                rows.append({'participant': f'P{p}', 'condition': cond,
                             'measure': mu + offset + rng.normal(0, 1.0)})
    return pd.DataFrame(rows)


def _errorbar_ends(fig):
    ends = []
    for c in _main_ax(fig).containers:
        if isinstance(c, ErrorbarContainer):
            for coll in c.lines[2]:
                for seg in coll.get_segments():
                    ends.append((seg[0][1], seg[1][1]))
    return ends


@pytest.mark.parametrize('chart', ['bar_ci', 'dot_ci', 'line_ci'])
def test_unit_matches_per_participant_means(trials, chart):
    means = (trials.groupby(['condition', 'participant'])['measure'].mean()
             .reset_index())
    func = getattr(figkit, chart)
    kwargs = {'band': False} if chart == 'line_ci' else {}
    by_unit = func(trials, 'condition', 'measure', unit='participant',
                   **kwargs)
    by_means = func(means, 'condition', 'measure', **kwargs)
    by_rows = func(trials, 'condition', 'measure', **kwargs)
    if chart == 'bar_ci':
        assert _bar_heights(by_unit) == pytest.approx(_bar_heights(by_means))
    else:
        assert np.concatenate([ln.get_ydata() for ln in _marker_lines(
            by_unit)]) == pytest.approx(np.concatenate(
                [ln.get_ydata() for ln in _marker_lines(by_means)]))
    assert np.array(_errorbar_ends(by_unit)) == pytest.approx(
        np.array(_errorbar_ends(by_means)))
    width_unit = [hi - lo for lo, hi in _errorbar_ends(by_unit)]
    width_rows = [hi - lo for lo, hi in _errorbar_ends(by_rows)]
    assert all(u > r for u, r in zip(width_unit, width_rows))
    assert by_unit.caption_note == by_rows.caption_note


def test_unit_with_supplied_bounds_raises(summary):
    summary = summary.assign(participant='P1')
    with pytest.raises(ValueError):
        figkit.bar_ci(summary, 'condition', 'mean', lower='lo', upper='hi',
                      interval_label='95% intervals', unit='participant')


def test_box_with_unit_plots_per_participant_means(trials):
    means = (trials.groupby(['condition', 'participant'])['measure'].mean()
             .reset_index())
    by_unit = figkit.box(trials, 'condition', 'measure', unit='participant')
    by_means = figkit.box(means, 'condition', 'measure')
    medians = [ln.get_ydata()[0] for ln in _main_ax(by_unit).lines
               if ln.get_color() == figkit.INK]
    expected = [ln.get_ydata()[0] for ln in _main_ax(by_means).lines
                if ln.get_color() == figkit.INK]
    assert medians == pytest.approx(expected)
    assert len(medians) == 3


# --- likert and heatmap ---

def test_likert_lists_absent_level_and_shares_sum_to_one(likert):
    data, levels = likert
    levels = levels + ['Not applicable']
    fig = figkit.likert_stacked(data, 'answer', 'group', levels=levels)
    legend_texts = [t.get_text() for t in fig.legends[0].get_texts()]
    assert sorted(legend_texts) == sorted(levels)
    ax = _main_ax(fig)
    totals = {}
    for p in ax.patches:
        key = round(p.get_y(), 6)
        totals[key] = totals.get(key, 0.0) + p.get_width()
    assert len(totals) == 2
    for total in totals.values():
        assert total == pytest.approx(1.0)


def test_likert_order_sets_groups_top_to_bottom(likert):
    data, levels = likert
    fig = figkit.likert_stacked(data, 'answer', 'group', levels=levels,
                                order=['Tool', 'Baseline'])
    ax = _main_ax(fig)
    labels = sorted(ax.get_yticklabels(), key=lambda t: t.get_position()[1])
    # The y axis is inverted, so the smallest position is drawn on top.
    assert [t.get_text() for t in labels] == ['Tool', 'Baseline']


def test_heatmap_counts_print_without_decimals():
    m = pd.DataFrame([[12, 3], [0, 7]], index=['a', 'b'], columns=['x', 'y'])
    texts = sorted(t.get_text() for t in
                   _main_ax(figkit.heatmap_annotated(m)).texts)
    assert texts == ['0', '12', '3', '7']


def test_heatmap_fractions_print_two_decimals_and_fmt_wins():
    m = pd.DataFrame([[0.5, 1.0]], index=['a'], columns=['x', 'y'])
    texts = [t.get_text() for t in
             _main_ax(figkit.heatmap_annotated(m)).texts]
    assert texts == ['0.50', '1.00']
    counts = pd.DataFrame([[12, 3]], index=['a'], columns=['x', 'y'])
    texts = [t.get_text() for t in _main_ax(
        figkit.heatmap_annotated(counts, fmt='{:.1f}')).texts]
    assert texts == ['12.0', '3.0']


def test_heatmap_one_text_per_cell():
    m = pd.DataFrame(np.arange(12, dtype=float).reshape(3, 4),
                     index=list('abc'), columns=list('wxyz'))
    fig = figkit.heatmap_annotated(m)
    assert len(_main_ax(fig).texts) == 12


# --- palette ---

def _srgb_to_linear(hex_colour):
    c = np.array([int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _linear_to_lab(lin):
    m = np.array([[0.4124564, 0.3575761, 0.1804375],
                  [0.2126729, 0.7151522, 0.0721750],
                  [0.0193339, 0.1191920, 0.9503041]])
    xyz = m @ lin / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > (6 / 29) ** 3, np.cbrt(xyz),
                 xyz / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]),
                     200 * (f[1] - f[2])])


PROTAN = [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216],
          [-0.003882, -0.048116, 1.051998]]
DEUTAN = [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413],
          [-0.011820, 0.042940, 0.968881]]
TRITAN = [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602],
          [0.004733, 0.691367, 0.303900]]


def test_first_three_colours_differ_in_lightness():
    lightness = [_linear_to_lab(_srgb_to_linear(c))[0]
                 for c in figkit.PALETTE[:3]]
    for a, b in itertools.combinations(lightness, 2):
        assert abs(a - b) >= 10


@pytest.mark.parametrize('matrix', [PROTAN, DEUTAN, TRITAN],
                         ids=['protan', 'deutan', 'tritan'])
def test_first_four_colours_survive_colour_vision_deficiency(matrix):
    m = np.array(matrix)
    labs = [_linear_to_lab(np.clip(m @ _srgb_to_linear(c), 0, 1))
            for c in figkit.PALETTE[:4]]
    for a, b in itertools.combinations(labs, 2):
        assert np.linalg.norm(a - b) >= 15


# --- sizes and style ---

def test_figsize_full_width():
    assert figkit.figsize('sigconf', 'full')[0] == \
        figkit.WIDTHS_IN[('sigconf', 'full')]
    w, h = figkit.figsize('sigconf', 'column', aspect=0.5)
    assert h == pytest.approx(w * 0.5)


def test_figsize_unknown_template():
    with pytest.raises(ValueError, match='sigconf'):
        figkit.figsize('lncs', 'column')


def test_use_style_sets_plain_look():
    with mpl.rc_context():
        figkit.use_style()
        rc = mpl.rcParams
        assert mpl.colors.to_hex(rc['axes.facecolor']) == '#ffffff'
        assert rc['pdf.fonttype'] == 42
        assert rc['axes.spines.top'] is False
        assert rc['axes.spines.right'] is False


def test_chart_leaves_global_style_alone(tidy):
    before = mpl.rcParams['pdf.fonttype']
    figkit.bar_ci(tidy, 'condition', 'measure')
    assert mpl.rcParams['pdf.fonttype'] == before

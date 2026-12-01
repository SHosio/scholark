"""Figure kit for HCI papers, sized for the ACM templates (CHI, CSCW).

This copy is yours to edit. Change the palette, the style file beside it
(hci.mplstyle) or any chart function to suit the paper. Every chart function
returns a matplotlib Figure with a `caption_note` sentence for the caption,
and save() writes the PDF for LaTeX and a PNG preview.
"""

import functools
import logging
import math
import os
import warnings

import matplotlib as mpl
import matplotlib.style
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter
from scipy import stats

# Okabe and Ito colours. The first three differ in lightness, so they also
# hold apart in greyscale print.
PALETTE = ['#0072B2', '#E69F00', '#009E73', '#CC79A7', '#56B4E9', '#D55E00']
# Seven markers against six colours, so twelve levels never repeat a pair.
MARKERS = ['o', 's', '^', 'D', 'v', 'P', 'X']
# Bars and boxes stay plain for the first PLAIN_HUES levels, since those
# colours already differ in lightness. Later levels take these in turn.
HATCHES = ['//', '..', 'xx', '\\\\', '++', 'oo', '--', '||', '**']
PLAIN_HUES = 3

# Inches. Checked against acmart (\columnwidth and \textwidth) on 2026-12-01.
WIDTHS_IN = {
    ('sigconf', 'column'): 3.33,
    ('sigconf', 'full'): 7.0,
    ('acmsmall', 'full'): 5.48,
    ('manuscript', 'full'): 5.95,
}

STYLE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'hci.mplstyle')

INK = '#222222'
MAX_HUES = 4


def use_style():
    """Load hci.mplstyle from the folder this file sits in."""
    mpl.style.use(STYLE_PATH)


def figsize(template='sigconf', span='column', aspect=0.62):
    """Width and height in inches for a template and span.

    The height is the width times `aspect`.
    """
    try:
        width = WIDTHS_IN[(template, span)]
    except KeyError:
        known = ', '.join(f"('{t}', '{s}')" for t, s in WIDTHS_IN)
        raise ValueError(f"Unknown template and span ('{template}', "
                         f"'{span}'). Known pairs are {known}.") from None
    return (width, width * aspect)


class _QuietFontNotes(logging.Filter):
    """Drop two harmless fontTools notes printed while subsetting macOS fonts."""

    NOTES = ("'created' timestamp seems very low",
             'extra bytes in post.stringData array')

    def filter(self, record):
        return not any(n in record.getMessage() for n in self.NOTES)


for _name in ('fontTools.ttLib.tables._h_e_a_d',
              'fontTools.ttLib.tables._p_o_s_t'):
    _font_log = logging.getLogger(_name)
    if not any(isinstance(f, _QuietFontNotes) for f in _font_log.filters):
        _font_log.addFilter(_QuietFontNotes())


def save(fig, path, preview_dir=None, dpi=200):
    """Write the figure as a PDF at `path` and a PNG preview.

    The PNG gets the same stem and lands in `preview_dir`, or beside the PDF
    when that is None. Folders are created as needed. For a figure made by
    the kit or sized with figsize(), the page keeps the template width, so
    the PDF drops into LaTeX at its true size.
    """
    pdf = os.fspath(path)
    stem, ext = os.path.splitext(os.path.basename(pdf))
    if ext.lower() != '.pdf':
        raise ValueError(f'The path should end in .pdf, got {pdf}.')
    pdf_dir = os.path.dirname(pdf)
    png_dir = os.fspath(preview_dir) if preview_dir is not None else pdf_dir
    for folder in (pdf_dir, png_dir):
        if folder:
            os.makedirs(folder, exist_ok=True)
    png = os.path.join(png_dir, stem + '.png')
    with mpl.rc_context():
        use_style()
        fig.savefig(pdf)
        fig.savefig(png, dpi=dpi)
    return {'pdf': pdf, 'png': png,
            'caption_note': getattr(fig, 'caption_note', '')}


# --- shared helpers ---

def _styled(func):
    """Run a chart function under the kit's style and restore the caller's."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        with mpl.rc_context():
            use_style()
            return func(*args, **kwargs)
    return wrapper


def _new_figure(template, span, aspect=0.62, height=None):
    width, h = figsize(template, span, aspect)
    fig = Figure(figsize=(width, height if height is not None else h),
                 layout='constrained')
    return fig, fig.add_subplot()


def _order(series, order):
    if order is not None:
        return list(order)
    present = series.dropna()
    if isinstance(series.dtype, pd.CategoricalDtype):
        seen = set(present)
        return [c for c in series.cat.categories if c in seen]
    values = list(pd.unique(present))
    try:
        return sorted(values)
    except TypeError:
        return values


def _hue_levels(data, hue, hue_order):
    if hue is None:
        return [None]
    levels = _order(data[hue], hue_order)
    if len(levels) > MAX_HUES:
        warnings.warn('More than four groups. Consider panels.', UserWarning,
                      stacklevel=4)
    return levels


def _cue(i):
    """Colour, marker and hatch for the i-th hue level.

    The hatch is '' for the first PLAIN_HUES levels.
    """
    hatch = '' if i < PLAIN_HUES else HATCHES[(i - PLAIN_HUES) % len(HATCHES)]
    return PALETTE[i % len(PALETTE)], MARKERS[i % len(MARKERS)], hatch


def _offsets(k, total):
    width = total / k
    return [(i - (k - 1) / 2) * width for i in range(k)], width


def _subset(table, hue, level):
    return table if level is None else table[table[hue] == level]


def _unit_means(data, keys, y, unit):
    """One row per unit in each group, holding that unit's mean of `y`."""
    d = data.dropna(subset=keys + [unit, y])
    return (d.groupby(keys + [unit], sort=False, observed=True)[y].mean()
            .reset_index())


def _intervals(data, x, y, hue, ci, lower, upper, interval_label, kind,
               unit=None):
    """Mean and interval per group, plus the caption sentence.

    `kind` is 'Error bars' or 'Shaded bands'. With `unit`, the rows of each
    unit are averaged first, so the interval runs over units. A group with
    one row or with constant values gets no interval (NaN bounds).
    """
    keys = [x] + ([hue] if hue is not None else [])
    if (lower is None) != (upper is None):
        raise ValueError('Give both lower and upper, or neither.')
    if lower is not None and unit is not None:
        raise ValueError('Supplied lower and upper bounds are final, so '
                         'leave unit out.')
    if lower is not None:
        if not interval_label:
            raise ValueError('Supplied bounds need interval_label, a phrase '
                             'that names the interval, such as "95% '
                             'within-subject confidence intervals".')
        d = data.dropna(subset=keys + [y])
        if d.duplicated(keys).any():
            raise ValueError('With lower and upper, give one row per group.')
        if ((d[lower] > d[y]) | (d[upper] < d[y])).any():
            raise ValueError('Each lower bound should sit at or below the '
                             'value and each upper bound at or above it.')
        table = d[keys + [y, lower, upper]].rename(
            columns={y: 'mean', lower: 'lo', upper: 'hi'})
        note = f"{kind} show {interval_label.rstrip('.')}."
        return table.reset_index(drop=True), note

    if not 0 < ci < 1:
        raise ValueError('ci should lie between 0 and 1, such as 0.95.')
    d = (data.dropna(subset=keys + [y]) if unit is None
         else _unit_means(data, keys, y, unit))
    rows = []
    for key, group in d.groupby(keys, sort=False, observed=True):
        values = group[y].to_numpy(dtype=float)
        n = len(values)
        mean = values.mean()
        half = np.nan
        if n >= 2:
            sd = values.std(ddof=1)
            # A tolerance, since a constant column can leave float noise.
            if sd > 1e-9 * max(1.0, abs(mean)):
                half = stats.t.ppf((1 + ci) / 2, n - 1) * sd / math.sqrt(n)
        key = key if isinstance(key, tuple) else (key,)
        row = dict(zip(keys, key))
        row.update(mean=mean, lo=mean - half, hi=mean + half)
        rows.append(row)
    table = pd.DataFrame(rows, columns=keys + ['mean', 'lo', 'hi'])
    note = f'{kind} show {ci * 100:g}% confidence intervals of the mean.'
    return table, note


def _errorbars(ax, px, sub, colour):
    """Draw error bars only for groups that have an interval."""
    has = (sub['lo'].notna() & sub['hi'].notna()
           & (sub['hi'] > sub['lo'])).to_numpy()
    if not has.any():
        return
    mean = sub['mean'].to_numpy()[has]
    yerr = [mean - sub['lo'].to_numpy()[has], sub['hi'].to_numpy()[has] - mean]
    ax.errorbar(np.asarray(px)[has], mean, yerr=yerr, fmt='none',
                ecolor=colour, elinewidth=0.8, capsize=2, capthick=0.8)


def _category_axis(ax, labels):
    ax.set_xticks(range(len(labels)), [str(v) for v in labels])
    ax.set_xlim(-0.5, len(labels) - 0.5)


def _legend(fig, handles, labels, ncol):
    """A legend above the axes that reads left to right, row by row.

    Matplotlib fills legend columns top to bottom, so the entries are
    reordered to keep their order along each row.
    """
    rows = math.ceil(len(labels) / ncol)
    sequence = [r * ncol + c for c in range(ncol) for r in range(rows)
                if r * ncol + c < len(labels)]
    fig.legend([handles[i] for i in sequence], [labels[i] for i in sequence],
               loc='outside upper center', ncol=ncol)


def _finish(ax, fig, x, y, xlabel, ylabel, grid, hue, handles=None):
    ax.set_xlabel(x if xlabel is None else xlabel)
    ax.set_ylabel(y if ylabel is None else ylabel)
    if grid:
        ax.yaxis.grid(True)
        ax.set_axisbelow(True)
    if hue is not None:
        if handles is None:
            handles, labels = ax.get_legend_handles_labels()
        else:
            labels = [h.get_label() for h in handles]
        ncol = len(labels) if len(labels) <= 4 else math.ceil(len(labels) / 2)
        _legend(fig, handles, labels, ncol)


def _positions(table, x, xs, offset):
    pos = {v: i for i, v in enumerate(xs)}
    sub = table[table[x].isin(pos)].copy()
    sub['_pos'] = [pos[v] + offset for v in sub[x]]
    return sub.sort_values('_pos')


# --- chart functions ---

@_styled
def bar_ci(data, x, y, hue=None, *, ci=0.95, lower=None, upper=None,
           interval_label=None, order=None, hue_order=None,
           template='sigconf', span='column', xlabel=None, ylabel=None,
           grid=False, aspect=0.62, unit=None):
    """Bars of the mean per group with an interval.

    The kit computes the t interval of the mean at level `ci`, or takes
    `lower` and `upper` columns from a summary frame (one row per group)
    together with `interval_label`.
    The data needs one row per participant in each group, and `unit`
    averages repeated rows first.
    """
    table, note = _intervals(data, x, y, hue, ci, lower, upper,
                             interval_label, 'Error bars', unit)
    xs = _order(data[x], order)
    levels = _hue_levels(data, hue, hue_order)
    offsets, width = _offsets(len(levels), 0.8)
    fig, ax = _new_figure(template, span, aspect)
    for i, level in enumerate(levels):
        colour, _, hatch = _cue(i)
        sub = _positions(_subset(table, hue, level), x, xs, offsets[i])
        ax.bar(sub['_pos'], sub['mean'], width=width, color=colour,
               hatch=hatch or None, edgecolor='white', linewidth=0.6,
               label=str(level))
        _errorbars(ax, sub['_pos'], sub, INK)
    _category_axis(ax, xs)
    _finish(ax, fig, x, y, xlabel, ylabel, grid, hue)
    fig.caption_note = note
    return fig


@_styled
def dot_ci(data, x, y, hue=None, *, ci=0.95, lower=None, upper=None,
           interval_label=None, order=None, hue_order=None,
           template='sigconf', span='column', xlabel=None, ylabel=None,
           grid=False, aspect=0.62, unit=None):
    """Dots at the mean per group with an interval, as bar_ci.

    The data needs one row per participant in each group, and `unit`
    averages repeated rows first.
    """
    table, note = _intervals(data, x, y, hue, ci, lower, upper,
                             interval_label, 'Error bars', unit)
    xs = _order(data[x], order)
    levels = _hue_levels(data, hue, hue_order)
    offsets, _ = _offsets(len(levels), 0.4)
    fig, ax = _new_figure(template, span, aspect)
    for i, level in enumerate(levels):
        colour, marker, _ = _cue(i)
        sub = _positions(_subset(table, hue, level), x, xs, offsets[i])
        _errorbars(ax, sub['_pos'], sub, colour)
        ax.plot(sub['_pos'], sub['mean'], linestyle='none', marker=marker,
                markersize=5, color=colour, label=str(level))
    _category_axis(ax, xs)
    _finish(ax, fig, x, y, xlabel, ylabel, grid, hue)
    fig.caption_note = note
    return fig


@_styled
def line_ci(data, x, y, hue=None, *, ci=0.95, lower=None, upper=None,
            interval_label=None, order=None, hue_order=None,
            template='sigconf', span='column', xlabel=None, ylabel=None,
            grid=False, band=True, aspect=0.62, unit=None):
    """Lines through the mean per x with a shaded band or error bars.

    A numeric `x` keeps its values on the axis. Any other `x`, or one given
    an `order`, is spaced evenly as categories. With a numeric `x` and
    `band=False`, the error bars of all hue levels share each x and overlap.
    The data needs one row per participant in each group, and `unit`
    averages repeated rows first.
    """
    kind = 'Shaded bands' if band else 'Error bars'
    table, note = _intervals(data, x, y, hue, ci, lower, upper,
                             interval_label, kind, unit)
    numeric = order is None and pd.api.types.is_numeric_dtype(data[x])
    xs = _order(data[x], order)
    levels = _hue_levels(data, hue, hue_order)
    if numeric or band:
        offsets = [0.0] * len(levels)
    else:
        offsets, _ = _offsets(len(levels), 0.15)
    fig, ax = _new_figure(template, span, aspect)
    for i, level in enumerate(levels):
        colour, marker, _ = _cue(i)
        sub = _subset(table, hue, level)
        if numeric:
            sub = sub.sort_values(x).assign(_pos=lambda t: t[x].astype(float))
        else:
            sub = _positions(sub, x, xs, offsets[i])
        if band:
            ax.fill_between(sub['_pos'], sub['lo'], sub['hi'], color=colour,
                            alpha=0.2, linewidth=0)
        else:
            _errorbars(ax, sub['_pos'], sub, colour)
        ax.plot(sub['_pos'], sub['mean'], marker=marker, color=colour,
                label=str(level))
    if not numeric:
        _category_axis(ax, xs)
    _finish(ax, fig, x, y, xlabel, ylabel, grid, hue)
    fig.caption_note = note
    return fig


@_styled
def box(data, x, y, hue=None, *, order=None, hue_order=None,
        template='sigconf', span='column', xlabel=None, ylabel=None,
        grid=False, aspect=0.62, unit=None):
    """Box plots per group, with whiskers at 1.5 times the IQR.

    The data needs one row per participant in each group. With `unit`, the
    boxes show each unit's mean, so repeated rows are averaged first.
    """
    keys = [x] + ([hue] if hue is not None else [])
    d = (data.dropna(subset=keys + [y]) if unit is None
         else _unit_means(data, keys, y, unit))
    xs = _order(data[x], order)
    levels = _hue_levels(data, hue, hue_order)
    offsets, width = _offsets(len(levels), 0.8)
    fig, ax = _new_figure(template, span, aspect)
    handles = []
    for i, level in enumerate(levels):
        colour, marker, hatch = _cue(i)
        fill = mpl.colors.to_rgba(colour, 0.3)
        sub = d if level is None else d[d[hue] == level]
        arrays, positions = [], []
        for j, xv in enumerate(xs):
            values = sub.loc[sub[x] == xv, y].to_numpy(dtype=float)
            if len(values):
                arrays.append(values)
                positions.append(j + offsets[i])
        if not arrays:
            continue
        ax.boxplot(
            arrays, positions=positions, widths=width * 0.8, whis=1.5,
            patch_artist=True, manage_ticks=False,
            boxprops=dict(facecolor=fill, edgecolor=colour, linewidth=0.8,
                          hatch=hatch or None),
            whiskerprops=dict(color=colour, linewidth=0.8),
            capprops=dict(color=colour, linewidth=0.8),
            medianprops=dict(color=INK, linewidth=1.2),
            flierprops=dict(marker=marker, markersize=2.5,
                            markerfacecolor=colour, markeredgecolor='none'))
        handles.append(Patch(facecolor=fill, edgecolor=colour,
                             hatch=hatch or None, label=str(level)))
    _category_axis(ax, xs)
    _finish(ax, fig, x, y, xlabel, ylabel, grid, hue, handles)
    fig.caption_note = ('Boxes show the median and quartiles, and whiskers '
                        'reach 1.5 times the interquartile range.')
    return fig


@_styled
def likert_stacked(data, response, group=None, *, levels, order=None,
                   template='sigconf', span='column', xlabel=None,
                   aspect=None):
    """One horizontal bar per group with the share of each response level.

    `levels` is the ordered list of response labels, from the first to the
    last. Levels nobody chose still appear in the legend. `order` lists the
    groups from top to bottom, as in the other charts.
    """
    levels = list(levels)
    d = data.dropna(subset=[response] + ([group] if group else []))
    unknown = sorted(set(d[response]) - set(levels), key=str)
    if unknown:
        raise ValueError(f'Responses not in levels: {unknown}.')
    groups = [None] if group is None else _order(d[group], order)
    shares = []
    for g in groups:
        answers = d[response] if g is None else d.loc[d[group] == g, response]
        counts = answers.value_counts()
        total = len(answers)
        shares.append([counts.get(lv, 0) / total if total else 0.0
                       for lv in levels])
    shares = np.array(shares)

    width = figsize(template, span)[0]
    height = width * aspect if aspect is not None else 0.9 + 0.28 * len(groups)
    fig, ax = _new_figure(template, span, height=height)
    colours = mpl.colormaps['Blues'](np.linspace(0.2, 0.9, len(levels)))
    ypos = np.arange(len(groups))
    left = np.zeros(len(groups))
    for j, level in enumerate(levels):
        ax.barh(ypos, shares[:, j], left=left, height=0.6, color=colours[j],
                edgecolor='white', linewidth=0.5, label=str(level))
        left += shares[:, j]
    ax.set_yticks(ypos, ['' if g is None else str(g) for g in groups])
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.set_xlabel('Share of responses' if xlabel is None else xlabel)
    ncol = len(levels) if len(levels) <= 3 else math.ceil(len(levels) / 2)
    handles, labels = ax.get_legend_handles_labels()
    _legend(fig, handles, labels, ncol)
    fig.caption_note = ''
    return fig


def _text_colour(rgba):
    """Black or white, whichever contrasts more with the cell colour."""
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
           for c in rgba[:3]]
    lum = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    return 'white' if 1.05 / (lum + 0.05) > (lum + 0.05) / 0.05 else 'black'


@_styled
def heatmap_annotated(matrix, *, fmt=None, template='sigconf',
                      span='column', xlabel=None, ylabel=None, aspect=None):
    """A heatmap of a pandas frame with every cell's number printed in it.

    Values that cross zero get a diverging scale centred on zero, and other
    values a light to dark blue scale. Empty (NaN) cells stay blank. With
    `fmt` left as None, a matrix of whole numbers (counts) prints with no
    decimals and any other matrix with two.
    """
    values = matrix.to_numpy(dtype=float)
    finite = values[np.isfinite(values)]
    if fmt is None:
        whole = finite.size and np.all(finite == np.round(finite))
        fmt = '{:.0f}' if whole else '{:.2f}'
    lo, hi = (finite.min(), finite.max()) if finite.size else (0.0, 1.0)
    if lo < 0 < hi:
        bound = max(-lo, hi)
        cmap, norm = mpl.colormaps['RdBu_r'], mpl.colors.Normalize(-bound,
                                                                   bound)
    else:
        cmap, norm = mpl.colormaps['Blues'], mpl.colors.Normalize(lo, hi)
    rows, cols = values.shape
    if aspect is None:
        aspect = min(1.0, max(0.45, 0.85 * rows / cols))
    fig, ax = _new_figure(template, span, aspect)
    image = ax.imshow(values, cmap=cmap, norm=norm, aspect='auto')
    for i in range(rows):
        for j in range(cols):
            v = values[i, j]
            if np.isfinite(v):
                ax.text(j, i, fmt.format(v), ha='center', va='center',
                        fontsize=7, color=_text_colour(cmap(norm(v))))
    col_labels = [str(c) for c in matrix.columns]
    long_labels = cols > 3 and max(len(c) for c in col_labels) > 3
    ax.set_xticks(range(cols), col_labels, rotation=45 if long_labels else 0,
                  ha='right' if long_labels else 'center',
                  rotation_mode='anchor')
    ax.set_yticks(range(rows), [str(r) for r in matrix.index])
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xlabel((matrix.columns.name or '') if xlabel is None else xlabel)
    ax.set_ylabel((matrix.index.name or '') if ylabel is None else ylabel)
    colorbar = fig.colorbar(image, ax=ax, fraction=0.05, pad=0.02)
    colorbar.outline.set_visible(False)
    colorbar.ax.tick_params(length=2)
    fig.caption_note = ''
    return fig

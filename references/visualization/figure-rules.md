# Figure rules for HCI plots

The defaults here rest on the figures of 510 award-winning CHI and CSCW papers from 2024 and 2025 (about 1,170 of them plots), plus ACM's template and accessibility rules. They are defaults. The author's own instructions override every rule in this file. The kit in `skills/figure-design/kit/figkit.py` implements them, and the numbers in brackets show how common each choice is in the field, for anyone deciding whether to change it.

## The default look

- White background [93% of plots].
- Bars, lines, box plots and dots with intervals.
- Error bars on bar, dot and line plots of means [54% carry them].
- Two or three group colours [64% of coloured plots].
- Panels side by side when a plot would get crowded [60% of plots have panels].
- No grid unless it helps reading values [47% use one, so it is the author's choice].
- No 3D, no pie charts, no decoration.

## Which plot for which data

| Data | Plot | Kit function |
| --- | --- | --- |
| One measure across groups or conditions | Bar or dot, each with a 95% confidence interval. A box plot when the spread is the point. | `bar_ci` or `dot_ci`, `box` |
| A measure over time or over an ordered factor | Line with an interval band, or bars | `line_ci`, `bar_ci` |
| Single Likert items | Stacked bar of response shares, one bar per condition | `likert_stacked` |
| Questionnaire scores (SUS, NASA-TLX and similar) | Bar or dot with interval, or box plot | `bar_ci` or `dot_ci`, `box` |
| Two continuous measures | Scatter | Plain matplotlib after `figkit.use_style()` |
| Counts by category | Bar, sorted by size unless the categories have an order | `bar_ci` when each category has repeated observations. Plain matplotlib bars after `figkit.use_style()` for plain counts. |
| A matrix (confusion, co-occurrence) | Heatmap with the numbers printed in the cells | `heatmap_annotated` |

The field's mix of plot types is line 20%, bar 17%, box 14%, grouped bar 13%, stacked bar 10%, dot with interval 10%, scatter 7% and heatmap 5%.

## Always

- **Say what the intervals are.** Every caption says what the error bars or bands are. About half of the field's plots with error bars never say, and reviewers ask.
- **Use 95% confidence intervals.** They are the default and the most common kind the field names [32% of plots with error bars, against 9% for standard errors and 8% for standard deviations]. Give the kit one row per participant in each group, or pass `unit` so it averages repeated trials first. An interval computed over raw trials comes out far too narrow.
- **Use the kit's palette.** It is safe for colour-blind readers.
- **Never rest meaning on colour alone.** The first three colours differ in lightness, so up to three groups stay apart in greyscale as plain fills. From the fourth group on, bars and boxes add a hatch. Dots and lines give every group its own marker.
- **Describe every plot.** Each plot gets a one or two sentence description for `\Description`, which ACM requires.

## Off unless the author asks

- Raincloud plots [6 of about 1,170 plots].
- Violin plots [2%].
- Raw points over bars or boxes [11%].
- Estimation plots and posterior plots.
- Significance stars and brackets [17%]. The text reports the test instead.
- Value labels on bars [22%].

## Captions and descriptions

A caption states what is plotted, the sample behind it, what the error bars are, and what any mark means. The kit's `caption_note` gives the sentence about the intervals or the box plot. Likert and heatmap figures return an empty note, so the caption says what the shares or the cell values are.

The description says what kind of plot it is, what the axes are, and the main pattern a sighted reader would see.

## Size and type

Make the plot at its printed size with `figsize`. Use one column by default and full width for panels. Text in the plot is 7 to 8 points at that size. Never scale a plot in LaTeX to make it fit.

## Colour

The palette, in order.

| Order | Hex |
| --- | --- |
| 1 | `#0072B2` |
| 2 | `#E69F00` |
| 3 | `#009E73` |
| 4 | `#CC79A7` |
| 5 | `#56B4E9` |
| 6 | `#D55E00` |

Use at most four group colours in one plot, then switch to panels. Likert shares use one hue, from light to dark.

## Table or plot

Use a table when the reader needs the exact numbers or there are fewer than about four values. Use a plot when the pattern is the point. Never show both for the same numbers.

## Changing these rules

Edit this file in your own copy of Scholark to change the rules for your field. Edit `figkit.py` and `hci.mplstyle` in a paper's analysis folder to change them for that paper. Or state a preference in your own instructions, which always win.

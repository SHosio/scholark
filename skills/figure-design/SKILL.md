---
name: figure-design
description: Make and check plots for an HCI paper in the style the venues print, from a notebook with an editable style kit. Use when the user says "make a figure", "plot this", "plot the results", "fix this plot", "this figure looks off", "check my figures", "review the plots", "make the figures CHI-ready", or "figure for the paper".
---

# figure-design

Make plots from data, or check the plots a paper already has. The style rules sit in one file, and a small Python kit turns them into code. The skill covers plots made from data. It skips every other kind of figure and says nothing about it.

## Read the rules first

Read `<SKILL_BASE_DIR>/../../references/visualization/figure-rules.md` in full before every run. It holds the defaults, the choice of plot for each kind of data, the colour palette and the caption rules. This skill describes the flow and never repeats the rules. The author's own instructions override the rules file.

The kit is in `<SKILL_BASE_DIR>/kit/`. `figkit.py` holds the plotting functions and `hci.mplstyle` holds the style. Read `figkit.py` before writing a plotting cell, and use the function names it defines.

## Which mode

- A request to make, plot or fix a figure runs **Make**.
- A request to check, review or audit the figures runs **Review**.
- When the request fits neither, ask which one the user wants.

## Make

1. **Find the notebook.** Use the project's own. A project that already works in Jupyter keeps a `.ipynb`. Otherwise use a Quarto notebook in Python, and when the project has none, create `analysis/results.qmd`.
2. **Place the kit.** Look beside the notebook for `figkit.py` and `hci.mplstyle`. Leave a file that is there alone, since the author may have edited it. Copy each one that is missing with `cp -n <SKILL_BASE_DIR>/kit/<file> <notebook folder>/`.
3. **Write the plotting cell.** Choose the plot with the table in the rules file. Pass `xlabel` and `ylabel` in the paper's terms, in sentence case and with units. When the data holds several rows per participant, pass `unit` so the kit averages them first. Call the kit's function, then `figkit.save(fig, "<figure folder>/<name>.pdf")`. The figure folder is the one the paper already includes its figures from, and `figures/` in the paper folder when it has none. The path is relative to the folder the notebook runs in, so a notebook in `analysis/` saves to `../figures/<name>.pdf`. `save` writes the PDF for LaTeX and a PNG preview beside it, and returns a dict with the keys `pdf`, `png` and `caption_note`.
4. **Run the notebook.** Use the way the project already runs it. Otherwise, when `uv` and `quarto` are on the path, run `uv run --with matplotlib --with pandas --with numpy --with scipy --with jupyter quarto render <notebook>`. When something is missing, say what, and ask the author how they run notebooks. Never install anything without asking.
5. **Look at the result.** Open the PNG and hold it against the rules file. Fix what is off, run again, and look again.
6. **Report** the PDF path, a caption that includes the returned `caption_note`, and a one or two sentence description for `\Description`.

Every number in a plot comes from the data through code. Never type a value into a plot by hand.

## Review

Open every plot the paper includes. Skip figures that are not plots, and say nothing about them. Hold each plot against the rules file and list every breach with the figure number, the rule and a fix. Change nothing, since the author decides what to do with the list.

## Session log

After a run, append one line to `.scholark/session-log.md` in the project root.

```
YYYY-MM-DD HH:MM:SS | figure-design | one-sentence summary of what ran and what came out
```

Use the local date and time with seconds (for example `2026-05-02 14:31:07`). Always include the date, so lines from earlier sessions stay readable.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the user. Leave `.gitignore` alone, since it is a tracked file that reaches co-authors. When that write is refused, give the user the line to add by hand and go on.

**Skip the log** when there is no clear project root (the user is in their home folder, for example), when the folder holds no obvious work (a paper, study materials, a draft), or when the user has said they want no session tracking.

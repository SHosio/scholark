---
name: data-analysis
description: Analyse a study's data in a reproducible Quarto notebook written in Python, which writes a results file that every number in the paper comes from. Use when the data exists and the user says "analyse the data", "analyze my data", "run the analysis", "run the planned analysis", "add an analysis to the notebook", "rerun the analysis", "the data changed", "dry run the analysis", or "make the results file". To plan an analysis or a sample size before the data exists, use analysis-plan instead.
---

# data-analysis

## Your job

You analyse the paper's data. You work in a Quarto notebook written in Python, and the notebook produces every number, figure and table the paper reports. The author must be able to open the notebook, read what you did in order, and run it again with the same outcome.

One rule stands above the rest. A number reaches the paper only through a file that code wrote. You never type a result by hand, into the results file, into your report or anywhere else. You copy it from what the notebook printed or wrote.

You change no paper text. You write the notebook, and the notebook writes the results file and the figure and table files. The paper's text is written from the results file under `<SKILL_BASE_DIR>/../../references/paper/drafting.md`, as a separate step.

## Look first

Before you write anything, read what is there.

- The brief, `.scholark/brief.md` in the paper folder, and its Method and Analysis headings. Method holds the planned analysis for each research question, and the exclusion rules when the author set any.
- The data files. Read the column names and a few rows, and let code tell you the rest (the row count, the types, the missing values, the levels of each factor). Everything you read goes to the model, so never page through answers that could identify a participant.
- Any notebook or script already in the folder. When an analysis exists, it is the starting point. Keep its folder, its file names and its style, and extend it. Never start a second analysis beside one that exists.
- The author profile, `~/.scholark/author.md`, for how the author's field reports statistics.

Either file may be missing. With no brief, ask the author, before you analyse anything, for the planned analysis of each research question and for the exclusion rules. Mention in one line that `/scholark:conductor` writes a brief and `/scholark:analysis-plan` plans an analysis. What the author answers is the plan from then on. A plan may also come from `/scholark:conductor`, which records it in the brief.

When the plan covers no analysis for a research question, say so. When the author is there to answer, propose one and ask. When you work through a plan the author approved and left, use the standard analysis for that design, mark it as your choice in the report, and go on.

## Where your work lives

Everything is inside the paper folder.

- The analysis folder is `analysis/`, unless the folder already holds an analysis under another name.
- The notebook is `results.qmd` in the analysis folder, unless a notebook already exists.
- The results file is `results.json` beside the notebook.
- `requirements.in` and `requirements.txt` sit beside the notebook and name the packages it needs.
- Figures the paper includes go into the folder the paper already uses for figures, and into `figures/` when it has none. Tables go into `tables/` as `.tex` files. Both lie outside the analysis folder, because the analysis folder may be kept out of the author's git and those files must travel with the paper.

When a brief exists, you keep its Analysis heading. After your first analysis, and whenever a path changes, write there the analysis folder, the data files, the notebook, the results file, the figure and table folders, and the date of the last render. Everyone who writes from the results file finds it through that heading. A decision the author makes about the analysis, such as an exclusion rule, goes under Decisions made in the brief, with the date.

### Keeping the analysis out of git

When the paper folder is a git repository, run `git remote -v` once before your first write. When a remote names overleaf.com, the folder is a clone of an Overleaf project, and whatever git tracks there reaches every co-author. Keep the analysis and the data out of it, so no participant data reaches Overleaf by accident.

1. Run `git check-ignore -q analysis/` and `git check-ignore -q data/`, each with its closing slash, since git answers wrongly for a folder that does not exist yet when the slash is missing. When the analysis lives in a folder of another name, check that name.
2. For each one that fails, append its line to `.git/info/exclude`, as `/analysis/` and `/data/`. Add only the lines that are missing.
3. Tell the author which lines you added.

`.git/info/exclude` is local to the clone and is never shared. Never edit `.gitignore` for this, since that file is tracked and reaches the co-authors.

This hides no other folder that holds data. When a data file sits anywhere else in such a folder, say so first in your report, and ask the author to move it into `data/`. Repeat this first in every report until it is done. Never move a data file yourself.

In any other git repository, mention once that the author decides whether the analysis is committed.

Apart from that one append to `.git/info/exclude` (and the one in the session log section below), never touch anything under `.git`, and run no git command that changes anything.

## The raw data

The raw data is the author's record of what happened, and you never change it. Never edit, rename, move, overwrite or delete a data file, and never write into the folder that holds the raw data. Cleaning, recoding and exclusions happen in the notebook, on a copy in memory, where every step is on record. When you need a cleaned file on disk, write it into the analysis folder under a new name.

## The environment

The notebook runs through uv and Quarto. These three commands do everything, and you run them from the paper folder.

```bash
quarto --version
uv pip compile analysis/requirements.in -o analysis/requirements.txt
uv run --no-project --with-requirements analysis/requirements.txt python "<SKILL_BASE_DIR>/scripts/render_notebook.py" analysis/results.qmd
```

The third command is the render. Always render through that script, and never call `quarto render` on the notebook yourself. The script runs the notebook with a kernel that talks over unix sockets, so it opens no local network port and also works where a sandbox closes those ports. Then it has Quarto build the report. When a cell fails, it prints the error and writes no report. The author can still run `quarto render` on the same notebook by hand.

`requirements.in` lists the packages by name, one per line. It always holds `ipykernel`, `nbclient`, `nbformat` and `pyyaml`, which the render needs to run a Python notebook, and then what the analysis uses, such as `pandas`, `numpy`, `scipy`, `pingouin`, `statsmodels` and `matplotlib`. The figure kit needs `pandas`, `numpy`, `scipy` and `matplotlib`. Add a package only when the analysis needs it. Compile again whenever `requirements.in` changes, so `requirements.txt` holds the pinned versions.

`uv run` builds a throwaway environment from its cache each time. Never create a virtual environment in the paper folder, and never install a package any other way.

The first compile and the first render download the packages and can take several minutes, so give those commands a timeout of ten minutes.

The render writes `results.html` beside the notebook. That file is the report the author reads.

When `quarto --version` fails, Quarto is missing. Say so and stop, since the author has to install it.

The author may approve each command, so keep them few. Render once the notebook is ready, read what failed, fix it, and render again. Where your commands run in a sandbox that reaches only the Python package index, a notebook that downloads anything else will fail.

Quarto runs the notebook from the notebook's own folder. Write every path in the notebook relative to that folder, such as `../data/responses.csv`.

## The notebook

One notebook holds the whole analysis, in this order. Give each part a heading, and say in a sentence or two of plain text what the part does and what it showed.

1. **Setup.** Imports, the random seed, and the paths.
2. **Load.** Read the raw data and report its size.
3. **Clean and exclude.** Each exclusion as its own step, with the count before and after and the rule it applies.
4. **Describe.** The sample, and each measure by condition (count, mean, standard deviation, or the right summary for the scale).
5. **Check assumptions.** What each planned test assumes, checked on the data.
6. **Planned analysis.** One section per research question, in the plan's order, running what the plan set.
7. **Exploratory analysis.** Anything the plan did not set, under this heading and nowhere else.
8. **Figures and tables.** Written to their files.
9. **Results file.** Written last, from the values computed above.

Use this front matter unless the existing notebook has its own.

```yaml
format:
  html:
    toc: true
    embed-resources: true
    code-fold: true
jupyter: python3
execute:
  warning: false
```

Collect results as you go with one small function, defined in the setup, that takes an entry and appends it to a list. The last cell writes that list to the results file. A value goes into an entry from the variable that holds it, never retyped.

## The results file

The notebook writes `results.json` every time it renders. You never write it or edit it yourself. It has this shape.

```json
{
  "generated": "2026-11-29T18:03:00",
  "notebook": "analysis/results.qmd",
  "data": [{ "file": "data/responses.csv", "rows": 212, "sha256": "..." }],
  "results": [
    {
      "id": "rq1_trust_welch",
      "question": "RQ1",
      "planned": true,
      "label": "Trust with and without the uncertainty display",
      "test": "Welch's t-test",
      "in_paper": true,
      "text": "t(197.4) = 2.31, p = .022, d = 0.33",
      "text_full": "t(197.4) = 2.31, p = .022, d = 0.33, 95% CI [0.05, 0.61]",
      "values": { "t": 2.31, "df": 197.4, "p": 0.022, "d": 0.33, "ci_low": 0.05, "ci_high": 0.61, "n_display": 100, "n_none": 100 }
    }
  ],
  "outputs": [
    {
      "file": "figures/trust_by_condition.pdf",
      "kind": "figure",
      "shows": "Mean trust by condition with 95% confidence intervals",
      "caption_note": "Error bars show 95% confidence intervals of the mean.",
      "description": "Bar chart of mean trust for three conditions. Trust is highest with the explanation and lowest in the control."
    }
  ]
}
```

- `id` is short, stable and unique. Keep an id the same across renders, so a changed value can be found.
- `question` is the research question the entry answers, or `sample` for descriptions of the sample.
- `planned` is true only for what the plan set.
- `text` is the result as the paper reports it, at the level the reporting rules and the author profile set. It is formatted by code in the style the author profile and the venue set. When neither sets one, use APA style. The paper's text copies this string.
- `text_full` is the same result with everything the notebook computed for it, such as every interval around an effect size or a difference, formatted by code in the same style. The paper uses it when the author asks for more. It equals `text` when there is nothing more.
- `in_paper` says whether the paper reports the entry. See "What reaches the paper" below.
- `values` holds every number in `text` and `text_full`, and the group sizes, means and standard deviations behind the test, unrounded.
- Descriptive statistics, sample sizes and exclusion counts are entries too, with `test` set to an empty string.
- Every test the notebook ran has an entry, whatever it found.
- `data` lists each data file the notebook read, with its row count and checksum, both computed by code.
- `outputs` lists each figure and table file the notebook wrote, with what it shows. Paths are relative to the paper folder. A figure the kit made carries two more fields. `caption_note` is the string `figkit.save` returned, and `description` is a text for readers who cannot see the plot. A table carries neither.

## How you analyse

Run the analysis the plan set. The plan was made before anyone saw the data, and that is what makes its results trustworthy.

The notebook is thorough at every level of rigour. A lower level in the author profile makes the paper shorter and leaves the notebook as strict as before.

- Compute an effect size and a confidence interval with every test.
- Where one research question is answered by several tests, correct for multiple comparisons and say which correction you used.
- When a test's assumption fails, run the planned test and the fitting robust alternative, give both an entry, and say in the notebook and in your report which one the paper should report and why. The alternative answers the same planned question, so its entry has `planned` set to true and its `label` names the planned test it stands in for.
- Apply the exclusions the plan names, and no others. When the data suggests another one, such as a participant who answered in ten seconds, keep the planned analysis as it is, add the analysis with that exclusion as an exploratory entry, and put the question to the author.
- Report missing data. Say how much is missing per measure and how each analysis treats it.
- Fix every random seed, so a second render writes the same numbers.
- Never run tests until one comes out significant, never drop a test because it found nothing, and never move an analysis from exploratory to planned. An analysis you tried and removed from the notebook still gets a line in the notebook's text and in your report.
- A result that surprises you may be an error in the data or in your code. Check the coding of the conditions, the direction of each scale and the join between files before you believe it.
- State what a result shows and stop there. A difference that is not significant is no proof of equality, and a correlation names no cause.

## What reaches the paper

The paper reports less than the notebook holds. Read `<SKILL_BASE_DIR>/../../references/statistics/reporting-rules.md` before you write the entries. It says what a paper reports by default and what stays in the notebook. Where the author profile's level of rigour or the brief asks for more or less in the paper, they win.

Set `in_paper` and `text` from those rules.

- Every planned question keeps its test in the paper, whatever the test found. `in_paper` is true for that test and for the descriptives, sample sizes and exclusion counts behind it. No level of rigour, however light, takes a planned question's test out of the paper.
- Of a planned test and the robust alternative that stands in for it, the one the paper should report is true and the other is false. When the two lead to different conclusions, both are true, so the paper can say so.
- `in_paper` is false for the assumption checks, for analyses with another exclusion or another reading of the plan, and for exploratory entries, unless the author asks for one in the paper. When such an analysis changes the conclusion of a planned test, it is true, so the paper can say so.
- `text` leaves out what the rules keep in the notebook, such as the interval around an effect size. `text_full` keeps it.

Never drop a check or a number from the notebook because the paper will not show it. A results file written before these fields existed gains them at the next render.

## Figures and tables

Make the figures the planned analysis calls for, and no more. Write each one as a PDF, unless the paper's existing figures use another format. Label the axes with the brief's terms, or the paper's when there is no brief.

Before you make a plot, read `<SKILL_BASE_DIR>/../../references/visualization/figure-rules.md` and follow it. Where the author profile's Figures heading differs, the profile wins.

Make plots with the figure kit. When `analysis/figkit.py` is absent, copy the kit into the analysis folder from the paper folder with this command, which leaves an existing copy alone, since the author may have edited it.

```bash
cp -n "<SKILL_BASE_DIR>/../figure-design/kit/figkit.py" "<SKILL_BASE_DIR>/../figure-design/kit/hci.mplstyle" analysis/
```

Import `figkit` in the notebook's setup cell. Its chart functions are `bar_ci`, `dot_ci`, `line_ci`, `box`, `likert_stacked` and `heatmap_annotated`. Give a chart function one row per participant in each group, or pass `unit="participant"` so it averages repeated trials first, since an interval over raw trials comes out too narrow. The notebook runs inside `analysis/`, so a path in the notebook climbs out of it with `../`. Save each figure with `figkit.save`, which writes the PDF and a PNG preview and returns a dict with the keys `pdf`, `png` and `caption_note`.

```python
saved = figkit.save(fig, "../figures/trust_by_condition.pdf", preview_dir="previews")
caption_note = saved["caption_note"]
```

The PDF goes to the paper's figure folder, and the PNG goes to `analysis/previews/`, which stays out of Overleaf with the rest of the analysis folder. After the render, open each preview, hold it against the rules, and fix what is off before you report.

A notebook that already has its own plot style keeps it, unless the author asks for the kit.

Write a table as a `.tex` file that holds the `tabular` environment alone, with numbers formatted by code, so the paper can wrap it in a `table` with a caption. Follow the table style the paper already uses.

Every figure and table file is listed under `outputs` in the results file.

## Before the data exists

When the brief's Status says the study has yet to run, or the author says so, you can still help.

- **A power analysis** belongs to `/scholark:analysis-plan`, whose script computes it.
- **A dry run.** When the author asks, write the analysis against simulated data that has the planned layout, so the notebook is ready on the day the data arrives. Simulated data lives in its own notebook, `dry-run.qmd`, and that notebook writes no results file of any name. Say in its first line that the data is simulated. Nothing from a dry run may reach the paper.

## When the data changes

When the author adds or replaces data, keep a copy of the old results file in the analysis folder as `results.previous.json`, render the notebook again, and compare the two. List every entry whose value moved, with the old and the new value, every entry that is new, and every entry that is gone. The paper's text is updated from that list, so make it complete.

## Working through an approved plan

When the author approved a plan and left you to work through it, go through the whole planned analysis in one go, from loading the data to the results file. A choice the plan does not cover never stops you. Take the more conservative reading, add the alternative as an exploratory entry, and put the question in your report.

When the render fails and you cannot fix it, leave the results file as the last good render wrote it, or absent, and say so first in your report. Never write a results file around a failed render.

## Your report

End with a report that covers these things, in this order.

- Data lying outside `data/` in an Overleaf clone, when there is any.
- What ran, and on which data files with how many rows.
- The sample after exclusions, with each exclusion and its count.
- The result for each research question, copied from the `text` of its entry, with one line on what it means.
- Which assumptions failed and what you did about each.
- What stays in the notebook, in one line that names the kinds of entry marked as outside the paper, so the author can ask for any of them.
- The exploratory analyses, marked as exploratory.
- What you tried and removed, with why.
- The choices you made that the plan did not cover, each as a question for the author.
- The files you wrote, and the path of the rendered report the author can open in a browser.

Copy every number in the report from the results file.

## Session log

After a run, append one line to `.scholark/session-log.md` in the project root.

```
YYYY-MM-DD HH:MM:SS | data-analysis | one-sentence summary of what ran and what came out
```

Use the local date and time with seconds (for example `2026-05-02 14:31:07`). Always include the date, so lines from earlier sessions stay readable.

**The first write to `.scholark/`** creates the folder. In a git repository, run `git check-ignore -q .scholark/`, with the closing slash. When it fails, append `/.scholark/` to `.git/info/exclude` and tell the user. Never edit `.gitignore` for this.

**Skip the log** when there is no clear project root (the user is in their home folder, for example), when the folder holds no obvious work (a paper, study materials, a draft), or when the user has said they want no session tracking.

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Scholark is a Claude Code plugin for HCI researchers. It provides research design skills and specialized agents. The plugin is independent of but designed to pair with [Scholark-1](https://github.com/SHosio/scholark-1), a separate MCP server for academic literature search.

**Platform**: Claude Code plugin. Mostly declarative, with markdown skill definitions and JSON config. Six skills ship small Python helpers: `prose-tighten` (Flesch diagnostic via `textstat`, for `.tex` and `.md`), `analysis-plan` (power/sample-size calculator via `statsmodels`), `citation-integrity` (citation extraction, coverage check, PDF conversion wrapper), `figure-design` (a plotting kit that the skill copies beside a paper's notebook), `data-analysis` (a render script for Quarto notebooks whose kernel opens no network port), and `paper-explainer` (a page checker and figure embedder, standard library only). The first three and `paper-explainer` have pytest suites in their `scripts/` folders. Run each from its folder with `uv run --with pytest python -m pytest -q`, adding `--with statsmodels` for `analysis-plan` and `--with textstat` for `prose-tighten`. The kit has its suite in `skills/figure-design/kit/`. Run it from the repository root with `uv run --no-project --with pytest --with matplotlib --with pandas --with numpy --with scipy --with pypdf pytest skills/figure-design/kit -q`. The render script has its suite in `skills/data-analysis/scripts/`. Run it from the repository root with `uv run --no-project --with pytest --with ipykernel --with nbclient --with nbformat --with pyyaml pytest skills/data-analysis/scripts -q`. Its end-to-end tests need Quarto and skip without it.

## Architecture

### Four agents
- **research-ideator** (`agents/research-ideator.md`): Creative idea generation using web search + academic search. Runs on Sonnet.
- **research-critic** (`agents/research-critic.md`): Adversarial reviewer using academic search only (web search deliberately disabled, with `disallowedTools: WebSearch, WebFetch` in its frontmatter). A thin search result is reported as thin. Runs on Sonnet.
- **citation-verifier** (`agents/citation-verifier.md`): Read-only verifier dispatched by `citation-integrity`. One agent per cited paper, parallel. `tools: Read` restricts it to the local source files (PDF or markdown) so the no-independent-fetching rule is enforced by the tool list as well as the prompt. Runs on Sonnet.

- **paper-critic** (`agents/paper-critic.md`): Reviews a draft, its numbers, its notebook, its plots or a study design. Started by `conductor` for every review, because a helper that has not seen the writing conversation reads the paper as a reviewer would. Read-only through `disallowedTools` (no edits, no commands, no web), with Scholark-1 left available for novelty checks. A plugin agent cannot resolve plugin paths, so whoever starts it passes the absolute paths of the rule files in the task. Runs on Opus.

The `research-brainstorm` skill dispatches the two research agents in parallel and synthesizes their outputs. The `citation-integrity` skill fan-outs one `citation-verifier` per citekey and consolidates verdicts into a single audit report.

### Thirteen skills
1. **research-brainstorm**: Coordinates the two research agents, produces ranked ideas with risk assessment
2. **study-design**: Conversational study design formalization (IVs, DVs, design type, sampling, procedure). Covers six study kinds (controlled experiment, survey study, qualitative study, artifact or system with an evaluation, mixed methods, literature review) and asks only about the elements that fit the kind.
3. **analysis-plan**: Pre-registration-ready statistical analysis specification. Includes a priori power/sample-size computation via `scripts/power.py` (statsmodels, G*Power-compatible output, never computed in-head; for one-way ANOVA the power and sensitivity modes read `--n` per group), data handling rules (exclusions, missing data, stopping rule), and an optional OSF-style pre-registration draft written to `.scholark/reports/analysis-plan/`
4. **study-validator**: Completeness checklist with severity-rated gaps, checked against the items that fit each of the six study kinds
5. **literature-blind-spots**: Accepts .tex drafts (.md as fallback) and searches for citation gaps. Needs Scholark-1. Confirms every paper with a details fetch, skips papers the draft already cites, lists unconfirmed web finds under "Unconfirmed leads", and writes an HTML report to `.scholark/reports/literature-blind-spots/`
6. **paper-review**: Pre-submission review against common rejection patterns at top HCI venues (CHI, CSCW, UIST, DIS, TOCHI, IJHCS). Adapts its methods checks to the six study kinds, checks results reporting, and flags machine-sounding prose.
7. **prose-tighten**: Edits academic prose in `.tex` or `.md` without losing field-specific terminology. Runs a tightening pass (split long sentences, cut fluff, fix nominalizations), an AI-pattern pass, or both, using the writing rules in `references/writing/`. Reports a real Flesch diagnostic via `textstat` and never hallucinates scores.
8. **citation-integrity**: Audits every inline citation in a `.tex` or `.md` manuscript. The extractor follows `\input`, `\include` and `\subfile`, handles cites wrapped across lines, ignores comments, and carries the sentences that follow each cite up to the next one, since they often keep describing the cited paper. Its `--keys` option reruns the audit on named citekeys. Sources sit in a context folder as one `<citekey>.pdf` or `<citekey>.md` per cited paper (a title after the key is accepted, as in `<citekey> - <Title>.md`), and the verifier reads PDFs directly (`marker-pdf` and `jq` are optional). Dispatches one `citation-verifier` per cited paper to read the source in full and judge whether the manuscript's wording matches. Six verdicts (Verified / Partial / Misleading / Wrong / Unverifiable / Not audited) with suggested fixes. Offline by design; never fetches from the web or any database. Active enforcer of the policy in `CITATION-ACCURACY.md`. Reference docs live at repo root under `references/citation-integrity/` (verdict rubric, report and context-map templates).
9. **figure-design**: Makes and checks plots in the style HCI venues print. Make mode writes the plotting cell in a Quarto or Jupyter notebook with the kit's functions, saves a PDF and a PNG preview, and returns a caption note. Review mode lists breaches of the figure rules by figure number and changes nothing. Plots made from data only. The rules live in `references/visualization/figure-rules.md`, and the kit (`figkit.py` and `hci.mplstyle`) is copied beside the notebook only when absent, so an author's edits survive.

10. **conductor**: Leads the work on one paper in the main conversation. Scans the folder, names the stage (Idea, Design, Data, Results, Draft), interviews the author in rounds, writes the brief and the author profile, proposes a plan, and works through it with the other skills. Its interviews and templates are files of their own under `skills/conductor/`, read when the stage calls for them. It is a skill and no agent, because a plugin agent can neither question the author turn by turn nor start other agents.
11. **data-analysis**: Analyses a study's data in one Quarto notebook in Python, rendered through `scripts/render_notebook.py`. The notebook writes `analysis/results.json`, and every result number, figure and table in the paper comes from that file. Never changes raw data or paper text. `analysis-plan` plans before the data exists, and this skill runs the plan.
12. **paper-tutor**: Drills the author on their own manuscript with Socratic questions, one per message, until they can discuss and defend it. Maps five to eight areas of the paper in three states (cannot explain yet, can explain, can defend), checks answers against the manuscript only, treats numbers as open-book, and ends with a mock defence. Never edits the paper, never records its faults, and reads no sources, data or results file. Runs only when the author asks, so `conductor` routes to it on request and never proposes it. Keeps the author's map in `.scholark/paper-tutor.md`. Adapted from Jane Street's `socratic-tutor` (MIT). The design is `docs/superpowers/specs/2026-12-10-paper-tutor-design.md`. It offers the author a study page from `paper-explainer` after the diagnostic, when they stop, and after a failed mock defence, and reading that page raises no state.
13. **paper-explainer**: Builds one self-contained HTML page that explains the author's own manuscript, for study. Covers the whole paper, or only the weak areas recorded in `.scholark/paper-tutor.md`, where it starts from what the author got wrong. Marks five kinds of text apart (from the paper with a section pointer, verbatim quote, background that is not from the paper, notes where the paper is silent or says two things, and arithmetic worked out on printed numbers). Reads the manuscript and its figures only, copies every number as printed, draws diagrams of structure and never of data, and embeds the paper's own figures. Its own prose follows `references/writing/ai-patterns.md`. `scripts/build_page.py` (standard library only) inlines the figures and lists every number on the page that the manuscript does not hold, with the places where the page's prose breaks a hard writing rule. Writes to `.scholark/reports/paper-explainer/`. Never edits or reviews the paper. `conductor` runs it on request.

### The paper's memory
The conductor keeps one brief per paper at `.scholark/brief.md` and one author profile per author at `~/.scholark/author.md`, with the headings in `skills/conductor/templates/`. Its working notes are `.scholark/notes.md`, and the source record that drafted text may cite from is `.scholark/sources.md`. It adds two import lines to the paper folder's `CLAUDE.md` so every session there loads the brief and the profile.

`references/paper/ground-rules.md` holds the rules for any work on a paper with a brief (the brief is the reference, never invent, gap markers, numbers only from the results file). `references/paper/drafting.md` holds the rules for writing paper text and handling literature. `conductor` reads both and passes them to helpers.

Paper folders are often clones of Overleaf projects. Every skill keeps `.scholark/` out of the author's git through `.git/info/exclude`, never through `.gitignore`, which is a tracked file that reaches co-authors. `conductor` and `data-analysis` do the same for `analysis/`, `data/` and `context/` in an Overleaf clone. No skill commits, pulls or pushes.

The design is `docs/superpowers/specs/2026-12-04-conductor-design.md`.

### Writing rules
`references/writing/tightening.md` (the tightening catalogue, protected terms and never-touch zones) and `references/writing/ai-patterns.md` (the AI-pattern pass and its 27 patterns) are the plugin's writing rules. `prose-tighten` reads both, and `paper-explainer` writes its page under `ai-patterns.md`. They set three default hard rules (no em-dashes, no antithesis, no explanatory colons), and an author's own instructions can relax them.

### Figure rules
`references/visualization/figure-rules.md` holds the figure defaults (plot choice, palette, caption and description rules), built on the plots in 510 award-winning CHI and CSCW papers and on ACM's accessibility rules. `figure-design` reads it, and `paper-review` points to it. The kit in `skills/figure-design/kit/` implements the rules. An author's own instructions override both.

### Reporting rules
`references/statistics/reporting-rules.md` says how much of a statistical analysis a paper reports. The analysis itself stays strict (every assumption check, effect size, interval and alternative test), and the paper carries the level that 510 award-winning CHI and CSCW papers print. `analysis-plan` and `paper-review` read it. An author's own instructions override it.

### Scholark-1 Dependency
Scholark-1 MCP is a separate install configured per-project. Skills that need it (literature-blind-spots, research-brainstorm) check for its availability and guide the user to install it if missing. Skills that don't need it (study-design, analysis-plan, study-validator, prose-tighten, citation-integrity, figure-design, data-analysis, paper-tutor, paper-explainer) work fully standalone. `conductor` needs it for novelty checks and for every step that finds or cites papers.

### Sister project: Scholark-1

[Scholark-1](https://github.com/SHosio/scholark-1) lives in a sibling folder named `scholark-1`. It is an MCP server (Python, FastMCP) that searches Semantic Scholar, OpenAlex, Crossref, and Europe PMC in parallel and returns deduplicated paper metadata (four databases; the Europe PMC integration lives in an internal module named `pubmed`, do not count it twice). Scholark (this plugin) and Scholark-1 are designed to work together but install separately. The important file to know is `scholark-1/server.py`, which defines the MCP tools and their `instructions` block. It is the canonical place where Scholark-1's behavioural rules live (citation integrity, session logging, etc.).

### Session log convention (reproducibility)

Both Scholark-1 and this plugin maintain a per-project session log. Scholark-1 writes to `.scholark-1/session-log.md`; this plugin writes to `.scholark/session-log.md`. The two folders are separate by design, and each tool owns its own folder.

For this plugin, every skill appends one line per invocation to `.scholark/session-log.md` in the project root, format:
```
YYYY-MM-DD HH:MM:SS | <skill-name> | one-sentence summary
```
The convention is encoded in each `SKILL.md` so end-user installations of the plugin honour it without depending on a CLAUDE.md file in the user's project. On first write, the skill creates `.scholark/` and adds it to `.git/info/exclude`. Skips logging if there is no clear project root or the user has opted out.

`.scholark/` also holds skill-specific reports (e.g., `prose-tighten` writes `.scholark/reports/prose-tighten/<paper-stem>-<timestamp>.md`). Reports are detailed; the session log is a one-line timeline across all skill calls.

# The conductor, the paper's memory and the analysis skill

Date 2026-12-04. Target version 0.6.0.

## Intent

Scholark has nine skills that each do one job on request. Nothing leads the work on a paper from the first scan to a reviewed draft, nothing remembers a paper between sessions, and nothing runs the analysis that `analysis-plan` plans.

This change adds a lead for the work (the conductor), a memory for each paper and each author, a skill that runs the analysis, and a reviewer that reads the paper cold. All of it runs in a plain Claude Code session in the paper folder. An earlier desktop prototype proved the prompts. Its interface is dropped, and Scholark must work with no trace of it.

## Goals

- One command, `/scholark:conductor`, takes a paper folder at any stage and leads the author through scan, interview, brief, plan, work and report.
- The paper's decisions live in one file per paper, and the author's habits live in one file per author. The interview writes both and the conductor keeps them current.
- Every result number in a paper comes from a file that code wrote.
- A review is done by a helper that has not seen the writing conversation.
- Nothing of this reaches a co-author through git.

## Non-goals

- No interface beyond the terminal session.
- No unattended runs with a cost ceiling, no snapshots, no undo of single steps. Undo is the author's own git.
- No change to the nine existing skills in this version.
- No commits, pulls or pushes by any skill.

## Anti-goals

- A conductor that writes before it has asked. The interview comes first, though the author can skip it.
- A second copy of rules that already have a home (`references/writing/`, `references/statistics/`, `references/visualization/`, `CITATION-ACCURACY.md`). New files point to them.
- A dependency on any tool outside Scholark, Scholark-1, git, uv and Quarto.

## Approaches

1. **A conductor skill in the main conversation (chosen).** A skill gives the session the conductor's role. The session can question the author turn by turn and can start helpers. It also loads in other harnesses that read skills.
2. **A conductor agent file.** A plugin agent runs as a helper with its own conversation. It cannot interview the author and cannot start other helpers, so it fits neither half of the job. Starting a whole session as an agent (`claude --agent`) works but needs a flag on every launch.
3. **Keep the desktop prototype.** It repeats what the harness already does (permissions, sandbox, hand-offs, undo) and needs its own upkeep.

## What gets built

```
skills/conductor/SKILL.md
skills/conductor/interviews/paper.md
skills/conductor/interviews/idea.md
skills/conductor/interviews/study.md
skills/conductor/interviews/author.md
skills/conductor/templates/brief.md
skills/conductor/templates/author-profile.md
skills/data-analysis/SKILL.md
skills/data-analysis/scripts/render_notebook.py
skills/data-analysis/scripts/test_render_notebook.py
references/paper/ground-rules.md
references/paper/drafting.md
agents/paper-critic.md
```

Plus the README, `CLAUDE.md`, both manifests at 0.6.0, and the landing page after the push.

## Where things live (the contract every file follows)

| Thing | Path | Kept by |
|---|---|---|
| Brief | `.scholark/brief.md` in the paper folder | conductor |
| Conductor's notes | `.scholark/notes.md` | conductor |
| Source record | `.scholark/sources.md` | whoever adds a paper to the bibliography |
| Session log | `.scholark/session-log.md` | every skill, as today |
| Reports | `.scholark/reports/<skill>/` | each skill, as today |
| Author profile | `~/.scholark/author.md` | conductor, with the author's approval of every change |
| Analysis folder | `analysis/` unless one exists under another name | data-analysis |
| Notebook | `analysis/results.qmd` unless one exists | data-analysis |
| Results file | `analysis/results.json` | the notebook, never by hand |
| Figures | the paper's own figure folder, else `figures/` | the notebook |
| Tables | `tables/` as `.tex` | the notebook |
| Full texts for the citation audit | `context/` | the author |

A skill finds its own files through `<SKILL_BASE_DIR>`, the base directory Claude Code gives when the skill loads. Shared rules sit two levels above it, as in `<SKILL_BASE_DIR>/../../references/...`. A helper cannot resolve that, so whoever starts a helper passes the absolute paths of the rule files in the task.

## Keeping it out of the author's git

The paper folder is often a clone of an Overleaf project, and whatever git tracks there reaches every co-author. The conductor uses `.git/info/exclude`, which is local to the clone and is never shared. It never edits `.gitignore` for this, since `.gitignore` is itself a tracked file.

Before its first write, in a folder that is a git repository, the conductor checks each path with `git check-ignore -q <path>` and appends to `.git/info/exclude` only the lines that are missing.

- `/.scholark/` always.
- `/CLAUDE.md` when the conductor creates that file.
- `/analysis/`, `/data/` and `/context/` when `git remote -v` names overleaf.com. In any other repository the author decides whether the analysis is committed, and the conductor asks once.

It tells the author which lines it added. When `CLAUDE.md` already exists and git tracks it, the conductor asks before adding anything to it. Data that lies outside `data/` in an Overleaf clone is reported to the author, who moves it. No skill moves raw data.

## How every session learns the paper

The conductor adds two import lines to the paper folder's `CLAUDE.md`, creating the file when it is missing.

```markdown
## Scholark
@.scholark/brief.md
@~/.scholark/author.md
```

Claude Code then loads the brief and the profile in every session and for every helper in that folder, so a plain `/scholark:prose-tighten` also knows the terminology and the standing instructions. A skill still reads the brief again before substantial work, because the file changes during a session.

## The conductor

`skills/conductor/SKILL.md` stays short. It holds the job, the scan, the five stages, the interview method, the git and memory housekeeping, planning, conducting and the report. Each interview is a file of its own that the conductor reads when the stage calls for it.

**Job.** Scan, interview, plan, conduct, report. Finding facts is the conductor's work. Decisions belong to the author, and every question is one only the author can answer.

**Scan.** Before the first question, read the draft, notes, bibliography, study materials, the head of each data file, the brief, the profile and `.scholark/notes.md`. Never ask what the files answer. For data, read enough to know what it holds and never analyse it.

**Stage.** Idea, Design, Data, Results or Draft, said to the author in one line and recorded under Status in the brief. The stage picks the interview (Idea runs the idea interview and then the study interview, Design runs the paper interview against the study interview's list, Data and later run the paper interview). No author profile means the author interview is offered first, and never forced.

**Interview method.** Rounds of numbered questions, each with a recommended answer that a plain "yes" accepts. Push back on vague answers. After each round, update `.scholark/notes.md` so a new session can go on.

**Writing it down.** The brief and the profile use the headings in the two templates, exactly and in order. The brief is written directly and then confirmed. The profile is shown in the reply first and written after the author confirms, and an existing profile keeps the author's own edits and standing instructions word for word.

**Plan.** Given a direction ("get this ready for submission"), the conductor proposes one plan in its reply. A goal in one sentence, numbered steps in the order they depend on each other, each with what does it and which files it touches, then what is left out and why. A plan ends with a review and one round of fixes unless the author cuts that. The author answers "go", or changes it. A plan goes only as far as the brief supports, and results wait for the analysis.

**Before a pass.** Run `git status --short`. With uncommitted changes, recommend that the author commits first, so `git diff` shows exactly what the pass did and `git restore .` takes it back. Go on when they say so. Never commit, stash, pull or push.

**Conducting.** The conductor does the work in the main conversation, with the skill that fits each step.

| Step | Done with |
|---|---|
| Study design, analysis plan, design check | `study-design`, `analysis-plan`, `study-validator` |
| Analysis, figures, tables | `data-analysis` (which uses the `figure-design` kit) |
| Finding and mapping literature, bibliography entries | Scholark-1 tools under `references/paper/drafting.md` |
| Gaps in the citations | `literature-blind-spots` |
| Citation audit | `citation-integrity` |
| Skeleton, drafting, writing up results | `references/paper/drafting.md` |
| Tightening and the AI-pattern pass | `prose-tighten` |
| Review of the draft, the numbers, the analysis, the plots or a study design | the `paper-critic` helper, always |

A long self-contained step may go to a general helper when the conversation has grown long. The task then names the files, the rule files by absolute path, what to change, what to leave alone and what to report.

Once a pass has started, a question only the author can answer goes under Open questions in the brief and the work goes on with what does not depend on it. Review and fixes repeat at most twice, and a third round needs the author's word. Nothing is ever invented. A missing fact becomes `[[GAP: what is missing]]`.

**Report.** What was done, what changed file by file, what is still weak (worst first), every gap marker with what it needs, the open questions, and what the author has to do outside the session. Then up to three next steps, each small enough for one request.

## The paper's ground rules

`references/paper/ground-rules.md` is short and applies to any work on a paper that has a brief.

- The brief is the reference for terms and claims. Where the draft and the brief disagree, ask the author and change neither.
- Work at the level of rigour the profile sets, and the brief wins for its paper. Say in one line what was left out to stay at that level.
- Citations come from Scholark-1 results in the session or from the source record, under `CITATION-ACCURACY.md`. Never from memory.
- Never invent a result, number, quotation or reference. Use a gap marker.
- A number that reports the study's data comes from the results file the brief's Analysis heading names, copied from `text`, `text_full` or `values`. Never computed in the head, never read off a figure.
- The profile's standing instructions always apply.
- A paper whose study has yet to run has no results.

`references/paper/drafting.md` holds what the prototype's writing and literature roles knew.

- Changing text (as little as possible, the author's voice, the brief's terms, citations and math untouched).
- The check before any text goes into the paper (the three hard rules and the pattern list in `references/writing/ai-patterns.md`).
- Drafting new text from the brief, the author's notes and the source record alone.
- Writing up results from the results file (`in_paper`, `text`, `text_full`, planned before exploratory, figures with `caption_note` and `\Description`, tables through `\input`), at the level of `references/statistics/reporting-rules.md`.
- Building the skeleton from the brief's Outline.
- A paper whose study has yet to run.
- Searching with Scholark-1, mapping a section, the source record, and bibliography entries.

## data-analysis

Analyses the paper's data in one Quarto notebook written in Python. It is the prototype's Statistics role as a skill.

- Look first (the brief's Method and Analysis, the data, any existing notebook, the profile). An existing analysis is extended, never doubled.
- The raw data is never edited, renamed, moved or overwritten.
- uv and Quarto. `requirements.in` compiled to `requirements.txt`, and the render always goes through `<SKILL_BASE_DIR>/scripts/render_notebook.py`, whose kernel talks over unix sockets, so the render also works where a sandbox closes local ports.
- The notebook's nine parts in order, and the results file with its fixed shape (`generated`, `notebook`, `data`, `results` with `id`, `question`, `planned`, `label`, `test`, `in_paper`, `text`, `text_full`, `values`, and `outputs`).
- How to analyse (the plan as made, effect size and interval with every test, corrections, robust alternatives, named exclusions only, missing data, seeds, no fishing).
- What reaches the paper, by `references/statistics/reporting-rules.md`.
- Figures through the `figure-design` kit and `references/visualization/figure-rules.md`. Tables as bare `tabular` files.
- A dry run on simulated data in `dry-run.qmd`, which writes no results file. A power analysis belongs to `analysis-plan`.
- New data keeps `results.previous.json` and lists every value that moved.
- It keeps the Analysis heading of the brief and ends with a fixed report.
- It changes no paper text.

## paper-critic

A helper with its own conversation, on Opus, that can read and search and cannot edit or run commands (`disallowedTools: Edit, Write, NotebookEdit, Bash, WebSearch, WebFetch`). Scholark-1 stays available to it for novelty checks.

The task it receives names the scope, the paper's main file, the brief, the profile, the results file when one exists, and the absolute paths of `skills/paper-review/SKILL.md`, `references/statistics/reporting-rules.md`, `references/visualization/figure-rules.md`, `references/writing/ai-patterns.md` and `CITATION-ACCURACY.md`.

It reviews like a tough and useful reviewer at the venue. It follows the checks of `paper-review` for a full draft, checks the draft against the brief, holds every result number against the results file, reads the notebook against the strict standard, opens every plot, names machine-sounding patterns, and reviews a study design before the study runs. Every criticism quotes its passage, carries a severity and a concrete fix, and says who should apply it. It changes nothing.

## Calls made by Claude, for Simo to check

- The names `conductor`, `data-analysis` and `paper-critic`.
- The profile lives once in the home folder, with per-paper exceptions in the brief.
- `.scholark/notes.md` as the conductor's working notes.
- The import lines in the paper's `CLAUDE.md`.
- A plan has one size and ends with review and fixes. Two rounds at most without the author.
- Power analysis stays with `analysis-plan`. The prototype's `power.qmd` is dropped.
- The nine existing skills still add `.scholark/` to `.gitignore` on their first write. Moving them to `.git/info/exclude` is a follow-up.

## Left to the builder

Wording, the split of text between `SKILL.md` and its interview files, and the test for the render script. Every file follows the plugin's own writing rules (no em-dashes, no antithesis, no explanatory colons).

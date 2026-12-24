# Scholark

A Claude Code plugin for HCI researchers. Skills and agents that support the research workflow from ideation through manuscript finalization.

For full-powered academic literature search, pair with [Scholark-1](https://github.com/SHosio/scholark-1), the MCP server that searches Semantic Scholar, OpenAlex, Crossref, and Europe PMC in parallel.

## What's Included

### Agents
- **research-ideator**: Creative, web-augmented agent that generates divergent research ideas from current trends, adjacent fields, and unconventional angles
- **research-critic**: Rigorous adversarial reviewer grounded in published literature and HCI methodology conventions. Has no web tools
- **paper-critic**: Read-only reviewer that the conductor starts for every review. It has not seen the writing conversation, so it reads the draft, the numbers, the notebook, the plots or a study design the way a reviewer at the venue would. Runs on Opus
- **citation-verifier**: Read-only agent dispatched by `citation-integrity`. One per cited paper. Judges whether the manuscript's wording matches what the source actually says. No web, no MCP, only the local source file (PDF or markdown)

### Skills
- `/scholark:conductor`: Leads the work on one paper. Scans the folder, interviews you until the paper is pinned down, writes the brief, proposes a plan, and works through it with the other skills once you say go. Works on an idea, a study design, fresh data, a half-finished draft or a full one. See "The conductor" below
- `/scholark:data-analysis`: Analyses your data in one Quarto notebook written in Python, following the planned analysis. The notebook writes a results file, and every number, figure and table in the paper comes from it. Raw data is never changed
- `/scholark:research-brainstorm`: Explore a research question from multiple angles using both agents, then converge on the 2-3 strongest options
- `/scholark:study-design`: Formalize a study design. Variables, conditions, counterbalancing, participants, procedure. Covers six study kinds (controlled experiment, survey study, qualitative study, artifact or system with an evaluation, mixed methods, literature review)
- `/scholark:analysis-plan`: Pre-specify statistical and qualitative analysis with assumption checks and violation handling. Computes a priori power and sample size with a bundled calculator (G*Power-compatible, never estimated in-head), covers exclusion rules, missing data, and stopping rules, and can emit an OSF-style pre-registration draft. For one-way ANOVA, power and sensitivity read `--n` per group
- `/scholark:study-validator`: Completeness checklist that flags missing elements reviewers would catch, adapted to each of the six study kinds
- `/scholark:paper-review`: Pre-submission review against common rejection patterns at top HCI venues. Adapts its methods checks to the study kind, checks results reporting, and flags machine-sounding prose
- `/scholark:literature-blind-spots`: Analyze a draft paper for citation gaps and find real papers to fill them. Confirms every paper through Scholark-1, skips papers the draft already cites, and writes an HTML report to `.scholark/reports/literature-blind-spots/`, with unconfirmed web finds under "Unconfirmed leads"
- `/scholark:prose-tighten`: Tighten prose and remove AI writing tells in a `.tex` or `.md` paper without losing field-specific terminology. Runs a tightening pass (splits long sentences, cuts fluff, fixes nominalizations), an AI-pattern pass, or both. Asks before touching technical terms
- `/scholark:figure-design`: Make and check plots in the style HCI venues print, from a Quarto or Jupyter notebook, with an editable style kit. Picks the plot for the data, writes the caption note and the `\Description` text, and in Review mode lists every breach of the figure rules by figure number. Covers plots made from data only
- `/scholark:citation-integrity`: Audit every inline citation in a `.tex` or `.md` manuscript. Expects one `<citekey>.pdf` or `<citekey>.md` per cited paper in a context folder. Follows `\input`, `\include` and `\subfile`. Spawns one verifier per cited paper, reads each source in full, and flags Wrong, Misleading, Partial, Unverifiable, or Not audited citations with suggested fixes. Offline by design
- `/scholark:paper-tutor`: Drills you on your own manuscript until you can discuss and defend it. For the author who wrote much of the paper with agents and wants to be sure they understand it. Asks Socratic questions one at a time, holds each answer against what the paper says, keeps a map of what you can explain and what you can defend, and ends with a mock defence. Numbers are open-book. It changes nothing in the paper and runs only when you ask. Adapted from Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills) (MIT)
- `/scholark:paper-explainer`: Builds one HTML page that explains your own manuscript in depth, for the author who wants to study what an agent helped write. Draws the argument and the study as diagrams, shows the paper's own figures with a guide to reading each, explains every analysis step and result in plain words, and points from every block to the section it came from. Every number is copied from the manuscript and checked against it, and the page's own prose is held to the plugin's AI-pattern rules. Builds the whole paper, or only the areas `paper-tutor` recorded as weak. It changes nothing in the paper

### What works without Scholark-1

The **study-design**, **analysis-plan**, **study-validator**, **prose-tighten**, **citation-integrity**, **figure-design**, **data-analysis**, **paper-tutor**, and **paper-explainer** skills work fully on their own. No MCP needed.

The **conductor** interviews, plans, runs the analysis and has the draft reviewed without Scholark-1. It needs Scholark-1 for novelty checks and for every step that finds or cites papers.

The **research-brainstorm** and **paper-review** skills work partially without Scholark-1. Brainstorm's critic agent loses its ability to ground critiques in published work, and paper-review can't verify claims against literature.

The **literature-blind-spots** skill requires Scholark-1, since it confirms every paper with a details fetch. Without it the skill stops. If you ask it to go on with web search alone, every paper it finds goes under "Unconfirmed leads" for you to check by hand.

The **prose-tighten** skill needs no literature search. It works on `.tex` and `.md` files and reads the plugin's writing rules in `references/writing/`.

The **figure-design** skill needs Python with matplotlib, pandas, numpy and scipy, and Quarto or Jupyter to run the notebook. It asks before installing anything. The defaults follow the plots in 510 award-winning CHI and CSCW papers from 2024 and 2025, plus ACM's template and accessibility rules. Every default can be changed in `references/visualization/figure-rules.md` and in the kit.

The statistics follow one rule. The analysis is strict and the paper is brief. `analysis-plan` plans every check, and `references/statistics/reporting-rules.md` says how much of the analysis a paper reports, set to the level of the same 510 award-winning papers. Ask for more whenever a venue or a reviewer wants it.

## The conductor

Open Claude Code in your paper folder and run `/scholark:conductor`. It works in five steps.

1. **Scan.** It reads the draft, the notes, the bibliography and the head of each data file, and says where the paper stands (Idea, Design, Data, Results or Draft).
2. **Interview.** It asks numbered questions in rounds, each with a recommended answer, so you can reply "1 yes, 2 no, it is a field study". The first time, it also offers an interview about how you work and reads a few of your own papers.
3. **Brief.** It writes what the interview settled to `.scholark/brief.md` (pitch, status, research questions, claims and evidence, terminology, method, analysis, outline, venue, decisions, open questions). Your author profile goes to `~/.scholark/author.md` and serves every paper.
4. **Plan and work.** Give it a direction, such as "get this ready for submission". It proposes numbered steps, you say go, and it works through them with the other skills. A review by the `paper-critic` agent and one round of fixes close the plan.
5. **Report.** What changed file by file, what is still weak, every gap it marked, and the questions only you can answer.

Nothing is invented. A missing fact becomes a visible `[[GAP: what is missing]]` marker in the text, and a number that reports your data comes only from the results file the analysis notebook wrote.

**Your co-authors see none of it.** The conductor lists `.scholark/` in `.git/info/exclude`, a file that never leaves your clone. In a clone of an Overleaf project it does the same for `analysis/`, `data/` and `context/`, so no participant data reaches Overleaf. It never commits, pulls or pushes.

**Every session knows the paper.** The conductor adds two import lines to the paper folder's `CLAUDE.md`, so the brief and your profile load in every Claude Code session there, also when you run a single skill.

**Undo is your own git.** Commit before you say go. `git diff` then shows exactly what the conductor did, and `git restore .` takes it back.

**Fewer questions from Claude Code.** A plan edits files and runs `uv`, `quarto` and read-only `git` commands. Switch the session to accept edits before you say go, or allow those commands once, and it runs without stopping at each step. The conductor also reads its own rule files in the plugin folder and your profile in `~/.scholark/`, and Claude Code asks before reading outside the paper folder. To stop those questions for good, list both folders under `permissions.additionalDirectories` in `~/.claude/settings.json`.

## Install

### 1. Install the plugin

The easiest way is through the plugin marketplace, inside any Claude Code session:

```
/plugin marketplace add SHosio/scholark
/plugin install scholark@scholark
```

This installs the plugin persistently. It is available in every session and updates when you run `/plugin marketplace update scholark`.

Alternatively, clone the repo and load it for a single session with the `--plugin-dir` flag:

```bash
git clone https://github.com/SHosio/scholark.git
claude --plugin-dir ./scholark
```

Use an absolute path to load it from any directory:

```bash
claude --plugin-dir /path/to/scholark
```

Either way, skills are namespaced under `scholark:` (e.g., `/scholark:research-brainstorm`).

### 2. Install Scholark-1 (recommended)

For brainstorming, critique, and literature blind spot analysis to use real published papers, install the [Scholark-1](https://github.com/SHosio/scholark-1) MCP server in your research project:

```bash
git clone https://github.com/SHosio/scholark-1.git
cd scholark-1
cp .env.example .env
# Edit .env with your API keys (optional, most tools work without them)
```

Then add it to your research project's `.mcp.json`:

```json
{
  "mcpServers": {
    "scholark-1": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/scholark-1", "scholark-1"]
    }
  }
}
```

### 3. Configure API keys (optional)

In your Scholark-1 `.env` file:

- `SEMANTIC_SCHOLAR_API_KEY`: Higher rate limits (free key from [semanticscholar.org](https://www.semanticscholar.org/product/api))
- `OPENALEX_EMAIL`: Polite pool priority (just your email, no signup)
- `UNPAYWALL_EMAIL`: Required only for open access PDF lookup (just your email)

## Writing Style

To set the register (formal vs. conversational, hedge level, audience), add a line to your project's `CLAUDE.md`:

```
Academic paper targeting CHI 2026. Formal but not stiff. Hedge claims appropriately.
```

If you ask Claude to read your draft, it will naturally calibrate to your voice. The `CLAUDE.md` line ensures the right register even in sessions where your paper isn't loaded.

For mechanical prose tightening (splitting long sentences, cutting fluff, fixing nominalizations) or removing AI writing tells, use the `prose-tighten` skill. It works on `.tex` and `.md` and leaves field-specific terminology alone, asking you when uncertain.

The plugin's writing rules live in `references/writing/`. `tightening.md` holds the tightening catalogue, and `ai-patterns.md` holds the AI-pattern pass and its 30 patterns. They set three default hard rules (no em-dashes, no antithesis, no explanatory colons). Your own instructions, for example a line in your project's `CLAUDE.md`, can relax them. The pattern list is the author's own taste, shipped whole. If a pattern does not suit you (pattern 29 removes bold labels at the start of paragraphs, for one), say so in your instructions or edit the file.

Want more control? Edit `CLAUDE.md` with as much or as little style guidance as you like, or add another writing skill to the plugin yourself. In Claude Code, everything is a markdown file you own.

## Workflow

The conductor leads this for you. Each skill also works alone, and a typical session flows through them in order:

1. **Brainstorm**: Start with an idea, get divergent perspectives, narrow to 2-3 options
2. **Design**: Formalize the chosen option into a complete study design
3. **Analysis**: Pre-specify the analysis plan for each dependent variable. Once the data is in, `data-analysis` runs that plan in a notebook
4. **Validate**: Run a completeness check before piloting
5. **Tighten**: When you have a draft, run `prose-tighten` on the `.tex` or `.md` to clean up sentence-level prose without touching your terminology
6. **Review**: Run `paper-review` on the tightened draft to catch structural issues reviewers will flag
7. **Audit**: Run `citation-integrity` once the citation set is stable. Each cited paper is read in full and the manuscript's wording is checked against it
8. **You**: Read the output. Apply judgment. Decide what stays, what goes, and what needs rethinking. AI can generate options at scale, but taste, conviction, and knowing when something *feels wrong* are yours alone. The tool is built that way on purpose.

The literature blind spots and citation integrity skills both work independently. Point them at a draft anytime. `figure-design` works at any point once there is data.

`paper-tutor` stands outside this flow. Run it whenever you doubt that you could explain your own paper to a reviewer, with "quiz me on my paper". No other skill will suggest it.

`paper-explainer` stands outside it too. Say "explain my paper to me" for a page to study from, with no questions asked of you. Inside a drill, the tutor offers the same page for the areas you could not explain.

## Citation Accuracy Warning

The citation and literature tools are designed to remove the grunt work, such as cleaning up BibTeX files, finding DOIs and tracking down missing references. You still have to read the papers you cite. If you are doing your job as a researcher and actually engaging with the work you reference, you will catch most errors naturally.

That said, LLMs hallucinate references. A particularly insidious failure mode is Claude "recognizing" a famous researcher's name and substituting it for the actual author, then dismissing correct metadata as a database error. The skills now explicitly instruct Claude to verify online and flag discrepancies to you rather than silently guessing, but no safeguard is foolproof. Verify what you cite.

## Requirements

- [Claude Code](https://claude.ai/code) with plugin support
- [Scholark-1](https://github.com/SHosio/scholark-1) for literature search features (recommended and optional)
- [uv](https://docs.astral.sh/uv/) and [Quarto](https://quarto.org) for `data-analysis`, which builds its Python environment from a requirements file and renders the notebook

## Philosophy

The skills in this plugin are grounded in established HCI methodology, including contribution type frameworks (Wobbrock & Kientz, 2016), current CHI reviewing standards, reflexive thematic analysis (Braun & Clarke), estimation-based statistical reporting, and open science practices. On top of that foundation, the current version reflects the personal opinions and reviewing experience of [Dr. Simo Hosio](https://github.com/SHosio). It is opinionated by design.

**You should adapt it.** Fork the repo, use the skills on your own work, and when something doesn't fit your field or your perspective, tell Claude to change it. The skills are markdown files. Every disagreement is a chance to encode your own expertise. Over time, the plugin becomes a living reflection of your methodology standards.

## A Note on Ethics and Integrity

This tool can write. It can draft paragraphs, formulate arguments, and produce text that reads like a competent academic paper. That is precisely what makes it dangerous if used thoughtlessly.

**The purpose of academic work is to develop thinking.** The reasoning, the struggle with a messy literature and the slow refinement of an argument make up the work. A paper is just the artifact that comes out the other end. If you outsource the thinking to an AI and rubber-stamp the output, you are only generating documents. The work will be hollow, and so will your development as a scholar.

AI-assisted science is genuinely exciting. Using these tools to pressure-test your ideas, explore methodological alternatives, catch blind spots, or accelerate tedious structural work is legitimate and powerful. But there is a bright line between *augmenting your thinking* and *replacing it*. You must stay on the right side of that line, and you must be honest with yourself about which side you are on.

**Before using Scholark's writing capabilities, know the rules:**

- **Your venue's policy.** ACM, IEEE, and other publishers have explicit and evolving policies on AI-generated content in submissions. Read them. They differ, and they change.
- **Your institution's policy.** Universities and research groups increasingly have their own guidelines on AI use in academic work. Follow them.
- **Your own ethical standards.** No policy can substitute for your own judgment. If you cannot defend how you used the tool to a colleague, to a reviewer, or to yourself, you should not have used it that way.

The future of AI in research is still being written. Help shape it responsibly, and stay out of the cautionary tales.

The author assumes no responsibility for how these tools are used. You are solely accountable for the integrity and ethics of your own research.

## Workshops

Dr. Simo Hosio is available for hire to give workshops on Claude Code for academic work, from installing and using these tools to forking and customizing them for your own field. [Get in touch.](https://simohosio.com)

## License

MIT

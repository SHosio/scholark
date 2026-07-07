# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Scholark is a Claude Code plugin for HCI researchers. It provides research design skills and specialized agents. The plugin is independent of but designed to pair with [Scholark-1](https://github.com/SHosio/scholark-1), a separate MCP server for academic literature search.

**Platform**: Claude Code plugin. Mostly declarative — markdown skill definitions and JSON config. Three skills ship small Python helpers: `prose-tighten` (Flesch diagnostic via `textstat`), `analysis-plan` (power/sample-size calculator via `statsmodels`), and `citation-integrity` (citation extraction, coverage check, PDF conversion wrapper). The prose-tighten and analysis-plan helpers have pytest suites in their respective `scripts/` folders; run them with `python3 -m pytest` from those directories.

## Architecture

### Three-Agent System
- **research-ideator** (`agents/research-ideator.md`): Creative idea generation using web search + academic search. Runs on Sonnet.
- **research-critic** (`agents/research-critic.md`): Adversarial reviewer using academic search only (web search deliberately disabled). Runs on Sonnet.
- **citation-verifier** (`agents/citation-verifier.md`): Read-only verifier dispatched by `citation-integrity`. One agent per cited paper, parallel. `tools: Read` restricts it to local source markdown so the no-independent-fetching rule is structural, not just prose. Runs on Sonnet.

The `research-brainstorm` skill dispatches the two research agents in parallel and synthesizes their outputs. The `citation-integrity` skill fan-outs one `citation-verifier` per citekey and consolidates verdicts into a single audit report.

### Eight Skills
1. **research-brainstorm**: Coordinates the two research agents, produces ranked ideas with risk assessment
2. **study-design**: Conversational study design formalization (IVs, DVs, design type, sampling, procedure)
3. **analysis-plan**: Pre-registration-ready statistical analysis specification. Includes a priori power/sample-size computation via `scripts/power.py` (statsmodels, G*Power-compatible output; never computed in-head), data handling rules (exclusions, missing data, stopping rule), and an optional OSF-style pre-registration draft written to `.scholark/reports/analysis-plan/`
4. **study-validator**: Completeness checklist with severity-rated gaps
5. **literature-blind-spots**: Accepts .tex drafts (.md as fallback), searches for citation gaps, outputs HTML report
6. **paper-review**: Pre-submission review against common rejection patterns at top HCI venues (CHI, CSCW, UIST, DIS, TOCHI, IJHCS)
7. **prose-tighten**: Tightens academic prose in `.tex` (split long sentences, cut fluff, fix nominalizations) without losing field-specific terminology. Reports a real Flesch diagnostic via `textstat`; never hallucinates scores.
8. **citation-integrity**: Audits every inline citation in a `.tex` or `.md` manuscript. Dispatches one `citation-verifier` per cited paper to read the source in full and judge whether the manuscript's wording matches. Six verdicts (Verified / Partial / Misleading / Wrong / Unverifiable / Not audited) with suggested fixes. Offline by design; never fetches from the web or any database. Active enforcer of the policy in `CITATION-ACCURACY.md`. Reference docs live at repo root under `references/citation-integrity/` (verdict rubric, report and context-map templates).

### Scholark-1 Dependency
Scholark-1 MCP is a separate install configured per-project. Skills that need it (literature-blind-spots, research-brainstorm) check for its availability and guide the user to install it if missing. Skills that don't need it (study-design, analysis-plan, study-validator) work fully standalone.

### Sister project: Scholark-1

[Scholark-1](https://github.com/SHosio/scholark-1) lives at `/Users/simohosio/Code/personal/scholark-1` on this machine. It is an MCP server (Python, FastMCP) that searches Semantic Scholar, OpenAlex, Crossref, and Europe PMC in parallel and returns deduplicated paper metadata (four databases; the Europe PMC integration lives in an internal module named `pubmed`, do not count it twice). Scholark (this plugin) and Scholark-1 are designed to work together but install separately. Important file to know: `scholark-1/server.py` defines the MCP tools and their `instructions` block — it is the canonical place where Scholark-1's behavioural rules live (citation integrity, session logging, etc.).

### Session log convention (reproducibility)

Both Scholark-1 and this plugin maintain a per-project session log. Scholark-1 writes to `.scholark-1/session-log.md`; this plugin writes to `.scholark/session-log.md`. The two folders are separate by design — each tool owns its own folder.

For this plugin, every skill appends one line per invocation to `.scholark/session-log.md` in the project root, format:
```
YYYY-MM-DD HH:MM:SS | <skill-name> | one-sentence summary
```
The convention is encoded in each `SKILL.md` so end-user installations of the plugin honour it without depending on a CLAUDE.md file in the user's project. On first write, the skill creates `.scholark/` and adds it to the project's `.gitignore` (if one exists). Skips logging if there is no clear project root or the user has opted out.

`.scholark/` also holds skill-specific reports (e.g., `prose-tighten` writes `.scholark/reports/prose-tighten/<paper-stem>-<timestamp>.md`). Reports are detailed; the session log is a one-line timeline across all skill calls.

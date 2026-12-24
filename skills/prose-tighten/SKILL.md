---
name: prose-tighten
description: Tighten academic prose and remove AI writing tells in a .tex or .md paper, without losing field-specific terminology. Splits long sentences, cuts fluff, fixes nominalizations, and fixes the 30 AI writing patterns, in headings and captions too. Asks before touching technical terms. Use when the user says "tighten this", "tighten the intro", "shorten this section", "make this clearer", "check writing complexity in X", "prose pass on the methods", "this paragraph is too dense", "fix the prose in section 3", "remove AI tells", "anti-AI pass", "this sounds like AI", "de-AI this", or "clean up the writing".
---

# prose-tighten

Edit the prose of a paper in a `.tex` or `.md` file, in place, and keep every field-specific term. The skill runs two kinds of work. Tightening splits long sentences, removes fluff phrases, fixes nominalizations and shortens wordy connectives. The AI-pattern pass removes the tics that make text read as machine-written. The skill asks before touching any technical term it cannot place.

> **Pairs naturally with `paper-review`.** Run `prose-tighten` first to clean up sentence-level prose, then `paper-review` for structural and argumentative review on the cleaner text.

## Read the writing references first

The rules live in two shared files at the root of this plugin. Claude Code gives this skill's base directory when the skill loads, and the files sit two levels above it.

- `<SKILL_BASE_DIR>/../../references/writing/tightening.md` holds the tightening catalogue, the protected terms and the never-touch zones.
- `<SKILL_BASE_DIR>/../../references/writing/ai-patterns.md` holds the six steps of a pattern pass, the hard rules and the 30 numbered patterns.

Read both in full before every pass, including a pass that runs only one kind of work. This skill describes the flow. The two files hold the rules, and this skill never repeats or overrides them.

## Which pass to run

- A request to tighten, shorten or clarify ("tighten the intro", "this paragraph is too dense") runs the **tightening pass** with the catalogue in `tightening.md`.
- A request to remove AI tells ("anti-AI pass", "this sounds like AI") runs the **pattern pass** with the steps and patterns in `ai-patterns.md`.
- A request to clean up the writing runs **both**, the tightening pass first and then the pattern pass on the tightened text.
- When the request fits none of these, ask which one the user wants.

Whatever the pass, hold every sentence you rewrite against the hard rules in `ai-patterns.md` before you write it to the file. A tightening edit whose new sentence holds an em-dash, an antithesis or an explanatory colon is wrong.

When the user wrote the text themselves and asks only for a check ("check my intro for AI tells"), follow step 5 of `ai-patterns.md`. Fix the hard rules in place and list everything else as suggestions in the report.

## Hard rules

These hold on every run.

1. **Never invent Flesch numbers.** Flesch numbers come from `scripts/flesch.py`, which calls `textstat`, or they are left out with a note. Never approximate them, estimate them or count syllables in your head. If the tool is missing, the diagnostic is skipped, and that is fine.
2. **Never optimize for Flesch.** Report the score before and after as a diagnostic, and say it is never a target. Never chase a higher score, and never replace a precise term with a vaguer one to move it.
3. **Never replace technical vocabulary without the user's confirmation.** Protected terms, as `tightening.md` defines them, are never replaced and never asked about. For any other technical term, follow Step 7.
4. **Never touch the never-touch zones** that `tightening.md` lists for LaTeX and for markdown. The one opening is the one that file gives a pattern pass for captions.
5. **Every rewritten sentence meets the hard rules in `ai-patterns.md`**, together with any further hard rule the author's own instructions add.

## Step 1. Find the working paper

If the user names a file, use it.

Otherwise look in the project root and its immediate subfolders.

- **LaTeX.** A `.tex` file that contains both `\documentclass{}` and `\begin{document}` is the entry point. In a single-paper project this is unambiguous.
- **Markdown.** A `.md` or `.markdown` file that reads like a paper, with a title, an abstract or introduction and several section headings. Skip `README`, `CHANGELOG`, `LICENSE`, notes files and anything under `.scholark/`.

If there are several candidates, or both a LaTeX and a markdown paper, list them and ask which one to work on. If there is none, ask "I can't find a paper in this project. Which `.tex` or `.md` file should I work on?"

The user's request says *what* to work on ("the intro", "the methods", "the whole paper"). Finding the file is your job.

## Step 2. Identify the sections to process

Map the user's words to the paper's structure.

**LaTeX**
- "the intro" or "introduction" → `\section{Introduction}`, or the closest match
- "section 3" → the third `\section{}` in document order
- "methods and results" → several sections, processed in order
- "the abstract" → `\begin{abstract}...\end{abstract}`

**Markdown**
- "the intro" or "introduction" → the matching heading, at whatever level the paper uses for sections (`#` or `##`)
- "section 3" → the third heading at the section level, in document order. When a single `#` heading holds the paper's title, the `##` headings below it are the sections.
- "methods and results" → several sections, processed in order
- "the abstract" → a heading named Abstract. An abstract inside the YAML front matter sits in a never-touch zone, so say so and ask before editing it.

In both formats, "the whole paper", or no reference at all, means whole-paper mode. A markdown section runs from its heading to the next heading of the same or a higher level.

If the reference is ambiguous ("the part about RCA"), list the paper's sections and ask the user to pick.

## Step 3. Resolve papers split across files

**LaTeX.** If the entry point contains `\input{}`, `\include{}` or `\subfile{}`, follow them recursively to build one flat view of the document. Track where each line came from, so every piece of prose maps back to its file. The prose of a section may live in another file. For example, `\section{Related Work}` sits in `main.tex` and its body is `\input{rw}`, so the prose is in `rw.tex`.

- `\input{rw}` resolves to `rw.tex`, since `.tex` is the default extension.
- Relative paths resolve from the file that does the including.
- `\subfile{}` (the subfiles package) is followed the same way.
- Skip includes inside `\iffalse...\fi` and on commented-out lines.
- A missing include gets a warning ("rw.tex is referenced and was not found"), and the rest continues.
- A circular include stops the run with a clear error before any edit.
- A path outside the project root is never edited. Ask the user to invoke the skill on that file directly.

**Markdown.** Markdown has no standard include. A paper may be split across files that the user names, and the skill treats them as one document in the order the user gives, with each file's headings in sequence. If the user names no files and the project lists its chapter files in order (a Quarto `_quarto.yml`, for example), offer that list and ask whether it is the paper.

## Step 4. Volume check (whole-paper mode only)

In whole-paper mode, scan every section first and count the candidates. If the total is over 150, ask before editing.

> "I found N candidates across M sections. A pass that big is hard to review in one diff, so I suggest going section by section. Shall I run the whole paper anyway?"

Below 150, run without asking. The number is a starting point to tune in practice.

## Step 5. Multi-file safety check

If the pass will edit any file other than the paper's entry point, ask once before any edit.

> "This pass will edit rw.tex, which main.tex includes. Shall I go ahead?"

This holds in every mode. A pass on a single file skips the question, and so does a markdown paper split across files the user named, since the user has already chosen them.

## Step 6. Scan for candidates

Read the prose in scope with the never-touch zones of `tightening.md` masked.

- In a tightening pass, collect candidates from each category of the catalogue in `tightening.md`.
- In a pattern pass, follow steps 1 to 3 of `ai-patterns.md` and collect the places where a pattern does no real work. Note each by pattern number and name.

Some patterns sit outside ordinary sentences, so a pattern pass also reads three places that a tightening pass leaves alone.

- **Headings.** `\section{}` down to `\subsubsection{}`, and markdown headings. Patterns 1, 13 and 30 apply. Rewrite the words of the heading as a plain noun phrase and leave its `\label{}` as it is. The paper's title stays as it is. In markdown, search the paper for links to the old heading and point them at the new one.
- **Bold paragraph labels.** `\paragraph{Measurement.}`, `\textbf{Measurement.}` or `**Measurement.**` at the start of a paragraph. Pattern 13 applies to each label, and pattern 29 applies when a run of paragraphs each carries one. For pattern 29, remove the labels and, where a paragraph then no longer says what it is about, name the topic in its first sentence. Leave the paragraphs where they are, without merging or reordering them. Keep the labels when the author's instructions or the venue's template ask for them, and keep a `\label{}` that sat on a `\paragraph{}`.
- **Captions.** `tightening.md` opens them to a pattern pass for the hard rules and for patterns 28 and 30 only. Change only the sentences that have a tic.

A fix never adds a fact and never drops a claim. When the two halves of a verbless pair have no relation stated in the text around them ("Three reviews, four weeks."), cut the fragment if the text around it already says the same, and otherwise write the plainest sentence that joins them and list it under uncertain calls in the report. When the denied half of an antithesis is a real claim of the paper ("the gain is not about the interface"), the claim stays. State it as a finding of its own, away from the sentence it was set against, so the pair does not return as two sentences, and list the rewrite under uncertain calls.

## Step 7. Triage terminology

Sort every technical term you consider replacing.

- **Protected**, as `tightening.md` defines it. Leave it as it is and never ask about it.
- **Uncertain**, meaning no definition exists and no plain synonym clearly means the same. Collect these and ask about all of them in one plain question before any edit. For example, "These terms look technical and I found no definition for them. Should I keep microservices, anomalies and reflexive thematic analysis as they are, or may I simplify some of them?"
- **Clearly tightenable**, meaning a plain synonym exists and the term reads as padding. Make the best guess, edit, and flag it in the report.

If the user wants every term kept, make only the other edits and say in the summary that all terminology was kept as the user asked.

In whole-paper mode, collect uncertain terms across all sections, list each term once, and ask the one question before any section is edited. One answer covers every occurrence of a term.

## Inside a conductor pass

When the `conductor` skill runs this skill inside a pass, the author is away, so ask nothing. Keep every uncertain term as it is and list it in the report. Work section by section when Step 4 counts more than 150 candidates. Edit the included files the plan names without the question of Step 5.

## Step 8. Apply the edits in place

Edit the file or files directly. A sentence that contains a citation, math or another protected zone is tightened around it, and the protected text passes through unchanged. Before writing each rewritten sentence, check it against the hard rules in `ai-patterns.md`.

In whole-paper mode, edit section 1, then section 2, and so on, with no chat updates in between. In a clean-up run, finish the tightening pass on a section before its pattern pass.

If a section cannot be parsed cleanly partway through the paper, stop at that section. Report what was finished and where the run stopped. Never finish silently with a partial mess.

## Step 9. Compute Flesch (diagnostic only)

Compute Flesch Reading Ease and Flesch-Kincaid Grade Level before and after the edits, with the helper at `<SKILL_BASE_DIR>/scripts/flesch.py`. It strips LaTeX from a `.tex` file and markdown from a `.md` or `.markdown` file, then prints JSON in the form `{"fre": <float>, "fkgl": <float>, "words": <int>, "sentences": <int>}`.

Use the first of these that works.

1. If `uv` is on the path, run `uv run --with textstat python <SKILL_BASE_DIR>/scripts/flesch.py <file>`.
2. Otherwise, if `python3 -c "import textstat"` succeeds, run `python3 <SKILL_BASE_DIR>/scripts/flesch.py <file>`.
3. Otherwise skip the score and say so in one line of the summary ("Flesch diagnostic skipped, since neither uv nor textstat is available").

If the first command fails when it runs (with no network to fetch `textstat`, for example), try the next. Never offer to install a package. Run the script on each file the pass edits. The score covers the whole file, and the summary says so when the pass covered only part of it.

Per hard rule 1, a score never comes from your own reasoning. If the tool fails, the diagnostic is left out.

## Step 10. Deliver the results

Five things, on every run.

### A. Edits in place

The diff is the main surface for review, in the user's editor, in Overleaf or in their version control.

### B. A short summary in the chat

```
prose-tighten complete

Pass: clean-up (tightening, then AI patterns)
Sections: Introduction (lines 12-87), Related Work (lines 89-203)
Edits: 5 sentences split, 8 fluff phrases removed, 3 nominalizations fixed,
       2 wordy connectives, 1 passive to active, 4 terminology terms touched
AI patterns fixed: 6 (3 Corrective antithesis x2, 14 Announcing importance x3,
       26 Decorative "-ing" tails x1)

Flesch (diagnostic only, never a target)
  Reading Ease    32.1 → 38.4
  Grade Level     14.9 → 13.7

Full report in .scholark/reports/prose-tighten/<paper-stem>-<timestamp>.md

Please review the diff and confirm no critical terminology or meaning was lost.
If anything is wrong, revert in your editor or your version control.
```

Leave out the lines for a pass that did not run. If the diagnostic was skipped, give the one-line reason in place of the numbers.

### C. A report file

Write it to `.scholark/reports/prose-tighten/<paper-stem>-<YYYY-MM-DD-HHMM>.md` in the project root. The timestamp keeps every pass as its own file, so the reports build up an audit trail. The report has five sections.

- **A. Change log.** Every tightening edit, grouped by catalogue category, with file, line numbers and the text before and after.
- **B. Terminology touched.** Every term changed, whether the user confirmed it or the skill decided, with the original, the replacement, the reason and how confident the call was. This is the record for checking that nothing load-bearing was lost.
- **C. Uncertain calls.** Edits outside terminology that the skill was unsure of (an ambiguous antecedent, a split that may shift emphasis), each with a line on what to verify.
- **D. Skipped candidates.** What the skill noticed and left alone, such as terms the user kept and long sentences whose structure was essential.
- **E. AI patterns fixed.** Every fix from a pattern pass, with the pattern number and name, the file and line, and the text before and after. When the run gave suggestions only (step 5 of `ai-patterns.md`), list them here and mark them as suggestions.

### D. The closing check

The last two lines of the summary in B, asking the user to review the diff and saying how to revert, appear on every run without exception.

### E. A reminder about unsaved history

If the project uses version control and the file had uncommitted changes before the run, say so and suggest saving that earlier state first, so there is a clean point to return to. If the file was clean, say nothing.

## Edge cases

- **Another file type** (`.txt`, `.docx`, `.pdf`). Say "prose-tighten works on `.tex` and `.md` files. Point me at the source file." Do no partial work.
- **Pasted text.** If the user pastes text into the chat, run the requested pass on it and return the cleaned text with the list of changes. Write no report file.
- **No paper found.** Ask the question in Step 1.
- **Several candidate papers.** List them and ask the user to pick.
- **Parse failures.** In LaTeX, unbalanced braces, unclosed environments or broken includes. In markdown, an unclosed code fence or math block. Report the file and line, make no edits, and suggest the user fixes the syntax and tries again.
- **Nothing to change.** Report that the prose is already tight and give the Flesch numbers as confirmation. This is a good result.
- **The user cancels.** Before the edits start, no file has changed, so stop cleanly. During the edits, the last finished edit stays on disk, and the user reverts in their editor or their version control. The skill never tries to roll back its own edits.
- **No version control.** The skill still works. Tell the user the file has no version history, so their editor's undo or a copy of the file is the only way back, and skip the reminder in E.
- **The same file twice.** Each run writes a new report. Terminology answers are never carried between runs, so every run asks afresh.
- **An empty section.** When a heading's body is only an include (`\input{...}`), follow the include and work on the prose there.

## Workflow

1. Run `prose-tighten` for tighter prose with the terminology kept.
2. Review the diff, and keep or revert each change.
3. Run `paper-review` on the tightened draft for a structural review.

## Session log

After a run, append one line to `.scholark/session-log.md` in the project root.

```
YYYY-MM-DD HH:MM:SS | prose-tighten | one-sentence summary of what ran and what came out
```

Use the local date and time with seconds (for example `2026-05-02 14:31:07`). Always include the date, so lines from earlier sessions stay readable.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the user. Leave `.gitignore` alone, since it is a tracked file that reaches co-authors. When that write is refused, give the user the line to add by hand and go on.

**Skip the log** when there is no clear project root (the user is in their home folder, for example), when the folder holds no obvious work (a paper, study materials, a draft), or when the user has said they want no session tracking.

The log is for the user's own reproducibility and reflection. It records what ran, on what, and what came out.

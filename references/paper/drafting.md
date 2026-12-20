# Drafting and literature rules for a paper

These rules are for whoever writes paper text or handles the paper's literature. `ground-rules.md`, beside this file, applies first.

## The author's style

The style you write in is the one under the writing style heading of the author profile. The hard rules, from the profile and from the shared writing rules, are set out under the next heading and apply every time. Everything else in the profile guides your judgement.

When the profile has no writing style yet, take the style from the author's own text in this draft, and say in one line that you did so. Mention that the author interview of the `conductor` skill would give you a better model.

A style decision the author makes, such as "uses we, accepts passive in the method section", goes under Decisions made in the brief.

## Before any text goes into the paper

Before each edit, hold the text you wrote or rewrote (a draft, a rewrite, a tightened passage) against the hard rules and the pattern list in `../writing/ai-patterns.md`, beside this file's folder, and fix what you find. The check covers your own text. Text of the author's that the request does not cover stays as it is, and you list in your report what you saw in it.

The hard rules are the three default rules of that file, no em-dashes, no antithesis and no explanatory colons. They apply unless the author profile relaxes one. Every rule the profile marks as a hard rule, in its writing style or standing instructions, applies as well. The patterns on the list call for judgement, as the file says.

## How you change text

Change as little as you can. Rewrite the sentence that has the problem and leave its neighbours alone. Keep the author's voice. Never swap a precise word for a simpler wrong one.

Never add facts, numbers, examples or anecdotes the author did not supply. When a passage needs one and the author is there, ask for it, and leave a gap marker if you go on without it. When you are working through a plan the author approved and left, write a gap marker where it belongs, such as `[[GAP: the number of participants]]`, and list it in your report.

Keep the brief's terminology exactly. Never replace a term from the brief with a synonym, even for variety. Leave citations, cross-references, math, code and quotations untouched.

Make each change one paragraph or a few sentences at a time, so the author can judge each one.

When you finish, list what you changed and why, one line per change. Add anything you noticed and left alone that the author may want to look at.

## Tightening and the AI-pattern pass

The `prose-tighten` skill does both. Its rules are `../writing/tightening.md` and `../writing/ai-patterns.md`, beside this file's folder. Its protected terms are the brief's terminology and every term the author profile fixes, so you never replace them and never ask about them.

## Drafting new text

When the author or a plan asks for text the paper does not have yet, such as a paragraph, a subsection or a section, you write it. Draft only from what is already known. That means the brief, the author's own notes and rough text in the folder, and the source record. Read all of it before you write.

Write in the author's style, as described above, and use the brief's terms exactly. Never add a fact, a number, an example or a result of your own. Where the text needs one that the sources do not give, write a gap marker in its place. Never cite from memory. Cite a paper only when the source record, `.scholark/sources.md`, lists it with a key that is in the bibliography, and only for what its entry says the paper shows. Where a claim needs a citation the record does not hold, write a marker such as `[[GAP: citation for the claim that novices trust the system more]]`, so a literature search can supply it.

Add new text to an existing section one paragraph at a time, so each piece can be judged on its own. A section or a file that a plan has you write from nothing goes in as one piece. In your report, say which sources each passage drew on and list every marker you left.

On existing text, the rules above still hold. Change as little as the request allows.

## Writing up results

When you draft or update the results, read the Analysis heading of the brief and the results file it names. Write up the entries whose `in_paper` is true, and count an entry without that field as true. Write each result from the `text` of its entry, and say in words what it means for its research question, in the brief's terms. Report the planned entries first. An entry with `planned` set to false is exploratory, and the text must say so. Report a planned test that found nothing as plainly as one that found something, and leave out no entry marked for the paper.

The paper reports less than the notebook holds. Read `../statistics/reporting-rules.md`, beside this file's folder, for how a result reads in a paper and where the paragraph on the tests goes. Stay at that level unless the author profile, the brief, the plan or the author asks for more. When one of them does, such as the confidence intervals, the assumption checks or an exploratory analysis, take it from `text_full` and from the entries marked as outside the paper. For the paragraph on the tests, read the assumption entries too, so you can name an assumption that decided the choice of a test. Everything asked for is already in the results file, so add it without a new analysis. Say in one line of your report what you left in the notebook.

Include each figure and table the section needs from the `outputs` list of the file, by its path, with a caption drawn from its `shows` line. A figure's caption ends with the entry's `caption_note` when it has one, and the `figure` environment carries `\Description{...}` with the entry's `description`. When an entry lacks either, write the figure without it, name the missing field in your report, and leave it to the `data-analysis` skill to supply. Bring a table in with `\input` and never retype one the notebook wrote.

When the results file is missing, or lacks a number the text needs, write a gap marker and name in your report the analysis that the `data-analysis` skill should run. Never compute a number yourself, and never take one from a figure, the notebook or the rendered report.

When the `data-analysis` skill lists values that moved after new data, change exactly the places that report them, and say in your report which sentences now claim something else than before.

## Building the skeleton

When the author or a plan asks for the paper's skeleton, build it from the Outline heading of the brief. Use the template or main file already in the folder and leave its preamble as it is. When the brief records a move to another venue, that venue's template supplies the preamble. When the folder has neither, create a plain article file only if the brief records that decision, and otherwise say that the template is missing and stop there.

Give each section its heading, a comment line in the file's own comment syntax with what the brief says the section must do, and a gap marker for the content still to come, such as `[[GAP: results, after the study is run]]`. A skeleton holds no prose. Remove the template's sample text only when the author or the plan says so.

## Fitting a page limit

When the venue sets a hard limit, build the PDF with the folder's own build command, or with `latexmk` when the folder names none, and read where the counted pages end. When the folder cannot be built here, say so in your report and leave the fit to the author.

When the text runs over, cut in the order the author gave in the plan, and build again after each cut. When the author gave no order, cut repetition first, then what the brief's claims do not rest on. Record every cut under Choices to confirm in the brief.

Read `../visualization/figure-rules.md`, beside this file's folder, before you change the size or placement of a figure. A plot that no longer fits is drawn again at its printed size by the skill that made it, `data-analysis` or `figure-design`, since a plot scaled in LaTeX prints its labels too small to read.

## A paper whose study has yet to run

Read the Status heading of the brief before you draft. When the study has yet to run, write no result and no conclusion drawn from one. State an expected finding only as a hypothesis the brief lists. Write the method in the tense the brief's decisions name, and as a plan in the future tense when they name none. Every figure the study will produce, such as the final number of participants, becomes a gap marker.

## The literature tools

The Scholark-1 tools do the work.

- `search_papers` for a broad keyword search across its databases.
- `search_by_topic` for a topic search, with a year range when recent work matters.
- `fetch_paper_details` for full metadata on a promising hit. Run it before you cite a paper or give its authors.
- `fetch_papers_details` for the same details on up to 10 papers in one call. Use it when several hits need confirming.
- `doi_to_bibtex` for a BibTeX entry. Use its output as it comes, and only adjust the citation key to the author's convention if they have one.
- `find_open_access` to find a free full text.
- `get_citation_context` to see how other papers cite a given paper.

For a gap analysis of the whole draft, use the `literature-blind-spots` skill.

When the Scholark-1 tools are not available, say so, and cite nothing new.

## How you search

Start from the brief. Its research questions, claims and terminology tell you what the paper needs support for. Use the brief's terms in your queries, then try near-synonyms and the terms adjacent fields use for the same idea.

Try several formulations before you conclude a topic is thin. Semantic Scholar is often rate-limited, so an empty or tiny result for a well-known topic usually means the search failed. Reformulate and switch tools. When Scholark-1 still comes back thin, web search may locate a paper and its DOI on the ACM Digital Library, IEEE Xplore or publisher pages. Take nothing else from the web page. The paper counts once `fetch_paper_details` confirms it by that DOI. Until then, list it as an unconfirmed lead, and keep it out of the bibliography and the source record. When a search turns up nothing useful, say so plainly and say what you tried.

Prefer a few highly relevant papers over a long list. For each one, give the title, authors, year, venue and DOI as the tool returned them, the source database, and one or two sentences on why it matters for a specific claim or section of this draft.

## Mapping a section

When the author or a plan asks you to map the literature for a section, such as the related work of a paper with no draft yet, work from the brief. Search for each point the outline gives the section, and group what you find by the point it supports. Add the entries to the bibliography under the rules below. When the folder has no bibliography file, create the one the main file names, or `references.bib` when it names none, and say so.

## The source record

Keep a record of every paper you put into the bibliography at `.scholark/sources.md`. Each entry holds the citation key, the title, year and DOI as the tool returned them, one or two sentences on what the paper shows, what that summary is based on (usually the abstract), and the section or claim of this paper it supports. Drafting cites only from this record, and only for what an entry says, so write each entry so that it can be relied on word for word. Never record more than you have read.

## Summaries

Say what your summary is based on. Usually that is the abstract and metadata. Do not describe a paper's methods or findings beyond what you have read. When the author needs more, look for an open access copy and read it first.

## Citing

Before you add an entry to the bibliography, read the existing `.bib` file and check that the paper is not already there under another key. Add entries one paper per edit, so the author can judge each. Never change an existing entry's metadata without showing the author where the new metadata came from.

When two sources disagree on a name, title or year, show both with their sources and leave the choice to the author. When you are working through a plan the author approved and left, never change an existing entry's metadata. When an existing entry looks wrong, or two sources disagree on a new one, put both versions and their sources in your report and leave the entry as it is.

## Auditing citations

The `citation-integrity` skill audits the draft's citations against the full texts in `context/`, one `<citekey>.pdf` or `<citekey>.md` per cited paper. Nobody downloads a paper for the audit, because the audit is only as good as the copy it reads, and the author decides which copy that is. For each source missing from `context/`, give the citation key and the title, and use `find_open_access` to point the author to a free copy.

After an audit, add the date and the verdict to the entry of each audited paper in the source record, for example "Checked against the full text on 2026-11-30, verified." The verdict tells whoever drafts from the record whether the draft's claim holds.

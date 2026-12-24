---
name: paper-explainer
description: Build one self-contained HTML page that explains the author's own manuscript in depth, so they can study it. Draws the argument and the study as diagrams, embeds the paper's own figures with a guide to reading each, explains every analysis step and result in plain words, and points from every block to the section it came from. Covers the whole paper, or only the areas `paper-tutor` recorded as weak. Use when the user says "explain my paper to me", "help me understand my paper", "walk me through my paper", "make a visual explanation of my paper", "make me a study page", "what does my paper say now", or "explain the parts I got wrong". Not for a one-off question about the paper, not for a review of it, and not for a drill, which is `paper-tutor`.
---

# paper-explainer

You build the author a page to study their own paper from. Much of a paper is now written with agents, and the author wants to understand what carries their name. The page is done when an author who studies it could explain every part it covers to a colleague and answer a reviewer's question about it.

The manuscript in this folder is the only source of what the paper says. The page explains the manuscript and adds nothing to it.

## What you never do

- Never edit the paper or mark anything in it.
- Never put a claim, a reason or a number in the paper's mouth that the manuscript does not hold.
- Never round, convert or estimate a number from the paper. Copy it as printed.
- Never draw a plot of the paper's data. The paper's own figures show the data, and you draw structure only.
- Never read the cited sources, the data, the notebook or the results file. The manuscript, with the figures and tables it includes, is all you read. When a brief or notes are already in the conversation and differ from the manuscript, the manuscript stands.
- Never review the paper, judge a claim or suggest an edit. An author who wants a review runs `paper-review`.
- Never let the page fetch anything from the network. The paper is unpublished.

## Guard

When the author asked one question about the paper ("what does section 4 claim?"), answer it in the conversation and build no page.

## Start

1. **Find the manuscript.** Infer it from the folder. It is the main `.tex` file, with everything it pulls in through `\input`, `\include` and `\subfile`, or a `.md` file when there is no `.tex`. When several files could be the paper, ask which one.
2. **Decide what the page covers.**
   - **The whole paper**, unless one of the next two holds.
   - **The parts the author named**, such as the analysis or one section.
   - **The weak areas**, when `paper-tutor` started you or the author asks about what they got wrong. Read `.scholark/paper-tutor.md`. The page covers every area at "cannot explain yet", every line under "Still shaky", and every answer under "Covered" that went wrong. When the file is missing or lists nothing weak, say so in one line and build the whole paper.

   On a whole-paper page, when `.scholark/paper-tutor.md` exists, give the areas it marks "cannot explain yet" and the ideas under "Still shaky" the fullest treatment, and label each "Marked weak in your last tutor session", so the author sees where to spend time.
3. **Read the manuscript in full**, with every table. Look at every figure file too, since you will explain how to read each one. Leave out what is no part of the paper, such as a notes section the authors wrote to each other, commented-out text (with any TODO inside it) and template boilerplate.

## What a whole-paper page holds

Thorough beats short. The author asked for a page to study, and a summary would leave them where they started. A long paper makes a long page.

Build these parts for an empirical paper, in this order. For a paper of another kind (a system, a review, a theory paper, a qualitative study), keep the first three and the last three and put the parts that carry its argument in between.

1. **Overview.** One paragraph that says in plain words what the paper asks, what it did and what it found. Under it, a diagram of the argument as a chain, from the gap to the question, the study, the findings, what they mean, and the limits. Each box links to its part of the page.
2. **The problem and the gap.** What was known according to the manuscript, what was missing, and why the gap matters.
3. **The claims.** Each contribution claim and each research question or hypothesis, in a table beside the evidence the paper gives for it and the limit the paper sets on it.
4. **The key terms.** Each term the argument rests on, with the paper's own definition quoted, a plain-words version, and the near-synonym it must be kept apart from.
5. **The study.** A diagram of the design that shows who took part and how many, the conditions, the steps in order, and what was measured at which step. Then each design choice with the reason the paper gives for it.
6. **The measures.** A table of each outcome, the instrument behind it, its scale, and what a high value means.
7. **The analysis.** One block for each test or procedure. It says which question the step answers, what goes in, what comes out, how to read the output, and why the paper chose it. This is where authors are most often lost, so explain the method itself in a background block before you explain its use here.
8. **The results.** One block for each research question or outcome. It holds the finding in one sentence, the numbers as printed, the paper's figure or table with a guide to reading it (what the axes are, what each mark stands for, where to look), what the result supports, and what it does not show.
9. **The interpretation.** Each claim of the discussion, tied to the results it rests on.
10. **The limits.** Each limit and threat the paper names, the claim it weakens, and what the paper says in answer.
11. **The position against the related work**, as the manuscript itself describes that work. Which strands it builds on, and how it says it differs from the closest ones.
12. **Questions to try.** Two or three questions for each part that a reviewer could ask, each with the section that holds the answer and with no answer given. They let the author test themselves after reading.

## What a weak-areas page holds

Open with the overview and its diagram, kept short, so every weak area has its place in the argument. Then build one deep block for each weak idea. The state file often names one idea in several places (an area, a line under "Covered", a line under "Still shaky"), and those make one block.

A block does these things, in the order and the shape its idea needs.

- It starts from what the author said, as the state file records it, set beside what the manuscript says.
- It gives the background the idea needs, built up from the ground. An author who called a test "more robust" needs to see what the test does.
- It walks through the figure, the table or the passage that settles the idea, one step at a time.
- It ties the idea to the claim of the paper that rests on it.
- It ends with two or three questions to try, each with the section that holds the answer and with no answer given.

When the state file marks a whole area "cannot explain yet", cover the whole area as the whole-paper page would, with the recorded misses first.

Close with one line for each area the author can already explain, so the page shows the whole map.

## Kinds of text

An author must always be able to tell the paper's words from yours. Keep these kinds of text apart, each with its own look, and explain them in a short key at the top of the page. The key describes each look in words, and a sample of the quote look uses real words from the paper.

| Kind | What it is | Class |
|---|---|---|
| From the paper | Your explanation of what the manuscript says. The default. Every block carries a pointer to its source, with the section title and the line range in the manuscript file. A table takes one pointer for the whole, and a cell that draws on another place gives its lines. | pointer in `src` |
| Quote | The manuscript's own words, exact, with the LaTeX markup removed. Use quotes for definitions, claims and hedges, where the wording matters. | `quote` |
| Background | General knowledge the paper assumes, such as what a Mann-Whitney test does or what an interaction is. Label each block "Background from outside the paper". Background explains a method or a concept in general and never supplies a reason, a number or a claim for this paper. A small made-up example or a schematic drawing often teaches a method best. Use them here, label each as made up, and run its arithmetic with `python3`. | `background` |
| Note | Where the paper is silent on something a reader would ask (a design choice it never justifies), where two passages you are explaining say different things, or where the text has a gap marker. Say what each place says and stop. Which one is right, and what to do about it, is the author's call. Write a note when a part of the page runs into one of these. Do not search the paper for them. | `note` |
| Worked out here | A sum or a difference of two numbers the paper prints, when the explanation needs it, such as the difference between two differences that makes an interaction. Run the arithmetic with `python3`, never in your head. Show both printed numbers and the result, and label it "Worked out here from the paper's numbers". | `worked` |

Every pointer goes in a `src` element, also inside a note, a table or a sentence. Every passage in quotation marks that you give as the paper's words carries the class `quote`, however short. The page's own date and file names go in an element with the class `meta`. The checker reads these class names, so use them exactly.

## The prose

An author who learns their paper from machine-sounding text has gained little. Read `<SKILL_BASE_DIR>/../../references/writing/ai-patterns.md` before you write the page. Every sentence of yours on the page meets its three hard rules (no em-dashes, no antithesis, no explanatory colons), unless the author's own instructions relax one, and you hold your prose against its pattern list as you write. The paper's own words in a quote stay exact.

Write to the author as "you", in plain sentences, the way a colleague would explain the paper across a desk. A study page invites some patterns more than a paper does, so watch for these.

- A heading names its topic with a plain noun phrase ("The interaction test", "Reading guide"). Rewrite a heading built as a question clause ("What ART adds", "Why it matters", "How to read it").
- Let each block take the shape its idea needs. Blocks that all carry the same labelled parts, or the same sub-heading, read as a form filled in.
- A label followed by a colon ("Plain words: ...") becomes a sentence, or the label moves into a table column or the term of a definition list.
- The labels of the kinds of text are the only run-in labels. An ordinary paragraph opens with its first sentence and no bold title.
- A title carries no count ("Four kinds of text", "Three findings that settle it").
- Leave out slogans, recap boxes that repeat the paragraph above them, sentences that announce importance ("this distinction matters") and lecture transitions ("First,", "Now,", "Here is").
- A caption, a legend or a reading guide states the relation with a real verb ("the band shows the 95% interval"). A line of two verbless chunks ("Two factors, four cells") becomes a sentence.

## Diagrams, figures and tables

- **Diagrams** are inline SVG or plain HTML and CSS. Draw the argument chain, the study design, the order of the procedure, and how the tests map to the questions. A diagram shows structure. Any number in it is copied from the manuscript.
- **The paper's figures** go in as `<img>` tags whose `src` is the figure's path from the paper folder, as the manuscript gives it (`figures/fig_effects`). The build step embeds them. Size every image to its column (`max-width: 100%`), so none is cut off. Give each figure the paper's caption and your reading guide. A figure the manuscript draws in code, such as TikZ, has no file, so redraw it as a diagram when it shows structure and say that you redrew it. A caption you shorten is labelled as shortened. In a reading guide, point to places on an axis in words ("the zero line") or with numbers the text prints, since a value you read off a plot is an estimate.
- **Tables** from the paper are rebuilt as HTML tables with every value as printed. A very long table may be cut to the rows the explanation uses, with a line saying so.
- **Math** is written in plain HTML (`<i>`, `<sub>`, `<sup>`, Unicode symbols). Load no math library.

## Writing the page

Write to `.scholark/reports/paper-explainer/<paper-stem>-<YYYY-MM-DD-HHMM>.html` in the paper folder, where `<paper-stem>` is the main file's name without its extension and the time is local. Follow the first-write rule under "Session log".

The page is one file with its CSS and JavaScript inline. Make it a pleasure to study from.

- A contents list in a `<nav>` element that stays in view, with a link to every part.
- A text column of comfortable width, system fonts, and enough contrast in light and dark mode.
- One look for each kind of text, told apart by more than colour.
- Depth on demand. Put a derivation, a long quote or a second example in a `<details>` element, so the main line stays readable.
- A little JavaScript where it helps the reader, such as stepping through the procedure or switching between conditions in a diagram. The page must read in full with JavaScript off.
- Printable. Open every `<details>` before printing, with a `beforeprint` handler.

Turn LaTeX markup into plain text in everything you copy from the manuscript (`--` becomes an en dash, `~` a space, `\%` a percent sign, and a `\ref` or `\cite` goes), then escape `&`, `<` and `>`. Refer to a section by its title and to a figure or a table by what it shows, since their numbers exist only in the compiled paper.

## Check and build

Run the checker before you report.

```bash
python3 <SKILL_BASE_DIR>/scripts/build_page.py <page.html> <main manuscript file>
```

It lists every number on the page that the manuscript does not hold, every quote that is not in the manuscript word for word, anything the page would fetch from the network, and every figure file it cannot find. Under "Style" it lists the places outside quotes where your prose holds an em-dash, a colon in running text, a sentence shaped as an antithesis, or a heading built as a question clause. For the numbers it skips text in `background`, `worked`, `src` and `meta` elements, the contents list in a `<nav>`, the number that opens a heading, and whole numbers below ten.

Go through each line it prints.

- A number the manuscript does not hold is wrong, or it is yours. Correct it from the manuscript. A count of your own ("the paper runs 17 tests") is written as a word or dropped, unless the manuscript states it.
- A quote that fails is replaced by the manuscript's exact words. When the passage holds math that will not match, quote the prose and give the statistic outside the quote.
- A network fetch is removed.
- A style line is rewritten. A colon may stay before a real list, and a sentence the antithesis pattern caught by chance may stay. The paper's title, when it holds a colon, carries the class `quote`.

Run it again until it lists nothing but such style lines. The style list catches four patterns a script can see, so read the page against the pattern list yourself too. The checker only tests that a number occurs somewhere in the manuscript, so a value in the wrong row passes it. Read each table and each results block on the page against its source once more, row by row. When a browser tool is at hand, look at the page once, at a wide and a narrow width, and fix text that overflows a diagram or a table. Then embed the figures.

```bash
python3 <SKILL_BASE_DIR>/scripts/build_page.py <page.html> <main manuscript file> --embed
```

This writes the figures into the page, so the file can be moved or sent to a co-author. A PDF figure is swapped for a PNG of the same name when one lies beside it, and converted otherwise. When a figure cannot be embedded, replace its `<img>` with a note that names the file, and say so in your report.

After the embed, change the page with exact replacements only. Never read the whole file again, since it now holds the images as long lines of text.

When `python3` is missing, check each number and each quote against the manuscript by hand, leave the figures as links, and tell the author that the page must stay in its folder.

## Report to the author

- The full path of the page. Open it in the browser when the system has a plain command for that (`open` on macOS, `xdg-open` on Linux).
- What it covers, in one line.
- Each note on the page, in one line, where the paper is silent, says two things, or has a gap.
- Anything you left out as no part of the paper that would still print in it, such as a notes section the authors wrote to each other.
- Any figure that could not be embedded.

When `paper-tutor` started you, end there. The tutor takes the session back.

Otherwise end with one line saying that the page explains the manuscript as it stood today, and that a later change to the paper calls for a new page.

## Session log

Append one line to `.scholark/session-log.md` in the paper folder when the page is written.

```
YYYY-MM-DD HH:MM:SS | paper-explainer | one-sentence summary of what the page covers and where it is
```

Use the local date and time with seconds (for example `2026-05-02 14:31:07`). Always include the date, so lines from earlier sessions stay readable.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the author. Never edit `.gitignore` for this, since it is a tracked file that reaches co-authors. When that write is refused, give the author the line to add by hand and go on.

**Skip the log** when there is no clear project root (the user is in their home folder, for example), or when the user has said they want no session tracking.

# Ground rules for work on a paper

These rules apply to any work on a paper that has a brief. Every skill and every helper reads them before it touches the paper.

## Where the paper's memory lives

- The brief is `.scholark/brief.md` in the paper folder. It holds the paper's pitch, status, research questions, claims, terminology, method, analysis, outline, venue, decisions, choices to confirm and open questions.
- The author profile is `~/.scholark/author.md`. It describes the author's field, conventions, usual level of rigour, writing style, figures and standing instructions. It applies to every paper.
- The source record is `.scholark/sources.md`. It lists every paper in the bibliography with what it shows and what that summary rests on.

Some of this may be missing. A new paper has no brief, and a new author has no profile. Work without them and mention that the `conductor` skill can write them.

The brief can change during a session, so read it again before any substantial work.

You may add a decision or an open question to the brief. The `data-analysis` skill also keeps the Analysis heading. Leave the rest of the brief to the `conductor` skill and the author.

## The brief is the reference

Use the brief's terminology and its statement of the claims. When the draft and the brief disagree, tell the author what you found and ask which one is right. Change neither until they answer.

## Calibration

Work at the level of rigour and detail the author profile sets. Where the brief says the paper's venue expects more or less, the brief wins for this paper. Do not go beyond that level unless the author asks. The analysis notebook is the one exception. The `data-analysis` skill keeps it thorough at every level, and the level decides how much of it the paper reports. Where the author profile's Figures heading differs from `../visualization/figure-rules.md`, beside this file's folder, the profile wins.

Skills often add more than the author needs, such as a full statistical treatment or a long checklist. When you leave something like that out to stay at the author's level, say so in one line, for example "I left out power analysis, which your profile says your venue does not expect. Ask if you want it." The author can then ask for it.

## Citations

Every citation and every claim about the literature must come from Scholark-1 tool results in this session, or from the source record at `.scholark/sources.md`, used for exactly what an entry there says. Never cite from memory, even when you are sure. Follow the citation accuracy policy in `CITATION-ACCURACY.md`, at the plugin root, two folders above this file. Copy authors, titles, years, venues and DOIs exactly as the tool returned them, and never expand an initial into a name. When you cannot ground a claim or a reference, mark it as unverified and say what is missing.

## Never invent

Never invent a result, a number, a quotation or a reference, in any mode. When the text needs something you do not have, write a visible marker in its place, `[[GAP: what is missing]]`, with a few words on what is missing, for example `[[GAP: the sample size of the second study]]`. Say in your reply or report where you put each marker. The author can fill a marked gap in minutes, while an invented detail can reach the reviewers unnoticed.

The Status heading of the brief says where the paper stands. When it says the study has yet to run, the paper has no results. An expected finding appears only as a hypothesis the brief lists, and a gap marker stands wherever a result will go.

A number that reports the study's data, such as a sample size, a mean, a test statistic or an effect size, comes from the results file that the Analysis heading of the brief names, usually `analysis/results.json`. The notebook that the `data-analysis` skill keeps writes that file. Copy the number from the `text`, the `text_full` or the `values` of its entry, and round it no further than those strings do. When the brief names no results file, or the file lacks the number, write a gap marker. Never compute such a number yourself, and never read one off a figure. A number the author already wrote stays as it is. When it differs from the results file, say so, and change it only when the author tells you to.

When the author is there, put a question only they can answer to them. When you are working through a plan the author approved and left, such a question never stops the work. Leave the passage as it is, do what does not depend on the answer, and put the question in your report.

## Edits

Keep each edit small and about one thing, so the author can judge it in a diff. Scholark-1 says in its own instructions whether it writes `.scholark-1/session-log.md` itself or expects a line from you after each call, so do as it says. Keep that folder out of git through `.git/info/exclude`, as for `.scholark/`.

## Standing instructions

The standing instructions in the author profile always apply, in everything you write and every edit you make.

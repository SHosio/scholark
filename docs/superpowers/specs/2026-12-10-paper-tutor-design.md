# paper-tutor design

Written 2026-12-10. Awaiting Simo's approval.

## Intent

Authors now write papers with heavy help from agents, and some end up unsure whether they understand what they produced. `paper-tutor` is for that author. It drills them on their own manuscript with Socratic questions until they can discuss and defend the paper.

The skill adapts Jane Street's `socratic-tutor` (MIT, https://github.com/janestreet/agent_skills) to one fixed subject, the manuscript in the folder. The README credits it.

## Goals

- The author can explain every part of the manuscript in their own words and hold that explanation under pushback.
- The tutor teaches by asking. It asks one question per message and waits.
- The manuscript is the answer key. The tutor checks each answer against what the paper says.

## Non-goals

- Editing the paper, marking gaps in it, or recording faults in it. When the author and the manuscript disagree, fixing the paper is the author's manual job.
- Reading cited sources, data files, the notebook or the results file. The tutor reads the manuscript and nothing else.
- Recall of exact statistics. No author remembers every decimal.
- Judging the paper's quality. That belongs to `paper-review` and `paper-critic`.
- Running on anyone's initiative but the author's. No skill offers it, and the conductor never puts it in a plan or a list of next steps.
- A skill that lists the other skills. The README and the lander do that.

## Anti-goals

- A tutor that explains the paper to the author. The author would then have offloaded the understanding too.
- Flattery, or a vague answer counted as correct.
- A session that feels like an exam on trivia (numbers, citation years, section order).

## Approaches

**A. The full course.** Jane Street's structure carried over whole, with levels 0 to 5 per area, a diagnostic, unannounced review and a final assessment. Most rigorous and heaviest. Levels such as "unaware" and "heard of it" fit a new topic and make little sense for the author's own paper.

**B. The hot seat.** The tutor plays reviewer and audience, fires questions, and debriefs at the end. Lightest. It only tests, so a worried author leaves with the worry confirmed and nothing repaired.

**C. Drill, then defend.** A map of the paper's areas with three states, Jane Street's strict question loop, and a short mock defence to finish. Chosen (Claude's pick, to be confirmed by Simo) because it keeps the strictness that makes the original work, drops what a single paper does not need, and ends on the thing the author wants, a defence.

## Design

### Start

1. **Guard.** A one-off question about the paper gets a normal answer. The drill starts only when the author asks to be drilled, quizzed, tutored or prepared to defend. When intent is unclear, ask once.
2. **Find the manuscript.** Infer it from the folder (the main `.tex`, following `\input`, `\include` and `\subfile`, with `.md` as fallback). When several files could be the paper, ask which.
3. **Scope.** The whole paper by default, or the section the author names.
4. **Read the manuscript in full** before the first question.

### The map

Split the paper into five to eight areas, taken from what the manuscript holds. The usual set is below, and an area the manuscript does not have yet (results in a paper whose study has not run) is left out.

- the problem and the gap
- the contribution claims
- the key terms
- the method and why this design
- what the analysis does
- the results and what they mean
- the limits and threats
- the position against the related work, as the manuscript itself describes that work

Each area is in one of three states.

- **cannot explain yet**
- **can explain**
- **can defend**

Show the map after every change of state and whenever the author asks. Keep Jane Street's plain text rendering with bars.

### Diagnostic

Three to five questions, one at a time, spread over the areas and running from easy to hard. Teach nothing until it is done. An area answered correctly and in specifics starts at "can explain", and every other area starts at "cannot explain yet" (added after the dry run, where a diagnostic that placed nothing left the map empty). Then show the map, propose where to start, and let the author choose otherwise.

### The loop

One question per message. The message ends at the question, with no hint and no example answer after it.

Kinds of question, all drawn from this manuscript.

- Explain it to someone outside the field.
- Why this choice and no other (a design, a measure, a sample, a test), with the alternative a reviewer would raise.
- What result would have made the claim false.
- Read this figure or table and say what it shows.
- Does the study support this stronger claim (a plausible overclaim to reject).
- A reviewer's objection to answer.
- How one part bears on another (this result on that research question).
- What the paper means by a term, against its near-synonym.

**Numbers are open-book.** The tutor quotes the statistic or the sentence from the manuscript and asks what it shows, what supports it and what it does not license. It never asks the author to recall a value. The author is expected to know the direction of each main result and its rough size.

**A wrong answer** gets a narrower question that exposes the flaw in the reasoning. After two misses the tutor names the section and the lines of the manuscript to read, waits, and asks again later from another angle. It does not paraphrase the passage. "Just tell me" lifts this for the current question only, and the area is tested again afterwards.

**An answer that contradicts the manuscript** gets the place in the manuscript, one line saying the two differ, and the next question. Which one is right is the author's call, and nothing is written down about it.

**A question the manuscript does not answer** (why this design, when the paper gives no reason) is judged on whether the reasoning holds together. The tutor says the paper is silent there, since a reviewer may ask the same.

### Strictness

- A state rises only after two independent checks, one of them later in the session and without warning.
- A vague or half-right answer is not correct. Probe until it is clear whether the author understands.
- Credit the author only with what they said.
- "Can defend" needs a correct answer held under one round of devil's advocacy.
- An area that fails a later check drops a state.
- No flattery.

### Mock defence

When every area is at "can defend" (or at "can explain", if the author sets the lower target), the tutor plays a reviewer or an audience member. It asks one question per area and one that spans several, with no hints. On a pass it shows the final map and names the weakest areas with the manuscript sections to reread. Otherwise the loop resumes on the areas that failed.

### What the author can say at any time

- "show progress"
- "harder" or "easier"
- "just tell me"
- "stop", which saves the state and ends the session

### State

One file, `.scholark/paper-tutor.md`, holds the map, the date, what has been covered and the misconceptions cleared. It describes the author's understanding and says nothing about the paper's faults. On a new start the tutor offers to resume from it or begin again. `.scholark/` is kept out of git through `.git/info/exclude`, as the conductor does it. The skill appends the usual line to `.scholark/session-log.md`.

## Changes outside the new skill

- **`skills/conductor/SKILL.md`.** The description gains ways of addressing it by name ("hey conductor", "conductor, help me out", "conductor, today I want to"). The table of steps gains one row that sends a request to understand the paper to `paper-tutor`, with a line saying the conductor never proposes it.
- **`README.md`.** The skill entry, a line under "What works without Scholark-1", and the credit to Jane Street.
- **`lander/index.php`.** A backup named `index.php.2026-12-10-v0.6.0.bak` first, as before. Then the skill card, the two counts (11 to 12) and the boot line.
- **`CLAUDE.md`.** Twelve skills, with the new entry.
- **`.claude-plugin/plugin.json`.** Version 0.7.0 and the description.

## Left to the builder

- The exact trigger phrases. They must name the paper ("quiz me on my paper", "do I understand my own paper", "prepare me to defend this paper"), because Jane Street's `socratic-tutor` may be installed beside this one and claims the bare "quiz me" and "drill me".
- The wording of the skill and the layout of the map.
- The layout of the state file.

## Check before it ships

A dry run on a sample manuscript, with a helper playing an author who gives vague and wrong answers. The tutor passes when it keeps to one question per message, never gives away an answer, never asks for an exact number, and writes nothing but its own state file and the log line.

## Changed 2026-12-24

The tutor still asks and never explains. It now offers a study page built by the new `paper-explainer` skill at three points (with the map after the diagnostic, when the author stops with an area at "cannot explain yet", and after a failed mock defence), and on request. The page never comes before the diagnostic, since the diagnostic has to show what the author knows unaided. Reading the page counts as being told the answer, so it raises no state. The state file's "Covered" and "Still shaky" lines now record what the author answered, because the explainer builds the page from them. The phrase "help me understand my paper" moved to `paper-explainer`.

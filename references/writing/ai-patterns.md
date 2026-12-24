# AI writing patterns

How to strip AI writing tropes from a piece of text so it reads like a person wrote it. It works on any prose (emails, newsletters, posts, landing pages, slides, papers, proposals).

If you are given a file, edit that file. If you are given pasted text, return the cleaned text.

## How to run a pass

1. Read the whole piece before changing anything. Work out who it is for and what voice it is in. The voice to keep is the author's own, as the author's own instructions (an author profile, project instructions or a style note) or the author's existing text show it. Read those first when they exist.
2. Go through the piece against the patterns below. Fix a pattern when it is repetitive, vague, overstated, or pulls attention away from the point. Leave it alone when it does real work. A good contrast, a real parallel, a technical term or a punchline can stay.
3. Change as little as you can. Rewrite the sentence that has the tic and leave the rest of the paragraph alone. Never flatten the author's own voice into neutral prose, and never swap a precise word for a simpler wrong one.
4. Never add facts, anecdotes or personal stories the author didn't give you. If a first-person story ("I once...") has no source in the material, flag it or turn it into a question to the reader.
5. If the author wrote the text themselves and asked only to have it checked, limit edits to the hard rules and list everything else as suggestions.
6. When you're done, give a short list of what you changed and why, one line each.

## Hard rules (always fix)

These three apply unless the author's own instructions relax one. Any further rule the author marks as hard applies too.

- **No em-dashes.** Use a period, a comma, parentheses, or rewrite the sentence.
- **No antithesis.** "Not X, but Y", "X isn't A. It's B.", "It's not about X. It's about Y." State the positive claim directly.
- **No explanatory colons.** The "Here's the thing: ..." reveal, and colons used as a drumroll in sentence after sentence. Ordinary colons are fine for clock times, ratios, real lists, code and citations.

## Patterns to look for

The examples come from technical writing, and every pattern turns up in marketing and email copy too. They are prompts for judgement. None of them proves AI wrote something. The list is the taste of the plugin's author, and an author's own instructions can switch any pattern off.

1. **Counted symmetry.** "One filter, two notations." "Two tests answer two questions." Headings built to sound memorable.
2. **One metaphor used everywhere.** "What the linear part buys you", "what the weights can buy", "how much GLS buys". The same device stuck on unrelated points. In copy, watch for "leaks", "edges", "machines", "the bill arrives".
3. **Corrective antithesis.** "The answer is about X, not Y." A real distinction stated as a correction, over and over. (See the hard rule.)
4. **An invented misconception, then the reveal.** "Ridge is often introduced as a fix for collinearity. That description is incomplete." Drama made up around an ordinary explanation.
5. **Defending against an objection nobody raised.** "That is not an omission." "This isn't a contradiction." Give the reason directly.
6. **Grand compression claims.** "The argument in one sentence." "The whole book fits in one line." Promotional when it repeats.
7. **Slide-deck slogans.** "Structure beats tuning." "The penalty matters." Short punchy lines that sound rehearsed. In copy, aphorisms like "A leak you can see is a leak you can plug" or "A messy week reviewed teaches more than a perfect week forgotten".
8. **Made-up numbers of lessons.** "Four facts stand out." "Three things to know." Summaries that always arrive in neat counted packages.
9. **Over-polished mirror sentences.** "Attention retrieves from the context, and the MLP retrieves from the training data." The symmetry makes the claim sound cleaner and more absolute than it is.
10. **Giving objects a personality.** An estimator "decides", a planner "refuses", a list "betrays you", a distraction is "an assassin". Fine once, grating when it recurs.
11. **Forced economic metaphors.** "The information purchased by smoothness." "The day starts negotiating with you." "Anyone else's agenda gets a vote."
12. **Prose that keeps announcing its own agenda.** "This raises an additional question: ..." "Here the question changes." "Myth-busting day."
13. **Question-clause headings.** A heading or bold paragraph label built as an indirect question. "What the bound says." "Why it holds." "What Factor A isolates." It promises a reveal and the reader feels herded. Name the topic with a plain noun phrase, or drop the label and let the first sentence of the paragraph carry it.
14. **Announcing importance.** "This distinction matters." "This is the part that does the most work." Let the content show it.
15. **Tour-guide transitions.** "Back to finance." "Now, the fun part." Scripted segues that sound like a lecture video.
16. **Too many promises about what's coming next.** "The next chapter measures..." "Tomorrow I'll show you..." Fine once per piece, tiring when every section ends with one.
17. **Consultancy vocabulary.** "An operational playbook." "Freeze the geometry." Ordinary procedures given managerial branding.
18. **Moralised precision.** "Honest constants." "Honest validation." "The honest one." Say which property you mean.
19. **Theatrical scope disclaimers.** "Not a classification of every conceivable construction." The limit is real, and "every conceivable" inflates it.
20. **Repeating a caveat you already made.** The same limitation stated twice within a few paragraphs.
21. **Recap boxes that repeat the paragraph above them.**
22. **Turning a result into a moral.** "Fourth, more computation is not always better." A schoolteacher's lesson tacked on after a specific finding.
23. **Inflated significance.** "Transformative", "groundbreaking", "pivotal", "a testament to". Replace with the actual contribution and the evidence for it.
24. **Vague authority.** "Experts agree." "Studies have shown." Name a verified source and the claim it supports, or cut the line. Never supply a source from memory.
25. **Filler and fake analysis.** "In today's rapidly evolving landscape." Stock "challenges and future directions" paragraphs. Generic openings and closings that say nothing concrete.
26. **Decorative "-ing" tails.** "...highlighting the importance of X." "...underscoring its potential." They restate the claim. Explain the real connection or cut them.
27. **Mechanical sameness.** Every paragraph built the same way, the same sentence rhythm, the same transition, the same three-beat list. Vary it. A word list or one punctuation mark proves nothing on its own.
28. **The bare "is" label.** "The band is the 95% confidence interval." "The strip at the top is the progress indicator." A clipped "X is Y" that labels a thing, common in figure captions and table notes. Use the verb that states the relation. "The band denotes the 95% confidence interval." "Small points represent individual goals." Ordinary definitions of a measure ("Session duration is the time from...") are fine.
29. **A bold label on every paragraph.** "**Measurement.** Self-efficacy and clarity are..." A run of paragraphs that each open with a bold run-in title, typical of limitations and discussion sections. The plugin's author keeps them out of his papers, so the default here is to write without them. Write ordinary paragraphs in friendly prose, and keep such sections short.
30. **The verbless comma pair.** "Ten minutes, pen and paper." "Three questions, every four weeks." "Three pages, side by side." "One goal, twelve weeks." Two chunks set side by side with a comma and no verb, often opening with a number. One of them reads as a label. A deck full of them reads as a slogan machine. They pile up in slide subtitles, headings, lesson titles and the bold landing line of speaker notes, so check those places first. The same tic shows up as "X, and Y" with no subject ("Two minutes, and the day has a direction"), as two clipped imperatives ("Make it specific, make it pull") and as full-stop staccato ("Three dates. Three questions. One person to tell."). Write the sentence a person would say, with a verb. "Take ten minutes with pen and paper." "Ask three questions every four weeks." "Put your three pages side by side." Real lists of three or more items and fixed terms ("important, not urgent") can stay. In slides and speaker notes fix every case, even the first.

## Good writing to aim for

Zinsser's four principles from *On Writing Well*. Simplicity, brevity, clarity, humanity. Short words, concrete examples, one idea per sentence, the author's own voice. If a sentence sounds clever and you can't say what it means, rewrite it plainly.

## Background

The cues draw on Wikipedia's guide to signs of AI writing (https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and on research about changing word frequencies (https://aclanthology.org/2025.findings-acl.657/) and scientific writing style (https://aclanthology.org/2026.lrec-1.142/). Those studies describe patterns across large datasets. They can't tell you who wrote a single passage.

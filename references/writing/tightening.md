# Tightening academic prose

How to make academic prose shorter and clearer at the sentence level while keeping every field-specific term. The job is to remove fluff. Technical density stays, because reviewers expect precise terms and a precise term is often the shortest way to say a thing.

This file holds the catalogue of what to tighten, the rules for protected terms, and the zones that are never edited. The rules for AI writing patterns, including the hard rules every rewritten sentence must meet, are in `ai-patterns.md` next to this file.

## The catalogue

Each entry is a candidate for an edit. Use judgement on every one. A candidate that carries meaning stays as it is.

### Sentence level

- **Long sentences.** Over 30 words, or more than two independent clauses joined by conjunctions. Split them. This is a heuristic, so keep a long sentence whose structure is essential to the claim.
- **Fluff phrases.** Phrases that add length and no meaning. Common ones:
  - "plays a central role in", "plays a significant role in"
  - "as a result", "as a consequence"
  - "in practice", "in reality", "in essence"
  - "it is important to note that", "it should be noted that"
  - "due to the fact that" → "because"
  - "in order to" → "to"
  - "the fact that" → often deletable
  - "a number of" → "several" or "many"
  - "for the most part", "by and large"
- **Wordy connectives.** Replace with a shorter form when the meaning holds.
  - "in the event that" → "if"
  - "prior to" → "before"
  - "with regard to", "with respect to" → "about" or "for"
  - "in spite of the fact that" → "although"
  - "at the present time" → "now"
  - "for the purpose of" → "to" or "for"

### Verb and noun level (judgement calls)

- **Nominalizations.** Turn nouns made from verbs back into verbs. "the analysis of X" → "analyzing X". "performance of RCA" → "performing RCA". "the determination of Y" → "determining Y".
- **Passive to active.** Flip the voice when the active reads better and the agent is known. Keep the passive when the thing acted on is the topic of the sentence, since that is a legitimate use.
- **Hedging stacks.** "may potentially possibly" → pick one hedge.
- **Redundant qualifiers.** "very unique", "completely eliminated", "absolutely essential".

### Outside the catalogue

Leave these alone during a tightening pass.

- Replacing technical vocabulary with lay terms (see protected terms below).
- Restructuring arguments, sections or contributions.
- Reformatting citations.
- Rewriting paragraphs for cohesion.

## Protected terms

A protected term is never replaced and never asked about.

- Every term the project defines is protected. A definition can sit in a brief, a glossary, project instructions, or the paper itself (a sentence that defines or glosses the term).
- A technical term with no definition anywhere may still be load-bearing. Ask the author before replacing it. Niche method names, domain compound terms and acronyms without an expansion are the usual cases. Field terms such as "microservices", "anomalies" or "reflexive thematic analysis" look dense to a readability metric, and they are exactly what reviewers expect.
- A word that only looks technical, with a plain synonym that clearly means the same, needs no question. Make the best guess, edit, and flag the change so the author can check it.

## Never-touch zones

Mask these before looking for candidates. A sentence that contains one can still be tightened around it, and the protected text passes through unchanged.

### LaTeX

- **Citations and references.** `\cite{}`, `\citep{}`, `\citet{}`, `\autocite{}`, `\textcite{}`, `\parencite{}`, `\ref{}`, `\autoref{}`, `\label{}`, `\cref{}`, `\Cref{}`
- **Math.** `$...$`, `$$...$$`, `\(...\)`, `\[...\]`, and the `equation`, `align`, `eqnarray` and `gather` environments
- **Code and verbatim.** The `verbatim`, `lstlisting` and `minted` environments, and `\verb||`
- **Quoted speech.** ``` ``...'' ```
- **Figure and table captions.** The contents of `\caption{}`. A tightening pass never edits them. A pattern pass edits a caption only for the hard rules and for patterns 28 and 30 of `ai-patterns.md`, changes only the sentences that have a tic, and every number, reference and piece of math in it passes through unchanged.
- **Comments.** Anything after an unescaped `%`
- **Custom commands.** Leave `\customcmd{...}` whole and never edit inside it
- **Disabled includes.** Anything inside `\iffalse...\fi`, and commented-out `\input{}` lines

Plain prose between paragraphs is in scope, and so are the words inside display wrappers such as `\emph{}`, `\textbf{}` and `\textit{}`. The words of a heading (`\section{}` down to `\paragraph{}`) are in scope for a pattern pass and closed to a tightening pass.

### Markdown

- **Citations.** `[@key]`, `[@key, p. 4]`, `[@a; @b]` and bare `@key`
- **Code.** Fenced blocks (```` ``` ```` or `~~~`) and inline code in backticks
- **Math.** `$...$` and `$$...$$`
- **Quoted speech.** Words in quotation marks that quote a participant or a source
- **Block quotes.** Every line that starts with `>`, which in a paper usually holds quoted speech from participants
- **Link targets.** The URL or path in `[text](target)`, reference definitions such as `[key]: url`, and image paths
- **HTML comments.** Anything between `<!--` and `-->`
- **Front matter.** The YAML block between `---` lines at the top of the file

Plain prose and list items are in scope, and so are the words inside emphasis (`*...*`, `**...**`, `_..._`) and the visible text of a link. The words of a heading are in scope for a pattern pass and closed to a tightening pass. A caption (the line under a figure or table) follows the LaTeX rule for captions above.

## The Flesch score

Flesch Reading Ease and Flesch-Kincaid Grade Level are diagnostics. Report them before and after a pass, and never edit to raise them. Never trade a precise term for a vaguer one to move the number. A score comes from a tool that counts the text (`textstat`, for example), or it is left out. Never estimate one.

---
name: paper-review
description: Review an HCI paper draft for common rejection patterns before submission. Accepts .tex (expected) or .md (fallback). Use when the user says "review my paper", "what would reviewers say", "check my draft", "is this ready to submit", or "pre-submission review". Adapts the methods and results checks to the study kind, and flags machine-sounding prose.
---

# Paper Review

Review an HCI paper draft against the most common reasons papers get rejected from top venues (CHI, CSCW, UIST, DIS, TOCHI, IJHCS). It is a structural and argumentative review focused on the issues that sink papers in peer review, and it leaves copyediting aside.

> **Works best with [Scholark-1](https://github.com/SHosio/scholark-1) MCP.** If scholark-1 tools are available, the review can verify claims against published literature. If not, the review focuses on structural and argumentative issues. Check for scholark-1 availability and inform the user either way.

## Step 1: Read the Paper

Read the user's draft file (`.tex` is the expected format; `.md` is acceptable as a fallback). Follow every `\input{...}` and `\include{...}` from the main file, recursively, and read each included file, since sections often live in separate files and a review of the main file alone misses them. Read it all before making any judgments. Map the paper's structure: introduction, related work, methods, results, discussion, conclusion.

**Name the study kind.** Decide which of six kinds the paper reports (controlled experiment, survey study, qualitative study, artifact or system with an evaluation, mixed methods, literature review) and state it in one line at the top of the review. The methodology and results checks below depend on it. For mixed methods, apply the checks of each strand's kind to that strand.

## Step 2: Review Against Common Rejection Patterns

Check each of the following. For every issue found, be specific. Quote the problematic passage or point to the exact section. Don't flag issues that aren't there.

### Contribution Clarity

- **Is the contribution stated sharply in the introduction?** It should be prominent and precise, and say more than "we present a study of X." Can you state the contribution in one sentence after reading the intro? If you can't, a reviewer can't.
- **What type of contribution is this?** (empirical, artifact, methodological, theoretical, dataset, survey, opinion, replication). Is the paper clear about this? Papers that don't know what they are get rejected.
- **Is the contribution proportional to the paper length?** A thin contribution stretched across many pages is a top rejection reason (CHI ADR-Contribution).
- **Why now?** Does the introduction establish timeliness, meaning why this research matters at this moment? If missing, reviewers assume the work repeats what's known.

### Delta to Prior Art

- **Is the gap between this work and prior art explicitly stated?** The paper should state it outright and leave nothing for the reader to infer, for example "Prior work has done X. No one has yet done Y. We do Y."
- **Is the related work engaged with critically, or just listed?** A related work section that merely summarizes prior papers without analyzing how they relate to, contrast with, or build upon each other is a red flag.
- **Does the paper cite its own prior work transparently?** Failing to position one's own closely related publications is a desk rejection criterion.

### Research Questions and Answers

- **Are research questions clearly stated?** Where in the paper?
- **Are the research questions actually answered?** Go through each RQ and check whether the results and discussion explicitly address it. This is one of the most common reviewer complaints, where RQs set up in the introduction are never clearly resolved.
- **Do the answers match the RQs?** If RQ1 asks "how do users perceive X?" but the results only report task completion times, there's a mismatch.

### Claims-Evidence Alignment

- **Do claims match what was actually measured?** If the paper claims the system "improved learning" but only measured engagement or preference, that's overclaiming. Claims must be precisely calibrated to what the evaluation measured.
- **Are qualitative findings generalized beyond their scope?** E.g., treating 12 interviews as representative of a population.
- **Are there internal contradictions?** Results that conflict with each other within the paper, or interpretations that don't logically follow from the data.

### Methodology Transparency

- **Could another researcher replicate the study from this description?** Check what the study kind needs. For an experiment or survey, counterbalancing details, recruitment procedures, exact measures, analysis steps and task descriptions. For a qualitative study, the sampling rationale, the interview or observation guide, and the analysis steps. For an artifact, enough implementation detail to rebuild it. For a literature review, the search strategy, inclusion criteria, screening and the reporting guideline it follows (such as PRISMA).
- **Are design rationale choices explained?** The paper should say why each choice was made as well as what was designed. Why these conditions? Why this measure? Why this population?
- **For qualitative work:** Is the analytical approach clearly described? Scoping reviews of thematic analysis at CHI repeatedly find that a large share of papers do not describe how themes were developed (see "Using Thematic Analysis in Healthcare HCI at CHI: A Scoping Review", CHI 2023, DOI: 10.1145/3544548.3581203, and "Towards Better Reflexive Thematic Analysis in HCI: A Scoping Review of Practice at CHI", CHI 2026, DOI: 10.1145/3772318.3790417). Is the method used consistently with its epistemological commitments? (E.g., don't claim reflexive TA and then report inter-rater reliability.)

### Results Reporting

Results reporting is checked by study kind, so use the part below that fits. Quote each instance that falls short and give its location.

- **Quantitative results** (controlled experiment, survey study, quantitative strand, artifact with quantitative measures):
  - Each test is named, with its statistic, degrees of freedom and exact p (e.g., `t(23) = 2.41, p = .024`; `p < .001` is accepted for very small values). A bare "p < .05" or "significant" hides what was found.
  - Each test that answers a research question has an effect size. A missing confidence interval around it is no fault at HCI venues, so mention it at most as an optional addition.
  - The paper says why its tests fit. An assumption check needs a clause only where it decided the choice of test. Never ask for a list of assumption statistics.
  - For how much statistical detail a paper should carry, follow `<SKILL_BASE_DIR>/../../references/statistics/reporting-rules.md`. Flag detail beyond it as a possible cut, and flag only what falls short of it as a fault.
  - Several tests of one question are corrected for multiple comparisons, and the correction is named.
  - Exclusions are stated with their reasons, and the final N is given for each analysis.
  - Error bars in figures are defined (SD, SE, or 95% CI) in the caption or text.
- **Qualitative results** (qualitative study, qualitative strand):
  - The paper says how themes were developed, beyond naming the method.
  - Quotes carry participant ids (P3, P11), and the quotes come from a spread of participants.
  - Counts are used with care. "Most participants" or "8 of 12" can support a claim of prevalence, but in reflexive TA a count is no measure of a theme's importance, and the paper should not imply it is.
- **Artifact results** (artifact or system with an evaluation):
  - The evaluation fits the claim. A usability study supports a usability claim, and a claim of better outcomes needs a comparison.
  - A baseline is present and fair, and the paper says why it was chosen.
- **Literature review results:** counts from records found to records included, matching the flow diagram of the named reporting guideline.

### Discussion and Implications

- **Is the discussion substantive or formulaic?** A thin discussion that merely restates results is a rejection signal.
- **Are implications grounded in the paper's own findings?** This is critical. Design implications that are not traceable to the empirical findings of this specific paper are a common and serious reviewer complaint. For each implication, check whether the data in this paper actually supports it.
- **Are limitations genuine or checkbox?** Shallow limitations sections written to satisfy a perceived requirement rather than genuinely engaging with what the work cannot claim.
- **Does the paper address both technical and human/social dimensions?** Papers that solve only a technical problem without considering the human context get flagged in HCI.

### Literature Contextualization

- **Is the problem sufficiently contextualized?** Insufficient literature review is the #1 desk rejection reason at CHI (ADR-Context).
- **Are there obvious blind spots?** If scholark-1 is available, run targeted searches for key claims that seem under-cited. If not, flag areas where the literature coverage seems thin based on the claims being made.
- **Suggest `/scholark:literature-blind-spots` for a deep literature gap analysis** if issues are found here.

### Presentation

- **Are figures informative?** Hold every plot against `<SKILL_BASE_DIR>/../../references/visualization/figure-rules.md` as well (the `figure-design` skill in Review mode does this in full). Figures with captions like "A screenshot" without explaining significance. Missing confidence intervals or error bars in quantitative figures. Missing axis labels or units.
- **Is the writing accessible to an international audience?** Regional colloquialisms, jargon, or overly complex sentence structures that exclude non-native English speakers.
- **First impressions:** Missing references, formatting issues, inconsistent terminology. These signal carelessness and color the entire review.

#### Machine-sounding prose

Reviewers increasingly read stock phrasing as a sign of generated or careless text, and it costs the paper trust. Read `../../references/writing/ai-patterns.md` and check the draft against its patterns.

- Name each pattern found, and quote one or two passages that show it, with their location.
- Rate it **minor revision** when it appears in one place, and **major revision** when it recurs across sections.
- Point to `/scholark:prose-tighten` for the rewrite. This review names the patterns and leaves the rewriting to that skill.

### Submission Compliance

These issues lie outside the science, and each one can sink an otherwise strong paper at the desk or in review.

- **Generative AI disclosure.** ACM policy permits generative AI in producing a submission but requires full disclosure of what was created with it (text, figures, code, data), typically in the acknowledgments; AI tools cannot be listed as authors. If the conversation or the draft suggests AI-assisted writing or analysis (including Scholark itself), check that the disclosure exists and matches the actual use. Policies differ across publishers and change; prompt the user to re-read the target venue's current policy rather than assuming.
- **Anonymization (for anonymous review venues).** Self-citations phrased as "in our previous work \cite{...}" instead of third person; acknowledgments, funding, or ethics-approval numbers that identify the institution; links to repositories, OSF projects, or videos whose URLs or metadata deanonymize the authors. Flag each concrete leak with its location.
- **Figure and document accessibility.** CHI and other ACM venues expect accessible submissions. Figures need meaningful alt text, information must not be encoded by color alone, color palettes should be color-blind-safe, and tables should be real tables rather than images. Flag figures whose caption or alt text a screen-reader user could not use to understand the finding.

## Step 3: Report

Present the review in this structure:

### Strengths
What the paper does well. Be specific, since this tells the user what NOT to change. Reviewers note strengths too.

### Issues Found
For each issue:
```
**[Issue name]** (severity: likely reject / major revision / minor revision)
Where: [Section or page where the issue appears]
What: [Specific description of the problem, quoting the paper if possible]
Why it matters: [What a reviewer would say about this]
How to fix: [Concrete, actionable suggestion]
```

Order by severity, likely reject issues first.

### Verdict
- Issues found: X (Y likely reject, Z major revision, W minor revision)
- **Overall assessment:** [Strong submission / Needs revision on N areas / Significant structural issues to address]
- **Biggest risk:** [The single issue most likely to cause rejection]

### Suggested Next Steps
Point to relevant skills:
- `/scholark:literature-blind-spots` if literature gaps were found
- `/scholark:study-validator` if methodology gaps were found
- `/scholark:analysis-plan` if analysis issues were found
- `/scholark:prose-tighten` if machine-sounding prose was found

## Rules

- **Read the whole paper before judging.** Don't flag something in the introduction that gets resolved later.
- **Be a constructive Reviewer 2.** Direct and honest, but every critique gets a concrete fix. The goal is to strengthen the paper, and every critique serves that goal.
- **Don't invent problems.** If a section is solid, say so and move on. Not every paper has every issue.
- **Quote the paper.** When flagging an issue, point to the specific passage. "The discussion is weak" is not useful. "The discussion restates that 'participants preferred condition A' but doesn't explain why or what this means for design" is useful.
- **Distinguish fixable from fatal.** A missing positionality statement is fixable. A fundamental confound in the study design is potentially fatal. Rate accordingly.
- **Don't flag style preferences.** This is not about your preferred writing style. Focus on issues that would cause rejection. The patterns in `ai-patterns.md` count as such an issue, since reviewers react to them.
- **Ground your review in what top HCI venues actually expect.** Generic academic writing advice is no substitute.

## Citation Accuracy

If the review touches references, follow the scholark Citation Accuracy policy in `../../CITATION-ACCURACY.md` (at the scholark plugin root). Run its pre-output checklist before emitting the review. The core rules: copy metadata verbatim, never expand initials, never reconcile conflicting name strings across sources, re-verify any subagent-supplied citation via `fetch_paper_details`, and flag rather than fill when fields are partial or ambiguous. The user is always the final authority on citation accuracy.

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | paper-review | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date, so that log lines from previous sessions stay readable later.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the user. Leave `.gitignore` alone, since it is a tracked file that reaches co-authors. When that write is refused, give the user the line to add by hand and go on.

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection. It records what was run, on what, and what came out.

---
name: paper-review
description: Review an HCI paper draft for common rejection patterns before submission. Accepts .tex (expected) or .md (fallback). Use when the user says "review my paper", "what would reviewers say", "check my draft", "is this ready to submit", or "pre-submission review".
---

# Paper Review

Review an HCI paper draft against the most common reasons papers get rejected from top venues (CHI, CSCW, UIST, DIS, TOCHI, IJHCS). This is not copyediting — it is a structural and argumentative review focused on the issues that sink papers in peer review.

> **Works best with [Scholark-1](https://github.com/SHosio/scholark-1) MCP.** If scholark-1 tools are available, the review can verify claims against published literature. If not, the review focuses on structural and argumentative issues. Check for scholark-1 availability and inform the user either way.

## Step 1: Read the Paper

Read the user's draft file (`.tex` is the expected format; `.md` is acceptable as a fallback). Read it fully before making any judgments. Map the paper's structure: introduction, related work, methods, results, discussion, conclusion.

## Step 2: Review Against Common Rejection Patterns

Check each of the following. For every issue found, be specific — quote the problematic passage or point to the exact section. Don't flag issues that aren't there.

### Contribution Clarity

- **Is the contribution stated sharply in the introduction?** Not buried, not vague, not just "we present a study of X." Can you state the contribution in one sentence after reading the intro? If you can't, a reviewer can't.
- **What type of contribution is this?** (empirical, artifact, methodological, theoretical, dataset, survey, opinion, replication). Is the paper clear about this? Papers that don't know what they are get rejected.
- **Is the contribution proportional to the paper length?** A thin contribution stretched across many pages is a top rejection reason (CHI ADR-Contribution).
- **Why now?** Does the introduction establish timeliness — why this research matters at this moment? If missing, reviewers assume the work repeats what's known.

### Delta to Prior Art

- **Is the gap between this work and prior art explicitly stated?** Not implied, not left for the reader to infer. The paper should say clearly: "Prior work has done X, but not Y. We do Y."
- **Is the related work engaged with critically, or just listed?** A related work section that merely summarizes prior papers without analyzing how they relate to, contrast with, or build upon each other is a red flag.
- **Does the paper cite its own prior work transparently?** Failing to position one's own closely related publications is a desk rejection criterion.

### Research Questions and Answers

- **Are research questions clearly stated?** Where in the paper?
- **Are the research questions actually answered?** Go through each RQ and check whether the results and discussion explicitly address it. This is one of the most common reviewer complaints — RQs set up in the introduction that are never clearly resolved.
- **Do the answers match the RQs?** If RQ1 asks "how do users perceive X?" but the results only report task completion times, there's a mismatch.

### Claims-Evidence Alignment

- **Do claims match what was actually measured?** If the paper claims the system "improved learning" but only measured engagement or preference, that's overclaiming. Claims must be precisely calibrated to what the evaluation measured.
- **Are qualitative findings generalized beyond their scope?** E.g., treating 12 interviews as representative of a population.
- **Are there internal contradictions?** Results that conflict with each other within the paper, or interpretations that don't logically follow from the data.

### Methodology Transparency

- **Could another researcher replicate the study from this description?** Check for: counterbalancing details, recruitment procedures, exact measures used, analysis steps, task descriptions.
- **Are design rationale choices explained?** Not just what was designed, but why. Why these conditions? Why this measure? Why this population?
- **For qualitative work:** Is the analytical approach clearly described? Scoping reviews of thematic analysis at CHI repeatedly find that a large share of papers do not describe how themes were developed (see "Using Thematic Analysis in Healthcare HCI at CHI: A Scoping Review", CHI 2023, DOI: 10.1145/3544548.3581203, and "Towards Better Reflexive Thematic Analysis in HCI: A Scoping Review of Practice at CHI", CHI 2026, DOI: 10.1145/3772318.3790417). Is the method used consistently with its epistemological commitments? (E.g., don't claim reflexive TA and then report inter-rater reliability.)

### Discussion and Implications

- **Is the discussion substantive or formulaic?** A thin discussion that merely restates results is a rejection signal.
- **Are implications grounded in the paper's own findings?** This is critical — design implications that are not traceable to the empirical findings of this specific paper are a common and serious reviewer complaint. For each implication, check: does the data in this paper actually support this?
- **Are limitations genuine or checkbox?** Shallow limitations sections written to satisfy a perceived requirement rather than genuinely engaging with what the work cannot claim.
- **Does the paper address both technical and human/social dimensions?** Papers that solve only a technical problem without considering the human context get flagged in HCI.

### Literature Contextualization

- **Is the problem sufficiently contextualized?** Insufficient literature review is the #1 desk rejection reason at CHI (ADR-Context).
- **Are there obvious blind spots?** If scholark-1 is available, run targeted searches for key claims that seem under-cited. If not, flag areas where the literature coverage seems thin based on the claims being made.
- **Suggest `/scholark:literature-blind-spots` for a deep literature gap analysis** if issues are found here.

### Presentation

- **Are figures informative?** Figures with captions like "A screenshot" without explaining significance. Missing confidence intervals or error bars in quantitative figures. Missing axis labels or units.
- **Is the writing accessible to an international audience?** Regional colloquialisms, jargon, or overly complex sentence structures that exclude non-native English speakers.
- **First impressions:** Missing references, formatting issues, inconsistent terminology. These signal carelessness and color the entire review.

### Submission Compliance

These are not scientific issues, but each one can sink an otherwise strong paper at the desk or in review.

- **Generative AI disclosure.** ACM policy permits generative AI in producing a submission but requires full disclosure of what was created with it (text, figures, code, data), typically in the acknowledgments; AI tools cannot be listed as authors. If the conversation or the draft suggests AI-assisted writing or analysis (including Scholark itself), check that the disclosure exists and matches the actual use. Policies differ across publishers and change; prompt the user to re-read the target venue's current policy rather than assuming.
- **Anonymization (for anonymous review venues).** Self-citations phrased as "in our previous work \cite{...}" instead of third person; acknowledgments, funding, or ethics-approval numbers that identify the institution; links to repositories, OSF projects, or videos whose URLs or metadata deanonymize the authors. Flag each concrete leak with its location.
- **Figure and document accessibility.** CHI and other ACM venues expect accessible submissions: figures need meaningful alt text, information must not be encoded by color alone, color palettes should be color-blind-safe, and tables should be real tables rather than images. Flag figures whose caption or alt text a screen-reader user could not use to understand the finding.

## Step 3: Report

Present the review in this structure:

### Strengths
What the paper does well. Be specific — this helps the user know what NOT to change. Reviewers note strengths too.

### Issues Found
For each issue:
```
**[Issue name]** (severity: likely reject / major revision / minor revision)
Where: [Section or page where the issue appears]
What: [Specific description of the problem — quote the paper if possible]
Why it matters: [What a reviewer would say about this]
How to fix: [Concrete, actionable suggestion]
```

Order by severity — likely reject issues first.

### Verdict
- Issues found: X (Y likely reject, Z major revision, W minor revision)
- **Overall assessment:** [Strong submission / Needs revision on N areas / Significant structural issues to address]
- **Biggest risk:** [The single issue most likely to cause rejection]

### Suggested Next Steps
Point to relevant skills:
- `/scholark:literature-blind-spots` if literature gaps were found
- `/scholark:study-validator` if methodology gaps were found
- `/scholark:analysis-plan` if analysis issues were found

## Rules

- **Read the whole paper before judging.** Don't flag something in the introduction that gets resolved later.
- **Be a constructive Reviewer 2.** Direct and honest, but every critique gets a concrete fix. The goal is to strengthen the paper, not tear it down.
- **Don't invent problems.** If a section is solid, say so and move on. Not every paper has every issue.
- **Quote the paper.** When flagging an issue, point to the specific passage. "The discussion is weak" is not useful. "The discussion restates that 'participants preferred condition A' but doesn't explain why or what this means for design" is useful.
- **Distinguish fixable from fatal.** A missing positionality statement is fixable. A fundamental confound in the study design is potentially fatal. Rate accordingly.
- **Don't flag style preferences.** This is not about your preferred writing style. Focus on issues that would cause rejection.
- **Ground your review in what top HCI venues actually expect.** Not generic academic writing advice.

## Citation Accuracy

If the review touches references, follow the scholark Citation Accuracy policy in `../../CITATION-ACCURACY.md` (at the scholark plugin root). Run its pre-output checklist before emitting the review. The core rules: copy metadata verbatim, never expand initials, never reconcile conflicting name strings across sources, re-verify any subagent-supplied citation via `fetch_paper_details`, and flag rather than fill when fields are partial or ambiguous. The user is always the final authority on citation accuracy.

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | paper-review | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date — log lines from previous sessions must remain readable later.

**On first write to `.scholark/`:** create the folder and append `.scholark/` to the project's `.gitignore` with a short comment noting it was added by Scholark (only if `.gitignore` exists and the entry is not already there).

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection: what was run, on what, what came out.

---
name: study-validator
description: Run a completeness check on a study design. Flags missing elements that reviewers would catch. Use when the user says "check my study design", "is anything missing", "validate this", "review my design", or "what would a reviewer say". Checks each of six study kinds (controlled experiment, survey study, qualitative study, artifact or system with an evaluation, mixed methods, literature review) against the items that fit it.
---

# Study Validator

Run a systematic completeness check on the user's study design. Flag what's missing, explain why it matters, and suggest how to address each gap.

## How to Work

Review the conversation history (or a provided document) for the current study design.

**Settle the study kind first.** The checklist differs by kind, and checking a qualitative study for counterbalancing or power produces false gaps. The six kinds are controlled experiment, survey study, qualitative study (interviews, observation, diaries), artifact or system with an evaluation, mixed methods, and literature review. Infer the kind from the design, say it back in one line ("Checking this as a mixed-methods study, with a survey strand and an interview strand."), and let the user correct it before going on. For mixed methods, each strand gets the items of its own kind.

Each checklist group below opens with an **Applies to** line, and every item in the group shares it unless the item names its own kinds in brackets. Check only the items that apply to this study kind and skip the rest. "Quantitative strand" and "qualitative strand" mean the two parts of a mixed-methods study.

For each gap found:

1. **Name the gap.** Say what is missing.
2. **Explain why it matters.** Say what goes wrong without it (reviewer rejection, unreliable results, wasted time).
3. **Suggest how to fix it.** Give concrete, actionable steps.

## Checklist

### Core Design
**Applies to:** every study kind.
- [ ] **Contribution type.** Has the user articulated what type of contribution this work makes (empirical, artifact, methodological, theoretical, etc.)? Most strong papers combine types. If unclear, flag it, since a paper without a clear contribution type struggles in review.
- [ ] **Research question(s).** Is there a clear, specific RQ that the study can answer, beyond a topic area?
- [ ] **Hypotheses** [controlled experiment, survey study that tests relationships, quantitative strand]. Are predictions stated? Directional or non-directional? If exploratory, is that stated?
- [ ] **IV specification** [controlled experiment, quantitative strand]. All independent variables named with levels clearly defined.
- [ ] **DV specification** [controlled experiment, survey study, artifact, quantitative strand]. All dependent variables named with exact measurement method. For a survey, the constructs and the validated scales that measure them.
- [ ] **Design type** [controlled experiment, quantitative strand, artifact with a comparison]. Between, within or mixed, stated with the rationale for the choice.

### Experimental Rigor
**Applies to:** controlled experiment, quantitative strand.
- [ ] **Counterbalancing.** For within-subjects, the scheme is specified (Latin square, full, randomized) and N is compatible with it.
- [ ] **Control/baseline condition.** What are participants compared against? Is it the right comparison?
- [ ] **Sample size justification.** An a priori power analysis with the effect size source cited (comparable studies or CHI field distributions, never Cohen's generic benchmarks or a pilot's effect size). If N is fixed, a sensitivity analysis instead.
- [ ] **Task design.** Are tasks representative? Enough tasks to avoid ceiling and floor effects? Practice trials?

### Survey
**Applies to:** survey study.
- [ ] **Sampling frame.** Who could be reached, through which channel, and who that leaves out.
- [ ] **Sample size justification.** A power analysis for each planned test of a relationship, or a precision target for estimates.
- [ ] **Instrument.** Validated scales where they exist, pretesting of new items, and attention checks with a stated rule for failing them.

### Qualitative
**Applies to:** qualitative study, qualitative strand, and an artifact evaluation that uses interviews or observation. Never flag a missing power analysis here, because power does not apply to qualitative sampling.
- [ ] **Sampling rationale.** Information power (Malterud, Siersma & Guassora, 2016), saturation where the method supports it (Braun & Clarke reject saturation for reflexive TA), or a transparent pragmatic rationale, stated before data collection. A study with no sampling rationale at all has a gap.
- [ ] **Interview or observation guide.** A draft guide exists, its questions trace back to the research questions, and it will be piloted.
- [ ] **Analysis method and rigour criteria.** The method is named, and its rigour criteria match it (inter-rater reliability for codebook and content approaches, reflexivity practices and never IRR for reflexive TA, constant comparison and theoretical sampling for grounded theory).
- [ ] **Researcher positionality.** A positionality statement is planned, which top HCI venues increasingly expect for interpretive work. This also applies to participatory or community-based work of any kind.

### Artifact Evaluation
**Applies to:** artifact or system with an evaluation.
- [ ] **Evaluation fits the claim.** The evaluation measures what the paper will claim the artifact does. A usability study supports a usability claim, and a claim of better outcomes needs a comparison.
- [ ] **Baseline.** The artifact is compared against the state of the art, current practice, or an ablated version, with the choice justified.
- [ ] **Implementation detail.** Enough is planned for the paper that another team could rebuild it (architecture, key algorithms and parameters, models and versions, hardware, and what will be released).

### Literature Review Protocol
**Applies to:** literature review.
- [ ] **Search strategy.** Databases, exact query strings, date range and any snowballing.
- [ ] **Inclusion and exclusion criteria.** Stated before screening.
- [ ] **Screening.** Stages, number of screeners, how disagreements are resolved, and an agreement measure if two people screen.
- [ ] **Reporting guideline.** PRISMA 2020, PRISMA-ScR for a scoping review, or another named guideline, with a flow diagram from records found to records included.

### Procedure
**Applies to:** every study kind except literature review.
- [ ] **Participant criteria.** Inclusion and exclusion criteria, and the demographics to collect.
- [ ] **Session walkthrough.** A step-by-step procedure a research assistant could follow.
- [ ] **Training phase** [controlled experiment, artifact, quantitative strand]. How are participants introduced to conditions? Equal training across conditions?
- [ ] **Data collection timing.** When are questionnaires administered or interviews held? Pre, post or during?
- [ ] **Session duration.** Realistic? Fatigue a concern?

### Analysis
**Applies to:** controlled experiment, survey study, quantitative strand, and an artifact evaluation with quantitative measures.
- [ ] **Analysis plan per DV.** Specific test named for each dependent variable.
- [ ] **Assumption checks.** What to check and what to do if violated.
- [ ] **Post-hoc strategy.** If using 3+ levels, which post-hoc correction?
- [ ] **Effect size measures.** Which ones and why.
- [ ] **Exclusion and outlier rules.** Participant- and trial-level exclusion criteria stated with exact thresholds, before data collection. "Careless participants will be removed" is too vague to count as a rule.
- [ ] **Missing data handling.** Expected missingness and the strategy for it (complete-case, imputation, or a model that tolerates it). Which N each analysis will report.
- [ ] **Stopping rule.** When data collection ends (fixed N, time window, or pre-specified sequential design). No optional stopping based on peeking at results.
- [ ] **Exploratory vs. confirmatory.** Clear distinction between pre-registered and exploratory analyses.

### Ethics & Reporting
**Applies to:** every study kind except literature review, unless an item says otherwise.
- [ ] **Informed consent.** Procedure described.
- [ ] **Deception & debriefing.** If applicable, debriefing plan specified.
- [ ] **Data handling.** Anonymization, storage, retention policy.
- [ ] **Compensation.** Participant payment or credit.
- [ ] **Limitations** [every study kind]. Known threats to validity acknowledged.
- [ ] **Pilot study.** Plan for piloting before full data collection.

### Accessibility & Inclusivity
**Applies to:** every study kind except literature review.
- [ ] **Participant diversity.** Has the study considered who is included and who is excluded? Does the participant pool risk being limited to WEIRD populations without justification?
- [ ] **Who benefits, who doesn't.** Can the user articulate who benefits from this work and who might not? Are there populations who are affected but not represented in the study?

### Literature & Contribution Positioning
**Applies to:** every study kind.
- [ ] **Literature contextualization.** Has the user situated their work within existing HCI scholarship? Insufficient literature review is the most common reason for desk rejection at CHI (ADR-Context). If working from a draft, check that claims are supported by cited prior work.
- [ ] **Contribution clarity.** Can the contribution be stated in one sentence? Is it proportional to the paper length? A disproportionately small contribution is the second most common desk rejection reason (ADR-Contribution).
- [ ] **Delta to prior art.** Is it clear what this work adds beyond what already exists? If working with a paper draft, check that the gap between this work and prior art is explicitly stated.

### Open Science & Transparency
**Applies to:** every study kind, unless an item says otherwise.
- [ ] **Pre-registration** [controlled experiment, survey study, quantitative strand]. Has the user considered pre-registering the study? It is optional, and most published CHI/CSCW papers do not pre-register. Flag as **minor** at most, and only if the study makes strong confirmatory claims.
- [ ] **Data and materials sharing.** Plan for sharing data, code, instruments, or study materials? Even if not possible (e.g., sensitive qualitative data), acknowledging the decision matters.
- [ ] **Reporting transparency** [controlled experiment, survey study, quantitative strand]. Will the analysis report effect sizes with confidence intervals alongside p-values?

## Output Format

Open with the study kind in one line, then present results in three sections:

### What's Solid
Briefly acknowledge the strong elements. Don't skip this, since it tells the user what NOT to change.

### Gaps Found
For each gap, use:
```
**[Gap name]** (severity: critical / important / minor)
Why it matters: [1-2 sentences]
How to fix: [Concrete suggestion]
```

Order by severity, critical first.

### Summary
Count only the items that apply to this study kind. A skipped item is neither passed nor a gap.
- Study kind: [kind]
- Items checked: X
- Passed: X
- Gaps found: X (Y critical, Z important, W minor)
- Skipped as not applicable: [the skipped groups and bracketed items, in one line]
- Overall readiness: [Ready for piloting / Needs work on N areas / Major gaps to address]

## Rules

- **Check everything that applies.** Don't skip an applicable item because it seems obvious, and never raise a gap from an item that does not fit the study kind.
- **Severity matters.** A missing pilot plan is minor. A confounded IV is critical. Rate accurately.
- **Don't invent problems.** If the design is solid on a dimension, say so and move on.
- **Be constructive.** Every gap gets a concrete suggestion along with the flag.
- **Suggest next steps.** If gaps are found, point to which skill can help (e.g., "Use `/scholark:analysis-plan` to specify the missing analysis details").

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | study-validator | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date, so that log lines from previous sessions stay readable later.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the user. Leave `.gitignore` alone, since it is a tracked file that reaches co-authors. When that write is refused, give the user the line to add by hand and go on.

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection. It records what was run, on what, and what came out.

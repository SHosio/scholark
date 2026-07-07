---
name: study-validator
description: Run a completeness check on a study design. Flags missing elements that reviewers would catch. Use when the user says "check my study design", "is anything missing", "validate this", "review my design", or "what would a reviewer say".
---

# Study Validator

Run a systematic completeness check on the user's study design. Flag what's missing, explain why it matters, and suggest how to address each gap.

## How to Work

Review the conversation history (or a provided document) for the current study design. Check each item below. For each gap found:

1. **Name the gap** — what's missing
2. **Explain why it matters** — what goes wrong without it (reviewer rejection, unreliable results, wasted time)
3. **Suggest how to fix it** — concrete, actionable steps

## Checklist

### Core Design
- [ ] **Contribution type** — Has the user articulated what type of contribution this work makes (empirical, artifact, methodological, theoretical, etc.)? Most strong papers combine types. If unclear, flag it — a paper without a clear contribution type will struggle in review.
- [ ] **Research question(s)** — Is there a clear, specific RQ? Not just a topic area, but a testable question.
- [ ] **Hypotheses** — Are predictions stated? Directional or non-directional? If exploratory, is that stated?
- [ ] **IV specification** — All independent variables named with levels clearly defined.
- [ ] **DV specification** — All dependent variables named with exact measurement method.
- [ ] **Design type** — Between/within/mixed stated with rationale for the choice.

### Rigor
- [ ] **Counterbalancing** — For within-subjects: scheme specified (Latin square, full, randomized). N compatible with scheme.
- [ ] **Control/baseline condition** — What are participants compared against? Is it the right comparison?
- [ ] **Sample size justification** — For quantitative strands: a priori power analysis with the effect size source cited (comparable studies or CHI field distributions, not Cohen's generic benchmarks, and never a pilot's effect size). For qualitative strands: an information power or saturation rationale appropriate to the method (Braun & Clarke reject saturation for reflexive TA). A qual-only study with no power analysis is fine; a qual-only study with no sampling rationale at all is a gap.
- [ ] **Participant criteria** — Inclusion/exclusion criteria. Demographics to collect.
- [ ] **Task design** — Are tasks representative? Enough tasks to avoid ceiling/floor? Practice trials?

### Procedure
- [ ] **Session walkthrough** — Step-by-step procedure a research assistant could follow.
- [ ] **Training phase** — How are participants introduced to conditions? Equal training across conditions?
- [ ] **Data collection timing** — When are questionnaires administered? Pre/post/during?
- [ ] **Session duration** — Realistic? Fatigue a concern?

### Analysis
- [ ] **Analysis plan per DV** — Specific test named for each dependent variable.
- [ ] **Assumption checks** — What to check and what to do if violated.
- [ ] **Post-hoc strategy** — If using 3+ levels, which post-hoc correction?
- [ ] **Effect size measures** — Which ones and why.
- [ ] **Exclusion and outlier rules** — Participant- and trial-level exclusion criteria stated with exact thresholds, before data collection. "Careless participants will be removed" is not a rule.
- [ ] **Missing data handling** — Expected missingness and the strategy for it (complete-case, imputation, or a model that tolerates it). Which N each analysis will report.
- [ ] **Stopping rule** — When data collection ends (fixed N, time window, or pre-specified sequential design). No optional stopping based on peeking at results.
- [ ] **Qualitative method** — If mixed methods: coding approach and rigor criteria appropriate to that method (inter-rater reliability for codebook/content approaches; reflexivity practices, never IRR, for reflexive TA; saturation assessment for grounded theory).
- [ ] **Exploratory vs. confirmatory** — Clear distinction between pre-registered and exploratory analyses.

### Ethics & Reporting
- [ ] **Informed consent** — Procedure described.
- [ ] **Deception & debriefing** — If applicable, debriefing plan specified.
- [ ] **Data handling** — Anonymization, storage, retention policy.
- [ ] **Compensation** — Participant payment or credit.
- [ ] **Limitations** — Known threats to validity acknowledged.
- [ ] **Pilot study** — Plan for piloting before full data collection.
- [ ] **Researcher positionality** — For qualitative, mixed-methods, or community-based work: has the user considered a positionality statement? This is increasingly expected at top HCI venues.

### Accessibility & Inclusivity
- [ ] **Participant diversity** — Has the study considered who is included and who is excluded? Does the participant pool risk being limited to WEIRD populations without justification?
- [ ] **Who benefits, who doesn't** — Can the user articulate who benefits from this work and who might not? Are there populations who are affected but not represented in the study?

### Literature & Contribution Positioning
- [ ] **Literature contextualization** — Has the user situated their work within existing HCI scholarship? Insufficient literature review is the most common reason for desk rejection at CHI (ADR-Context). If working from a draft, check that claims are supported by cited prior work.
- [ ] **Contribution clarity** — Can the contribution be stated in one sentence? Is it proportional to the paper length? A disproportionately small contribution is the second most common desk rejection reason (ADR-Contribution).
- [ ] **Delta to prior art** — Is it clear what this work adds beyond what already exists? If working with a paper draft, check that the gap between this work and prior art is explicitly stated.

### Open Science & Transparency
- [ ] **Pre-registration** — Has the user considered pre-registering the study? Not mandatory — the vast majority of published CHI/CSCW papers do not pre-register. Flag as **minor** at most. Only mention if the study makes strong confirmatory claims.
- [ ] **Data and materials sharing** — Plan for sharing data, code, instruments, or study materials? Even if not possible (e.g., sensitive qualitative data), acknowledging the decision matters.
- [ ] **Reporting transparency** — Will the analysis report effect sizes with confidence intervals, not just p-values?

## Output Format

Present results in three sections:

### What's Solid
Briefly acknowledge the strong elements. Don't skip this — it helps the user know what NOT to change.

### Gaps Found
For each gap, use:
```
**[Gap name]** (severity: critical / important / minor)
Why it matters: [1-2 sentences]
How to fix: [Concrete suggestion]
```

Order by severity — critical first.

### Summary
- Total items checked: X
- Passed: X
- Gaps found: X (Y critical, Z important, W minor)
- Overall readiness: [Ready for piloting / Needs work on N areas / Major gaps to address]

## Rules

- **Check everything.** Don't skip items because they seem obvious.
- **Severity matters.** A missing pilot plan is minor. A confounded IV is critical. Rate accurately.
- **Don't invent problems.** If the design is solid on a dimension, say so and move on.
- **Be constructive.** Every gap gets a concrete suggestion, not just a flag.
- **Suggest next steps.** If gaps are found, point to which skill can help (e.g., "Use `/scholark:analysis-plan` to specify the missing analysis details").

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | study-validator | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date — log lines from previous sessions must remain readable later.

**On first write to `.scholark/`:** create the folder and append `.scholark/` to the project's `.gitignore` with a short comment noting it was added by Scholark (only if `.gitignore` exists and the entry is not already there).

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection: what was run, on what, what came out.

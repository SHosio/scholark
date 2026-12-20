---
name: analysis-plan
description: Pre-specify the statistical and qualitative analysis plan for a study, including a priori power analysis and sample size. Use when the user wants to define which tests to run, what assumptions to check, how to handle violations, missing data, or exclusions, or how many participants they need. Triggers on phrases like "analysis plan", "what statistical test", "how should I analyze", "which ANOVA", "power analysis", "sample size", or "plan the analysis".
---

# Analysis Plan

Help the user pre-specify their analysis plan, covering the exact statistical tests, assumption checks, qualitative coding approach, and mixed methods integration strategy. This should be concrete enough to include in a pre-registration or methods section.

## How to Work

Walk through the analysis conversationally, one DV at a time. For each dependent variable, specify the complete analysis pipeline: test → assumptions → violations → post-hocs → effect sizes. Name the test and explain why it's the right one for this design.

## Sample Size and Power (a priori)

Before test selection, pin down the sample size rationale. A plan that names the perfect test for an underpowered study is still a broken plan.

### Hard rule: power numbers come from the script, never from your head

Compute sample size, achieved power, and minimal detectable effects with the bundled helper. Never approximate, never estimate, never reason about noncentral distributions mentally. If the tool isn't available and the user declines to install its dependency, omit the numbers and note the omission, following the same policy as the Flesch diagnostic in `prose-tighten`.

```bash
python3 <SKILL_BASE_DIR>/scripts/power.py --test independent-t --effect 0.5 --alpha 0.05 --power 0.8
python3 <SKILL_BASE_DIR>/scripts/power.py --test one-way-anova --effect 0.25 --groups 3
python3 <SKILL_BASE_DIR>/scripts/power.py --test independent-t --n 30 --solve effect   # sensitivity
```

Supported: `independent-t` (Cohen's d), `paired-t` (Cohen's dz, also one-sample), `one-way-anova` (Cohen's f), `chi-square` (Cohen's w). Output is JSON with per-group and total N, rounded up per group (G*Power convention). `--n` is the size of each group for `independent-t` and `one-way-anova`, and the total sample for `paired-t` and `chi-square`. For designs the script does not cover (mixed factorial, linear mixed models), recommend G*Power for classical designs or simulation-based power analysis (e.g., the `simr` R package) for mixed models, and have the user report the parameters they used. Do not fill the gap with invented numbers.

**First-run dependency check.** Verify `statsmodels` is importable (`python3 -c "import statsmodels"`). If not, ask the user whether to install it (`python3 -m pip install statsmodels`) or skip the computation. Skipping is fine. Fabricating numbers never is.

### Where the expected effect size comes from

- **Comparable published studies** in the same task and measure family. This is the default source.
- **Field-specific distributions.** For interpreting and choosing plausible effect sizes at CHI, point the user to Ortloff et al. (2025) "Small, Medium, Large? A Meta-Study of Effect Sizes at CHI" (DOI: 10.1145/3706598.3713671), which reports effect size distributions across 12 CHI research fields from 1692 papers. Prefer these over Cohen's generic benchmarks.
- **Not from a pilot study.** Effect size estimates from small pilots are extremely noisy, and powering a study on them systematically produces underpowered designs (Albers & Lakens, 2018, "When power analyses based on pilot data are biased"). Pilots are for procedure and instrument checks, never for effect size estimation.
- **Sensitivity analysis when N is fixed.** If the sample size is set by resources (a class, a patient pool), flip the question: given this N, what is the minimal detectable effect (`--solve effect`), and is an effect of that size still worth studying?

Never plan around post hoc "observed power" computed from collected data. It is a transformation of the p-value and adds no information.

## Quantitative Analysis

For each dependent variable, cover:

### Test Selection
- Match the test to the design:
  - **One IV, two levels, between:** Independent samples t-test (or Mann-Whitney U)
  - **One IV, two levels, within:** Paired samples t-test (or Wilcoxon signed-rank)
  - **One IV, 3+ levels, between:** One-way ANOVA (or Kruskal-Wallis)
  - **One IV, 3+ levels, within:** Repeated-measures ANOVA (or Friedman)
  - **Two+ IVs, mixed:** Mixed-design ANOVA (or aligned rank transform, ART). ART (Wobbrock et al., 2011) is widely used in HCI for nonparametric factorial analyses. Use it when assumptions of normality or homogeneity are violated in factorial designs. It ranks the data in a way that preserves interaction effects, unlike simpler rank transforms.
  - **Continuous predictors:** Linear regression, linear mixed models
  - **Repeated measures with unbalanced data, trial-level data, or crossed random factors:** Linear mixed models (LMMs) with participants as a random effect (random intercepts at minimum; justify the random-effects structure). Much of quantitative HCI has moved from RM-ANOVA to LMMs because they handle missing observations, per-trial data, and continuous covariates without averaging away variance. If stimuli or tasks are sampled from a larger population (e.g., 8 tasks standing in for "tasks in general"), consider crossed random effects for items too, otherwise generalization claims are limited to those exact items. For non-normal DVs (counts, binary outcomes), generalized linear mixed models (GLMMs). Report how the model was specified and how convergence issues will be handled (e.g., simplify the random-effects structure in a pre-stated order).
  - **Count/categorical DV:** Chi-square, logistic regression, Poisson regression
  - **Likert-scale data:** Discuss the parametric vs. non-parametric debate. Ordinal (cumulative link) regression is the robust alternative; with repeated measures, a cumulative link mixed model (CLMM, e.g., R's `ordinal::clmm`). Treating single Likert items as interval data is the common reviewer complaint; multi-item validated scales averaged into a score are more defensible as interval.
- Explain why this test matches the design structure

### Claims of "No Difference" (equivalence testing)

A non-significant p-value is not evidence of equivalence, and reviewers increasingly flag "there was no difference between conditions" backed only by p > .05. If the research question is that two conditions perform *similarly* (e.g., "the accessible version is no worse than the original"), pre-specify an equivalence test:

- **TOST (two one-sided tests)** with explicit equivalence bounds. The bounds are the smallest effect size the user would still consider meaningful, justified the same way as the expected effect size above.
- Lakens (2017) "Equivalence Tests: A Practical Primer" is the standard reference; the `TOSTER` R package implements it.
- If the user cannot articulate equivalence bounds, the honest phrasing in the paper is "we found no evidence of a difference", never "the conditions were equivalent".

### Assumption Checks
- **Normality:** Shapiro-Wilk test, Q-Q plots. What to do if violated (transform, use non-parametric alternative, note robustness for large N)
- **Homogeneity of variance:** Levene's test. Welch's correction if violated
- **Sphericity (within-subjects):** Mauchly's test. Greenhouse-Geisser or Huynh-Feldt correction if violated
- **Independence:** A design-level check, with no statistical test

### Post-hoc Tests
- When needed (omnibus test significant with 3+ levels)
- Which method: Bonferroni (conservative), Tukey HSD (balanced), Holm (step-down), Games-Howell (unequal variance)
- Pairwise comparisons with adjusted p-values

### Effect Sizes
- **t-tests:** Cohen's d
- **ANOVA:** Partial eta-squared or generalized eta-squared
- **Chi-square:** Cramér's V
- **Regression:** R², adjusted R²
- **Compute an effect size and its confidence interval for every test.** The analysis keeps both. How much of that reaches the paper is a separate question, covered under "What goes in the paper" below.
- **Avoid relying on Cohen's generic benchmarks** (small=0.2/0.01, medium=0.5/0.06, large=0.8/0.14). These are rules of thumb that don't map well to HCI-specific domains. Instead, derive expected effect sizes from comparable published studies. If the user needs domain-specific benchmarks, point them to Ortloff et al. (2025) "Small, Medium, Large? A Meta-Study of Effect Sizes at CHI."

### Multiple Comparisons
- If testing multiple DVs: how to handle family-wise error rate
- Bonferroni correction across DVs vs. treating each DV as independent analysis
- Pre-registered vs. exploratory distinction

## Data Handling Rules (pre-specify before seeing the data)

Every pre-registration template (OSF, AsPredicted) requires these three, and vague exclusion rules are the classic backdoor to p-hacking. An analysis plan without them is not pre-registration-ready, whatever else it covers.

### Exclusion criteria and outliers
- **Participant-level exclusions:** exact rules, decided now. Failed attention checks (how many?), completion time below a threshold, self-reported non-compliance, technical failures. State the rule and the threshold. "Obviously careless participants will be removed" is too vague to count as a rule.
- **Trial/observation-level exclusions:** e.g., "trials with completion time > 3 SD from the participant's mean" or "below 200 ms". Name the method (SD cutoff, MAD, IQR) and whether excluded trials are dropped or winsorized.
- **Report both ways if in doubt.** If an exclusion rule is debatable, plan to run the analysis with and without the exclusion. The paper reports the second run only when it changes the conclusion.
- **Exclusions must be reported in the paper**, saying how many were excluded and under which rule.

### Missing data
- How much missingness is expected, and from what (dropout, skipped items, sensor/logging failures)?
- **Handling strategy, stated now:** complete-case analysis, mean/mode imputation (rarely defensible), multiple imputation, or a model that tolerates missingness (LMMs handle unbalanced repeated measures natively, which is one more argument for them).
- If a participant's data is partially missing, is the participant excluded, or are the available observations used? Different answers change N per analysis; the plan should say which N each analysis will report.

### Stopping rule
- **When does data collection end?** Fixed N from the power analysis (the default), a fixed time window, or a sequential design.
- **No optional stopping.** Peeking at p-values and collecting "a few more participants" until significance inflates false positives dramatically. If the user wants flexibility about when to stop, pre-specify a sequential analysis with alpha spending (e.g., group-sequential designs; Lakens 2014 covers the practical version) instead of improvising.
- For qualitative strands, the stopping rationale lives in the sampling logic (information power or a saturation assessment); state which one and how it will be documented.

## Qualitative Analysis

If the study includes qualitative data (interviews, open-ended responses, think-aloud protocols):

### Coding Approach

Match the method to the research goals. These are not interchangeable. Each carries different epistemological commitments.

- **Reflexive thematic analysis** (Braun & Clarke, 2006; updated 2019, 2024). The dominant qualitative method in HCI. Inductive or deductive? Semantic or latent? TA is a *family* of methods. Reflexive TA treats themes as constructed through interpretation, so avoid calling them "discovered" or "emergent." Subjectivity is the analytical engine, and the method treats it as a resource.
- **Content analysis.** Lighter-weight, frequency-based approach. Good for systematic categorization of responses (e.g., open-ended survey questions). Less interpretive depth than thematic analysis, but appropriate when the goal is to quantify qualitative patterns rather than deeply interpret meaning.
- **Grounded theory.** Constant comparison, theoretical sampling, saturation. Use it to build theory from data, and pick another method to test an existing framework.
- **Affinity diagramming.** For design-oriented research and collaborative sense-making.

### Rigor

Rigor looks different depending on the qualitative approach:

- **For reflexive TA:** Inter-rater reliability (Cohen's kappa, etc.) is **not appropriate**, as Braun & Clarke's 2024 RTARG guidelines explicitly state. Reflexive TA relies on researcher subjectivity as a resource. Quality is assessed through reflexivity, thick description, and coherence. Coder agreement plays no part. Do not recommend IRR for reflexive TA.
- **For content analysis or codebook TA:** Inter-rater reliability IS appropriate, using Cohen's kappa or Krippendorff's alpha. How many raters? What threshold? (kappa > 0.7 typically acceptable). Codebook development: initial codes → pilot coding → discussion → refined codebook.
- **For grounded theory:** Theoretical saturation. How will you determine when to stop? Document the saturation assessment process.
- **Member checking / triangulation** if applicable. Valuable across methods but not universally required.

### Reporting
- Example quotes with participant identifiers
- Code frequency tables or thematic maps
- Connection between themes and quantitative findings

## Mixed Methods Integration

If combining quantitative and qualitative:

- **Convergent design:** Collect both simultaneously, compare/contrast in interpretation
- **Explanatory sequential:** Quantitative first, then qualitative to explain patterns
- **Exploratory sequential:** Qualitative first, then quantitative to test emerging themes
- **How do they integrate?** Joint display tables, side-by-side comparison, narrative weaving

## Exploratory vs. Confirmatory

- Clearly separate confirmatory analyses (pre-registered hypotheses) from exploratory analyses
- Exploratory findings must be flagged as such in reporting
- Avoid HARKing (Hypothesizing After Results are Known)

## How to End

Summarize the complete analysis plan in a structured format suitable for a pre-registration document or methods section.

**Offer to write a pre-registration draft.** If the user accepts, write it to `.scholark/reports/analysis-plan/<study-slug>-<YYYY-MM-DD-HHMM>.md` in the project root (same report convention as the other skills; on first write to `.scholark/`, follow the setup rules in the session-log section below). Structure the draft around the standard OSF pre-registration fields, filled from the conversation:

1. Study title and authors (leave blank fields explicit, never invent)
2. Research questions and hypotheses (directional/non-directional, confirmatory vs. exploratory)
3. Design (IVs, DVs, design type, counterbalancing)
4. Sampling plan: target N with the power analysis inputs and script output verbatim (test, effect size and its source, alpha, power), recruitment, inclusion/exclusion criteria
5. Analysis plan per DV: test, assumption checks, violation handling, post-hocs, effect sizes with CIs
6. Data handling rules: exclusions, outliers, missing data, stopping rule
7. Qualitative analysis approach and rigor criteria (if applicable)

Mark any field the conversation did not cover as `[NOT YET SPECIFIED]` rather than filling it in. The draft is the user's to finish; a visibly incomplete field is more useful than a plausible invention.

Then suggest:
- `/scholark:study-validator` to check if anything is missing from the overall study design

## What goes in the paper

The plan is strict, and the analysis that follows it runs every check and keeps every number. The paper reports less than the analysis holds. Before you say how a result will be written up, read `<SKILL_BASE_DIR>/../../references/statistics/reporting-rules.md` and follow it. By default a paper gives, for each research question, the descriptives, one named test with its statistic and p, one effect size, and the correction named once. Assumption statistics, confidence intervals around effect sizes, alternative tests and exploratory analyses stay in the analysis unless the user asks for them in the paper.

Tell the user in one line that the plan covers more than the paper will show, and that the rest is ready when a reviewer or a venue asks for it. A pre-registration lists the full plan either way.

## Rules

- **Be specific.** Where a vague plan says "run an ANOVA", write "2x3 mixed-design ANOVA with interface type (3 levels) as between-subjects factor and task type (2 levels) as within-subjects factor, DV = task completion time in seconds."
- **Always specify what to do when assumptions are violated.** This is where most analysis plans fail.
- **Match the test to the data, even when convention says otherwise.** If Likert data is better analyzed with ordinal regression than ANOVA, say so.
- **Don't over-specify.** Cover the planned analyses thoroughly, but don't enumerate every possible exploratory analysis.
- **Never produce power or sample-size numbers by in-head reasoning.** They come from `scripts/power.py`, from G*Power, or from a simulation the user runs. If none is available, the number is omitted with a note. There is no fallback.
- **A plan without exclusion rules, missing-data handling, and a stopping rule is incomplete.** Raise these unprompted; users rarely ask for them and pre-registration platforms always do.

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | analysis-plan | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date, so that log lines from previous sessions stay readable later.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the user. Leave `.gitignore` alone, since it is a tracked file that reaches co-authors. When that write is refused, give the user the line to add by hand and go on.

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection. It records what was run, on what, and what came out.

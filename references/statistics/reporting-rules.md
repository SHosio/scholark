# Reporting rules for statistics in HCI papers

The analysis is strict and the paper is brief. The notebook runs every check and keeps every number. The paper reports what a reader needs to judge each finding, at the level HCI venues print.

The defaults here rest on the text of 510 award-winning CHI and CSCW papers from 2024 and 2025, of which 183 report significance tests. A number in brackets is the share of those 183 papers that mention the thing. Each share is a floor, since it comes from a word search. These are defaults. The author's own instructions override every rule in this file.

## In the notebook, always

The notebook never gets thinner to match the paper.

- The assumption checks of every test, and what was done when one failed.
- An effect size with a confidence interval for every test.
- A correction wherever several tests answer one question.
- The planned test and the fitting robust alternative, side by side, when an assumption fails.
- The analysis with and without any exclusion that is open to debate.
- Every test that ran, whatever it found.
- Exploratory analyses under their own heading.

## In the paper, by default

For each research question, the paper gives these and stops.

- **The sample.** The final N for each analysis, and each exclusion with its count and reason.
- **Descriptives for each condition.** Mean and standard deviation [42%], or median and interquartile range when the test works on ranks [13%]. In the sentence for two or three conditions, in a table beyond that.
- **One test, named, with its statistic, degrees of freedom and exact p.** For example `t(23) = 2.41, p = .024`. Write `p < .001` for very small values.
- **One effect size for each test that answers a research question** [43%]. No interval around it.
- **The correction, named once** in the sentence that introduces the comparisons [44% mention a correction]. After a correction, the paper gives the adjusted p values alone.
- **Post-hoc comparisons.** The pairs that differ go in the sentence, and the rest get one clause. Use a table when there are more than about six pairs.
- **A planned test that found nothing.** Reported as briefly and as plainly as one that found something.

One short paragraph, at the start of the results or at the end of the method, names the tests and says why they fit. A failed assumption appears there in a clause, and only when it decided the choice of test [34% mention a normality check]. For example, "Ratings were not normally distributed, so we compared conditions with Wilcoxon signed-rank tests." A mixed model [14%] gets one sentence there that names its fixed and random effects. A power analysis done before the study [16%] gets one sentence in the method.

## In the notebook only, unless the author asks

- The statistics of the assumption checks, such as Shapiro-Wilk, Levene and Mauchly values.
- Confidence intervals around effect sizes and differences [28% mention any confidence interval].
- The alternative test, when it agrees with the reported one.
- Analyses with other exclusions, when they agree with the main one.
- Exploratory analyses.
- Model diagnostics and comparisons of model structure.
- The details of a power analysis beyond its one sentence. Power computed from the collected data never appears at all.
- Bayesian estimates [4%] and equivalence tests, unless the paper's claim rests on them.

When the alternative test, another exclusion or another reading of the plan changes the conclusion, the paper says so in one sentence. That is the one case where notebook material enters the paper unasked.

## Wrong at every level

- Leaving out a planned test because it found nothing.
- "Significant" or "p < .05" with no test named.
- Reading a result that is not significant as proof that two conditions are equal.
- A number in the paper that the notebook did not produce.

## The tests the field uses

Rank-based tests such as Wilcoxon and Friedman 49%, t-tests 39%, ANOVA 39%, regression 28%, chi-square 23%, mixed models 14%, Bayesian analysis 4%. The design picks the test, and these shares pick nothing. They show what a reviewer at these venues is used to reading.

## Asking for more

The author can raise the level for one result, one section or the whole paper, with a request such as "add the confidence intervals", "report the assumption checks" or "report everything for the first research question". The numbers already exist in the notebook, so nothing needs a new analysis. A venue that expects more, such as a journal or a registered report, is a reason to raise the level for that paper.

The rendered notebook makes a ready supplement. A paper whose author shares it can point to it in one sentence.

## Changing these rules

Edit this file in your own copy of Scholark to change the defaults for your field. Or state a preference in your own instructions, which always win.

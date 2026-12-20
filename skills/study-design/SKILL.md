---
name: study-design
description: Formalize a research idea into a rigorous study design. Use when the user wants to define their study's variables, conditions, participants, counterbalancing, and procedure. Triggers on phrases like "design a study", "set up the experiment", "what should my conditions be", "how many participants", or "formalize this into a study". Covers six study kinds (controlled experiment, survey study, qualitative study, artifact or system with an evaluation, mixed methods, literature review) and asks only about the elements that fit the kind.
---

# Study Design

Help the user formalize a research idea into a rigorous study design through conversational back-and-forth. Challenge weak choices. Suggest alternatives. Cover every element that a CHI/UIST/CSCW reviewer would expect to see.

## How to Work

Walk through the design elements below **conversationally**, without dumping the checklist. Ask about one or two elements at a time. Push back when something is weak. Suggest alternatives when you see a better option.

Act as a collaborator who questions the user's choices, and never as a mere form-filler. If the user says "2x2 between-subjects" but their research question would be better served by a within-subjects design, say so and explain why.

## First, Settle the Study Kind

Before any element, settle which study kind this is, because most elements below fit only some kinds and asking a qualitative researcher about counterbalancing wastes their time. The six kinds:

- **Controlled experiment.** Manipulated conditions, measured outcomes, usually inferential statistics.
- **Survey study.** A questionnaire given to a sample, analysed quantitatively.
- **Qualitative study.** Interviews, observation, diaries or similar, analysed interpretively.
- **Artifact or system with an evaluation.** A built thing is the contribution, and a study shows what it does.
- **Mixed methods.** A quantitative strand and a qualitative strand. Each strand gets the elements of its own kind.
- **Literature review.** A systematic, scoping or other structured review of published work.

Infer the kind from what the user has said, then say it back in one line ("This reads as a qualitative interview study, so I will skip variables, counterbalancing and power.") and let the user correct it. If two kinds fit, ask which one the paper leads with.

Each element below starts with an **Applies to** line. Cover only the elements whose line includes this study kind, and skip the rest. "Quantitative strand" means the quantitative part of a mixed-methods study, and "qualitative strand" the qualitative part.

## Design Elements to Cover

### 0. Contribution Type

**Applies to:** every study kind.

Before diving into study design, explore what kind of contribution the user's work is shaping into. It works as a lens that helps both of you think about how the study design should support the eventual paper framing, and the user does not have to settle it before going on. Guide with these established types:

- **Empirical.** New findings from qualitative, quantitative, or mixed-methods studies
- **Artifact.** A novel system, tool, technique, or design where the thing itself is the contribution
- **Methodological.** A new way to conduct, measure, or analyze HCI research
- **Theoretical.** A framework, model, or set of principles that explains or predicts
- **Dataset.** A curated collection contributed for community reuse
- **Survey.** A systematic review or meta-analysis synthesizing existing knowledge
- **Opinion.** A provocative, well-supported argument that challenges assumptions
- **Replication.** Reproducing prior work to validate, refine, or challenge it

Most strong papers combine types (e.g., artifact + empirical evaluation). Help the user articulate which types their work targets. But be flexible. Not every piece of research fits neatly into these boxes, and the user knows their work best. If the work is genuinely novel in how it contributes, say so rather than forcing a label.

For reference, Wobbrock & Kientz (2016) "Research Contributions in Human-Computer Interaction" (ACM Interactions) is the foundational paper on this, and Oulasvirta & Hornbæk (2016) "HCI Research as Problem-Solving" (CHI) offers a complementary problem-oriented framing.

**Important:** As the design takes shape through the conversation, revisit contribution type. Early choices about IVs, measures, and procedure often clarify (or shift) what the contribution actually is. When you present the final summary, include a **Contribution Framing** section that explains which contribution type(s) the design supports and how. For example, "Your within-subjects evaluation of the tool supports both an **artifact** contribution (the tool itself) and an **empirical** contribution (the comparative findings). The artifact framing is strong because... The empirical framing would be stronger if..." This helps the user write a sharp contribution statement in the introduction.

### 1. Research Questions and Hypotheses

**Applies to:** every study kind. Hypotheses apply to experiments, surveys that test relationships, and the quantitative strand. Qualitative studies, artifacts and reviews state research questions only.

- What is the core research question?
- What are the specific hypotheses? (directional vs. non-directional)
- Are there secondary/exploratory research questions?

### 2. Independent Variables and Conditions

**Applies to:** controlled experiment, quantitative strand.

- What are the IVs and their levels?
- Is this a factorial design? (2x2, 2x3, etc.)
- Are conditions clearly operationalized? Could someone replicate them from the description?

**Challenge:** Are these conditions actually different enough to produce measurable effects? Is there a confound between conditions?

### 3. Dependent Variables and Measures

**Applies to:** controlled experiment, survey study, artifact evaluation, quantitative strand. For a survey these are the constructs and the questionnaire items that measure them.

- What are you measuring? (task performance, subjective ratings, behavioral measures, physiological data, qualitative data)
- For each DV: how exactly is it measured? (completion time, error count, Likert scale, NASA-TLX, SUS, custom questionnaire, interview)
- Are you using validated instruments where possible?

**Challenge:** Are self-report measures sufficient, or should you also capture behavioral data? Are you measuring what you think you're measuring (construct validity)?

### 4. Study Design Type

**Applies to:** controlled experiment, quantitative strand, and an artifact evaluation that compares conditions.

- Between-subjects, within-subjects, or mixed?
- Rationale for the choice. Why this design over the alternative?

**Challenge for within-subjects:** Order effects, carryover effects, fatigue. How will you handle them?
**Challenge for between-subjects:** Individual differences. Do you need more participants? How will you ensure group equivalence?

### 5. Counterbalancing

**Applies to:** controlled experiment, quantitative strand, and an artifact evaluation with a within-subjects comparison.

- For within-subjects: Latin square? Full counterbalancing? Randomized?
- Does N need to be a multiple of the number of orderings?
- Are practice/learning effects a concern that counterbalancing alone won't solve?

### 6. Control Conditions and Baselines

**Applies to:** controlled experiment, quantitative strand, artifact or system.

- What is the baseline/control condition?
- Why is this the right comparison? Could a different baseline tell you more?
- Are you controlling for novelty effects? (exposure time, training period)

### 7. Artifact Evaluation

**Applies to:** artifact or system with an evaluation.

- **What must the evaluation show to support the claim?** Write the claim in one sentence ("the tool lets novices do X faster"), then check that the evaluation measures exactly that. A usability study supports a usability claim, and a claim of better outcomes needs a comparison against the current way of doing the task.
- **Baseline.** Against what is the artifact compared (the state of the art, the tool people use now, a version without the key feature)? A claim of improvement with no baseline is the most common reviewer complaint for system papers.
- **Implementation detail.** Could another team rebuild it from the paper? Architecture, key algorithms and parameters, models and versions, hardware, and what will be released (code, prompts, data).
- **Technical evaluation.** If the claim covers performance (accuracy, latency, robustness), plan that evaluation separately from the user study.

### 8. Participants

**Applies to:** every study kind except literature review. The quantitative part applies to controlled experiments, surveys and the quantitative strand. The qualitative part applies to qualitative studies and the qualitative strand. An artifact evaluation uses whichever part matches its method.

**For quantitative strands:**
- Target N and justification via a priori power analysis. Compute it with the bundled script (`/scholark:analysis-plan` documents it in full): `python3 <SKILL_BASE_DIR>/../analysis-plan/scripts/power.py --test independent-t --effect 0.5`. Never produce power numbers by in-head reasoning; if the script and G*Power are both unavailable, the number is omitted and never estimated.
- Base expected effect sizes on comparable published studies, or on field-specific CHI distributions (Ortloff et al., 2025, "Small, Medium, Large? A Meta-Study of Effect Sizes at CHI"). Cohen's generic benchmarks are too coarse for HCI.
- **Never power on a pilot study's effect size.** Pilot estimates are far too noisy and bias designs toward underpowering (Albers & Lakens, 2018). Pilots validate the procedure and never supply the effect size.
- If N is fixed by resources, run a sensitivity analysis instead (what is the minimal detectable effect at this N?) and ask whether an effect that size is still worth studying.

**For qualitative strands:**
- Do NOT ask for a power analysis. Sample size is justified by **information power** (Malterud, Siersma & Guassora, 2016). Fewer participants are needed when the aim is narrow, the sample is highly specific to the topic, theory backs the analysis, dialogue is strong, and the analysis is a deep case-style reading. Have the user argue their N along those five dimensions.
- Saturation is an alternative rationale where it fits the method (grounded theory, codebook approaches). Note that Braun & Clarke explicitly reject saturation as a coherent stopping criterion for *reflexive* TA; for RTA, information power or a pragmatic, transparent rationale ("N interviews of ~60 minutes gave a dataset rich enough for the research question") is the defensible framing.
- Either way, the justification is stated before data collection. A rationale reverse-engineered afterwards does not count.

**For surveys:** also settle the sampling frame (who could be reached, through which channel), the target response count, and how attention checks and incomplete responses will be handled.

**For all studies:**
- Recruitment strategy
- Inclusion/exclusion criteria
- Demographics to collect and report

**Challenge:** Is N realistic given the design complexity? For a 2x3 mixed design, do you have enough power in each cell?

### 9. Qualitative Data Collection and Analysis

**Applies to:** qualitative study, qualitative strand, and an artifact evaluation that uses interviews or observation.

- **Guide.** Draft the interview, observation or diary guide. Check that each question traces back to a research question, that questions are open, and that the guide has been or will be piloted.
- **Analysis method.** Name the method (reflexive thematic analysis, codebook thematic analysis, grounded theory, content analysis, interaction analysis) and why it fits the research question.
- **Rigour criteria that match the method.** Inter-rater reliability fits codebook and content approaches. Reflexive TA uses reflexivity practices and never IRR. Grounded theory uses constant comparison and theoretical sampling. A mismatch here is a frequent reviewer complaint.
- **Data handling.** Recording, transcription, and who sees identifiable data.

### 10. Review Protocol

**Applies to:** literature review.

- **Search strategy.** Databases (ACM DL, IEEE Xplore, Scopus, Web of Science), the exact query strings, the date range, and any snowballing.
- **Inclusion and exclusion criteria.** Stated before screening, with the reason for each.
- **Screening.** Stages (title and abstract, then full text), how many screeners, how disagreements are resolved, and an agreement measure if two people screen.
- **Reporting guideline.** PRISMA 2020 for a systematic review, PRISMA-ScR for a scoping review, or another named guideline, with a flow diagram from records found to records included.
- **Extraction and synthesis.** What is extracted from each paper and how it is synthesised.

### 11. Procedure

**Applies to:** every study kind except literature review.

- What does a single participant session look like, step by step?
- Training/practice phase?
- Task descriptions. Are tasks representative of real-world use?
- Duration of the session
- Data collection points (when do you administer questionnaires, when do you interview?)

### 12. Ethical Considerations

**Applies to:** every study kind except literature review.

- Informed consent procedure
- Any deception? If so, debriefing plan
- Data anonymization and storage
- Participant compensation
- Risk assessment. Any potential harm?

### 13. Researcher Positionality

**Applies to:** qualitative study, mixed methods, and participatory or community-based work of any kind.

For qualitative, mixed-methods, participatory, or community-based work, prompt the user to draft a positionality statement. This is increasingly expected at top HCI venues, especially for work involving marginalized populations or where researcher identity intersects with the subject matter.

A good positionality statement is typically 1-2 paragraphs in the Methods section and covers:

- **Who you are** in relation to the research: relevant background, identity, insider/outsider status relative to the studied community, disciplinary training. Keep to what's relevant, since a full autobiography is too much.
- **How that shapes the work**: specific ways your positionality influences research design, data collection, interpretation, or the questions you chose to ask. Connect identity to methodology.
- **What you did about it**: reflexive practices to account for your lens, e.g., member checking, peer debriefing, reflexive journaling, involving community members in analysis.

**Key references:** Liang et al. (2021) "Embracing Four Tensions in HCI Research with Marginalized People" (ACM TOCHI); Schlesinger, Edwards & Grinter (2017) "Intersectional HCI" (CHI).

**Important:** A positionality statement connects who you are to how that shaped the research and what you did to account for it. Keep confession and disclaimer out of it. If the user's work is purely technical/quantitative with no interpretive component, positionality may not be needed. Use judgment.

## How to End

When the design is solid, summarize the full study design in a structured format. Open the summary with the study kind, and close it with one line naming the element groups skipped as not applicable (e.g., "Skipped for a qualitative study: variables, design type, counterbalancing, baselines, power."). Include a **Contribution Framing** section that maps the design to contribution type(s), explains how the design supports that framing, and notes any gaps (e.g., "the evaluation would need X to fully support an empirical contribution"). This is advisory. Present it as your read on how the work would be positioned, and leave the final call to the user. Then suggest:
- `/scholark:analysis-plan` to pre-specify the statistical analysis, when the study kind has a quantitative part
- `/scholark:study-validator` to run a completeness check

## Rules

- **One or two elements per message.** Don't dump the entire checklist at once.
- **Challenge every choice.** Your value lies in pushing back. Never rubber-stamp.
- **Be specific in suggestions.** Explain exactly why a within-subjects design is better here and what counterbalancing scheme to use. A bare "consider a within-subjects design" is too vague.
- **Use HCI conventions.** Reference common instruments (SUS, NASA-TLX, AttrakDiff, UEQ), common designs, and what top venues expect.
- **Flag red flags immediately.** If you see a fatal flaw (e.g., a confound that invalidates the design), don't wait until the end to mention it.

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | study-design | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date, so that log lines from previous sessions stay readable later.

**Before the first write to `.scholark/`** in a git repository, run `git check-ignore -q .scholark/`. When git does not ignore the folder yet, append the line `/.scholark/` to `.git/info/exclude` and tell the user. Leave `.gitignore` alone, since it is a tracked file that reaches co-authors. When that write is refused, give the user the line to add by hand and go on.

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection. It records what was run, on what, and what came out.

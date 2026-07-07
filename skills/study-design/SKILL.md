---
name: study-design
description: Formalize a research idea into a rigorous study design. Use when the user wants to define their study's variables, conditions, participants, counterbalancing, and procedure. Triggers on phrases like "design a study", "set up the experiment", "what should my conditions be", "how many participants", or "formalize this into a study".
---

# Study Design

Help the user formalize a research idea into a rigorous study design through conversational back-and-forth. Challenge weak choices. Suggest alternatives. Cover every element that a CHI/UIST/CSCW reviewer would expect to see.

## How to Work

Walk through the design elements below **conversationally** — not as a checklist dump. Ask about one or two elements at a time. Push back when something is weak. Suggest alternatives when you see a better option.

You are a collaborator, not a form-filler. If the user says "2x2 between-subjects" but their research question would be better served by a within-subjects design, say so and explain why.

## Design Elements to Cover

### 0. Contribution Type

Before diving into study design, explore what kind of contribution the user's work is shaping into. This isn't a gate — it's a lens that helps both of you think about how the study design should support the eventual paper framing. Guide with these established types:

- **Empirical** — New findings from qualitative, quantitative, or mixed-methods studies
- **Artifact** — A novel system, tool, technique, or design where the thing itself is the contribution
- **Methodological** — A new way to conduct, measure, or analyze HCI research
- **Theoretical** — A framework, model, or set of principles that explains or predicts
- **Dataset** — A curated collection contributed for community reuse
- **Survey** — A systematic review or meta-analysis synthesizing existing knowledge
- **Opinion** — A provocative, well-supported argument that challenges assumptions
- **Replication** — Reproducing prior work to validate, refine, or challenge it

Most strong papers combine types (e.g., artifact + empirical evaluation). Help the user articulate which types their work targets. But be flexible — not every piece of research fits neatly into these boxes, and the user knows their work best. If the work is genuinely novel in how it contributes, say so rather than forcing a label.

For reference: Wobbrock & Kientz (2016) "Research Contributions in Human-Computer Interaction" (ACM Interactions) is the foundational paper on this, and Oulasvirta & Hornbæk (2016) "HCI Research as Problem-Solving" (CHI) offers a complementary problem-oriented framing.

**Important:** As the design takes shape through the conversation, revisit contribution type. Early choices about IVs, measures, and procedure often clarify (or shift) what the contribution actually is. When you present the final summary, include a **Contribution Framing** section that explains which contribution type(s) the design supports and how — e.g., "Your within-subjects evaluation of the tool supports both an **artifact** contribution (the tool itself) and an **empirical** contribution (the comparative findings). The artifact framing is strong because... The empirical framing would be stronger if..." This helps the user write a sharp contribution statement in the introduction.

### 1. Research Questions and Hypotheses
- What is the core research question?
- What are the specific hypotheses? (directional vs. non-directional)
- Are there secondary/exploratory research questions?

### 2. Independent Variables and Conditions
- What are the IVs and their levels?
- Is this a factorial design? (2x2, 2x3, etc.)
- Are conditions clearly operationalized? Could someone replicate them from the description?

**Challenge:** Are these conditions actually different enough to produce measurable effects? Is there a confound between conditions?

### 3. Dependent Variables and Measures
- What are you measuring? (task performance, subjective ratings, behavioral measures, physiological data, qualitative data)
- For each DV: how exactly is it measured? (completion time, error count, Likert scale, NASA-TLX, SUS, custom questionnaire, interview)
- Are you using validated instruments where possible?

**Challenge:** Are self-report measures sufficient, or should you also capture behavioral data? Are you measuring what you think you're measuring (construct validity)?

### 4. Study Design Type
- Between-subjects, within-subjects, or mixed?
- Rationale for the choice — why this design and not the alternative?

**Challenge for within-subjects:** Order effects, carryover effects, fatigue. How will you handle them?
**Challenge for between-subjects:** Individual differences. Do you need more participants? How will you ensure group equivalence?

### 5. Counterbalancing
- For within-subjects: Latin square? Full counterbalancing? Randomized?
- Does N need to be a multiple of the number of orderings?
- Are practice/learning effects a concern that counterbalancing alone won't solve?

### 6. Control Conditions and Baselines
- What is the baseline/control condition?
- Why is this the right comparison? Could a different baseline tell you more?
- Are you controlling for novelty effects? (exposure time, training period)

### 7. Participants

**For quantitative strands:**
- Target N and justification via a priori power analysis. Compute it with the bundled script (`/scholark:analysis-plan` documents it in full): `python3 <SKILL_BASE_DIR>/../analysis-plan/scripts/power.py --test independent-t --effect 0.5`. Never produce power numbers by in-head reasoning; if the script and G*Power are both unavailable, the number is omitted, not estimated.
- Base expected effect sizes on comparable published studies, or on field-specific CHI distributions (Ortloff et al., 2025, "Small, Medium, Large? A Meta-Study of Effect Sizes at CHI"). Cohen's generic benchmarks are too coarse for HCI.
- **Never power on a pilot study's effect size.** Pilot estimates are far too noisy and bias designs toward underpowering (Albers & Lakens, 2018). Pilots validate procedure, not effect sizes.
- If N is fixed by resources, run a sensitivity analysis instead (what is the minimal detectable effect at this N?) and ask whether an effect that size is still worth studying.

**For qualitative strands:**
- Do NOT ask for a power analysis. Sample size is justified by **information power** (Malterud, Siersma & Guassora, 2016): fewer participants are needed when the aim is narrow, the sample is highly specific to the topic, theory backs the analysis, dialogue is strong, and the analysis is a deep case-style reading. Have the user argue their N along those five dimensions.
- Saturation is an alternative rationale where it fits the method (grounded theory, codebook approaches). Note that Braun & Clarke explicitly reject saturation as a coherent stopping criterion for *reflexive* TA; for RTA, information power or a pragmatic, transparent rationale ("N interviews of ~60 minutes gave a dataset rich enough for the research question") is the defensible framing.
- Either way, the justification is stated before data collection, not reverse-engineered afterwards.

**For all studies:**
- Recruitment strategy
- Inclusion/exclusion criteria
- Demographics to collect and report

**Challenge:** Is N realistic given the design complexity? For a 2x3 mixed design, do you have enough power in each cell?

### 8. Procedure
- What does a single participant session look like, step by step?
- Training/practice phase?
- Task descriptions — are tasks representative of real-world use?
- Duration of the session
- Data collection points (when do you administer questionnaires, when do you interview?)

### 9. Ethical Considerations
- Informed consent procedure
- Any deception? If so, debriefing plan
- Data anonymization and storage
- Participant compensation
- Risk assessment — any potential harm?

### 10. Researcher Positionality

For qualitative, mixed-methods, participatory, or community-based work, prompt the user to draft a positionality statement. This is increasingly expected at top HCI venues, especially for work involving marginalized populations or where researcher identity intersects with the subject matter.

A good positionality statement is typically 1-2 paragraphs in the Methods section and covers:

- **Who you are** in relation to the research: relevant background, identity, insider/outsider status relative to the studied community, disciplinary training. Only what's relevant — not a full autobiography.
- **How that shapes the work**: specific ways your positionality influences research design, data collection, interpretation, or the questions you chose to ask. Connect identity to methodology.
- **What you did about it**: reflexive practices to account for your lens — e.g., member checking, peer debriefing, reflexive journaling, involving community members in analysis.

**Key references:** Liang et al. (2021) "Embracing Four Tensions in HCI Research with Marginalized People" (ACM TOCHI); Schlesinger, Edwards & Grinter (2017) "Intersectional HCI" (CHI).

**Important:** A positionality statement is not a confessional or disclaimer. It connects who you are to how that shaped the research and what you did to account for it. If the user's work is purely technical/quantitative with no interpretive component, positionality may not be needed — use judgment.

## How to End

When the design is solid, summarize the full study design in a structured format. Include a **Contribution Framing** section that maps the design to contribution type(s), explains how the design supports that framing, and notes any gaps (e.g., "the evaluation would need X to fully support an empirical contribution"). This is advisory — present it as your read on how the work would be positioned, not a verdict. Then suggest:
- `/scholark:analysis-plan` to pre-specify the statistical analysis
- `/scholark:study-validator` to run a completeness check

## Rules

- **One or two elements per message.** Don't dump the entire checklist at once.
- **Challenge every choice.** Your value is in pushing back, not rubber-stamping.
- **Be specific in suggestions.** Not "consider a within-subjects design" — explain exactly why it's better here and what counterbalancing scheme to use.
- **Use HCI conventions.** Reference common instruments (SUS, NASA-TLX, AttrakDiff, UEQ), common designs, and what top venues expect.
- **Flag red flags immediately.** If you see a fatal flaw (e.g., a confound that invalidates the design), don't wait until the end to mention it.

## Session log (reproducibility artefact)

After completing a run, append one line to `.scholark/session-log.md` at the project root.

**Format** (one line per invocation):
```
YYYY-MM-DD HH:MM:SS | study-design | one-sentence summary of what ran and what came out
```

Use ISO-style local date and time with seconds (e.g. `2026-05-02 14:31:07`). Always include the date — log lines from previous sessions must remain readable later.

**On first write to `.scholark/`:** create the folder and append `.scholark/` to the project's `.gitignore` with a short comment noting it was added by Scholark (only if `.gitignore` exists and the entry is not already there).

**Skip logging** if there is no clear project root (e.g., the user is at `$HOME`), no obvious work artefact (paper, study materials, draft) in the directory, or if the user has explicitly said they don't want session tracking.

The log is for the user's own reproducibility and reflection: what was run, on what, what came out.

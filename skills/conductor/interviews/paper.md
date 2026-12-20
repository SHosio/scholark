# The paper interview

Use the rounds method from the conductor skill. Cover all of these, in whatever order the answers lead.

- The research question, stated so that a reader could tell whether the paper answered it.
- The contribution, its type (empirical, artifact, method, theory, dataset, survey, and so on), and why it is new.
- The audience and the target venue.
- The method or study design, in enough detail that the author would accept it as a description of what they did.
- Each claim the paper makes, and the evidence behind it. A claim with no evidence goes into open questions.
- Terminology. Which terms the paper uses, what each one means here, and which near-synonyms to avoid. Look for places where the draft uses two words for one thing, and ask which one wins.
- How the work sits against related work, and which papers it is closest to.
- Limitations the author accepts.
- What is still undecided.

At Design, also hold the design against the list in `study.md` beside this file, and ask about every point it leaves open.

## Where the analysis lives

When the folder holds data files or the draft reports numbers, also ask where the analysis lives. That means which script, notebook or tool produced each reported number, and whether it is in the folder. Record the answer under Method. Without it, nobody can check a number against its source.

When the data is there and no analysis exists, the `data-analysis` skill will write one, and it is held to what Method says. So confirm the planned analysis for each research question, and ask for the exclusion rules, meaning who or what is left out of the analysis and why. Recommend the rules the design implies. Record both under Method. Method says what is analysed. How much of the analysis the paper reports follows Scholark's reporting rules, so write nothing about that into Method, and record a wish for more or less detail under Decisions made only when the author states one.

## Where the data lies

Look at where the data lies. When the paper folder is a clone of an Overleaf project, which `git remote -v` shows by naming overleaf.com, the lines you add to `.git/info/exclude` keep `analysis/`, `data/` and `context/` out of the author's git, and no other folder that holds data. `context/` holds the full texts of the cited papers for the citation audit and nothing else, so study materials go into a folder of their own. Ask the author to move data that lies elsewhere into `data/`, so no participant data reaches Overleaf by accident. You never move raw data, and no skill does. In any other repository, the author decides whether the analysis is committed, and you ask once, as the conductor skill describes.

## Novelty

To test a novelty claim, search with Scholark-1 (`search_papers`, `search_by_topic`, and `fetch_paper_details` on the closest hits). Report the closest papers you found with their DOIs and say how each one differs from the author's claim, as far as the abstracts let you judge. Say which databases answered and what your search did not cover. A search that finds nothing is weak evidence of novelty, so say that too.

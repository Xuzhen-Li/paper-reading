# Visual guide to paper-reading (2026-12-24)

[中文](README.zh.md)

This folder holds ten figures that go with the reading method in this repository. Nine are published figures or photographs with a Public Domain, CC0, or CC BY license. One is a schematic drawn for this repository. Each entry gives the source, the license, and where the picture fits in `paper-reading`. Full checksums are in [FIGURE_ATTRIBUTION_20261224.md](../../FIGURE_ATTRIBUTION_20261224.md).

## 1. Levels and workflow

![Workflow from one PDF to an L1, L2, or L3 note](reading_levels_workflow_schematic.png)

The schematic follows `paper-reading/SKILL.md`. The option card comes first and sets the level, sections, depth, and extras. L1 keeps the claim and the evidence. L2 adds a skim card, a short guide, a number lookup, and a judgment. L3 adds the full walkthrough with 3–6 main figures, a methods flowchart, excerpts, writing notes, related papers with DOIs, and panel crops. Every level ends with the prose gate and a preview check. The drawing script is [scripts/make_reading_levels_workflow.py](scripts/make_reading_levels_workflow.py).

Source: original schematic generated for this repository. License: CC0 1.0 (Original schematic generated for this repository).

## 2. How researchers read an IMRaD paper

These three charts come from a survey of 139 science and health researchers (Shiely et al., *PLOS ONE* 2024). They show the order in which people read sections, and how hard and how important each section is. They help explain why an L3 note walks through the paper in its own order and still gives figures and tables their own place.

![Reading order of paper sections](reading_order_imrad_pone0297034_g001.png)

Fig 1. Research paper reading order for each section. Most respondents start with the abstract. Results figures and tables tend to come before the results text.

![Perceived difficulty of paper sections](difficulty_imrad_pone0297034_g002.png)

Fig 2. Perceived difficulty for each section. Methods and results are rated hardest, which is where the methods flowchart and the figure walkthrough in an L3 note do the most work.

![Perceived importance of paper sections](importance_imrad_pone0297034_g003.png)

Fig 3. Perceived importance for each section. Methods and results score highest.

Source: Shiely F, Gallagher K, Millar SR, Nadolu B (2024) How, and why, science and health researchers read scientific (IMRAD) papers. *PLOS ONE* 19(1): e0297034. DOI [10.1371/journal.pone.0297034](https://doi.org/10.1371/journal.pone.0297034), PMCID [PMC10802960](https://pmc.ncbi.nlm.nih.gov/articles/PMC10802960/). License: CC BY 4.0.

## 3. Reading figures critically

Both figures come from Rougier, Droettboom and Bourne, "Ten Simple Rules for Better Figures" (*PLoS Computational Biology* 2014). They show common ways a chart can mislead or hide its message. Use them when writing the figure walkthrough or a panel crop note.

![Disc area versus radius, and full versus partial axis range](do_not_mislead_pcbi1003833_g006.png)

Figure 6, "Do not mislead the reader." The same four values look very different when disc radius, rather than disc area, stands for the value, or when a bar axis does not start at zero.

![Chartjunk compared with a small-multiples layout](avoid_chartjunk_pcbi1003833_g007.png)

Figure 7, "Avoid chartjunk." Seven overlapping series on the left become readable as separate rows on the right.

Source: Rougier NP, Droettboom M, Bourne PE (2014) Ten Simple Rules for Better Figures. *PLoS Computational Biology* 10(9): e1003833. DOI [10.1371/journal.pcbi.1003833](https://doi.org/10.1371/journal.pcbi.1003833), PMCID [PMC4161295](https://pmc.ncbi.nlm.nih.gov/articles/PMC4161295/). License: Public Domain (Creative Commons Public Domain declaration).

## 4. Critical appraisal and review

![A reviewer at the NIH Center for Scientific Review reading a proposal](peer_review_csr_scientificreview.jpg)

A reviewer at the National Institutes of Health Center for Scientific Review reads a grant proposal. The judgment section of a note asks the same kind of questions a reviewer asks: what the data support, what confounds the result, and which limits the authors leave open.

Source: Wikimedia Commons, [File:ScientificReview.jpg](https://commons.wikimedia.org/wiki/File:ScientificReview.jpg), from the Center for Scientific Review, NIH. License: Public domain (work of the US federal government).

## 5. Related literature and citation links

![Synthesized document co-citation network with cluster labels](document_cocitation_network.png)

A synthesized document co-citation network. Cluster labels mark topics, red lines mark main paths of direct citations, and yellow lines mark core references. The related-papers section of an L3 note does a smaller version of this: it names the predecessor and competitor papers that change how a result reads, each with its DOI.

Source: Chen C, Song M (2019) Visualizing a field of research: A methodology of systematic scientometric reviews. *PLOS ONE*. DOI [10.1371/journal.pone.0223994](https://doi.org/10.1371/journal.pone.0223994). Via Wikimedia Commons, [File:A synthesized document co-citation network.png](https://commons.wikimedia.org/wiki/File:A_synthesized_document_co-citation_network.png). License: CC BY 4.0.

![When a field needs a literature review, a review of reviews, or more research](litreview_types_pcbi1003149_g001.png)

Figure 1 from "Ten Simple Rules for Writing a Literature Review." It maps how many research papers and how many reviews a field already has to the kind of review that is still needed. It is useful when a note weighs where one paper sits among earlier work.

Source: Pautasso M (2013) Ten Simple Rules for Writing a Literature Review. *PLoS Computational Biology* 9(7): e1003149. DOI [10.1371/journal.pcbi.1003149](https://doi.org/10.1371/journal.pcbi.1003149), PMCID [PMC3715443](https://pmc.ncbi.nlm.nih.gov/articles/PMC3715443/). License: CC BY 4.0.

## 6. Data and code availability

![Illustration of a researcher carrying data toward a data repository](data_deposit_pbio1001779_g001.png)

Illustration from "Troubleshooting Public Data Archiving." The skim card records a code row when the paper links a full script set, and the license row says when data or code are available only on request.

Source: Roche DG et al. (2014) Troubleshooting Public Data Archiving: Suggestions to Increase Participation. *PLoS Biology* 12(1): e1001779. DOI [10.1371/journal.pbio.1001779](https://doi.org/10.1371/journal.pbio.1001779). Illustration: Ainsley Seago. Via Wikimedia Commons, [File:To deposit or not to deposit, that is the question - journal.pbio.1001779.g001.png](https://commons.wikimedia.org/wiki/File:To_deposit_or_not_to_deposit,_that_is_the_question_-_journal.pbio.1001779.g001.png). License: CC BY 4.0.

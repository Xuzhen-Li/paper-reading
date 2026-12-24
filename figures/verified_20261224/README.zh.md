# paper-reading 图解指南（2026-12-24）

[English](README.md)

本文件夹收录 10 张配合本仓库阅读方法的图。其中 9 张是已发表的图或照片，许可为 Public Domain、CC0 或 CC BY；另 1 张是为本仓库绘制的示意图。每条写明来源、许可，以及这张图对应 `paper-reading` 的哪一步。完整校验和见 [FIGURE_ATTRIBUTION_20261224.md](../../FIGURE_ATTRIBUTION_20261224.md)。

## 1. 分级与流程

![从一篇 PDF 到 L1、L2 或 L3 笔记的流程](reading_levels_workflow_schematic.png)

示意图按 `paper-reading/SKILL.md` 绘制。先出选项卡，确定分级、板块、深度和扩展。L1 速览只留主张和证据。L2 标准加上速览卡、短导读、数字速查和判断。L3 精读再加上按论文顺序的全文导读和 3–6 张主图、方法流程图、原文摘抄、写作学习、带 DOI 的关联论文，以及小图精讲的局部裁切。每一级最后都经过文字审查和预览检查。绘图脚本见 [scripts/make_reading_levels_workflow.py](scripts/make_reading_levels_workflow.py)。

来源：为本仓库生成的原创示意图。许可：CC0 1.0 (Original schematic generated for this repository)。

## 2. 研究者怎样读 IMRaD 论文

这三张图来自一项对 139 名科学与健康研究者的调查（Shiely 等，*PLOS ONE* 2024），分别显示读者读各部分的顺序，以及各部分的难度和重要性。它们有助于说明为什么 L3 笔记按论文自身顺序展开导读，同时给图表单独的位置。

![论文各部分的阅读顺序](reading_order_imrad_pone0297034_g001.png)

Fig 1. 各部分的阅读顺序。多数受访者先读摘要；结果中的图表往往先于结果文字被阅读。

![论文各部分的阅读难度](difficulty_imrad_pone0297034_g002.png)

Fig 2. 各部分的阅读难度。方法和结果被认为最难，L3 笔记中的方法流程图和逐图推演主要就用在这里。

![论文各部分的重要性](importance_imrad_pone0297034_g003.png)

Fig 3. 各部分的重要性。方法和结果得分最高。

来源：Shiely F, Gallagher K, Millar SR, Nadolu B (2024) How, and why, science and health researchers read scientific (IMRAD) papers. *PLOS ONE* 19(1): e0297034. DOI [10.1371/journal.pone.0297034](https://doi.org/10.1371/journal.pone.0297034)，PMCID [PMC10802960](https://pmc.ncbi.nlm.nih.gov/articles/PMC10802960/)。许可：CC BY 4.0。

## 3. 批判性地读图

两张图出自 Rougier、Droettboom 和 Bourne 的 "Ten Simple Rules for Better Figures"（*PLoS Computational Biology* 2014），展示图表误导读者或遮住信息的常见方式。写逐图推演或小图精讲时可以对照。

![圆面积与半径、完整与截断的坐标轴范围](do_not_mislead_pcbi1003833_g006.png)

Figure 6，"Do not mislead the reader." 同样的四个数值，用圆的半径而不是面积表示，或者柱状图纵轴不从零开始时，看起来差别很大。

![图表杂讯与分面小图的对比](avoid_chartjunk_pcbi1003833_g007.png)

Figure 7，"Avoid chartjunk." 左边七条曲线互相重叠，右边拆成独立的行后就清楚了。

来源：Rougier NP, Droettboom M, Bourne PE (2014) Ten Simple Rules for Better Figures. *PLoS Computational Biology* 10(9): e1003833. DOI [10.1371/journal.pcbi.1003833](https://doi.org/10.1371/journal.pcbi.1003833)，PMCID [PMC4161295](https://pmc.ncbi.nlm.nih.gov/articles/PMC4161295/)。许可：Public Domain（Creative Commons Public Domain declaration）。

## 4. 批判性评估与评审

![NIH 科学评审中心的评审人在阅读申请书](peer_review_csr_scientificreview.jpg)

美国国立卫生研究院科学评审中心（Center for Scientific Review）的一位评审人在阅读一份基金申请。笔记的「我的判断」部分问的是同类问题：数据支持到哪一步，有什么混杂，作者留下了哪些局限。

来源：Wikimedia Commons，[File:ScientificReview.jpg](https://commons.wikimedia.org/wiki/File:ScientificReview.jpg)，来自 NIH Center for Scientific Review。许可：Public domain（美国联邦政府作品）。

## 5. 关联文献与引用关系

![带聚类标签的文献共被引网络](document_cocitation_network.png)

一张合成的文献共被引网络。聚类标签标出主题，红线是直接引用的主路径，黄线是核心参考文献。L3 笔记的「关联」部分是它的缩小版：列出改变结果解读方式的前驱论文和竞争论文，每篇带 DOI。

来源：Chen C, Song M (2019) Visualizing a field of research: A methodology of systematic scientometric reviews. *PLOS ONE*. DOI [10.1371/journal.pone.0223994](https://doi.org/10.1371/journal.pone.0223994)。经 Wikimedia Commons，[File:A synthesized document co-citation network.png](https://commons.wikimedia.org/wiki/File:A_synthesized_document_co-citation_network.png)。许可：CC BY 4.0。

![领域何时需要综述、综述的综述或更多研究](litreview_types_pcbi1003149_g001.png)

"Ten Simple Rules for Writing a Literature Review" 的 Figure 1。它按一个领域已有的研究论文数量和综述数量，对应仍然需要的综述类型。判断一篇论文在前人工作中的位置时可以参考。

来源：Pautasso M (2013) Ten Simple Rules for Writing a Literature Review. *PLoS Computational Biology* 9(7): e1003149. DOI [10.1371/journal.pcbi.1003149](https://doi.org/10.1371/journal.pcbi.1003149)，PMCID [PMC3715443](https://pmc.ncbi.nlm.nih.gov/articles/PMC3715443/)。许可：CC BY 4.0。

## 6. 数据与代码可用性

![研究者抱着数据走向数据存储库的插图](data_deposit_pbio1001779_g001.png)

"Troubleshooting Public Data Archiving" 的插图。论文提供全套脚本时，速览卡写代码行；数据或代码只能按请求获取时，写在许可一行。

来源：Roche DG et al. (2014) Troubleshooting Public Data Archiving: Suggestions to Increase Participation. *PLoS Biology* 12(1): e1001779. DOI [10.1371/journal.pbio.1001779](https://doi.org/10.1371/journal.pbio.1001779)。插图：Ainsley Seago。经 Wikimedia Commons，[File:To deposit or not to deposit, that is the question - journal.pbio.1001779.g001.png](https://commons.wikimedia.org/wiki/File:To_deposit_or_not_to_deposit,_that_is_the_question_-_journal.pbio.1001779.g001.png)。许可：CC BY 4.0。

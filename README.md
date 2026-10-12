# paper-reading

[中文](README.zh.md) / [English](README.md)

[Open the demo: Dong 2023](examples/2023-dong-grapevine-dual-domestication/note.md)

Turns one research PDF into a Chinese illustrated reading note. Your PDF library stays on your machine and this repository does not host it.

Slash commands are `/paper-reading` or `/精读`. Any agent that can read `paper-reading/SKILL.md` and run this repository's Python scripts follows the same steps. There is no separate installer for other products. Details are in [USAGE.md](USAGE.md) and `paper-reading/SKILL.md`.

The pictures below are sections of the rendered demo note, not a journal page crop. The full note is [note.md](examples/2023-dong-grapevine-dual-domestication/note.md). If Fig. 1 appears in the pictures, it uses main-text figure crops from the existing note; for sources, see [SOURCES.md](examples/2023-dong-grapevine-dual-domestication/figures/SOURCES.md).

![skim card](examples/2023-dong-grapevine-dual-domestication/preview/01-skim-card.png)

![key results](examples/2023-dong-grapevine-dual-domestication/preview/02-key-results.png)

![figure inside the note](examples/2023-dong-grapevine-dual-domestication/preview/03-figure-in-note.png)

![figure walkthrough](examples/2023-dong-grapevine-dual-domestication/preview/04-figure-walkthrough.png)

![judgment](examples/2023-dong-grapevine-dual-domestication/preview/07-judgment.png)

![modules](examples/2023-dong-grapevine-dual-domestication/preview/05-modules.png)

![Q&A](examples/2023-dong-grapevine-dual-domestication/preview/06-qa.png)

Before the PDF, submit the option card titled 这次读到哪一步？. Level, section preset, depth, and extra are dropdowns. The preset 「L3 全套，可加选」 already includes classification, the skim card, the paper skim, key figures, judgment, related notes, modules, and Q&A. The two checkbox groups add sections on top of that set. Unticked boxes are not written. Related article count is its own field. Reading starts after 「提交选择，继续阅读」. The figure is one submitted selection. The ticks belong to that run and are not the default.

![这次读到哪一步](docs/codex-option-card.png)

Note and skim sections include classification, skim card, paper skim group, judgment group, related group, term map, full walkthrough, number lookup, excerpts, writing craft, methods flowchart, background, hypothesis timeline, hypothesis, methods, key results, most important figures, key conclusion quotes, authors, highlights, limits, relevance to me, citable or do not treat as, related papers, related concepts, term lookup, research history, and read related articles.

Figures, modules, Q&A, and outreach sections include key figures, per figure walkthrough, key supplement figures, detail crops, modules, Q&A group, methods explained, evidence chain walkthrough, pipeline walkthrough, WeChat material group, story hook, central metaphor, people, dispute, link to a general reader, one screenshot line, follow up topics, and open theory questions.

Depth is main text plus main figures, main text only, or claim changing supplements. Extra is none, crops only, polish wording, or polish against the PDF numbers. The figure above submitted 「主文 + 主图」 and 「不要」, with related article count 3. The words `按默认`, or the L3 full preset write classification, the skim card, the paper skim group, key figures, the judgment group, the related group, modules, and Q&A.

Claude Code still uses `AskUserQuestion` for level and depth first, then asks later questions while reading.

Modules have no fixed list. Finish reading this PDF first, then open a second card titled `这篇的模块，写哪些？`. Options come from this paper's result chain. Do not reuse Dong 2023 or another note's module titles.

Detail figures use `scripts/mark_figure_detail.py` to crop to the small region under discussion. Put marks on a copy and never overwrite `fig0N.png`. Those crops get their own `## 小图精讲` heading so each panel shows in the outline. Do not nest another `*...*` inside that italic caption; the preview then hides the following image. `audit_note_prose.py --strict` checks this.

## Install

```bash
git clone https://github.com/Xuzhen-Li/paper-reading.git
cd paper-reading
PKG="$(pwd)/paper-reading"
mkdir -p ~/.cursor/commands
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/paper-reading.md" > ~/.cursor/commands/paper-reading.md
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/精读.md" > ~/.cursor/commands/精读.md
```

```bash
export PAPER_LIB_DIR=/path/to/pdf-library   # read-only
export NOTES_DIR=/path/to/notes
export FIGURES_DIR=/path/to/notes/_figures
export TMP_DIR=/path/to/tmp
```

```text
/paper-reading
```

```text
/paper-reading 润色 2026-some-note.md
```

```bash
python3 "$PKG/scripts/audit_note_prose.py" "$NOTE" --strict
```

## Examples

Primary: [Dong et al. 2023 grapevine dual domestication](examples/2023-dong-grapevine-dual-domestication/README.md). Open [note.md](examples/2023-dong-grapevine-dual-domestication/note.md). The pictures at the top of this page are rendered sections of that note.

Secondary: [Hofmeister et al. 2023 SHAPEIT5](examples/2023-hofmeister-shapeit5/README.md). Link only the original schematic [scaffold-and-ser.png](examples/2023-hofmeister-shapeit5/figures/scaffold-and-ser.png).

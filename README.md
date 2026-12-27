# paper-reading

[中文](README.zh.md) / [English](README.md)

[Open the demo: Dong 2023](examples/2023-dong-grapevine-dual-domestication/note.md)

This tool turns a single research PDF into an illustrated reading note written in Chinese. Your PDF library stays on your own computer, and this repository does not host it.

You start a reading session with the slash command `/paper-reading` or `/精读`. Any AI agent that can read `paper-reading/SKILL.md` and run the Python scripts in this repository follows the same steps, so you do not need a separate installer for other products. Full details are in [USAGE.md](USAGE.md) and `paper-reading/SKILL.md`.

The previews below are sections of the rendered demo note rather than crops from a journal page. You can read the complete note in [note.md](examples/2023-dong-grapevine-dual-domestication/note.md). Where Fig. 1 appears in these previews, it uses main-text figure crops from that existing note; see [SOURCES.md](examples/2023-dong-grapevine-dual-domestication/figures/SOURCES.md) for the sources.

![skim card](examples/2023-dong-grapevine-dual-domestication/preview/01-skim-card.png)

![key results](examples/2023-dong-grapevine-dual-domestication/preview/02-key-results.png)

![figure inside the note](examples/2023-dong-grapevine-dual-domestication/preview/03-figure-in-note.png)

![figure walkthrough](examples/2023-dong-grapevine-dual-domestication/preview/04-figure-walkthrough.png)

![judgment](examples/2023-dong-grapevine-dual-domestication/preview/07-judgment.png)

![modules](examples/2023-dong-grapevine-dual-domestication/preview/05-modules.png)

![Q&A](examples/2023-dong-grapevine-dual-domestication/preview/06-qa.png)

Before the agent reads your PDF, submit the option card titled 这次读到哪一步？. Level, section preset, depth, and extra are dropdown menus. The preset 「L3 全套，可加选」 already includes classification, the skim card, the paper skim, key figures, judgment, related notes, modules, and Q&A. The two checkbox groups let you add extra sections on top of that set, and any box you leave unchecked will not be written. Related article count has its own field. Reading begins once you submit 「提交选择，继续阅读」. The screenshot below shows one submitted selection; the checked boxes belong to that specific run and are not the default.

![这次读到哪一步](docs/codex-option-card.png)

Note and skim sections cover classification, skim card, paper skim group, judgment group, related group, term map, full walkthrough, number lookup, excerpts, writing craft, methods flowchart, background, hypothesis timeline, hypothesis, methods, key results, most important figures, key conclusion quotes, authors, highlights, limits, relevance to me, citable or do not treat as, related papers, related concepts, term lookup, research history, and read related articles.

Figures, modules, Q&A, and outreach sections cover key figures, per figure walkthrough, key supplement figures, detail crops, modules, Q&A group, methods explained, evidence chain walkthrough, pipeline walkthrough, WeChat material group, story hook, central metaphor, people, dispute, link to a general reader, one screenshot line, follow up topics, and open theory questions.

For depth, you can choose main text plus main figures, main text only, or claim-changing supplements. For extra, the options are none, crops only, polish wording, or polish against the PDF numbers. The run shown in the screenshot above submitted 「主文 + 主图」 and 「不要」, with a related article count of 3. Typing `按默认` or choosing the L3 full preset writes classification, the skim card, the paper skim group, key figures, the judgment group, the related group, modules, and Q&A.

If you use Claude Code, it still uses `AskUserQuestion` to ask for level and depth first, then asks the later questions while reading.

Modules do not have a fixed list. The agent finishes reading the current PDF first and then opens a second card titled `这篇的模块，写哪些？`, using options drawn from that paper's own result chain. Do not reuse module titles from Dong 2023 or from another note.

For close-up detail figures, `scripts/mark_figure_detail.py` crops down to the small region under discussion. Always place marks on a copy and never overwrite `fig0N.png`. Each crop gets its own `## 小图精讲` heading so every panel shows up in the outline. Do not nest another `*...*` inside that italic caption, or the preview will hide the image that follows. `audit_note_prose.py --strict` checks for this.

## Install

Run these commands in your terminal to download this repository and set up the two slash command files:

```bash
git clone https://github.com/Xuzhen-Li/paper-reading.git
cd paper-reading
PKG="$(pwd)/paper-reading"
mkdir -p ~/.cursor/commands
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/paper-reading.md" > ~/.cursor/commands/paper-reading.md
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/精读.md" > ~/.cursor/commands/精读.md
```

Next, set the folder paths for your read-only PDF library, your notes, your figures, and temporary files:

```bash
export PAPER_LIB_DIR=/path/to/pdf-library   # read-only
export NOTES_DIR=/path/to/notes
export FIGURES_DIR=/path/to/notes/_figures
export TMP_DIR=/path/to/tmp
```

To start reading a paper, enter:

```text
/paper-reading
```

To polish an existing note, enter:

```text
/paper-reading 润色 2026-some-note.md
```

To run the strict check on a note, use:

```bash
python3 "$PKG/scripts/audit_note_prose.py" "$NOTE" --strict
```

## Examples

The primary example is [Dong et al. 2023 grapevine dual domestication](examples/2023-dong-grapevine-dual-domestication/README.md). You can open its full [note.md](examples/2023-dong-grapevine-dual-domestication/note.md); the screenshots at the top of this page are rendered sections of that note.

The secondary example is [Hofmeister et al. 2023 SHAPEIT5](examples/2023-hofmeister-shapeit5/README.md). For this example, link only the original schematic [scaffold-and-ser.png](examples/2023-hofmeister-shapeit5/figures/scaffold-and-ser.png).

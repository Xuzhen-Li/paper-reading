# paper-reading

[中文](README.zh.md) / [English](README.md)

[打开演示：Dong 2023 葡萄双重驯化](examples/2023-dong-grapevine-dual-domestication/note.md)

把一篇研究 PDF 写成一篇中文带图阅读笔记。PDF 库留在本机，不会上传到这个仓库。

斜杠命令是 `/paper-reading` 或 `/精读`。能读本仓库 `paper-reading/SKILL.md`、又能跑本仓 Python 脚本的代理，遵循同一套步骤。不需要为个别产品单独做安装器。细则见 [USAGE.md](USAGE.md) 和 `paper-reading/SKILL.md`。

下面是主案例笔记渲染之后的板块，不是期刊 PDF 的整页截图。完整笔记在 [note.md](examples/2023-dong-grapevine-dual-domestication/note.md)。图里若出现 Fig. 1，使用了笔记已有的正文主图裁切，来源见 [SOURCES.md](examples/2023-dong-grapevine-dual-domestication/figures/SOURCES.md)。

![速览卡](examples/2023-dong-grapevine-dual-domestication/preview/01-skim-card.png)

![关键结果](examples/2023-dong-grapevine-dual-domestication/preview/02-key-results.png)

![关键插图](examples/2023-dong-grapevine-dual-domestication/preview/03-figure-in-note.png)

![详细推演](examples/2023-dong-grapevine-dual-domestication/preview/04-figure-walkthrough.png)

![我的判断](examples/2023-dong-grapevine-dual-domestication/preview/07-judgment.png)

![逐模块](examples/2023-dong-grapevine-dual-domestication/preview/05-modules.png)

![Q&A](examples/2023-dong-grapevine-dual-domestication/preview/06-qa.png)

打开 PDF 之前提交名称为「这次读到哪一步？」的选项卡。分级、板块、深度和扩展是下拉菜单。板块选「L3 全套，可加选」时，全套会包含分类、速览卡、论文速读、关键插图、判断、关联、逐模块和 Q&A。下面两组勾选是在这套内容上增加写入，没勾的不写。阅读相关文章数量需要单独填写。点击「提交选择，继续阅读」之后才开始读。下图是一次已提交的选择，图里的勾选属于那一次操作，不是默认状态。

![这次读到哪一步](docs/codex-option-card.png)

笔记与速读板块包括分类、速览卡、论文速读整组、判断整组、关联整组、术语对照、全文导读、数字速查、原文摘抄、写作学习、方法流程图、背景与问题、代表性假说与关键论文、假说、方法、关键结果、最重要的图表、关键结论原文、作者团队、亮点、局限性、与我的关系、可引用或不要当作、同类论文、关联概念、术语速查、研究历史、读相关文章。

图、模块、问答与对外板块包括关键插图、每张图的详细推演、关键补充图、细讲配图、逐模块、Q&A 整组、方法讲透、证据链推演、关键流程推演、公众号素材整组、故事钩子、核心比喻、人物线、争议点、与普通人的连接、一句话可截图、后续选题、理论问题。

深度分为主文加主图、只读主文、再加会改主张的补充材料。扩展分为不要、只抽图、润色措辞、润色核数字。上图提交的是「主文 + 主图」以及「不要」，读相关文章篇数是 3。消息里写「按默认」，或者板块选 L3 全套，会写入分类、速览卡、论文速读整组、关键插图、判断整组、关联整组、逐模块、Q&A。

Claude Code 依然使用 `AskUserQuestion` 先问分级和深度，其余选项在阅读过程中提问。

逐模块没有固定名单。需要先读完 PDF，再新开一张选项卡，标题是「这篇的模块，写哪些？」。选项需要来自本篇结果链，不能套用 Dong 2023 或其他笔记的模块标题。

细讲配图使用 `scripts/mark_figure_detail.py` 裁切到正在讲的小块，标注写在副本上，不能覆盖 `fig0N.png`。这些裁切图单独写成 `## 小图精讲`，确保大纲里能看到每一块。图下方斜体说明里不要嵌套斜体，否则预览会隐藏后面的图片。`audit_note_prose.py --strict` 会检查这件事。

## 安装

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

## 案例

主案例：[Dong 等 2023 葡萄双重驯化](examples/2023-dong-grapevine-dual-domestication/README.md)。打开 [note.md](examples/2023-dong-grapevine-dual-domestication/note.md)。首页图是这篇笔记渲染后的板块。

次案例：[Hofmeister 等 2023 SHAPEIT5](examples/2023-hofmeister-shapeit5/README.md)。只链接自制示意图 [scaffold-and-ser.png](examples/2023-hofmeister-shapeit5/figures/scaffold-and-ser.png)。

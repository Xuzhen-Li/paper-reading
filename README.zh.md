# paper-reading

[中文](README.zh.md) / [English](README.md)

[打开演示：Dong 2023 葡萄双重驯化](examples/2023-dong-grapevine-dual-domestication/note.md)

这个工具能把一篇研究 PDF 整理成一篇中文带图阅读笔记。你的 PDF 库只留在自己电脑上，不会上传到这个仓库。

开始读论文时，输入斜杠命令 `/paper-reading` 或 `/精读` 就行。只要某个 AI 代理能读本仓库的 `paper-reading/SKILL.md`，又能跑本仓 Python 脚本，就会按同一套步骤往下走，不需要为其他产品单独做安装器。具体用法和细则可以看 [USAGE.md](USAGE.md) 和 `paper-reading/SKILL.md`。

下面这几张图是主案例笔记渲染后的各个板块，并不是期刊 PDF 的整页截图。如果你想看完整成品，可以直接打开 [note.md](examples/2023-dong-grapevine-dual-domestication/note.md)。图里若出现 Fig. 1，用的是这篇笔记里已有的正文主图裁切，图片来源见 [SOURCES.md](examples/2023-dong-grapevine-dual-domestication/figures/SOURCES.md)。

![速览卡](examples/2023-dong-grapevine-dual-domestication/preview/01-skim-card.png)

![关键结果](examples/2023-dong-grapevine-dual-domestication/preview/02-key-results.png)

![关键插图](examples/2023-dong-grapevine-dual-domestication/preview/03-figure-in-note.png)

![详细推演](examples/2023-dong-grapevine-dual-domestication/preview/04-figure-walkthrough.png)

![我的判断](examples/2023-dong-grapevine-dual-domestication/preview/07-judgment.png)

![逐模块](examples/2023-dong-grapevine-dual-domestication/preview/05-modules.png)

![Q&A](examples/2023-dong-grapevine-dual-domestication/preview/06-qa.png)

在打开 PDF 之前，你需要先提交一张名为「这次读到哪一步？」的选项卡。里面的分级、板块、深度和扩展都是下拉菜单。板块选「L3 全套，可加选」时，全套本身已经包含分类、速览卡、论文速读、关键插图、判断、关联、逐模块和 Q&A。下面两组勾选框用来在这套内容上额外加选，没勾选的项目不会写入。阅读相关文章的数量需要单独填写。点下「提交选择，继续阅读」之后，才会真正开始读论文。下图是一次已经提交过的选择，图里的勾选只属于那一次操作，不是默认状态。

![这次读到哪一步](docs/codex-option-card.png)

笔记与速读板块里可选的内容有：分类、速览卡、论文速读整组、判断整组、关联整组、术语对照、全文导读、数字速查、原文摘抄、写作学习、方法流程图、背景与问题、代表性假说与关键论文、假说、方法、关键结果、最重要的图表、关键结论原文、作者团队、亮点、局限性、与我的关系、可引用或不要当作、同类论文、关联概念、术语速查、研究历史、读相关文章。

图、模块、问答与对外板块里可选的内容有：关键插图、每张图的详细推演、关键补充图、细讲配图、逐模块、Q&A 整组、方法讲透、证据链推演、关键流程推演、公众号素材整组、故事钩子、核心比喻、人物线、争议点、与普通人的连接、一句话可截图、后续选题、理论问题。

深度下拉菜单有三个选项：主文加主图、只读主文、再加会改主张的补充材料。扩展下拉菜单有四个选项：不要、只抽图、润色措辞、润色核数字。上面那张截图里提交的是「主文 + 主图」和「不要」，读相关文章的篇数填的是 3。如果你直接在消息里写「按默认」，或者在板块里选了 L3 全套，最终会写入分类、速览卡、论文速读整组、关键插图、判断整组、关联整组、逐模块和 Q&A。

如果你用的是 Claude Code，它依然使用 `AskUserQuestion` 先问分级和深度，其余选项会在阅读过程中陆续向你提问。

逐模块这部分没有固定的预设名单。代理会先通读完当前这篇 PDF，再新开一张标题为「这篇的模块，写哪些？」的选项卡，里面的选项都来自本篇论文自己的结果链，不能照搬 Dong 2023 或其他笔记的模块标题。

做细讲配图时，会用 `scripts/mark_figure_detail.py` 把原图裁切到正在讲解的那一小块。所有标注都要画在副本上，绝对不能覆盖原来的 `fig0N.png`。这些裁切出来的局部图会单独放在 `## 小图精讲` 标题下，这样在文档大纲里就能直接看到每一块。另外要注意，图下方的斜体说明里不要再嵌套斜体，否则预览时会把后面的图片隐藏掉。`audit_note_prose.py --strict` 会检查这件事。

## 安装

在终端里运行下面这组命令，下载本仓库并安装两个斜杠命令文件：

```bash
git clone https://github.com/Xuzhen-Li/paper-reading.git
cd paper-reading
PKG="$(pwd)/paper-reading"
mkdir -p ~/.cursor/commands
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/paper-reading.md" > ~/.cursor/commands/paper-reading.md
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/精读.md" > ~/.cursor/commands/精读.md
```

接着设置四个路径，分别对应你的只读 PDF 库、笔记目录、配图目录和临时目录：

```bash
export PAPER_LIB_DIR=/path/to/pdf-library   # read-only
export NOTES_DIR=/path/to/notes
export FIGURES_DIR=/path/to/notes/_figures
export TMP_DIR=/path/to/tmp
```

开始读论文时，输入：

```text
/paper-reading
```

想润色已有笔记时，输入：

```text
/paper-reading 润色 2026-some-note.md
```

运行严格检查时，使用：

```bash
python3 "$PKG/scripts/audit_note_prose.py" "$NOTE" --strict
```

## 案例

主案例是 [Dong 等 2023 葡萄双重驯化](examples/2023-dong-grapevine-dual-domestication/README.md)，可以直接打开完整笔记 [note.md](examples/2023-dong-grapevine-dual-domestication/note.md)，本页最上面的预览图就是这篇笔记渲染后的各个板块。

次案例是 [Hofmeister 等 2023 SHAPEIT5](examples/2023-hofmeister-shapeit5/README.md)，这里只链接自制示意图 [scaffold-and-ser.png](examples/2023-hofmeister-shapeit5/figures/scaffold-and-ser.png)。

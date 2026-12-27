# paper-reading — 安装与用法 / install and usage

## 中文

这是一个可移植的技能包，能把一篇 PDF 整理成中文 L3 笔记，按顺序完成抽取、裁图、SI 清单、英文草稿、中文导读、摘句和检查。

### 本包是什么

`paper-reading/` 目录本身就是一整套完整的技能包，里面包含 `SKILL.md`、`references/`、`scripts/`、`templates/` 和 `commands/`。

这个包里不包含你自己的 PDF 库。使用前，你可以把 `config.example.yml` 复制一份并改名为 `config.yml`（放在和 `SKILL.md` 同一个目录下），也可以直接导出环境变量，具体写法见下方「安装 / Install」里的 `export` 代码块。

### 安装说明

在仓库根目录下安装斜杠命令就可以了。注意不要同时把这个目录软链接到 `~/.cursor/skills/`，因为这套技能开启了 `disable-model-invocation: true`，同时做软链接又装斜杠命令会让 `paper-reading` 出现两次。

具体命令见下方「安装 / Install」。装好以后新开一个对话，输入 `/paper-reading` 或 `/精读`，并附上 PDF（或文件路径 / DOI）就能开始。如果想润色已有笔记，输入 `/paper-reading 润色 某笔记.md`。

只要某个 AI 代理能读本仓的 `SKILL.md`、又能跑本仓 Python，按同一套步骤使用就行，不会为个别产品另做安装器。

### 路径硬规则（给代理）

1. `PAPER_LIB_DIR` 严格只读，禁止在这个目录里新建、修改或删除任何文件。
2. 笔记写成 `NOTES_DIR` 下的新 markdown 文件。如果同一个 DOI 已经有笔记，就先停下来，除非用户明确点名了那个文件名。
3. 裁好的图只放到 `FIGURES_DIR/<slug>/`，pdftotext 导出结果、备份和英文草稿只放到 `TMP_DIR`。
4. SI 清单只写进 YAML（`si_dir`、`si_inventory`），不要放进成稿正文。
5. 每次写完笔记后，对绝对路径执行 `ls` 和 `wc -l`，再跑下方的检查命令。

### 本包不做的事

如果后面还要用下游技能把笔记改成公众号文章、信息图或 HTML 页面，请务必在笔记的副本上操作。不要对中文笔记运行 `nature-polishing`。检查笔记正文请使用本包的 `audit_note_prose.py`，不要拿别的散文检查脚本去硬套带有 YAML 头的笔记。

## English

This is a portable skill package that turns one PDF into a Chinese L3 note, moving step by step through extracting text, cropping figures, recording SI, writing an English draft, writing a Chinese guide, collecting excerpts, and running a final check.

### What this package is

The `paper-reading/` folder contains the entire skill, including `SKILL.md`, `references/`, `scripts/`, `templates/`, and `commands/`.

It does not include your PDF library. Before you start, either copy `config.example.yml` to `config.yml` next to `SKILL.md`, or export the variables shown in the Install section below.

### Install notes

Install the slash commands from the clone root only, and do not also symlink this folder into `~/.cursor/skills/`. Because the skill sets `disable-model-invocation: true`, adding both a symlink and slash commands makes `paper-reading` appear twice.

The setup commands are in the Install section below. Once they are ready, open a new chat, enter `/paper-reading` or `/精读`, and attach a PDF (or give a file path or DOI). To polish an existing note, enter `/paper-reading 润色 some-note.md`.

Any AI agent that can read this repo's `SKILL.md` and run its Python follows the same steps, so there is no separate installer for other products.

### Path iron rules (agents)

1. Treat `PAPER_LIB_DIR` as strictly read-only. Never create, edit, or delete files there.
2. Write each note as a new markdown file in `NOTES_DIR`. If a note for the same DOI is already present, stop unless the user named that filename.
3. Put figure crops only under `FIGURES_DIR/<slug>/`, and put pdftotext output, backups, and English drafts only in `TMP_DIR`.
4. Put the SI inventory in YAML (`si_dir`, `si_inventory`), not in the published body.
5. After every write, run `ls` and `wc -l` on the absolute path, then run the check command below.

### Not this package

If you want to turn a note into a public WeChat article, an infographic, or an HTML page, run those downstream skills on a copy of the note. Do not run `nature-polishing` on the Chinese note. Use this package's `audit_note_prose.py` for note checks, and do not force other prose checkers onto notes that start with YAML.

## 安装 / Install

下载本仓库并安装斜杠命令 / Clone the repository and install the slash commands:

```bash
git clone https://github.com/Xuzhen-Li/paper-reading.git
cd paper-reading
PKG="$(pwd)/paper-reading"
mkdir -p ~/.cursor/commands
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/paper-reading.md" > ~/.cursor/commands/paper-reading.md
sed "s|{{SKILL_DIR}}|$PKG|g" "$PKG/commands/精读.md" > ~/.cursor/commands/精读.md
```

设置四个目录环境变量 / Set the four directory environment variables:

```bash
export PAPER_LIB_DIR=/path/to/pdf-library   # read-only
export NOTES_DIR=/path/to/notes
export FIGURES_DIR=/path/to/notes/_figures
export TMP_DIR=/path/to/tmp
```

在对话里启动阅读或润色 / Start reading or polish a note in chat:

```text
/paper-reading
/paper-reading 润色 2026-some-note.md
```

## 检查 / Check

对写好的笔记运行严格检查 / Run the strict check on a note:

```bash
python3 "$PKG/scripts/audit_note_prose.py" "$NOTE" --strict
```

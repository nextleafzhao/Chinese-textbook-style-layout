# 语文教材式排版

用 XeLaTeX 复刻人教版《语文》必修/选修上册及选择性必修下册的课文版式：褐红标题、居中缩进的正文块、贴页底的双栏注文，以及正文/标题/注文中三种尺寸的自动圈码（①②③…）。

## 目录

```
yuwenbook.sty          版式引擎
模板.tex               用法模板，照抄即可改写新稿
翦玉令·燕辞归.tex/.pdf  示例一
七见断灭智论抄.tex/.pdf 示例二
_fonts/markonly/       圈码字体
```

## 一个成品 tex 的两处外部引用

1. **样式文件**：`\usepackage{yuwenbook}` —— 本目录下的 `yuwenbook.sty`，须与 .tex 同目录。
2. **字体目录**：`\def\ywfontdir{_fonts/markonly/}` —— 圈码字体所在目录。版式会优先取该目录下的 ttf，取不到则按字体名回退到系统字体（方正 → 思源/Windows 自带 → Fandol）。

> 说明：本目录的 `_fonts/markonly/` 只放了圈码字体 `RBNQWV_RopeSequenceNumberST-R.ttf`，正文宋体等其余字体均走系统回退。若某字在当前字体的回退链中缺失（例如 `䰟`），需把含该字的字体放进 `\ywfontdir` 或调整回退顺序。

## 编译

```
xelatex 翦玉令·燕辞归.tex
xelatex 翦玉令·燕辞归.tex
```

跑两次使页脚页码稳定。需要 TeX Live；示例二另需天城文字体 Nirmala UI。

## 写法要点

- 标题里写 `①`，圈码自动出现在标题右上角。
- 正文一行一句，句子里直接写 `②③`，会自动变成教材式圈码。
- 注文每条以 `①` 开头，排版时自动分成一条条注文并与正文分栏对齐。
- `ywpage` 环境一页一盒；`ywflow` 环境交给 LaTeX 自动分页，注文贴到当前页页底。
- 实在不知道怎么写的，克隆本项目之后交给大肥鱼之类的Agent。
## 选择性必修下册（lower）

默认 `\usepackage{yuwenbook}` 和显式 `[upper]` 均使用原有上册引擎；`\usepackage[lower]{yuwenbook}` 选择下册语义引擎。两个模式择一使用，不混用命令。共享下册版式集中于 `yuwenbook-lower.def`，通过原有 `yuwenbook.sty` 加载。根目录 `模板.tex` 默认仍为上册模板，取消 `% \ywlowertrue` 的注释即可切换下册示例。

- `books/unit1/`：第一单元 19 页。
- `books/poem/`：古诗词诵读 4 页（115–118）。
- `books/practice-jianyuling/`：练习本 2 页。
- `templates/lower/`：下册通用内容示例和接口说明。
- `tools/lower-assets.json`：本地字体、插图、背景、冻结基准的路径及 SHA-256。

### 准备本地素材并编译

在父仓库根目录执行（将路径替换为完整学习仓库的位置）：

```powershell
python tools/import_lower_assets.py "D:\repos\语文书排版学习"
python tools/import_lower_assets.py "D:\repos\语文书排版学习" --check
```

脚本只复制清单内的素材，先校验 SHA-256；不同内容的已有目标不会被覆盖。字体及教材素材不随此代码提交分发。书级字体角色在各书 `fonts/fonts.tex` 中定义，实际字体放在 `_fonts/lower/<书名>/`，图像与冻结基准放在 `_assets/lower/`。旧上册的 `_fonts/markonly/` 不受影响。

各书需在其目录下用 XeLaTeX 连续编译两遍：

```powershell
cd books/unit1
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
cd ../..
```

对 `books/poem` 和 `books/practice-jianyuling` 同样操作。下册根模板也编译两遍。验收需安装 Python 3、PyMuPDF：

```powershell
python -m pip install pymupdf
python tools/check_semantic.py
```

脚本检查全部 23 页教材正文的有序文本（仅处理明确记录的旧 PDF 提取差异）、3 本书的页数、页面尺寸、文本边界，以及练习本 19 个注号、标题、板块和引文。像素对比可另用 `tools/compare_pdf.py`（需 Pillow）。旧逐字复刻入口仍保留在独立学习仓库，父仓库不复制其整页坐标源码和重复素材。

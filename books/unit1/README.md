# 第一单元语义成品书

19 页成品书：`content.tex` 按原版页序写全书内容，`\newpage` 固定页序；`main.pdf` 19 页。页型仍分四类：

- 单元扉页：`\ywUnitTitle` + `ywUnitIntro`
- 诗词页：`\ywPoemTitle` + `\ywPoemAuthor` + 诗句环境 + `ywNotes`
- 板块页：`\ywBlockIcon` + `\ywBlockTitle` + `ywBlockBody`、`ywQuote`；原版板块后有虚线引文框时用 `ywQuoteBox` + `\ywQuoteItem`，没有则省略
- 叙事/讲解正文页：`ywProse` 或 `ywTextBody`/`ywTextLines` + `ywNotes`，可选 `\ywFigure`

字体文件由导入工具放入 `_fonts/lower/unit1/`；本书 FZ 子集只在 `fonts/fonts.tex` 登记——正文 `ssk-u1`、注释 `ssjw-u1`、作者 `fsjw-u1`、诗题 `zysky-u1`、板块 `ltz-u1`、楷体 `kt-u1`、页脚页码 `dx-u1`、课序号 `zysjw-u1`；圈码 ①–㉟ 用 `marknoto` 子集并配 charclass 声明。不用 Fandol 回退。

逐页校准：页级参数（`\ywNoteSetup`、`\ywNotesTracking`、`\ywTextTracking`、`\ywPageTop`、`\ywPageRule` 等）写在 `content.tex` 对应页处，用完即重置，只影响当前页。

p19 注释右栏用内容侧手工双栏（`p19-notes-left/right.tex`），因为 `multicols` 自动均衡会把右栏整体下移；改模板分栏时需回归此页。

旧逐字复刻成品仍由 学习项目中的 `src/main-unit1.tex` 和 `src/pages/u1-*.tex` 保持冻结，用于 `_assets/lower/baseline/` 回归。

编译：

```powershell
cd books/unit1
xelatex main.tex
xelatex main.tex
```
# 语文书版式模板

这是按版面语义排版的模板：内容只写栏目题、诗题、作者、诗句、赏析/学习提示和注释，不写坐标、不铺整页底图、不逐字摆节点。字号、行距、分栏、分页和页脚由 `yuwenbook.sty` 的 lower 版式（`yuwenbook-lower.def`） 统一决定。

## 直接编译

```powershell
xelatex 模板.tex
xelatex 模板.tex
```

在根目录 `模板.tex` 中启用 `\ywlowertrue`。模板示例输出一页 A4，白底、无页眉。`fancyhdr` 的页码在第一遍后写入 `.aux`，第二遍才稳定；正文内容本身一遍即可出页。

## 新建一本书

1. 参考 `books/poem/main.tex` 新建入口，将 `templates/lower/content.tex` 复制为新书内容。
2. 改 `main.tex` 顶部：

   ```tex
   \makeatletter
   \def\input@path{{../../}}
   \makeatother
   \newcommand{\YWFontTable}{fonts/fonts}
   \usepackage[lower]{yuwenbook}
   ```

3. 写 `content.tex`，只使用语义命令，不出现坐标、`\g`、`ywpage`、`\ywbackground`。
4. 字体：把本书用到的合法本地字体放进 `_fonts/lower/<书名>/`，在 `fonts/fonts.tex` 里定义 `\YWSerif`、`\YWSerifBold`、`\YWTitleFont`、`\YWAuthorFont`、`\YWKai`、`\YWMarkFont`、`\YWBlockTitleFont`；注释/页脚/圈码/课文序号等角色可用 `\YWNoteFont`、`\YWFooterFont`、`\YWMarkFont`、`\YWLessonNumberFont` 覆盖，未定义回退正文字体。不要改父项目全局字体表。
5. 在书目录编译两遍，检查页数、分栏、页脚和缺字。

## 语义命令

| 命令/环境 | 用途 |
|---|---|
| `\ywSectionName{...}` | 设置栏目名；栏目题和页脚共用，只写一次 |
| `\ywSectionIcon{...}` | 可选栏目题图标；不设则只排文字 |
| `\ywSectionTitleTop{...}` | 栏目题上间距，默认 6bp；按书调整 |
| `\ywSectionTitleIndent{...}` | 栏目题左侧缩进，默认 0bp |
| `\ywSectionTitle` | 正文流里的栏目题头；默认取 `\ywSectionName`，也可 `\ywSectionTitle[...]` 单独覆盖 |
| `\ywBlockTitle{...}` | 二级板块标题，14bp 黑体；左侧圆图标、右侧点线，例如“学习提示”“助读·赏析” |
| `\ywBlockIcon{...}` | 可选板块图标；模板默认用 `_assets/lower/template/block-mark.png` |
| `\ywPoemLayout{缩进}{栏宽}` | 诗栏缩进与栏宽；诗题、作者、诗句共用 |
| `\ywPoemTitleShift{...}` | 诗题/作者相对诗栏的额外横移，默认 0pt |
| `\ywPoemTitle{...}` | 诗题，默认 18bp |
| `\ywPoemTitleSetup{颜色}{字号}{行距}{上间距}{下间距}` | 按书校准诗题；下间距决定与作者或诗句的距离 |
| `\ywPoemAuthor{...}` | 作者，默认 12bp |
| `\ywPoemAuthorSetup{字号}{行距}` | 按书调整作者字号与行距 |
| `\ywPoemAuthorGap{...}` | 作者与诗句之间的距离，默认 12bp；无作者时不起作用 |
| `ywPoemBody` | 诗句，一行一段，每行在诗栏内居中，12bp/21bp |
| `ywPoemBodyLeft` | 诗句左对齐；行首缩进由内容显式给，用于原版“奇行缩进、偶行顶格”的课文 |
| `ywPoemBodyBlock` | 诗句块：句与句左对齐、整块按最宽行居中；行用 `\\` 分隔 |
| `\ywPoemSetup{12bp}{20bp}` | 按本书调整诗句字号/行距 |
| `ywCommentary` | 赏析/讲解正文，12bp/21bp 楷体，首行缩进 2em |
| `\ywCommentaryTop{...}` | 赏析/讲解的上间距，默认 10bp |
| `\ywCommentaryTracking{...}` | 赏析字距，可逐页覆盖 |
| `ywTextBody` | 成段正文：首行缩进两字、两端对齐；用于原版按段落排的课文（如《氓》《离骚》） |
| `\ywTextParindent{...}` / `\ywTextTracking{...}` | 成段正文首行缩进 / 字距，可逐页覆盖 |
| `ywTextLines` | 定行正文环境：每行按原版行断开，配合下列行命令 |
| `\ywTextLine{缩进}{文本}` / `\ywTextLineT{缩进}{字距}{文本}` | 定行：两端对齐到栏右；T 版另给该行字距 |
| `\ywTextLineLast{缩进}{文本}` / `\ywTextLineLastT{缩进}{字距}{文本}` | 段末行：保持自然行宽 |
| `ywBlockBody` | 板块标题后的正文，12bp/21bp 楷体；正文宽 420bp，首行缩进 1.5em，比 `ywCommentary` 少一层上间距 |
| `ywQuoteBox` | 可选虚线引文框，接在 `ywBlockBody` 后；浅底色、圆角虚线框，框内 10.5bp/21bp 楷体 |
| `\ywQuoteItem{引文}{出处}` | 虚线框内一条引文；正文首行缩进两字，出处右对齐 |
| `\ywQuoteLine{缩进}{文本}` / `\ywQuoteLineLast{缩进}{文本}` | 虚线框内引文逐行固定：前者两端对齐至框内宽，后者保持自然行宽 |
| `\ywQuoteSource{出处}` | 虚线框内出处右对齐 |
| `ywNotes` | 注释区，默认两栏、排在正文之后；每条注释不拆栏不拆页 |
| `ywNotesOne{宽度}` | 单栏注释区，指定栏宽 |
| `\ywNote{①}{...}` | 单条注释；换行悬挂缩进 `\YWNoteHang`，默认 1.2em |
| `\ywNoteBreak` | 注释区手工换栏 |
| `\ywNoteCont{文本}` | 注释跨栏续排：接上一栏末条，栏顶不重复序号 |
| `\ywNoteSetup{9bp}{15bp}` | 按本书调整注释字号/行距 |
| `\ywNotesSetup{缩进}{加宽}` | 注释区左缩进与栏宽加量 |
| `\ywNotesColumns{n}` / `\ywNotesColumnSep{...}` | 注释栏数 / 栏距，默认 2 栏 / 18bp |
| `\ywNotesTop{...}` / `\ywNotesVShift{...}` | 注释上间距 / 页级垂直微调 |
| `\ywNotesParskip{...}` | 注条间距；为 0 时 `\ywNote` 按行数补偿，多行注与单行注共用同一行距网格 |
| `\ywNotesTracking{...}` | 注释字距，可逐页覆盖 |
| `\YWNoteMarkSize` | 注释区注号字号，默认 9.25bp |
| `\ywMark[字号]{①}` | 正文中的圈码标记，默认 9.25bp，盒宽 0.9×字号 |
| `\ywTitleMark[raise]{①}` | 课文标题后的注号，默认 9.25bp、raise 10.5bp、固定黑色；若注号是标题行最高盒，先包零高盒再抬升，否则行高被顶起、位置不动 |
| `\ywGap{1em}` | 诗句内部空格；也可用 `\hphantom{字}` |
| `\ywRule{起点}{长度}` | 正文流里注释上方细分隔线，0.5bp |
| `\ywSetBackground{...}` | 可选背景图；默认不铺底图 |
| `\ywFooterText{...}` | 可选页脚栏目名；默认继承 `\ywSectionName`，再拼页码 |
| `\ywPageTop{...}` | 页顶追加留白，只影响当前页 |
| `\ywLessonNumber{n}` / `\ywLessonNumberAt{x}{y}{n}` | 课文序号，FG 绝对坐标，默认 (67.272, 761.5)bp |
| `\YWLessonNumberFont` / `\YWLessonNumberSize` | 课文序号字体 / 字号，默认 24bp |
| `\ywPageRule{x}{y}{长度}{线宽}` | 页级横线，FG 绝对坐标，如注释上方横线 |
| `\ywPageArt{x}{y}{宽}{高}{文件}` | 页级插图，BG 绝对坐标 |
| `\ywPageText{x}{y}{字号}{文本}` | 页级文字，BG 绝对坐标，用注释字体 |
| `\ywBookTitle{...}` | 偶数页页脚书名；不设则保持单侧页脚 |
| `\ywFooterPageSetup{字体}{字号}` | 页脚页码字体 / 字号 |
| `\ywFooterNumBox{...}` / `\ywFooterEvenNumBox{...}` | 奇 / 偶页页码盒宽 |
| `\ywFooterEvenIndent{...}` | 偶数页页脚左缩进 |
| `\ywFooterRightOverhang{...}` | 奇数页页脚右悬，默认 12bp |
| `\ywFooterNumRaise{...}` | 偶数页页码抬升 |
| 字体角色宏 | `\YWNoteFont`、`\YWFooterFont`、`\YWMarkFont`、`\YWBodyFont`、`\YWProseFont` 等：注释/页脚/圈码/诗句/叙事正文字体；未定义时回退 `\YWSerif` 等 |

## 输入清单

一本书的 `content.tex` 按原书板块顺序写；有哪个板块就写哪个，不要求每本书齐全：

- 栏目题：`\ywSectionName{...}` + `\ywSectionIcon{...}` + `\ywSectionTitle`
- 诗题/作者：`\ywPoemTitle`、`\ywPoemAuthor`
- 诗句：`ywPoemBody`
- 赏析/助读：`ywCommentary`；如果带板块标题，先写 `\ywBlockIcon{...}` 和 `\ywBlockTitle{...}`，正文用 `ywBlockBody`
- 学习提示：`\ywBlockIcon{...}` + `\ywBlockTitle{学习提示}` + `ywBlockBody`
- 学习提示后的虚线引文框：原版有就加 `ywQuoteBox` + 多条 `\ywQuoteItem`，没有就省略
- 注释：`ywNotes` + 多条 `\ywNote`

## 第一单元页型

第一单元的语义模板不再走逐字复刻，而是用下列页型表达；完整示例见 `books/unit1/`。旧逐字成品保留在独立学习仓库；其冻结 PDF 通过素材导入脚本进入 `_assets/lower/baseline/`，供回归。

| 命令/环境 | 用途 |
|---|---|
| `\ywUnitTitle{...}` | 单元扉页大标题，31.5bp |
| `ywUnitIntro` | 单元导语，13bp/24bp，首行缩进 |
| `\ywUnitIntroSetup{左}{右}{上}` | 单元导语左右缩进与上间距 |
| `ywProse` + `\ywProseSetup{12bp}{21bp}` | 叙事/讲解正文，12bp/21bp |
| `ywQuote` | 引文，10.5bp/18bp |
| `\ywFigure[宽度]{图片}{图注}` | 插图与图注；宽度可省略，默认整行 |

## 版式约定

- 默认 A4、白底、无页眉；栏目题放在正文流里，不放进页眉。
- 页脚默认继承 `\ywSectionName`，拼页码；需要不同文字时用 `\ywFooterText` 覆盖，不设栏目名时只有页码。
- 诗句三种环境：`ywPoemBody` 每行在诗栏内居中；`ywPoemBodyLeft` 左对齐、缩进由内容显式给；`ywPoemBodyBlock` 句间左对齐、整块按最宽行居中。诗句内部空格用 `\ywGap` 或 `\hphantom`；不要用固定宽度的多行节点。
- 页级接口（`\ywPageTop`、`\ywPageRule`、`\ywNoteSetup`、`\ywNotesTracking`、`\ywTextTracking` 等）只影响当前页或重置前的后续文本；content.tex 逐页校准后应立即重置。
- 注释区默认两栏；每条注释是一个不可拆分的盒子，避免一条注被拆到两栏或两页。
- 注释字号是书级固定样式，由 `\ywNoteSetup` 在书稿开头设置一次；不按每页注释量自动改字号。一页放不下就自然换页，或由 Agent 拆页。

## 校验

模板输出没有原版可逐像素对照时，按版面验收：页数、标题/正文/注释层级、分栏、页脚、缺字和溢出。旧两本复刻的冻结基准位于 `_assets/lower/baseline/`，继续用 `tools/compare_pdf.py` 做像素和文本层回归。

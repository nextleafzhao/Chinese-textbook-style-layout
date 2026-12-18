# 古诗词诵读

四首诗的语义化排版，按原版页序显式分页：

1. 《拟行路难（其四）》/ 鲍照，页 115
2. 《客至》/ 杜甫，页 116
3. 《登快阁》/ 黄庭坚，页 117
4. 《临安春雨初霁》/ 陆游，页 118

## 编译

```powershell
cd books/poem
xelatex main.tex
xelatex main.tex
```

`main.tex` 设置栏目名、书名、页码起点和字号；`content.tex` 只写诗题、作者、诗句、赏析、注释，页与页之间用 `\newpage`。

## 字体

`fonts/fonts.tex` 只登记本书字体：`ssjw-poem-full` 用于诗句/注释，`zysky-poem-full` 用于诗题，`fsjw-poem-full` 用于作者，`kt-poem-full` 用于赏析，`zysjw-poem-full` 用于栏目题，`dx-poem-full` 用于页码。`*-full.ttf` 是按字体族合并后的子集，放在`_fonts/lower/poem/` 内，不写回全局字体表。

## 与原版的关系

原版指 `学习源/普通高中教科书·语文·选择性必修·下册_古诗词诵读.pdf`，以及与其肉眼难辨的 `v2.0`/`v2.1` 复刻 PDF/tex。`_assets/lower/baseline/poem.pdf` 只在肉眼一致时才视为原版。本书用原版 `_assets/lower/bg/poem/p01..p04.png` 作为去文字底图，保留栏目图标、注释上方细分隔线等非文字元素。

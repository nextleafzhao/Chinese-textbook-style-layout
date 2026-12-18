#!/usr/bin/env python3
"""Check every semantic page against the frozen reference text, in reading order.
Requires PyMuPDF. Does not rewrite either PDF or silently ignore arbitrary differences.
"""
import argparse
from collections import Counter
import difflib
import re
from pathlib import Path
import fitz

BOOKS = {'unit1': 19, 'poem': 4, 'practice-jianyuling': 2}
CAPTIONS = {4: '屈子行吟图［明］陈洪绶作', 15: '蜀道难图［元］赵孟頫作',
            17: '钱塘秋潮图（局部）［南宋］佚名作', 18: '淮扬洁秋图（局部）［清］石涛作'}
LESSONS = {2: '1', 7: '2', 14: '3', 17: '4'}


def compact(text):
    return re.sub(r'\s+', '', text)


def canonical(page, book, number, reference=False):
    # Text blocks in PDF stream order; use spatial regions only where the
    # original PDF paints floating parts out of reading order.
    blocks = [(b[1], compact(b[4])) for b in page.get_text('blocks') if b[6] == 0]
    blocks = [(y, t) for y, t in blocks if t]
    printed = number if book == 'unit1' else number + 114
    footer = ((str(printed) + '语文选择性必修下册') if printed % 2 == 0 else
              (('第一单元' if book == 'unit1' else '古诗词诵读') + str(printed)))
    expected_footer = not (book == 'unit1' and number == 1)
    found = [t for y, t in blocks if y > 780 and t == footer]
    if len(found) != int(expected_footer):
        raise ValueError(f'{book} p{number}: unexpected footer count {len(found)}')
    blocks = [(y, t) for y, t in blocks if not (y > 780 and t == footer)]
    prefix = []
    suffix = []
    if book == 'unit1':
        for mapping, dest in ((LESSONS, prefix), (CAPTIONS, suffix)):
            if number in mapping:
                wanted = mapping[number]
                matches = [(y, t) for y, t in blocks if t == wanted or (mapping is CAPTIONS and wanted in t)]
                if len(matches) != 1 or matches[0][1].count(wanted) != 1:
                    raise ValueError(f'{book} p{number}: missing/duplicate floating item {wanted}')
                index = blocks.index(matches[0])
                y, t = blocks.pop(index)
                rest = t.replace(wanted, '', 1)
                if rest:
                    blocks.insert(index, (y, rest))
                dest.append(wanted)
        if number in (6, 13, 16, 19):
            heading = [(y, t) for y, t in blocks if t == '学习提示']
            if len(heading) != 1:
                raise ValueError(f'{book} p{number}: missing/duplicate learning heading')
            blocks.remove(heading[0])
            # Heading appears before the prose (after the poem on p16/p19).
            blocks.append(heading[0])
        # Stable sorting by region preserves left-column then right-column
        # footnote order and inline circled markers, unlike sorting all lines by y.
        if number in (6, 13):
            blocks.sort(key=lambda b: 0 if b[1] == '学习提示' else 1)
        elif number in (12, 18):
            split = 500 if number == 12 else 620
            blocks.sort(key=lambda b: b[0] >= split)
        elif number in (16, 19):
            poem_end = 260 if number == 16 else 190
            blocks.sort(key=lambda b: 0 if b[0] < poem_end else 1 if b[1] == '学习提示' else 2 if b[0] < 600 else 3)
    elif number == 1:
        blocks.sort(key=lambda b: 0 if b[1] == '古诗词诵读' else 1)
    text = ''.join(prefix + [t for _, t in blocks] + suffix + ([footer] if expected_footer else []))
    if book == 'unit1' and reference and number in (2, 8):
        # Known legacy Rope cmap mappings, not arbitrary punctuation stripping.
        for old, new in {'@7': '㉗', '@8': '㉘', '@9': '㉙', '#0': '㉚', '#1': '㉛'}.items():
            text = text.replace(old, new)
    if book == 'unit1' and number == 4 and reference:
        # Seven outlined glyphs are visible but absent from the frozen text layer.
        # Restore them only at their verified textual locations.
        for old, new in [('修姱以羁', '修姱以鞿羁'), ('以蕙兮', '以蕙纕兮'),
                         ('以（jī）羁', '以鞿（jī）羁'), ('美好。羁，', '美好。鞿羁，'),
                         ('约束。，马缰绳', '约束。鞿，马缰绳'),
                         ('以蕙（xiāng）', '以蕙纕（xiāng）'), ('佩兰。，佩带', '佩兰。纕，佩带')]:
            if text.count(old) != 1:
                raise ValueError(f'p4 reference glyph anchor not unique: {old}')
            text = text.replace(old, new, 1)
    if book == 'unit1' and number == 13 and not reference:
        # xeCJKfntef renders six literal dot glyphs as emphasis, not prose.
        for old, new in [('.公.姥', '公姥'), ('.作.息', '作息'), ('.弟.兄', '弟兄')]:
            if text.count(old) != 1:
                raise ValueError(f'p13 emphasis anchor not unique: {old}')
            text = text.replace(old, new, 1)
    return text


def check(baseline, books):
    errors = []
    for book, n in BOOKS.items():
        with fitz.open(books / book / 'main.pdf') as doc:
            if len(doc) != n:
                errors.append(f'{book}: expected {n} pages, got {len(doc)}'); continue
            for i, page in enumerate(doc, 1):
                if abs(page.rect.width - 595.276) > .1 or abs(page.rect.height - 841.890) > .1:
                    errors.append(f'{book} p{i}: not A4')
                if '\ufffd' in page.get_text():
                    errors.append(f'{book} p{i}: replacement glyph')
                for block in page.get_text('blocks'):
                    if block[6] == 0 and (block[0] < -.5 or block[1] < -.5 or block[2] > page.rect.width + .5 or block[3] > page.rect.height + .5):
                        errors.append(f'{book} p{i}: text outside page')
            if book == 'practice-jianyuling':
                first, second = [compact(p.get_text()) for p in doc]
                for i in range(1, 20):
                    mark = chr(0x2460 + i - 1)
                    if first.count(mark) != 2:
                        errors.append(f'{book}: expected reference and note for {mark}')
                for word in ('翦玉令·燕辞归', '䰟', '项柳'):
                    if word not in first:
                        errors.append(f'{book}: missing {word}')
                for word in ('助读·赏析', '学习提示', '燕翩翩其辞归兮，蝉寂漠而无声。', '屈原《九辩》', '思公子兮徒离忧。', '屈原《九歌·山鬼》'):
                    if word not in second:
                        errors.append(f'{book}: missing {word}')
                print(f'{book}: {n} pages, title/19 notes/two learning sections checked')
                continue
            with fitz.open(baseline / f'{book}.pdf') as ref:
                if len(ref) != n:
                    errors.append(f'{book}: invalid baseline count'); continue
                for i, (a, b) in enumerate(zip(ref, doc), 1):
                    try:
                        x, y = canonical(a, book, i, True), canonical(b, book, i)
                    except ValueError as e:
                        errors.append(str(e)); continue
                    if x != y:
                        missing = ''.join((Counter(x) - Counter(y)).elements())
                        extra = ''.join((Counter(y) - Counter(x)).elements())
                        changes = [(op, x[j:k], y[l:m]) for op,j,k,l,m in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if op != 'equal']
                        errors.append(f'{book} p{i}: missing={missing!r}, extra={extra!r}, ordered diff={str(changes)[:240]}')
                    else:
                        print(f'{book} p{i:02}: PASS ordered text ({len(x)} characters)')
    if errors:
        print('\nFAIL:\n' + '\n'.join(errors)); return 1
    print('PASS: all semantic checks'); return 0


if __name__ == '__main__':
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, default=root / '_assets/lower/baseline')
    parser.add_argument('--books', type=Path, default=root / 'books')
    args = parser.parse_args()
    raise SystemExit(check(args.baseline, args.books))

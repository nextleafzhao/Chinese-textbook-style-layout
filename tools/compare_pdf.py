#!/usr/bin/env python3
"""逐页比较两个 PDF 的渲染结果。

用法：
    python tools/compare_pdf.py baseline.pdf new.pdf [dpi]

依赖 pymupdf 与 Pillow。仅用于校验，编译不需要它们。
"""

import sys

import pymupdf
from PIL import Image, ImageChops


def render(doc, index, dpi):
    pix = doc[index].get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main(a_path, b_path, dpi=200):
    a = pymupdf.open(a_path)
    b = pymupdf.open(b_path)
    print(f"pages: {len(a)} vs {len(b)}")
    if len(a) != len(b):
        return 1

    worst = (0, 0.0)
    for i in range(len(a)):
        ia = render(a, i, dpi)
        ib = render(b, i, dpi)
        if ia.size != ib.size:
            print(f"p{i + 1}: size {ia.size} vs {ib.size}")
            return 1

        diff = ImageChops.difference(ia, ib)
        if diff.getbbox() is None:
            print(f"p{i + 1}: identical")
            continue

        changed = sum(diff.convert("L").histogram()[1:])
        ratio = changed / (ia.size[0] * ia.size[1])
        print(f"p{i + 1}: changed_px={changed} ({ratio:.4%}) bbox={diff.getbbox()}")
        if ratio > worst[1]:
            worst = (i + 1, ratio)

    print(f"worst: p{worst[0]} {worst[1]:.4%}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    dpi = int(sys.argv[3]) if len(sys.argv) == 4 else 200
    raise SystemExit(main(sys.argv[1], sys.argv[2], dpi))

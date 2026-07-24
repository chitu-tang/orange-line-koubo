#!/usr/bin/env python3
"""橙线口播配图 · 字幕后期添加脚本

用法:
    python3 add_caption.py 输入.png "字幕文字" 输出.png

规范（与 SKILL.md 一致）:
    左下角一条短橙线 (#F97316) + 其下浅灰字幕 (#9CA3AF)。
    字体优先 macOS 圆体 (Yuanti SC)，回退宋体 (Songti SC)。
"""
import glob
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ORANGE = "#F97316"
GRAY = "#9CA3AF"

_FONT_PATHS = None


def _font_candidates() -> list:
    global _FONT_PATHS
    if _FONT_PATHS is None:
        _FONT_PATHS = (
            glob.glob(
                "/System/Library/AssetsV2/com_apple_MobileAsset_Font*/**/Yuanti.ttc",
                recursive=True,
            )
            + [
                "/System/Library/Fonts/Supplemental/Yuanti.ttc",
                "/System/Library/Fonts/Supplemental/Songti.ttc",
            ]
        )
    return _FONT_PATHS


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in _font_candidates():
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    print("警告: 未找到圆体/宋体，使用 PIL 默认字体（可能不支持中文）", file=sys.stderr)
    return ImageFont.load_default()


def add_caption(src: str, caption: str, dst: str) -> None:
    if not os.path.exists(src):
        print(f"错误: 找不到输入文件 {src}", file=sys.stderr)
        sys.exit(1)

    if len(caption) > 12:
        print(f"警告: 字幕 {len(caption)} 字，超过 12 字规范", file=sys.stderr)

    with Image.open(src) as im:
        img = im.convert("RGB")
    w, h = img.size
    draw = ImageDraw.Draw(img)

    font_size = max(12, int(h * 0.032))
    font = load_font(font_size)

    x0 = int(w * 0.05)
    line_y = int(h * 0.88)
    line_len = int(w * 0.07)
    line_w = max(4, int(h * 0.007))

    # 短橙线
    draw.rectangle([x0, line_y, x0 + line_len, line_y + line_w], fill=ORANGE)
    # 橙线下方浅灰字幕
    text_y = line_y + line_w + int(h * 0.018)

    # 越界校验（保存前）
    text_w = draw.textlength(caption, font=font)
    if x0 + text_w > w * 0.95:
        print("警告: 字幕超出安全区", file=sys.stderr)
    if text_y + font_size > h:
        print("警告: 字幕纵向越界", file=sys.stderr)

    draw.text((x0, text_y), caption, font=font, fill=GRAY)

    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    img.save(dst)
    print(f"已保存: {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print('用法: python3 add_caption.py 输入.png "字幕文字" 输出.png', file=sys.stderr)
        sys.exit(1)
    add_caption(sys.argv[1], sys.argv[2], sys.argv[3])

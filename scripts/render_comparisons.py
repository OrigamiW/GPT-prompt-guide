#!/usr/bin/env python3
"""Render exact-text comparison cards: python scripts/render_comparisons.py --font /path/to/CJK-font.otf.

Requires Pillow. Input: examples/comparisons.json. Output: assets/comparisons/*.png.
No model call is used. Every answer is a human-readable illustrative example.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WIDTH = 1600
MARGIN = 64
GAP = 32
COL = (WIDTH - 2 * MARGIN - GAP) // 2
PAD = 34
COLORS = dict(bg='#F3F4F6', ink='#18212C', muted='#526171', border='#D6DDE5', before='#7A4B38', after='#12645B')


def find_font(provided: str | None) -> Path:
    if provided:
        p = Path(provided).expanduser()
        if not p.is_file():
            raise SystemExit(f'Font not found: {p}')
        return p
    candidates = [
        Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),
        Path('/usr/share/fonts/truetype/noto/NotoSansSC-Regular.ttf'),
        Path('/System/Library/Fonts/PingFang.ttc'),
        Path('C:/Windows/Fonts/msyh.ttc'),
    ]
    for p in candidates:
        if p.is_file():
            return p
    try:
        output = subprocess.check_output(['fc-list', ':lang=zh', 'file'], text=True)
        for line in output.splitlines():
            p = Path(line.split(':')[0])
            if p.is_file():
                return p
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass
    raise SystemExit('Provide a Chinese font: --font /path/to/NotoSansCJKsc-Regular.otf')


class FontPair:
    def __init__(self, cjk_path, latin_path, size):
        self.cjk = ImageFont.truetype(str(cjk_path), size)
        self.latin = ImageFont.truetype(str(latin_path), size)
        self.size = size

    def runs(self, text):
        chunks = []
        for c in text:
            face = self.latin if ord(c) < 0x2E80 else self.cjk
            if chunks and chunks[-1][0] is face:
                chunks[-1] = (face, chunks[-1][1] + c)
            else:
                chunks.append((face, c))
        return chunks

    def getlength(self, text):
        return sum(face.getlength(run) for face, run in self.runs(text))


def paint_text(draw, xy, text, font, fill, anchor='lt'):
    if not isinstance(font, FontPair):
        draw.text(xy, text, font=font, fill=fill, anchor=anchor)
        return
    x, y = xy
    for face, run in font.runs(text):
        draw.text((x, y + font.size), run, font=face, fill=fill, anchor='ls')
        x += face.getlength(run)


def wrap(text: str, font, width: int) -> list[str]:
    # Character wrapping also handles mixed Chinese/math text without losing content.
    lines: list[str] = []
    for paragraph in text.split('\n'):
        if not paragraph:
            lines.append('')
            continue
        line = ''
        for c in paragraph:
            if line and font.getlength(line + c) > width:
                if (c in '，。；：！？、）】》」』”’.,;:!?)]' or line[-1] in '（【《「『“‘([') and len(line) > 1:
                    lines.append(line[:-1])
                    line = line[-1] + c
                else:
                    lines.append(line)
                    line = c
            else:
                line += c
        lines.append(line)
    return lines


def draw_lines(draw, lines, xy, font, fill, step):
    x, y = xy
    for line in lines:
        paint_text(draw, (x, y), line, font=font, fill=fill)
        y += step
    return y


def render(item: dict, index: int, font_path: Path, latin_path: Path, output: Path):
    font = lambda size: FontPair(font_path, latin_path, size)
    title_font, body_font, question_font, label_font, small_font = (font(n) for n in (48, 31, 31, 30, 25))
    title = wrap(item['title'], title_font, WIDTH - 2*MARGIN - 100)
    question = wrap(item['question'], question_font, WIDTH - 2*MARGIN - 2*PAD)
    before = wrap(item['before'], body_font, COL - 2*PAD)
    after = wrap(item['after'], body_font, COL - 2*PAD)
    note = wrap(item.get('note', ''), small_font, WIDTH - 2*MARGIN - 2*PAD)
    title_y = 88
    question_y = title_y + len(title)*66 + 32
    question_height = 68 + len(question)*46
    cards_y = question_y + question_height + 32
    card_height = max(390, 125 + max(len(before), len(after))*49 + 38)
    note_y = cards_y + card_height + 30
    note_height = 46 + len(note)*39 if note else 0
    footer_y = note_y + note_height + 30
    height = footer_y + 58
    canvas = Image.new('RGB', (WIDTH, height), COLORS['bg'])
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((MARGIN, 32, MARGIN+186, 64), radius=12, fill='#E0E6ED')
    paint_text(draw, (MARGIN+14, 38), 'GPT PROMPT GUIDE', font=font(17), fill=COLORS['muted'], anchor='lt')
    paint_text(draw, (WIDTH-MARGIN-75, 33), f'{index:02d}', font=font(31), fill=COLORS['muted'], anchor='lt')
    draw_lines(draw, title, (MARGIN, title_y), title_font, COLORS['ink'], 66)
    draw.rounded_rectangle((MARGIN, question_y, WIDTH-MARGIN, question_y+question_height), radius=20, fill='#E6EBF1')
    paint_text(draw, (MARGIN+PAD, question_y+20), '同一个问题', font=small_font, fill=COLORS['muted'], anchor='lt')
    draw_lines(draw, question, (MARGIN+PAD, question_y+61), question_font, COLORS['ink'], 46)
    for x, lines, label, accent, top_fill in [
        (MARGIN, before, '未加指令前 · 示例', COLORS['before'], '#F7EDE7'),
        (MARGIN+COL+GAP, after, '加了指令后 · 示例', COLORS['after'], '#E3F3ED'),
    ]:
        draw.rounded_rectangle((x, cards_y, x+COL, cards_y+card_height), radius=22, fill='white', outline=COLORS['border'], width=2)
        draw.rounded_rectangle((x+2, cards_y+2, x+COL-2, cards_y+85), radius=20, fill=top_fill)
        draw.rectangle((x+2, cards_y+50, x+COL-2, cards_y+85), fill=top_fill)
        paint_text(draw, (x+PAD, cards_y+26), label, font=label_font, fill=accent, anchor='lt')
        draw_lines(draw, lines, (x+PAD, cards_y+117), body_font, COLORS['ink'], 49)
    if note:
        paint_text(draw, (MARGIN+PAD, note_y+5), '改动要点', font=small_font, fill=COLORS['after'], anchor='lt')
        draw_lines(draw, note, (MARGIN+PAD, note_y+45), small_font, COLORS['muted'], 39)
    draw.line((MARGIN, footer_y-16, WIDTH-MARGIN, footer_y-16), fill=COLORS['border'], width=2)
    paint_text(draw, (MARGIN, footer_y+2), '说明性示例 · 用于展示回答方式的差异', font=small_font, fill=COLORS['muted'], anchor='lt')
    output.mkdir(parents=True, exist_ok=True)
    target = output / (item['slug'] + '.png')
    canvas.save(target, optimize=True)
    print(f'{target.relative_to(ROOT)}  {WIDTH} × {height}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', help='CJK TrueType/OpenType font path')
    parser.add_argument('--latin-font', help='Latin/math font; defaults to DejaVu Sans, Arial or Helvetica')
    args = parser.parse_args()
    font_path = find_font(args.font)
    latin_paths = [Path(args.latin_font)] if args.latin_font else [Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'), Path('C:/Windows/Fonts/arial.ttf'), Path('/System/Library/Fonts/Helvetica.ttc')]
    latin_path = next((p for p in latin_paths if p.is_file()), None)
    if latin_path is None:
        raise SystemExit('Provide a Latin/math font: --latin-font /path/to/DejaVuSans.ttf')
    entries = json.loads((ROOT/'examples/comparisons.json').read_text(encoding='utf-8'))
    if isinstance(entries, dict):
        entries = entries['examples']
    for index, item in enumerate(entries, 1):
        render(item, index, font_path, latin_path, ROOT/'assets/comparisons')


if __name__ == '__main__':
    main()

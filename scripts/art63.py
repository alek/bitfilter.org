# Cover for article 5.03: python3 scripts/art63.py issues/5/articles/03/images
# Greyscale, no text: a block-letter header built from character cells above a ragged column of
# "text" lines and a long greetings list, the layout of a 1990s .txt zine. Original composition.
import os, sys, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480; random.seed(63)
im = Image.new('L', (W, H), 8); d = ImageDraw.Draw(im)
cw, ch = 8, 12                      # one character cell
cols = W // cw
# block header: five 5x7 glyph shapes drawn with filled cells
# five abstract 5x7 glyph-like shapes (mirror-symmetric random cells), so no real letters are spelled
GLY = []
for g in range(5):
    rows = []
    for r in range(5):
        half = [random.random() < 0.55 for _ in range(3)]
        rows.append(''.join('1' if v else '0' for v in half[:2] + [half[2]] + half[:2][::-1]))
    GLY.append(' '.join(rows + ['00000', '00000']))
x0, y0 = 6, 3
for g, rows in enumerate(GLY):
    for r, line in enumerate(rows.split()):
        for c, bit in enumerate(line):
            if bit == '1':
                for dy in range(2):
                    for dx in range(2):
                        X = (x0 + g * 13 + c * 2 + dx) * cw; Y = (y0 + r * 2 + dy) * ch
                        d.rectangle([X + 1, Y + 1, X + cw - 1, Y + ch - 1], fill=235)
# rule
d.rectangle([6 * cw, 19 * ch + 4, (cols - 6) * cw, 19 * ch + 6], fill=150)
# body text: ragged lines of short "words"
y = 21
while y < 34:
    x = 6; end = cols - 6 - random.randint(0, 12)
    while x < end:
        n = random.randint(2, 9)
        if x + n > end: break
        d.rectangle([x * cw + 1, y * ch + 3, (x + n) * cw - 1, y * ch + ch - 3], fill=170)
        x += n + 1
    y += 1
# greetings: a long dim run of short handles
y = 35
while y < 39:
    x = 6
    while x < cols - 10:
        n = random.randint(3, 7)
        d.rectangle([x * cw + 1, y * ch + 4, (x + n) * cw - 1, y * ch + ch - 4], fill=90)
        x += n + 2
    y += 1
im.save(f'{OUT}/cover.png')

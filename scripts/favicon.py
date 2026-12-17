# Draws the bitfilter favicon: a pixel "b" in bone on charcoal, with one signal-orange bit.
# Writes favicon.svg, favicon.ico (16, 32, 48), apple-touch-icon.png (180) and icon-512.png to the site root.
import pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
BG, FG, SIG = (0x22, 0x25, 0x24), (0xe0, 0xd8, 0xc8), (0xdd, 0x7a, 0x2b)
GRID = [
    '........',
    '.#......',
    '.#......',
    '.####...',
    '.#...#..',
    '.#...#..',
    '.####.o.',
    '........',
]
N = len(GRID)

def hexc(c): return '#%02x%02x%02x' % c

rects = []
for y, row in enumerate(GRID):
    for x, ch in enumerate(row):
        if ch != '.':
            rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{hexc(FG if ch == "#" else SIG)}"/>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" shape-rendering="crispEdges">'
       f'<rect width="{N}" height="{N}" fill="{hexc(BG)}"/>' + ''.join(rects) + '</svg>\n')
(root / 'favicon.svg').write_text(svg)

def render(size):
    small = Image.new('RGB', (N, N), BG)
    for y, row in enumerate(GRID):
        for x, ch in enumerate(row):
            if ch != '.': small.putpixel((x, y), FG if ch == '#' else SIG)
    return small.resize((size, size), Image.NEAREST)

render(48).save(root / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
render(180).save(root / 'apple-touch-icon.png')
render(512).save(root / 'icon-512.png')
print('wrote favicon.svg favicon.ico apple-touch-icon.png icon-512.png')

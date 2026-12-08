"""Title key art: the Marlow house, unlit, with one red window (Rose's room) like a REC lamp.
A second version adds the two sisters at the upstairs windows; the game shows it only in the lake's reflection.

Output: godot/assets/title/house.png, house_ghost.png (RGBA, edges fade to ink), title_meta.json
Run from the repo root: python3 -I art/title/make_title.py
"""
import json
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "godot/assets/scenes/s01_exterior_dusk")
OUT = os.path.join(ROOT, "godot/assets/title")
os.makedirs(OUT, exist_ok=True)

INK = (14, 13, 11)
PAPER = (239, 233, 216)
RED = (204, 20, 31)

CROP = (110, 40, 1474, 950)      # house + tree band, down to the porch step (the waterline)
W2 = (645, 310, 735, 450)        # upstairs window, left of centre: Lily
W3 = (885, 310, 985, 450)        # upstairs window, right of centre: Rose's room, lit red

im = Image.open(os.path.join(SRC, "bg.png")).convert("RGBA")
for name in ("mid", "props"):
    im.alpha_composite(Image.open(os.path.join(SRC, name + ".png")).convert("RGBA"))
px = im.load()
w, h = im.size

# 1. kill every colour: the amber window and its light go dark (the house is unlit)
for y in range(h):
    for x in range(w):
        r, g, b, a = px[x, y]
        if r - b > 50 and r > 90:

            px[x, y] = INK + (a,)

# the old lamplight on the porch roof leaves a speckled cone: ink it out
ImageDraw.Draw(im).polygon([(1035, 712), (1165, 712), (1250, 845), (925, 845)], fill=INK + (255,))

# 2. Rose's window: the glass turns red, the glint strokes stay pale
def window_glass(box):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b, a = px[x, y]
            if (r + g + b) / 3 < 80:
                yield x, y

for x, y in window_glass(W3):
    px[x, y] = RED + (255,)

lit = im.copy()

# 3. the sisters: a pale, faceless figure in Lily's window, a dark one against Rose's red
def figure(draw, box, fill, long_hair, rng):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2 + rng.uniform(-4, 4)
    top = y0 + (y1 - y0) * 0.24
    hr = (x1 - x0) * 0.17
    # shoulders and body, cut by the sill
    draw.polygon([(cx - hr * 2.3, y1), (cx - hr * 1.9, top + hr * 2.7), (cx - hr * 0.6, top + hr * 1.9),
                  (cx + hr * 0.6, top + hr * 1.9), (cx + hr * 1.9, top + hr * 2.7), (cx + hr * 2.3, y1)], fill=fill)
    draw.rectangle([cx - hr * 0.45, top + hr * 1.2, cx + hr * 0.45, top + hr * 2.1], fill=fill)
    draw.ellipse([cx - hr, top, cx + hr, top + hr * 2.3], fill=fill)
    # wet hair hanging straight down, a few strands longer than the rest
    hair_end = top + hr * (5.2 if long_hair else 3.0)
    for i in range(14):
        sx = cx - hr * 1.05 + i * (hr * 2.1 / 13)
        end = hair_end + rng.uniform(-6, 10)
        draw.line([(sx, top + hr * 0.5), (sx + rng.uniform(-1.5, 1.5), end)], fill=fill, width=3)

ghost = lit.copy()
gd = ImageDraw.Draw(ghost)
rng = random.Random(1991)
figure(gd, (W2[0] + 6, W2[1] + 4, W2[2] - 6, W2[3]), PAPER + (235,), long_hair=False, rng=rng)
figure(gd, (W3[0] + 6, W3[1] + 4, W3[2] - 6, W3[3]), INK + (255,), long_hair=True, rng=rng)

# 4. crop and let the left and right edges dissolve into ink, so the house floats in the dark
def finish(img, name):
    c = img.crop(CROP)
    cw, ch = c.size
    mask = Image.new("L", c.size, 255)
    mp = mask.load()
    fade = 170
    for x in range(cw):
        e = min(x, cw - 1 - x)
        v = 255 if e >= fade else int(255 * (e / fade) ** 1.6)
        for y in range(ch):
            top = 255 if y > 40 else int(255 * y / 40)
            mp[x, y] = min(v, top)
    c.putalpha(Image.composite(c.getchannel("A"), Image.new("L", c.size, 0), mask))
    c.save(os.path.join(OUT, name))
    return c.size

size = finish(lit, "house.png")
finish(ghost, "house_ghost.png")

# where Rose's window sits inside the cropped image (for the glow sprite), as fractions
meta = {
    "size": size,
    "rose_window": [(W3[0] - CROP[0]) / size[0], (W3[1] - CROP[1]) / size[1],
                    (W3[2] - W3[0]) / size[0], (W3[3] - W3[1]) / size[1]],
}
with open(os.path.join(OUT, "title_meta.json"), "w") as f:
    json.dump(meta, f, indent=1)

# soft red glow, additive in the game
g = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
gp = g.load()
for y in range(256):
    for x in range(256):
        d = math.hypot((x - 128) / 128, (y - 128) / 128)
        a = max(0.0, 1 - d) ** 2.2
        gp[x, y] = (255, 40, 40, int(255 * a))
g.save(os.path.join(OUT, "glow.png"))
print("ok", meta)

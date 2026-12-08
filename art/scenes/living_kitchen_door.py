"""Cut a doorway to the kitchen into the near right wall of the living room (day + night).
The doorway sits in the back wall between the window and the bookcase (bg layer, behind the armchair); the doorway shows a slice of checker-tiled kitchen floor,
a wall clock and the water pipe Dana talks about. Ink and paper only."""
import random, math
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

PAPER = (239, 233, 216, 255); INK = (14, 13, 11, 255)

def door(name, night):
    src = f"art/scenes/_v_living_nokitchen/{name}/layer_bg.png"
    im = Image.open(src).convert("RGBA")
    rnd = random.Random(11)
    W, H = im.size
    # doorway box in the wall strip (2112 space); the near jamb is thicker than the far one
    x0, x1, y0, y1 = 1478, 1612, 330, 1020
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # the kitchen beyond: a pale wash, brighter at the floor (the night version is dimmer)
    room = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0)); rd = ImageDraw.Draw(room)
    h = y1 - y0
    for y in range(h):
        v = (0.10 + 0.55 * (y / h) ** 1.6) * (0.55 if night else 1.0)
        rd.line([(0, y), (x1 - x0, y)], fill=(*PAPER[:3], int(255 * v)))
    # stipple the wash so it reads as printed light, not a gradient
    a = np.array(room)
    noise = np.random.default_rng(3).random(a.shape[:2])
    a[..., 3] = np.where(noise < a[..., 3] / 255.0, 255, 0).astype(np.uint8)
    a[..., :3] = PAPER[:3]
    room = Image.fromarray(a)
    rd = ImageDraw.Draw(room)
    # checker floor (perspective: rows get thinner towards the back)
    fy = int(h * 0.70)
    rd.rectangle([0, fy, x1 - x0, h], fill=INK)
    rows = 6; yy = fy
    for r in range(rows):
        th = int(8 + r * 7)
        cw = 16 + r * 5
        for c in range(-1, (x1 - x0) // cw + 2):
            if (r + c) % 2 == 0:
                off = (r * 7) % cw
                rd.rectangle([c * cw - off, yy, c * cw - off + cw - 1, yy + th], fill=PAPER)
        yy += th + 2
        if yy > h: break
    # the wall clock: a paper face in a black rim, hands near twenty to midnight
    cx, cy, R = (x1 - x0) // 2 + 6, int(h * 0.24), 30
    rd.ellipse([cx - R - 6, cy - R - 6, cx + R + 6, cy + R + 6], fill=INK)
    rd.ellipse([cx - R, cy - R, cx + R, cy + R], fill=PAPER)
    for k in range(12):
        ang = k / 12 * math.tau
        rd.line([(cx + math.sin(ang) * (R - 7), cy - math.cos(ang) * (R - 7)), (cx + math.sin(ang) * (R - 2), cy - math.cos(ang) * (R - 2))], fill=INK, width=3)
    for ang, ln, wdt in [(-40 / 60 * math.tau, R - 8, 3), (-0.6 / 12 * math.tau, R - 15, 5)]:
        rd.line([(cx, cy), (cx + math.sin(ang) * ln, cy - math.cos(ang) * ln)], fill=INK, width=wdt)
    # the water pipe down the far wall, with a joint
    px = 22
    rd.rectangle([px, 0, px + 9, fy], fill=INK)
    rd.rectangle([px - 4, int(h * 0.45), px + 13, int(h * 0.45) + 10], fill=INK)
    rd.line([(px + 3, 0), (px + 3, fy)], fill=PAPER, width=2)
    d.rectangle([x0, y0, x1, y1], fill=INK)
    lay.alpha_composite(room, (x0, y0))
    # the frame: a paper casing line with a broken inner edge
    for (ax, ay, bx, by, w) in [(x0 - 10, y0 - 12, x1 + 8, y0 - 12, 6), (x0 - 10, y0 - 12, x0 - 10, y1, 6), (x1 + 8, y0 - 12, x1 + 8, y1, 4)]:
        steps = 40
        for i in range(steps):
            if rnd.random() < 0.12: continue
            t0, t1 = i / steps, (i + 1) / steps
            d.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=PAPER, width=w)
    # threshold
    d.rectangle([x0 - 12, y1, x1 + 10, y1 + 8], fill=PAPER)
    # the door itself, swung open into the kitchen: a black slab with a pale edge on the near side
    d.polygon([(x0, y0), (x0 + 34, y0 + 30), (x0 + 34, y1 - 22), (x0, y1)], fill=INK)
    d.line([(x0 + 34, y0 + 30), (x0 + 34, y1 - 22)], fill=PAPER, width=3)
    d.ellipse([x0 + 22, (y0 + y1) // 2, x0 + 30, (y0 + y1) // 2 + 8], fill=PAPER)
    out = im.copy(); out.alpha_composite(lay)
    out.convert("RGB").save(f"art/scenes/{name}/layer_bg.png")
    # preview = bg + mid + props + fg
    pv = Image.open(f"art/scenes/{name}/layer_bg.png").convert("RGBA")
    for L in ["mid", "props", "fg"]:
        pv.alpha_composite(Image.open(f"art/scenes/{name}/layer_{L}.png").convert("RGBA"))
    pv.convert("RGB").save(f"art/scenes/{name}/preview.png")

door("s03_living_day", False)
door("s03_living_night", True)

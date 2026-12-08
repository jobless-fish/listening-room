# C04 redrawn: the coat hooks in the hall, in brush ink with raking light, matching the hall's order
# (left to right: the empty hook over its clean oval, the man's overcoat gone gray with dust, the girl's yellow raincoat).
# Run from the project root: python3 -I art/scenes/coat_hooks_ink.py -> art/scenes/cu_c04_coat_hooks/preview.png
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noir_inserts import Ink, W, H, S, INK, PAPER

YEL = (224, 191, 42)
HERE = os.path.dirname(os.path.abspath(__file__))

def soften(m):
    return m.filter(ImageFilter.GaussianBlur(0.7 * S))

def curve(pts, n=10):
    """Catmull-Rom through the points, closed."""
    out = []; L = len(pts)
    for i in range(L):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % L], pts[(i + 2) % L]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out

def main():
    base = Ink(404, ground=0)      # the wall, the rail, the overcoat, the oval
    top = Ink(405, ground=255)     # ink drawn over the yellow coat (multiplied on)
    r = base.r
    # ---- wall: old striped paper, a wedge of light from the door on the right
    base.poly([(0, 0), (1056, 0), (1056, 792), (0, 792)], 16)
    light = [(470, 0), (1056, 0), (1056, 792), (300, 792)]
    base.poly(light, 92)
    for x in range(-200, 1100, 34):
        base.line([(x + r.uniform(-2, 2), 0), (x + 40 + r.uniform(-2, 2), 792)], 1.4, 14, j=0.8)
    # grime: stipple heavier toward the corners
    for _ in range(2600):
        x = r.uniform(0, W); y = r.uniform(120, H)
        rr = r.uniform(0.5, 1.6)
        base.d.ellipse([*base.P(x - rr, y - rr), *base.P(x + rr, y + rr)], fill=r.choice((0, 0, 14, 60)))
    # ---- the clean oval where a mirror hung for twenty years: paler, crisp, its nail hole
    base.ell(190, 430, 108, 138, 120)
    base.ell(190, 430, 96, 126, 150)
    base.scratch([(84, 300), (300, 300), (300, 560), (84, 560)], 30, 92, 60, 1.0, 150)
    base.ring(190, 430, 109, 139, 2.4, 230, a0=200, a1=330)       # the lit edge
    base.ring(190, 430, 109, 139, 3.4, 0, a0=20, a1=160)           # the shadowed edge
    base.ell(190, 286, 4, 4, 0)
    # ---- the rail: a wooden board with grain, lit along its lower edge
    rail = [(30, 112), (1026, 104), (1030, 168), (28, 176)]
    base.poly(rail, 8)
    for k in range(7):
        y0 = 118 + k * 8 + r.uniform(-2, 2)
        base.line([(40, y0), (360, y0 + 2), (700, y0 - 1), (1020, y0 - 4)], 1.1, 90, j=1.4)
    base.line([(28, 176), (1030, 168)], 3.2, 255)
    for x in (60, 1000):
        base.ell(x, 140, 7, 7, 150); base.line([(x - 4, 140), (x + 4, 140)], 1.4, 0)
    # ---- the hooks: brass, drawn as paper with an ink core
    for x in (190, 520, 820):
        base.ell(x, 186, 11, 11, 235)
        j = [(x, 192), (x, 228)] + [(x + 14 + math.cos(math.radians(180 - k * 30)) * 14, 232 + math.sin(math.radians(180 - k * 30)) * -14 + 10) for k in range(0, 7)]
        j = [(x, 192), (x, 232)] + [(x + 14 - math.cos(math.radians(k * 30)) * 14, 232 + math.sin(math.radians(k * 30)) * 14) for k in range(0, 7)]
        base.line(j, 6, 235, j=0.3)
        base.line(j[:2], 1.6, 0, j=0.2)
    # ---- the overcoat (middle): a heavy black drape, folds picked out where the light reaches
    def cast(poly, dx=-46, dy=18):
        base.poly([(x + dx, y + dy) for x, y in poly], 0, j=3)
    oc = curve([(430, 238), (520, 226), (612, 238), (666, 320), (688, 520), (712, 780), (530, 792), (342, 780), (364, 520), (382, 320)], 8)
    cast(oc)
    base.poly(oc, 0, j=1.2)
    base.line(oc[8:60], 3.4, 210, j=0.6)        # the rim of light on the right shoulder and side
    base.poly([(470, 232), (520, 314), (572, 232), (596, 244), (520, 360), (446, 244)], 26)           # lapels, a shade lighter
    base.line([(446, 244), (520, 360), (596, 244)], 2.6, 200)
    base.line([(520, 360), (514, 780)], 2.2, 120)
    for y in (430, 520, 610):
        base.ring(538, y, 8, 8, 2, 210)
    folds = [[(620, 300), (650, 430), (660, 600), (680, 770)], [(586, 380), (600, 560), (606, 770)],
             [(404, 330), (392, 500), (380, 770)], [(450, 420), (446, 600), (440, 770)]]
    for f, w in zip(folds, (3.2, 2.0, 1.4, 1.0)):
        base.line(f, w, 230, j=1.2)
    # sleeves hanging straight down at the sides, cuffs turned
    for sl in ([(392, 300), (366, 470), (360, 620), (402, 628), (414, 470), (424, 320)], [(650, 300), (676, 470), (684, 620), (642, 628), (628, 470), (618, 320)]):
        base.line(sl[:3], 1.6, 150, j=0.8); base.line(sl[3:], 1.6, 110, j=0.8)
        base.line([sl[2], sl[3]], 2.4, 200, j=0.5)
    # dust on the shoulders: gray stipple thickest where it settled
    for _ in range(900):
        x = r.uniform(380, 668); y = r.uniform(226, 340) + abs(r.gauss(0, 40))
        if not (380 < x < 668): continue
        rr = r.uniform(0.6, 1.5); base.d.ellipse([*base.P(x - rr, y - rr), *base.P(x + rr, y + rr)], fill=r.choice((120, 160, 200)))
    base.scratch(oc, 40, 88, 120, 1.0, 70)
    # a pocket flap
    base.line([(590, 560), (660, 556)], 2.4, 200); base.line([(590, 560), (594, 574), (656, 570), (660, 556)], 1.4, 150)
    # ---- the raincoat (right): a girl's size, hood hanging down the back, yellow under the ink
    rc = curve([(762, 240), (820, 230), (880, 240), (926, 300), (946, 470), (964, 636), (826, 648), (690, 636), (704, 470), (714, 300)], 8)
    hood = curve([(820, 206), (862, 222), (878, 282), (858, 344), (820, 362), (782, 344), (762, 282), (778, 222)], 8)
    cast(rc, -34, 16)
    base.poly(rc, 255, j=0.8); base.poly(hood, 255, j=0.8)
    # cast shadow of both coats on the lit wall, to the left (the light comes from the right)
    base.poly([(704, 470), (690, 640), (672, 700), (650, 650), (668, 470)], 0, j=2)

    # accent: yellow fill (the accent layer sits on the mono, the ink 'top' layer multiplies over it)
    acc = Image.new("L", base.m.size, 0); ad = ImageDraw.Draw(acc)
    ad.polygon([base.P(*p) for p in rc], fill=255); ad.polygon([base.P(*p) for p in hood], fill=255)
    # ink on the raincoat: the hood's seam, the placket, snaps, the folds, a hatched shadow down the left side
    top.line(hood + [hood[0]], 3.0, 0)
    top.line(rc + [rc[0]], 3.2, 0)
    top.line([(790, 300), (820, 330), (850, 300)], 1.6, 0)      # the hood's centre seam
    for sl in ([(730, 300), (712, 450), (708, 600)], [(744, 330), (740, 460), (742, 600)], [(910, 300), (930, 450), (936, 600)], [(896, 330), (900, 460), (902, 600)]):
        top.line(sl, 2.4, 0, j=0.8)
    for cx0 in (725, 919):
        top.line([(cx0 - 18, 586), (cx0 + 18, 588)], 2.4, 0); top.line([(cx0 - 18, 602), (cx0 + 18, 604)], 2.4, 0)
    gloss = []
    # vinyl gloss: long paper streaks where the light from the right slides down the coat
    for (x0, y0, x1, y1, w) in ((902, 300, 926, 600, 5), (914, 330, 936, 520, 2), (848, 240, 862, 330, 3), (796, 400, 802, 600, 2)):
        gloss.append(([(x0, y0), ((x0 + x1) / 2 + 3, (y0 + y1) / 2), (x1, y1)], w))
    top.line([(820, 352), (822, 640)], 2.6, 0)
    for y in (400, 460, 520, 580):
        top.ell(834, y, 7, 7, 0); top.ell(834, y, 3, 3, 255)
    for f in ([(900, 330), (922, 470), (936, 636)], [(744, 360), (736, 500), (728, 636)], [(870, 380), (880, 520), (892, 636)]):
        top.line(f, 2.0, 0, j=1.4)
    top.scratch([(704, 300), (770, 300), (760, 640), (690, 640)], 60, 96, 120, 1.5, 0)
    top.scratch([(784, 300), (856, 300), (856, 352), (784, 352)], 24, 20, 60, 1.2, 0)   # inside the hood, in shade
    # a few drops of old rain gone to dust spots
    for _ in range(60):
        x = r.uniform(712, 948); y = r.uniform(250, 630)
        top.d.ellipse([*top.P(x - 1.6, y - 1.2), *top.P(x + 1.6, y + 1.2)], fill=0)
    for pts, w in gloss:   # cut the gloss out of the yellow so the paper shows through
        ad.line([base.P(*p) for p in base._rough(pts, step=12, j=0.5, closed=False)], fill=0, width=int(w * S), joint="curve")
    # ---- composite
    m = soften(base.m); t = soften(top.m)
    lut = lambda c: [int(INK[c] + (PAPER[c] - INK[c]) * v / 255) for v in range(256)]
    im = Image.merge("RGB", (m.point(lut(0)), m.point(lut(1)), m.point(lut(2))))
    a = acc.filter(ImageFilter.GaussianBlur(0.8 * S))
    im = Image.composite(Image.new("RGB", im.size, YEL), im, a)
    shade = Image.merge("RGB", (t.point(lambda v: int(INK[0] + (255 - INK[0]) * v / 255)),) * 3)
    im = ImageChops.multiply(im, shade)
    # paper grain over everything
    n = Image.effect_noise(im.size, 22).point(lambda v: 128 + (v - 128) // 3)
    im = ImageChops.overlay(im, Image.merge("RGB", (n, n, n)))
    out = os.path.join(HERE, "cu_c04_coat_hooks"); os.makedirs(out, exist_ok=True)
    im.save(os.path.join(out, "preview.png"), optimize=True); print("wrote", out)

if __name__ == "__main__":
    main()

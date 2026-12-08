# The attic, mixed: the roof frame from attic_v2 (black rafters against lit roof boards), but the skylight,
# light slab, floor hatch and all objects kept from the original drawing (its mid/props/fg layers stay as they are).
# Run from the project root: python3 -I art/scenes/attic_mix.py  -> s06_attic and s06_attic_tin_open layer_bg + preview
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilllife import *

VP = (528, 336)
def pt(p, t): return (VP[0] + (p[0] - VP[0]) * t, VP[1] + (p[1] - VP[1]) * t)
LF, PK, RF = (14, 720), (528, 40), (1042, 720)
OLD = os.path.join(HERE, "_v_attic_old_bg", "layer_bg.png")

def build():
    c = Canvas(606)
    NEAR, FAR = 1.35, 0.14
    slopeL = [pt(LF, NEAR), pt(PK, NEAR), pt(PK, FAR), pt(LF, FAR)]
    slopeR = [pt(RF, NEAR), pt(PK, NEAR), pt(PK, FAR), pt(RF, FAR)]
    floor = [pt(LF, FAR), pt(RF, FAR), (1300, H + 60), (-250, H + 60)]
    gable = [pt(LF, FAR), pt(PK, FAR), pt(RF, FAR)]
    for sl in (slopeL, slopeR):
        c.poly(sl, grey(0.78)); c.stipple(sl, 3000, INK, (0.5, 1.3), 200)
    for k in range(1, 26):
        u = k / 26
        for F in (LF, RF):
            q = (F[0] + (PK[0] - F[0]) * u, F[1] + (PK[1] - F[1]) * u)
            c.line([pt(q, NEAR), pt(q, FAR)], 2.0 if k % 3 else 3.0, INK, 255, 0.8)
    c.darken(slopeR, 190, 50)
    c.darken([pt(LF, FAR), pt(PK, FAR), pt(PK, 0.5), pt(LF, 0.5)], 230, 30)
    c.darken([pt(LF, 1.35), pt((274, 390), 1.35), pt((274, 390), 0.9), pt(LF, 0.9)], 170, 40)
    c.poly(gable, INK)
    # floor: black boards to the vanishing point, like the original
    c.poly(floor, INK)
    for i in range(-16, 20):
        x = 528 + i * 64
        c.broken([((VP[0] + (x - VP[0]) * (0.1 + 0.9 * t)), pt(LF, FAR)[1] + (H + 40 - pt(LF, FAR)[1]) * t) for t in [k / 30 for k in range(31)]], 1.4, grey(0.6), 200, 0.35)
    # the original skylight, light shaft, slab and floor hatch, cut out of the old drawing
    old = Image.open(OLD).convert("RGB")
    keep = Image.new("L", c.im.size, 0); d = ImageDraw.Draw(keep)
    for poly in ([(372, 586), (660, 584), (770, 734), (462, 756)],          # the slab of light
                 [(150, 672), (440, 672), (470, 792), (130, 792)]):        # the floor hatch and ladder
        d.polygon([c.P(*p) for p in poly], fill=255)
    keep = keep.filter(ImageFilter.GaussianBlur(3 * S))
    c.im.paste(old, (0, 0), keep)
    # the skylight redrawn as in the original: a dotted pane, a cross of muntins, a black cap
    pane = [(422, 297), (466, 314), (340, 462), (290, 452)]
    shaft = [pane[2], pane[1], (660, 586), (770, 734), (462, 756), (372, 586)]
    c.poly(shaft, PAPER, 40, 0.3); c.stipple(shaft, 700, PAPER, (0.4, 1.2), 150)
    for k in range(18):
        x = 380 + k * 16 + c.r.uniform(-4, 4)
        c.broken([(x, 330 + (x - 380) * 0.5), (x + c.r.uniform(-2, 2), 590)], 1.0, grey(0.6), 140, 0.5)
    # rafters: black frames over everything, far to near
    for t in (.16, .2, .25, .31, .38, .46, .56, .68, .82, 1.0, 1.22):
        th = 7 * t ** 1.3
        for F in (LF, RF):
            a = pt(F, t); b = pt(PK, t)
            nx, ny = -(b[1] - a[1]), (b[0] - a[0]); L = math.hypot(nx, ny); nx, ny = nx / L * th * 2.2, ny / L * th * 2.2
            beam = [a, b, (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)] if F is LF else [a, b, (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)]
            c.poly(beam, INK, 255, 0.6)
            c.line([a, b], 1.6 * t, grey(0.8), 200, 0.4)
        y = pt((528, 336), t)[1] - 120 * t
        xa = pt((528 - 260, 336), t)[0]; xb = pt((528 + 260, 336), t)[0]
        if t < 1.0:
            c.poly([(xa, y), (xb, y), (xb, y + th * 2), (xa, y + th * 2)], INK)
            c.line([(xa, y), (xb, y)], 1.2 * t, grey(0.7), 180, 0.3)
    # the skylight sits over the rafters it interrupts (a framed opening)
    c.poly([(p[0] + dx, p[1] + dy) for p, (dx, dy) in zip(pane, ((-9, -12), (13, -6), (10, 13), (-13, 10)))], INK)
    c.poly(pane, PAPER)
    for u in range(4, 40, 7):
        for v in range(4, 160, 7):
            x, y = quad_pt(pane, u / 44, v / 162)
            c.dot(x, y, 1.0, grey(0.72))
    c.line([quad_pt(pane, .5, 0), quad_pt(pane, .5, 1)], 4, INK)
    c.line([quad_pt(pane, 0, .45), quad_pt(pane, 1, .45)], 4, INK)
    cap = [(414, 274), (482, 300), (466, 314), (422, 297)]
    c.poly(cap, INK); c.outline(cap, 2.2, PAPER)
    c.outline(pane, 2.4, INK)
    for name in ("s06_attic", "s06_attic_tin_open"):
        im = c.finish(name, vignette=0.6, dust=300)
        out = os.path.join(HERE, name)
        im.save(os.path.join(out, "layer_bg.png"))
        # preview = bg + the original mid/props/fg
        comp = im.convert("RGBA")
        for l in ("mid", "props", "fg"):
            comp = Image.alpha_composite(comp, Image.open(os.path.join(out, f"layer_{l}.png")).convert("RGBA").resize(im.size))
        comp.convert("RGB").save(os.path.join(out, "preview.png"))

if __name__ == "__main__":
    build()

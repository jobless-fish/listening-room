# The attic redrawn as cut-paper ink: black rafters against lit roof boards, one skylight, a slab of light
# on the floor where the tin sits. Same layout as before so the hotspots still land
# (chest 229..478 x 418..640, hatbox 720..822 x 533..621, tin 511..650 x 612..778).
# Run from the project root: python3 -I art/scenes/attic_v2.py  -> s06_attic and s06_attic_tin_open (layer_bg + preview)
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilllife import *

GREEN = (107, 193, 141); GREEN_D = (58, 120, 84)
VP = (528, 330)
def pt(p, t): return (VP[0] + (p[0] - VP[0]) * t, VP[1] + (p[1] - VP[1]) * t)
LF, PK, RF = (20, 720), (528, 60), (1036, 720)

def build(tin_open):
    c = Canvas(606 + tin_open)
    NEAR, FAR = 1.35, 0.28
    slopeL = [pt(LF, NEAR), pt(PK, NEAR), pt(PK, FAR), pt(LF, FAR)]
    slopeR = [pt(RF, NEAR), pt(PK, NEAR), pt(PK, FAR), pt(RF, FAR)]
    floor = [pt(LF, FAR), pt(RF, FAR), (1300, H + 60), (-250, H + 60)]
    gable = [pt(LF, FAR), pt(PK, FAR), pt(RF, FAR)]
    # --- the roof undersides: boards running down the slope, lit by the skylight on the left
    for sl in (slopeL, slopeR):
        c.poly(sl, grey(0.78))
        c.stipple(sl, 3000, INK, (0.5, 1.3), 200)
    # board seams converging on the far end, dense, ink
    for k in range(1, 26):
        u = k / 26
        for F in (LF, RF):
            a = pt((F[0] + (PK[0] - F[0]) * u, F[1] + (PK[1] - F[1]) * u), NEAR)
            b = pt((F[0] + (PK[0] - F[0]) * u, F[1] + (PK[1] - F[1]) * u), FAR)
            c.line([a, b], 2.0 if k % 3 else 3.0, INK, 255, 0.8)
    # the light only reaches part of it: the right slope and the far end fall into shadow
    c.darken(slopeR, 200, 50)
    c.darken([pt(LF, FAR), pt(PK, FAR), pt(PK, 0.55), pt(LF, 0.55)], 230, 30)
    c.darken([pt(LF, 1.35), pt((274, 390), 1.35), pt((274, 390), 1.0), pt(LF, 1.0)], 180, 40)
    # --- the gable end: vertical boards, a round vent letting in a grey day
    c.poly(gable, INK); c.lit(gable, 528, 220, 160, 7, 90, 1.0, grey(0.5))
    vx, vy = pt((528, 360), FAR)[0], 200
    c.poly(ellipse_pts(vx, vy, 22, 22), grey(0.85)); c.line([(vx - 22, vy), (vx + 22, vy)], 3, INK); c.line([(vx, vy - 22), (vx, vy + 22)], 3, INK)
    c.outline(ellipse_pts(vx, vy, 24, 24), 3, INK)
    # --- the floor: boards to the vanishing point, dark except where the light falls
    c.poly(floor, INK)
    for i in range(-16, 20):
        x = 528 + i * 64
        c.broken([((VP[0] + (x - VP[0]) * (0.22 + 0.78 * t)), 439 + (H + 40 - 439) * t) for t in [k / 30 for k in range(31)]], 1.6, grey(0.6), 220, 0.35)
    # the skylight on the left slope, and the slab of light it throws on the floor
    sky = [pt((200, 440), 0.85), pt((330, 270), 0.85), pt((330, 270), 0.62), pt((200, 440), 0.62)]
    c.poly(sky, PAPER); c.line([quad_pt(sky, .5, 0), quad_pt(sky, .5, 1)], 4, INK); c.line([quad_pt(sky, 0, .5), quad_pt(sky, 1, .5)], 4, INK)
    c.outline(sky, 4, INK)
    slab = [(420, 660), (720, 650), (800, 800), (360, 800)]
    shaft = [sky[0], sky[1], slab[1], slab[0]]
    lay_alpha = 46
    c.poly(shaft, PAPER, lay_alpha, 0.4)
    c.stipple(shaft, 500, PAPER, (0.5, 1.4), 200)
    c.poly(slab, PAPER)
    for i in range(-4, 6):
        x = 528 + i * 64
        a = (VP[0] + (x - VP[0]) * 0.22, 439)
        # board seams across the slab, in ink
        t0 = (650 - 439) / (H + 40 - 439); t1 = (800 - 439) / (H + 40 - 439)
        c.line([(a[0] + (x - a[0]) * t0, 650), (a[0] + (x - a[0]) * t1, 800)], 2.2, INK, 230, 0.4)
    c.stipple(slab, 1400, INK, (0.4, 1.1), 200)
    # --- rafters: black frames, far to near, the near ones heavy silhouettes
    for t in (.31, .37, .45, .55, .67, .82, 1.0, 1.22):
        th = 7 * t ** 1.3
        for F in (LF, RF):
            a = pt(F, t); b = pt(PK, t)
            nx, ny = -(b[1] - a[1]), (b[0] - a[0]); L = math.hypot(nx, ny); nx, ny = nx / L * th * 2.2, ny / L * th * 2.2
            beam = [a, b, (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)] if F is LF else [a, b, (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)]
            c.poly(beam, INK, 255, 0.6)
            c.line([a, b], 1.6 * t, grey(0.8), 200, 0.4)
        # a collar tie across each frame
        y = pt((528, 330), t)[1] - 120 * t
        xa = pt((528 - 260, 330), t)[0]; xb = pt((528 + 260, 330), t)[0]
        if t < 1.0:
            c.poly([(xa, y), (xb, y), (xb, y + th * 2), (xa, y + th * 2)], INK)
            c.line([(xa, y), (xb, y)], 1.2 * t, grey(0.7), 180, 0.3)
    # --- clutter in the dark middle distance: a sheeted chair, a leaning mirror, stacked boxes, a lamp
    chair = catmull([(560, 470), (600, 440), (640, 452), (660, 520), (650, 566), (570, 570), (552, 520)], 8)
    c.shadow(chair, 12, 10, 8, 200); c.poly(chair, grey(0.85)); c.hatch(chair, 5, 60, 1.2, INK, 150); c.darken([(620, 440), (680, 440), (680, 580), (610, 580)], 160, 14)
    for f in ((590, 450, 584, 566), (620, 448, 628, 566)): c.line([(f[0], f[1]), (f[2], f[3])], 1.6, INK, 200, 0.6)
    mir = [(426, 456), (460, 452), (468, 560), (432, 566)]
    c.poly(mir, INK); c.poly([(432, 464), (456, 460), (462, 552), (438, 556)], grey(0.35)); c.line([(440, 470), (452, 540)], 2, grey(0.8))
    for (bx, by, bw, bh) in ((330, 470, 60, 40), (340, 440, 46, 32)):
        q = [(bx, by), (bx + bw, by - 4), (bx + bw, by + bh), (bx, by + bh + 4)]
        c.poly(q, INK); c.outline(q, 1.6, grey(0.6))
    c.poly([(352, 400), (372, 400), (378, 440), (346, 440)], grey(0.25)); c.line([(362, 440), (362, 470)], 3, grey(0.5))
    # --- the cedar chest (hotspot 229..478 x 418..640)
    T = [(250, 500), (455, 494), (470, 540), (236, 548)]
    front = [T[3], T[2], (470, 630), (236, 638)]
    c.shadow(T[:2] + front[2:], 22, 18, 12, 240)
    c.poly(front, INK); c.grain(front, 0, 10, grey(0.4), 200, 2, 1.2); c.lit(front, 250, 560, 220, 7, -30, 1.0, grey(0.55))
    c.poly(T, INK); c.lit(T, 300, 500, 200, 5, 0, 1.2, grey(0.7)); c.outline(T, 2.4, PAPER)
    c.line([T[3], (236, 638), (470, 630), T[2]], 2.4, PAPER, 220)
    for x in (250, 455): c.poly([(x - 6, 556), (x + 8, 556), (x + 8, 620), (x - 6, 620)], grey(0.2))
    c.poly([(342, 546), (366, 546), (366, 574), (342, 574)], grey(0.85)); c.dot(354, 562, 3.5, INK)
    # --- the hatbox (hotspot 720..822 x 533..621)
    hb = ellipse_pts(770, 560, 50, 16)
    side = ellipse_pts(770, 560, 50, 16, 0, 32, 0, 180) + ellipse_pts(770, 608, 50, 16, 0, 32, 180, 0)
    c.shadow(side, 12, 10, 6, 220)
    c.poly(side, INK); c.stipple(side, 500, grey(0.7), (0.5, 1.2), 220); c.line(ellipse_pts(770, 608, 50, 16, 0, 32, 0, 180), 2, PAPER, 200)
    c.poly(hb, grey(0.2)); c.outline(hb, 2.2, PAPER); c.line([(752, 554), (770, 546), (790, 556)], 2, PAPER, 200)
    # --- the sewing tin in the light (hotspot 511..650 x 612..778)
    tx, ty, rx, ry, dep = 582, 706, 72, 26, 30
    tside = ellipse_pts(tx, ty, rx, ry, 0, 40, 0, 180) + ellipse_pts(tx, ty + dep, rx, ry, 0, 40, 180, 0)
    c.shadow(tside, 14, 10, 6, 240)
    c.poly(tside, GREEN_D); c.hatch(tside, 4, 90, 1.0, INK, 150)
    if not tin_open:
        c.poly(ellipse_pts(tx, ty, rx, ry), GREEN); c.outline(ellipse_pts(tx, ty, rx, ry), 2.2, INK)
        c.line(ellipse_pts(tx, ty, rx - 8, ry - 3, 0, 40, 190, 330), 1.6, (200, 240, 210), 230)
        c.text((tx, ty), "A.M.", "mono", 20, INK)
    else:
        c.poly(ellipse_pts(tx, ty, rx, ry), GREEN); c.poly(ellipse_pts(tx, ty + 3, rx - 7, ry - 4), INK)
        c.poly([(tx - 46, ty - 6), (tx - 8, ty - 10), (tx - 6, ty + 10), (tx - 44, ty + 14)], grey(0.85)); c.outline([(tx - 46, ty - 6), (tx - 8, ty - 10), (tx - 6, ty + 10), (tx - 44, ty + 14)], 1.2, INK)
        c.poly([(tx + 2, ty - 16), (tx + 50, ty - 12), (tx + 46, ty + 14), (tx, ty + 10)], PAPER); c.outline([(tx + 2, ty - 16), (tx + 50, ty - 12), (tx + 46, ty + 14), (tx, ty + 10)], 1.2, INK)
        for k in range(3): c.line([(tx + 8, ty - 8 + k * 6), (tx + 40, ty - 5 + k * 6)], 1, grey(0.4))
        lid = ellipse_pts(700, 748, 44, 18, -8)
        c.shadow(lid, 8, 8, 5, 230); c.poly(lid, GREEN); c.outline(lid, 2, INK); c.text((700, 748), "A.M.", "mono", 14, INK, rot=8)
    c.outline(tside, 2.0, INK)
    # --- cobwebs in the near corners where the slopes meet the floor
    for (cx0, cy0, sx) in ((0, 0, 1), (1056, 0, -1)):
        for k in range(6):
            a = math.radians(5 + k * 16); c.line([(cx0, cy0), (cx0 + sx * math.cos(a) * 170, cy0 + math.sin(a) * 170)], 1.0, grey(0.7), 170, 0.3)
        for r in (40, 80, 120, 160):
            pts = [(cx0 + sx * math.cos(math.radians(5 + k * 16)) * r * (0.92 if k % 2 else 1), cy0 + math.sin(math.radians(5 + k * 16)) * r) for k in range(6)]
            c.line(pts, 1.0, grey(0.7), 150, 0.4)
    name = "s06_attic_tin_open" if tin_open else "s06_attic"
    im = c.finish(name, vignette=0.6, dust=300)
    out = os.path.join(HERE, name)
    im.save(os.path.join(out, "layer_bg.png"))
    blank = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for l in ("mid", "props", "fg"): blank.save(os.path.join(out, f"layer_{l}.png"))

if __name__ == "__main__":
    build(False); build(True)

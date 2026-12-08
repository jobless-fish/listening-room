# Rose's room (3 states), the kitchen and the living room at night, redrawn as cut-paper ink like attic_v2:
# paper planes with ink seams, black masses, light that falls in hatching, soft cast shadows, one accent.
# Objects stay inside the hotspot rects in godot/data/hotspots.json (1056x792 space).
# Run from the project root: python3 -I art/scenes/rooms_v2.py [rose kitchen living]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilllife import *

RED = (196, 52, 40); AMBER = (214, 140, 38); AMBER_D = (120, 70, 20); ORANGE = (232, 142, 48)

def save(c, name, vignette=0.55, dust=260):
    im = c.finish(name, vignette=vignette, dust=dust)
    out = os.path.join(HERE, name)
    im.save(os.path.join(out, "layer_bg.png"))
    blank = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for l in ("mid", "props", "fg"): blank.save(os.path.join(out, f"layer_{l}.png"))

def rect(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]

def floorboards(c, y0, vp, n=18, step=70, col=None, a=210):
    """Plank seams running from the wall line toward the vanishing point, as broken paper lines on black."""
    for i in range(-n, n + 1):
        x = vp[0] + i * step
        pts = []
        for k in range(31):
            t = k / 30
            y = y0 + (H + 40 - y0) * t
            f = (y - vp[1]) / (y0 - vp[1])
            pts.append((vp[0] + (x - vp[0]) * f * 0.55, y))
        c.broken(pts, 1.6, col or grey(0.55), a, 0.35)

def wallpaper(c, poly, x0, x1, step=24, a=150):
    for x in range(int(x0), int(x1), step):
        c.broken([(x, -10), (x, H)], 1.2, INK, a, 0.45, 5)
    c.clipped(poly, lambda l: None)

# ===================================================================== ROSE'S ROOM
def rose(variant="base"):
    c = Canvas({"base": 51, "closet_open": 52, "hatch_down": 53}[variant])
    WALL_Y = 560
    wall = rect(0, 0, 1056, WALL_Y)
    # back wall: lit paper with a faint striped paper, darkening right and toward the ceiling
    c.poly(wall, grey(0.3))
    c.lit(wall, 260, 240, 520, 5, 90, 1.3, grey(0.78), 255)
    c.stipple(wall, 4000, INK, (0.5, 1.2), 170)
    for x in range(10, 1056, 26):
        c.broken([(x, 40), (x + 1, WALL_Y)], 1.1, INK, 120, 0.5, 5)
    c.darken(rect(0, 0, 1056, 70), 220, 30)
    c.darken(rect(800, 0, 300, WALL_Y), 200, 60)
    c.darken(rect(-40, 380, 340, 200), 150, 40)
    # crown moulding and skirting
    c.poly(rect(0, 0, 1056, 36), INK); c.line([(0, 36), (1056, 36)], 2, grey(0.6), 200)
    c.poly(rect(0, WALL_Y - 18, 1056, 22), INK); c.line([(0, WALL_Y - 18), (1056, WALL_Y - 18)], 1.6, grey(0.7), 200)
    # floor
    floor = [(0, WALL_Y), (1056, WALL_Y), (1056, H), (0, H)]
    c.poly(floor, INK)
    floorboards(c, WALL_Y, (528, 300))

    # --- window (hotspot 300..650 x 89..426): night lake, far shore, a dock and a boathouse
    win = rect(318, 96, 314, 300)
    c.shadow(win, 10, 12, 8, 200)
    c.poly(rect(306, 84, 338, 324), INK)
    glass = win
    c.poly(glass, grey(0.42)); c.lit(glass, 470, 120, 260, 5, 0, 1.2, grey(0.75), 255)
    c.stipple(glass, 900, PAPER, (0.4, 1.0), 120)
    shore = [(318, 262), (360, 250), (400, 256), (440, 240), (470, 248), (520, 236), (560, 252), (632, 244), (632, 286), (318, 286)]
    c.poly(shore, INK)
    for tx in range(326, 632, 13):   # a ragged treeline
        h = 10 + c.r.random() * 22
        c.poly([(tx - 6, 262), (tx, 262 - h - (tx % 5)), (tx + 6, 262)], INK)
    lake = rect(318, 286, 314, 110)
    c.poly(lake, grey(0.3))
    for k in range(14):
        y = 292 + k * 7.5
        x = 330 + c.r.random() * 200
        c.broken([(x, y), (x + 40 + c.r.random() * 140, y)], 1.4, grey(0.85), 200, 0.4)
    # the boathouse and the dock, black on the water
    c.poly([(520, 300), (580, 300), (580, 272), (550, 254), (520, 272)], INK)
    c.poly(rect(538, 284, 14, 16), grey(0.55))
    c.poly([(420, 318), (520, 312), (522, 318), (420, 324)], INK)
    for px in (430, 460, 490, 515): c.line([(px, 322), (px, 332)], 2, INK)
    # muntins, frame, sill
    c.line([(475, 96), (475, 396)], 7, INK); c.line([(318, 246), (632, 246)], 7, INK)
    c.outline(win, 5, INK)
    c.poly([(296, 396), (654, 396), (660, 412), (290, 412)], grey(0.85)); c.outline([(296, 396), (654, 396), (660, 412), (290, 412)], 1.6, INK)
    # curtains: black falls with a lit fold edge
    for (x0, s) in ((296, 1), (654, -1)):
        cur = catmull([(x0, 70), (x0 + s * 26, 70), (x0 + s * 18, 200), (x0 + s * 30, 330), (x0 + s * 20, 420), (x0, 424)], 8)
        c.poly(cur, INK)
        c.line([(x0 + s * 22, 80), (x0 + s * 16, 210), (x0 + s * 26, 400)], 1.4, grey(0.6), 200, 0.6)
    c.line([(280, 70), (672, 70)], 5, INK)
    # the light the window throws: a slab across the desk front and the floor
    slab = [(390, 600), (700, 600), (820, 792), (300, 792)]
    c.poly([(318, 396), (632, 396), slab[1], slab[0]], PAPER, 22, 0.3)
    c.poly(slab, grey(0.82)); c.stipple(slab, 1500, INK, (0.4, 1.1), 190)
    for i in range(-3, 4):
        x = 545 + i * 70
        c.line([(545 + (x - 545) * 0.75, 600), (545 + (x - 545) * 1.15, 792)], 2.0, INK, 220, 0.4)
    c.line([(475 + 80, 600), (475 + 130, 792)], 9, INK, 230)          # the muntin's shadow
    c.line([(340, 690), (760, 690)], 9, INK, 230)

    # --- desk under the window (drawer hotspot 360..590 x 385..563)
    top = [(340, 424), (610, 424), (628, 446), (322, 446)]
    c.shadow([(322, 446), (628, 446), (628, 600), (322, 600)], 16, 20, 12, 220)
    c.poly(rect(322, 446, 306, 100), INK)
    c.poly(top, grey(0.82)); c.grain(top, 0, 5, INK, 120, 1.5, 1.0); c.outline(top, 2, INK)
    for lx in (330, 612): c.poly(rect(lx, 540, 14, 80), INK); c.line([(lx + 13, 540), (lx + 13, 618)], 1.2, grey(0.6), 180)
    drawer = rect(372, 458, 206, 70)
    c.poly(drawer, grey(0.24)); c.lit(drawer, 470, 470, 170, 5, -20, 1.1, grey(0.65), 230); c.outline(drawer, 2.4, PAPER, 210)
    lab = [(404, 474), (494, 472), (495, 492), (405, 494)]
    c.poly(lab, PAPER); c.outline(lab, 1.0, INK)
    c.text((440, 483), "TAPES", "mono", 13, INK); c.line([(468, 483), (486, 483)], 1.6, INK); c.poly([(486, 479), (492, 483), (486, 487)], INK)
    c.poly(rect(520, 486, 26, 8), grey(0.85)); c.outline(rect(520, 486, 26, 8), 1, INK)
    # on the desk: a dead lamp, a pencil cup, a notebook
    c.poly([(352, 348), (392, 348), (404, 380), (340, 380)], INK); c.line([(372, 380), (372, 420)], 3, INK); c.poly(ellipse_pts(372, 424, 20, 5), INK)
    c.line([(346, 380), (400, 380)], 1.4, grey(0.7), 200)
    cup = rect(570, 396, 22, 28); c.poly(cup, INK); c.outline(cup, 1.2, grey(0.7))
    for dx, h in ((4, 18), (10, 24), (16, 14)): c.line([(570 + dx, 396), (568 + dx + 2, 396 - h)], 2, INK)
    nb = [(440, 428), (520, 426), (526, 440), (436, 442)]; c.poly(nb, PAPER); c.outline(nb, 1.2, INK); c.line([(470, 427), (470, 441)], 1, INK)
    # a chair pushed in, black, its back rail catching the window
    ch = [(400, 520), (560, 520), (560, 532), (400, 532)]
    c.poly([(420, 520), (436, 520), (430, 650), (414, 650)], INK); c.poly([(524, 520), (540, 520), (546, 650), (530, 650)], INK)
    c.poly(ch, INK); c.line([(400, 521), (560, 521)], 1.6, grey(0.8), 220)

    # --- calendar (hotspot 78..290 x 126..378): black header, red circle on 18, red star on 23, "hide it"
    cal = [(96, 138), (274, 134), (278, 366), (100, 370)]
    c.shadow(cal, 10, 12, 7, 190)
    c.poly(cal, PAPER); c.stipple(cal, 260, grey(0.7), (0.4, 0.9), 120)
    hb = [quad_pt(cal, 0, 0), quad_pt(cal, 1, 0), quad_pt(cal, 1, .16), quad_pt(cal, 0, .16)]
    c.poly(hb, INK)
    hc = quad_pt(cal, .5, .08); c.text(hc, "OCTOBER 1991", "mono", 15, PAPER)
    c.dot(*quad_pt(cal, .5, -0.02), 3, INK)
    for i, d in enumerate("SMTWTFS"):
        c.text(quad_pt(cal, (i + .5) / 7, .2), d, "mono_r", 8, grey(0.3))
    days = {}
    for d in range(1, 32):
        k = d + 1   # Oct 1 1991 was a Tuesday
        col, row = k % 7, k // 7
        u, v = (col + .5) / 7, .3 + row * .135
        days[d] = (u, v)
        c.text(quad_pt(cal, u, v), str(d), "mono_r", 11, INK)
    for r in range(5):
        v = .25 + r * .135
        c.line([quad_pt(cal, 0.03, v), quad_pt(cal, .97, v)], 0.8, grey(0.5), 200, 0.3)
    p18 = quad_pt(cal, *days[18]); c.outline(ellipse_pts(p18[0] + 1, p18[1], 12, 10, -10), 2.2, RED, 255, 0.6)
    p23 = quad_pt(cal, *days[23]); sx, sy = p23[0] + 1, p23[1] + 11
    c.poly([(sx + math.cos(math.radians(-90 + k * 36)) * (6 if k % 2 == 0 else 2.6), sy + math.sin(math.radians(-90 + k * 36)) * (6 if k % 2 == 0 else 2.6)) for k in range(10)], RED)
    p25 = quad_pt(cal, *days[25]); c.text((p25[0] + 2, p25[1] + 11), "hide it", "hand", 9, grey(0.45))
    c.outline(cal, 1.2, grey(0.45))

    # --- corkboard (hotspot 635..918 x 90..350): PRESS cards, the J-214 syllabus
    cb = rect(648, 100, 168, 236)
    c.shadow(cb, 10, 12, 8, 200)
    c.poly(rect(642, 94, 180, 248), INK)
    c.poly(cb, grey(0.36)); c.stipple(cb, 2600, grey(0.62), (0.5, 1.3), 200); c.stipple(cb, 1200, INK, (0.5, 1.2), 200)
    c.darken(rect(760, 90, 70, 260), 110, 30)
    for (x, y, r) in ((656, 112, -3), (656, 184, 2)):
        card = [(x, y), (x + 56, y + r), (x + 56, y + r + 60), (x, y + 60)]
        c.shadow(card, 5, 6, 3, 170); c.poly(card, PAPER); c.outline(card, 1, grey(0.4))
        c.poly(rect(x + 8, y + 8, 20, 24), INK); c.dot(x + 18, y + 16, 4, grey(0.8))
        c.line([(x + 32, y + 12), (x + 50, y + 12)], 1.6, INK)
        c.text((x + 28, y + 46), "PRESS", "mono", 9, INK)
        c.dot(x + 28, y + 3, 2.6, RED)
    syl = [(720, 110), (808, 108), (810, 236), (722, 238)]
    c.shadow(syl, 6, 7, 4, 180); c.poly(syl, PAPER); c.outline(syl, 1, grey(0.4))
    c.text((765, 124), "J-214", "mono", 13, INK); c.text((765, 140), "AUDIO REPORTING", "mono", 6.5, INK)
    for k in range(7): c.line([(730, 156 + k * 11), (800 - (k % 3) * 8, 156 + k * 11)], 1.0, grey(0.45), 230, 0.3)
    c.dot(765, 112, 2.6, INK)
    note = [(656, 258), (716, 254), (718, 304), (658, 308)]
    c.poly(note, PAPER); c.outline(note, 1, grey(0.4))
    for k in range(4): c.line([quad_pt(note, .1, .2 + k * .2), quad_pt(note, .85, .2 + k * .2)], 1, grey(0.45))
    tape = [(730, 254), (806, 250), (808, 302), (732, 306)]
    c.poly(tape, PAPER); c.outline(tape, 1, grey(0.4))
    c.poly([quad_pt(tape, .12, .2), quad_pt(tape, .88, .2), quad_pt(tape, .88, .7), quad_pt(tape, .12, .7)], INK)
    for u in (.3, .7): p = quad_pt(tape, u, .45); c.outline(ellipse_pts(p[0], p[1], 7, 7), 1.6, PAPER)
    c.outline(cb, 3, grey(0.15))

    # --- shelf (hotspot 630..900 x 331..450): books, and a clean rectangle in the dust
    st = [(640, 372), (812, 372), (818, 388), (632, 388)]
    c.shadow([(632, 388), (818, 388), (818, 400), (632, 400)], 10, 14, 8, 200)
    for (bx, bw, bh, lean) in ((648, 14, 62, 0), (663, 11, 54, 0), (675, 16, 66, 0), (692, 12, 50, 8), (708, 18, 58, 0)):
        bk = [(bx + lean, 372 - bh), (bx + bw + lean, 372 - bh), (bx + bw, 372), (bx, 372)]
        c.poly(bk, INK); c.line([(bx + 2 + lean, 372 - bh + 8), (bx + bw - 2 + lean, 372 - bh + 8)], 1.2, grey(0.6), 200)
    c.poly(st, grey(0.78)); c.stipple(st, 900, INK, (0.4, 0.9), 200)
    clean = [(744, 375), (800, 375), (804, 386), (742, 386)]
    c.poly(clean, grey(0.92)); c.outline(clean, 0.8, grey(0.5), 200)
    c.poly([(632, 388), (818, 388), (818, 398), (632, 398)], INK)
    for bx in (650, 796): c.poly([(bx, 398), (bx + 8, 398), (bx + 8, 420), (bx, 404)], INK)

    # --- the closet (hotspot 817..1066 x 164..667 closed; 656..1089 x 137..689 open)
    C0, C1, CT, CB = 838, 1040, 176, 650
    c.poly(rect(C0 - 12, CT - 12, C1 - C0 + 24, CB - CT + 12), INK)
    c.line([(C0 - 12, CT - 12), (C1 + 12, CT - 12)], 2, grey(0.55), 200)
    if variant == "base":
        door = rect(C0, CT, C1 - C0, CB - CT)
        c.poly(door, grey(0.2)); c.lit(door, 850, 300, 260, 6, -50, 1.1, grey(0.6), 220)
        for (py, ph) in ((CT + 24, 190), (CT + 240, 210)):
            pn = rect(C0 + 24, py, C1 - C0 - 48, ph); c.outline(pn, 2.2, INK); c.line([(C0 + 26, py + 2), (C1 - 26, py + 2)], 1.2, grey(0.75), 200)
        c.poly(ellipse_pts(C0 + 22, 420, 7, 7), grey(0.85)); c.outline(ellipse_pts(C0 + 22, 420, 7, 7), 1.4, INK)
        c.outline(door, 2.4, grey(0.6), 200)
        c.darken(rect(960, CT, 100, CB - CT), 140, 30)
    else:
        # inside: dark, a rail, a few hanging things, a hatch in the ceiling
        inside = rect(C0, CT, C1 - C0, CB - CT)
        c.poly(inside, INK)
        c.lit(inside, C0 + 20, 420, 220, 7, -60, 1.0, grey(0.4), 200)
        c.line([(C0, CT + 70), (C1, CT + 70)], 4, grey(0.55))
        if variant == "closet_open":
            for (gx, gw) in ((866, 50), (930, 44), (990, 40)):
                g = [(gx, CT + 72), (gx + gw, CT + 72), (gx + gw + 6, CT + 260), (gx - 4, CT + 262)]
                c.poly(g, grey(0.16)); c.outline(g, 1.4, grey(0.5), 200)
                c.line([(gx + gw / 2, CT + 62), (gx + gw / 2, CT + 72)], 1.6, grey(0.6))
        # shelf with boxes along the top
        c.poly(rect(C0, CT + 40, C1 - C0, 8), grey(0.5))
        c.poly(rect(C0 + 10, CT + 14, 60, 26), grey(0.25)); c.outline(rect(C0 + 10, CT + 14, 60, 26), 1, grey(0.55))
        # the ceiling hatch, seen from below
        hx0, hx1 = 900, 1012
        if variant == "closet_open":
            c.poly([(hx0, CT - 2), (hx1, CT - 2), (hx1 - 4, CT + 10), (hx0 + 4, CT + 10)], grey(0.4))
            c.outline([(hx0, CT - 2), (hx1, CT - 2), (hx1 - 4, CT + 10), (hx0 + 4, CT + 10)], 1.6, grey(0.8))
            c.line([(956, CT + 10), (957, CT + 120)], 1.6, RED)
            c.outline(ellipse_pts(957, CT + 128, 6, 9), 1.8, RED)
        else:
            # hatch dropped open, ladder folded down to the floor, cold grey air from above
            c.poly([(hx0, CT - 12), (hx1, CT - 12), (hx1, CT + 6), (hx0, CT + 6)], grey(0.62))
            c.stipple([(hx0, CT - 12), (hx1, CT - 12), (hx1, CT + 6), (hx0, CT + 6)], 200, INK, (0.4, 1), 200)
            shaft = [(hx0, CT), (hx1, CT), (hx1 + 40, CB), (hx0 - 30, CB)]
            c.poly(shaft, PAPER, 34, 0.4); c.stipple(shaft, 600, PAPER, (0.4, 1.2), 160)
            panel = [(hx0, CT + 4), (hx1, CT + 4), (hx1 + 6, CT + 120), (hx0 + 6, CT + 120)]
            c.poly(panel, grey(0.3)); c.outline(panel, 2, grey(0.75))
            rails = ((hx0 + 14, CT + 120, hx0 - 2, CB), (hx1 - 6, CT + 120, hx1 + 16, CB))
            for (xa, ya, xb, yb) in rails:
                c.poly([(xa - 5, ya), (xa + 5, ya), (xb + 6, yb), (xb - 6, yb)], grey(0.85)); c.outline([(xa - 5, ya), (xa + 5, ya), (xb + 6, yb), (xb - 6, yb)], 1.4, INK)
            for k in range(1, 9):
                t = k / 9
                y = CT + 120 + (CB - CT - 120) * t
                xa = rails[0][0] + (rails[0][2] - rails[0][0]) * t; xb = rails[1][0] + (rails[1][2] - rails[1][0]) * t
                c.poly([(xa + 4, y - 4), (xb - 4, y - 4), (xb - 4, y + 4), (xa + 4, y + 4)], INK)
                c.line([(xa + 4, y - 4), (xb - 4, y - 4)], 1.2, grey(0.8), 220)
            c.outline(ellipse_pts(hx1 + 14, CT + 136, 5, 8), 1.6, RED)
            c.line([(hx1 + 8, CT + 118), (hx1 + 14, CT + 128)], 1.4, RED)
        # the door, swung out toward us on the left hinge
        dr = [(C0 - 4, CT - 6), (742, CT - 34), (740, CB + 34), (C0 - 4, CB + 2)]
        c.shadow(dr, 14, 18, 10, 220)
        c.poly(dr, grey(0.22)); c.lit(dr, 760, 260, 240, 6, -70, 1.1, grey(0.62), 220)
        for (v0, v1) in ((.06, .42), (.5, .93)):
            pn = [quad_pt(dr, .18, v0), quad_pt(dr, .86, v0), quad_pt(dr, .86, v1), quad_pt(dr, .18, v1)]
            c.outline(pn, 2.0, INK)
        c.poly([(742, CT - 34), (754, CT - 32), (752, CB + 32), (740, CB + 34)], INK)
        kn = quad_pt(dr, .12, .52); c.poly(ellipse_pts(kn[0], kn[1], 6, 8), grey(0.85)); c.outline(ellipse_pts(kn[0], kn[1], 6, 8), 1.2, INK)
        c.outline(dr, 2.2, grey(0.55), 200)
        if variant == "hatch_down":
            # the hook-pole, leaning in the doorway (hotspot 771..826 x 177..606)
            c.line([(812, 604), (790, 206)], 6, INK); c.line([(810, 600), (789, 210)], 1.4, grey(0.8), 220)
            hook = [(790, 206), (786, 190), (790, 180), (800, 180), (804, 190)]
            c.line(hook, 3, grey(0.85)); c.line([(804, 190), (802, 198)], 3, grey(0.85))
            c.poly(ellipse_pts(812, 606, 9, 3), INK)
    # a rug edge in the foreground, and the bed's corner cutting the frame at the lower left
    bed = [(-20, 618), (200, 626), (226, 660), (220, 800), (-20, 800)]
    c.shadow(bed, 18, 16, 12, 220)
    c.poly(bed, INK)
    blanket = [(-20, 618), (200, 626), (226, 660), (-20, 652)]
    c.poly(blanket, grey(0.82)); c.hatch(blanket, 5, 20, 1.1, INK, 170)
    c.lit([(-20, 652), (226, 660), (220, 800), (-20, 800)], 200, 660, 160, 6, 80, 1.1, grey(0.5), 200)
    c.line([(-20, 652), (226, 660)], 2, INK)
    name = {"base": "s05_rose_room", "closet_open": "s05_rose_room_closet_open", "hatch_down": "s05_rose_room_hatch_down"}[variant]
    save(c, name)

# ===================================================================== KITCHEN
def kitchen():
    c = Canvas(71)
    CY = 432   # counter top line
    # back wall above the splash: plaster, upper cabinets on both sides of the window
    c.poly(rect(0, 0, 1056, CY), grey(0.7)); c.stipple(rect(0, 0, 1056, CY), 4000, INK, (0.5, 1.2), 170)
    c.darken(rect(0, 0, 1056, 60), 200, 30)
    # tiled splash from y 210 to the counter: paper tiles with ink grout, lit near the window
    sp = rect(150, 206, 906, CY - 206)
    c.poly(sp, grey(0.82))
    for x in range(150, 1060, 28): c.line([(x, 206), (x, CY)], 1.4, INK, 210, 0.4)
    for y in range(206, CY, 28): c.line([(150, y), (1056, y)], 1.4, INK, 210, 0.4)
    c.stipple(sp, 1500, INK, (0.4, 1.0), 170)
    c.darken(rect(860, 0, 220, CY), 180, 60)
    c.darken(rect(140, 0, 120, CY), 120, 40)
    # upper cabinets: black, paper hairline seams and pulls
    for (x0, x1) in ((150, 282), (668, 1056)):
        cab = rect(x0, 30, x1 - x0, 170)
        c.shadow(cab, 10, 14, 10, 200); c.poly(cab, INK)
        n = max(1, round((x1 - x0) / 130))
        for k in range(n):
            a = x0 + (x1 - x0) * k / n; b = x0 + (x1 - x0) * (k + 1) / n
            c.outline(rect(a + 8, 40, b - a - 16, 150), 1.4, grey(0.55), 200)
            c.poly(rect(a + (b - a) / 2 - 3 + (10 if k % 2 else -10), 172, 6, 14), grey(0.85))
        c.line([(x0, 200), (x1, 200)], 2, grey(0.75), 200)
    # --- window over the sink (hotspot 296..654 x 41..310): grey day, the bare tree
    win = rect(320, 52, 312, 236)
    c.poly(rect(306, 40, 340, 260), INK)
    c.poly(win, grey(0.9)); c.lit(win, 470, 60, 300, 6, 0, 1.0, PAPER, 255)
    for k in range(12):
        y = 70 + k * 16; x = 330 + c.r.random() * 160
        c.broken([(x, y), (x + 60 + c.r.random() * 100, y)], 1.4, grey(0.55), 200, 0.4)
    c.poly([(320, 230), (400, 222), (470, 228), (560, 218), (632, 226), (632, 288), (320, 288)], grey(0.45))
    c.stipple(rect(320, 222, 312, 66), 700, INK, (0.5, 1.2), 200)
    tree = [(556, 288), (552, 210), (540, 150), (520, 96), (502, 60)]
    c.line(tree, 7, INK, 255, 1.0); c.line([(548, 190), (590, 130), (610, 96)], 4, INK); c.line([(540, 150), (500, 120)], 3, INK)
    c.line([(590, 130), (626, 120)], 2, INK); c.line([(522, 100), (546, 70)], 2.4, INK); c.line([(560, 230), (604, 196)], 3, INK)
    c.line([(476, 52), (476, 288)], 7, INK); c.line([(320, 170), (632, 170)], 7, INK)
    c.outline(win, 5, INK)
    c.poly([(300, 288), (652, 288), (660, 302), (292, 302)], grey(0.88)); c.outline([(300, 288), (652, 288), (660, 302), (292, 302)], 1.4, INK)
    c.poly(rect(296, 302, 360, 8), INK)
    # half curtain
    cur = [(316, 52), (636, 52), (636, 96)] + catmull([(600, 104), (540, 92), (476, 104), (410, 92), (350, 104)], 5, False) + [(316, 96)]
    c.poly(cur, grey(0.25)); c.line([(316, 50), (636, 50)], 4, INK)
    # window light thrown on the counter, the splash and the floor
    c.poly([(320, 288), (632, 288), (700, CY), (260, CY)], PAPER, 40, 0.4)

    # --- counter, sink and faucet
    top = [(150, CY - 14), (1056, CY - 14), (1056, CY + 8), (150, CY + 8)]
    c.poly(top, grey(0.86)); c.stipple(top, 900, INK, (0.4, 0.9), 190); c.poly(rect(150, CY + 8, 906, 6), INK)
    c.poly([(360, CY - 12), (600, CY - 12), (592, CY - 2), (368, CY - 2)], INK)
    c.line([(468, CY - 12), (468, CY - 70), (496, CY - 82), (520, CY - 74)], 6, INK); c.line([(520, CY - 74), (520, CY - 62)], 4, INK)
    c.line([(470, CY - 14), (470, CY - 68), (494, CY - 80)], 1.4, grey(0.85), 220)
    # a dish rack shadow and a rag
    c.poly([(610, CY - 14), (660, CY - 14), (654, CY - 22), (614, CY - 24)], grey(0.4))

    # --- lower cabinets and the big drawer (hotspot 287..672 x 445..568)
    low = rect(150, CY + 14, 906, 640 - CY - 14)
    c.poly(low, INK)
    for (x0, x1) in ((158, 290), (676, 808), (812, 950), (954, 1050)):
        c.outline(rect(x0, CY + 22, x1 - x0, 50), 1.4, grey(0.55), 200)
        c.outline(rect(x0, CY + 80, x1 - x0, 540 - CY - 80 + 90), 1.4, grey(0.45), 190)
        c.poly(rect((x0 + x1) / 2 - 10, CY + 44, 20, 5), grey(0.8))
    dw = rect(298, 452, 364, 108)
    c.poly(dw, grey(0.22)); c.lit(dw, 470, 452, 240, 5, -15, 1.1, grey(0.72), 240)
    c.outline(dw, 2.4, PAPER, 220)
    c.poly(rect(450, 496, 60, 9), grey(0.9)); c.outline(rect(450, 496, 60, 9), 1.2, INK)
    c.poly(rect(298, 566, 364, 72), INK); c.outline(rect(306, 572, 348, 62), 1.4, grey(0.45), 190)
    c.poly(rect(150, 630, 906, 12), INK); c.line([(150, 630), (1056, 630)], 1.2, grey(0.5), 200)

    # --- floor: checkerboard in perspective
    VP = (480, 320); y0 = 642
    c.poly(rect(0, y0, 1056, H - y0), INK)
    def fx(x, y): return VP[0] + (x - VP[0]) * (y - VP[1]) / (H - VP[1])
    rows = [y0 + (H + 20 - y0) * (k / 5) ** 1.25 for k in range(6)]
    for r in range(5):
        for k in range(-14, 16):
            if (k + r) % 2: continue
            xa, xb = -40 + k * 80, -40 + (k + 1) * 80
            q = [(fx(xa, rows[r]), rows[r]), (fx(xb, rows[r]), rows[r]), (fx(xb, rows[r + 1]), rows[r + 1]), (fx(xa, rows[r + 1]), rows[r + 1])]
            c.poly(q, grey(0.8), 255, 0.6)
    c.stipple(rect(0, y0, 1056, H - y0), 3500, INK, (0.5, 1.3), 200)
    c.darken(rect(700, y0, 400, 200), 160, 50)
    c.poly([(300, 642), (680, 642), (760, 792), (200, 792)], PAPER, 30, 0.4)
    c.darken(rect(0, y0 - 6, 1056, 30), 180, 12)

    # --- fridge at the left edge (hotspot -94..152 x 79..623)
    fr = [(-30, 84), (118, 84)] + ellipse_pts(118, 112, 30, 28, 0, 8, 270, 360)[1:] + [(148, 612), (-30, 612)]
    c.shadow([(-30, 84), (150, 84), (150, 620), (-30, 620)], 18, 14, 14, 230)
    c.poly(fr, grey(0.78)); c.stipple(fr, 1300, INK, (0.4, 1.0), 180)
    c.hatch([(80, 80), (160, 80), (160, 620), (80, 620)], 5, 90, 1.1, INK, 170)
    c.darken([(110, 80), (160, 80), (160, 620), (110, 620)], 160, 10)
    c.line([(-30, 250), (148, 250)], 3, INK)
    for (y0h, y1h) in ((150, 220), (290, 400)):
        c.poly(rect(118, y0h, 10, y1h - y0h), grey(0.95)); c.outline(rect(118, y0h, 10, y1h - y0h), 1.4, INK)
    c.outline(fr, 2.6, INK)
    c.poly(rect(-30, 600, 176, 24), INK)
    # a magnet and a curled note on the fridge
    nt = [(20, 300), (74, 296), (78, 352), (24, 356)]; c.poly(nt, PAPER); c.outline(nt, 1, grey(0.4)); c.dot(48, 300, 4, RED)
    for k in range(3): c.line([quad_pt(nt, .15, .3 + k * .2), quad_pt(nt, .8, .3 + k * .2)], 1, grey(0.5))

    # --- pill bottle on its side (hotspot 175..277 x 363..417)
    pb = [(196, 392), (248, 386), (252, 412), (200, 418)]
    c.shadow(pb, 8, 6, 4, 220)
    c.poly(pb, AMBER); c.hatch(pb, 3, 90, 1.0, AMBER_D, 200)
    lbl = [quad_pt(pb, .2, .1), quad_pt(pb, .75, .1), quad_pt(pb, .75, .9), quad_pt(pb, .2, .9)]
    c.poly(lbl, PAPER); c.line([quad_pt(lbl, .1, .4), quad_pt(lbl, .9, .4)], 1, INK); c.line([quad_pt(lbl, .1, .7), quad_pt(lbl, .7, .7)], 1, INK)
    cap = [(248, 386), (266, 384), (270, 410), (252, 412)]
    c.poly(cap, PAPER); c.outline(cap, 1.4, INK); c.outline(pb, 1.6, INK)
    for (px, py) in ((276, 414), (234, 420), (186, 412)): c.poly(ellipse_pts(px, py, 4, 2.4), PAPER); c.outline(ellipse_pts(px, py, 4, 2.4), 0.8, INK)

    # --- bourbon and a glass (hotspot 716..821 x 235..418)
    bt = [(744, 418), (744, 300), (752, 286), (762, 280), (762, 246), (774, 246), (774, 280), (784, 286), (792, 300), (792, 418)]
    c.shadow(bt, 12, 8, 8, 230)
    c.poly(bt, INK)
    liq = [(746, 330), (790, 330), (790, 416), (746, 416)]
    c.poly(liq, AMBER_D); c.hatch(liq, 4, 90, 1.0, INK, 160)
    lab = rect(748, 344, 40, 44); c.poly(lab, AMBER); c.outline(lab, 1.2, INK)
    c.poly(rect(752, 350, 32, 6), INK); c.line([(754, 366), (782, 366)], 1, INK); c.line([(756, 374), (780, 374)], 1, INK)
    c.line([(750, 304), (750, 410)], 2, grey(0.9), 230); c.poly(rect(760, 240, 16, 8), grey(0.6))
    gl = [(798, 386), (818, 386), (816, 418), (800, 418)]
    c.poly(gl, grey(0.3), 200); c.poly([(799, 404), (817, 404), (816, 418), (800, 418)], AMBER); c.outline(gl, 1.4, PAPER, 230)

    # --- moka pot (hotspot 870..938 x 319..416)
    mk = [(880, 418), (884, 376), (878, 370), (886, 362), (884, 336), (892, 326), (912, 326), (920, 336), (918, 362), (926, 370), (920, 376), (924, 418)]
    c.shadow(mk, 10, 6, 6, 220)
    c.poly(mk, grey(0.3)); c.lit(mk, 886, 340, 60, 3, 90, 1.0, grey(0.85), 230)
    c.line([(890, 330), (888, 412)], 1.6, PAPER, 230); c.line([(880, 370), (926, 370)], 2, INK)
    c.line([(920, 338), (936, 344), (936, 372), (922, 376)], 4, INK)
    c.poly(ellipse_pts(902, 323, 6, 3), INK); c.outline(mk, 1.6, INK)
    # a hanging bulb on a cord, off
    c.line([(980, 0), (980, 70)], 2, INK); c.poly(ellipse_pts(980, 82, 9, 12), grey(0.5)); c.outline(ellipse_pts(980, 82, 9, 12), 1.4, INK)
    save(c, "s11_kitchen")

# ===================================================================== LIVING ROOM, NIGHT
def living():
    c = Canvas(91)
    WY = 520
    wall = rect(0, 0, 1056, WY)
    c.poly(wall, INK)
    # the floor lamp's light on the wall: paper hatching that dies out into the dark
    c.lit([(0, 0), (1056, 0), (1056, WY), (0, WY)], 400, 230, 330, 6, 90, 1.2, grey(0.55), 230)
    c.lit([(0, 0), (1056, 0), (1056, WY), (0, WY)], 400, 230, 170, 4, 90, 1.2, grey(0.75), 230)
    c.poly(rect(0, WY - 16, 1056, 20), INK); c.line([(0, WY - 16), (1056, WY - 16)], 1.4, grey(0.45), 200)
    # floor: dark boards
    c.poly(rect(0, WY, 1056, H - WY), INK)
    floorboards(c, WY, (528, 300), 18, 70, grey(0.4), 180)
    # a window with blinds, streetlight through the slats, and the stripes it throws on the floor
    wb = rect(612, 120, 178, 200)
    c.poly(rect(602, 110, 198, 220), INK)
    for k in range(13):
        y = 124 + k * 15
        c.poly(rect(614, y, 174, 9), grey(0.85), 255, 0.5)
    c.line([(700, 120), (700, 320)], 2, INK)
    c.outline(wb, 3, INK)
    for k in range(9):
        y = 548 + k * 12
        sl = [(600 + k * 26, y), (780 + k * 30, y), (786 + k * 31, y + 6), (604 + k * 27, y + 6)]
        c.poly(sl, grey(0.6), 190, 0.6)
    # --- the door to the hall (hotspot 194..326 x 138..599): ajar, grey hall light in the gap
    c.poly(rect(200, 140, 124, 400), INK)
    gap = [(296, 146), (322, 146), (322, 536), (296, 536)]
    c.poly(gap, grey(0.7)); c.stipple(gap, 300, INK, (0.4, 1.0), 200)
    c.poly([(322, 536), (296, 536), (220, 600), (340, 600)], grey(0.55), 140, 0.6)
    dr = [(206, 146), (296, 146), (290, 536), (206, 536)]
    c.poly(dr, grey(0.12)); c.lit(dr, 300, 300, 120, 5, 90, 1.0, grey(0.4), 200)
    for (y0, y1) in ((170, 320), (350, 510)): c.outline(rect(220, y0, 60, y1 - y0), 1.6, grey(0.45), 200)
    c.poly(ellipse_pts(282, 352, 5, 5), grey(0.85))
    c.outline(rect(196, 136, 132, 404), 4, grey(0.45), 200)
    # --- the floor lamp, the one warm thing in the room
    lx = 400
    sh = [(lx - 52, 170), (lx + 52, 170), (lx + 66, 226), (lx - 66, 226)]
    c.pool(lx, 600, 260, 70, ORANGE, 40)
    c.pool(lx, 200, 140, 90, ORANGE, 70)
    c.poly(sh, ORANGE); c.hatch(sh, 4, 90, 1.0, (150, 80, 24), 170); c.outline(sh, 2, INK)
    c.poly([(lx - 66, 226), (lx + 66, 226), (lx + 60, 232), (lx - 60, 232)], (255, 214, 140))
    c.line([(lx, 232), (lx, 560)], 4, INK); c.line([(lx + 1, 236), (lx + 1, 556)], 1, (150, 80, 24), 200)
    c.poly(ellipse_pts(lx, 562, 34, 8), INK); c.outline(ellipse_pts(lx, 562, 34, 8), 1.2, (150, 80, 24), 200)
    # --- the rug and the coffee table (hotspot 353..746 x 383..660)
    rug = [(300, 590), (820, 590), (900, 740), (220, 740)]
    c.poly(rug, grey(0.46)); c.stipple(rug, 3000, INK, (0.5, 1.3), 210); c.darken([(700, 580), (920, 580), (920, 760), (700, 760)], 150, 40)
    for k in range(1, 4): c.broken([quad_pt(rug, 0.03, k / 4), quad_pt(rug, 0.97, k / 4)], 1.4, INK, 200, 0.3)
    top = [(380, 478), (720, 478), (742, 506), (358, 506)]
    c.shadow([(358, 506), (742, 506), (742, 640), (358, 640)], 20, 24, 16, 230)
    for (x0, x1) in ((370, 386), (714, 730)): c.poly([(x0, 512), (x1, 512), (x1 - 2, 640), (x0 + 2, 640)], INK)
    for (x0, x1) in ((404, 416), (684, 696)): c.poly(rect(x0, 506, x1 - x0, 110), INK)
    c.poly([(358, 506), (742, 506), (742, 516), (358, 516)], INK)
    c.poly(top, grey(0.3)); c.grain(top, 0, 5, INK, 150, 1.5, 1.0)
    c.lit(top, 420, 470, 220, 4, 0, 1.1, (236, 186, 120), 220)
    c.line([(358, 506), (742, 506)], 1.6, (240, 190, 130), 220)
    # Dana's box: dark, a paper note, a yellowed label, index tabs sticking up
    bx = [(436, 416), (560, 414), (562, 490), (438, 492)]
    c.shadow(bx, 14, 10, 8, 230)
    for k in range(5):
        tx = 446 + k * 22
        tab = rect(tx, 404 - (k % 2) * 3, 16, 14); c.poly(tab, grey(0.8) if k % 2 else (214, 200, 160)); c.outline(tab, 0.8, INK)
    c.poly([(432, 410), (566, 408), (562, 420), (436, 422)], grey(0.2))
    c.poly(bx, grey(0.16)); c.hatch(bx, 4, 60, 0.9, grey(0.35), 200)
    c.lit(bx, 440, 420, 120, 5, -30, 1.0, (210, 170, 110), 200)
    c.poly(ellipse_pts(498, 426, 12, 3), INK)
    nt = [(448, 436), (500, 434), (502, 480), (450, 482)]; c.poly(nt, PAPER); c.outline(nt, 0.8, INK)
    for k in range(5): c.line([quad_pt(nt, .12, .15 + k * .17), quad_pt(nt, .85 - (k % 2) * .15, .15 + k * .17)], 0.8, grey(0.4))
    lb = [(510, 462), (552, 461), (553, 478), (511, 479)]; c.poly(lb, (220, 196, 130)); c.outline(lb, 0.8, INK)
    c.line([quad_pt(lb, .15, .4), quad_pt(lb, .85, .4)], 1, INK); c.line([quad_pt(lb, .2, .7), quad_pt(lb, .8, .7)], 0.8, INK)
    c.outline(bx, 1.6, grey(0.55), 220)
    # the portable recorder beside it
    rc = [(590, 446), (676, 444), (678, 494), (592, 496)]
    c.shadow(rc, 12, 8, 6, 230)
    c.poly(rc, grey(0.18)); c.lit(rc, 600, 450, 80, 4, -30, 1.0, (210, 170, 110), 200)
    for k in range(5): c.poly(rect(598 + k * 15, 438, 11, 8), grey(0.75))
    win2 = rect(606, 462, 54, 22); c.poly(win2, grey(0.75)); c.outline(win2, 1, INK)
    for u in (620, 646): c.poly(ellipse_pts(u, 473, 5, 5), INK); c.outline(ellipse_pts(u, 473, 3, 3), 0.8, grey(0.8))
    c.outline(rc, 1.4, grey(0.5), 220)
    c.line(catmull([(678, 486), (700, 500), (690, 512), (720, 504)], 6, False), 1.4, INK)
    c.poly(ellipse_pts(388, 492, 16, 5), grey(0.85)); c.outline(ellipse_pts(388, 492, 16, 5), 1, INK)   # a mug ring / coaster
    # --- armchairs: black silhouettes at the edges, the lamp catching their arms
    lc = catmull([(0, 300), (120, 290), (176, 330), (180, 470), (160, 700), (0, 720)], 8)
    c.poly(lc, INK); c.line([(120, 292), (174, 330), (178, 460)], 2.2, (230, 160, 90), 230, 0.6)
    c.hatch([(110, 300), (180, 300), (180, 700), (110, 700)], 6, 80, 1.0, grey(0.4), 140)
    rc2 = catmull([(1056, 310), (930, 300), (860, 340), (854, 480), (870, 690), (1056, 712)], 8)
    c.poly(rc2, INK); c.line([(930, 302), (862, 340), (856, 470)], 2.0, grey(0.55), 220, 0.6)
    # bookshelf on the far right wall, in the dark
    for k in range(4):
        y = 120 + k * 70
        c.line([(900, y), (1056, y)], 3, grey(0.4))
        x = 906
        while x < 1050:
            w = 6 + c.r.random() * 8; h = 40 + c.r.random() * 22
            c.poly(rect(x, y - h, w, h), grey(0.2 + c.r.random() * 0.15)); x += w + 2
    c.darken(rect(880, 60, 200, 400), 120, 30)
    save(c, "s03_living_night", vignette=0.7)

if __name__ == "__main__":
    which = sys.argv[1:] or ["rose", "kitchen", "living"]
    if "rose" in which:
        for v in ("base", "closet_open", "hatch_down"): rose(v)
    if "kitchen" in which: kitchen()
    if "living" in which: living()

# Close-ups redrawn as lit ink still-lifes (3/4 view, one lamp upper-left, real surfaces, one accent).
# Same clues and text as the first versions. Run from the project root:
#   python3 -I art/scenes/closeups_v2.py [c01 c02 ...]   -> art/scenes/<name>/preview.png
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilllife import *

YEL = (224, 191, 42); RED = (200, 38, 36); BLUE = (84, 132, 210); TEAL = (63, 168, 154)
GREEN = (107, 193, 141); SALMON = (224, 119, 91); TAPE = (214, 190, 140); KRAFT = (176, 140, 96)

def keyring(c, cx, cy, s=1.0, brass=True):
    """A ring of keys lying flat: a split ring, the small brass key, two door keys, a bottle opener."""
    ring = ellipse_pts(cx, cy, 34 * s, 28 * s, -10)
    c.line(ring, 5 * s, grey(0.15)); c.line(ring, 2.2 * s, grey(0.85))
    def key(x, y, ang, L, col, hi, bow=14):
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
        bx, by = x + dx * bow, y + dy * bow
        shaft = [(bx + nx * 5, by + ny * 5), (bx + dx * L + nx * 5, by + dy * L + ny * 5),
                 (bx + dx * L - nx * 7, by + dy * L - ny * 7)]
        for k in range(4):   # the cuts
            t = L * (0.5 + k * 0.12); shaft.append((bx + dx * t - nx * (7 if k % 2 else 12), by + dy * t - ny * (7 if k % 2 else 12)))
        shaft += [(bx - nx * 6, by - ny * 6)]
        c.shadow(shaft, 6, 8, 4, 150)
        c.poly(shaft, col); c.outline(shaft, 1.6, INK)
        c.line([(bx + nx * 2, by + ny * 2), (bx + dx * L * 0.9 + nx * 2, by + dy * L * 0.9 + ny * 2)], 1.6, hi, 200)
        head = ellipse_pts(x, y, bow, bow * 0.85, ang)
        c.shadow(head, 6, 8, 4, 150); c.poly(head, col); c.outline(head, 1.8, INK)
        c.dot(x, y, bow * 0.35, INK)
        c.line(ellipse_pts(x, y, bow * 0.7, bow * 0.6, ang, 16, 200, 300), 1.6, hi, 220)
    key(cx + 20 * s, cy + 30 * s, 70, 70 * s, YEL if brass else grey(0.7), (255, 240, 170) if brass else PAPER, 16 * s)
    key(cx - 22 * s, cy + 26 * s, 112, 80 * s, grey(0.86), PAPER, 18 * s)
    key(cx - 36 * s, cy + 8 * s, 138, 74 * s, grey(0.78), PAPER, 17 * s)
    op = [(cx + 30 * s, cy - 6 * s), (cx + 88 * s, cy - 24 * s), (cx + 96 * s, cy - 4 * s), (cx + 38 * s, cy + 14 * s)]
    c.shadow(op, 6, 8, 4, 150); c.poly(op, grey(0.85)); c.outline(op, 1.6, INK)
    c.poly(ellipse_pts(cx + 78 * s, cy - 10 * s, 9 * s, 6 * s, -18), INK)

# ---------------------------------------------------------------- C06 jacket pockets
def c06():
    c = Canvas(606, bg=INK)
    # the jacket front fills the frame: black canvas; the lamp catches the upper left in broken paper strokes
    body = [(-20, -20), (1076, -20), (1076, 812), (-20, 812)]
    c.lit(body, 200, 80, 520, 7, -62, 1.3, grey(0.75), 255)
    c.lit(body, 160, 60, 300, 9, 28, 1.0, grey(0.6), 255)
    # drape folds: lit ridges as long paper lines, valleys left black
    for x0, x1 in ((120, 180), (330, 300), (840, 880), (980, 1010)):
        c.darken([(x0 - 30, -10), (x0 + 4, -10), (x1 + 6, 802), (x1 - 30, 802)], 230, 6)
        c.broken(catmull([(x0 + 10, 0), (x0 + 14, 300), (x1 + 12, 560), (x1 + 14, 792)], 12, False), 1.6, PAPER, 200, 0.35)
    # the placket: a doubled seam, stitches, two snaps
    c.darken([(540, -10), (600, -10), (604, 802), (544, 802)], 240, 4)
    c.broken([(538 + c.r.uniform(-1, 1), y) for y in range(0, 800, 20)], 1.8, grey(0.8), 230, 0.2)
    for x in (548, 574):
        pts = [(x + c.r.uniform(-1, 1), y) for y in range(0, 800, 12)]
        for p, q in zip(pts[::2], pts[1::2]): c.line([p, q], 1.6, grey(0.6), 200, 0.2)
    for y in (90, 260):
        c.shadow(ellipse_pts(562, y, 16, 16), 4, 6, 3, 160); c.poly(ellipse_pts(562, y, 16, 16), grey(0.8)); c.outline(ellipse_pts(562, y, 16, 16), 1.8, INK)
        c.poly(ellipse_pts(562, y, 6, 6), grey(0.25)); c.line(ellipse_pts(562, y, 12, 12, 0, 12, 200, 290), 1.4, PAPER, 220)
    # LEFT pocket: patch pocket, flap unbuttoned and folded up, the mouth pulled open, the keys out on the cloth
    lp = [(90, 360), (470, 350), (480, 700), (100, 712)]
    c.shadow(lp, 8, 10, 8, 200); c.poly(lp, INK); c.lit(lp, 160, 360, 300, 6, -62, 1.1, grey(0.6))
    c.outline(lp, 2.2, grey(0.7))
    for e in ([(104, 372), (110, 698)], [(458, 364), (468, 690)], [(112, 698), (468, 688)]):
        pts = [(e[0][0] + (e[1][0] - e[0][0]) * t / 40, e[0][1] + (e[1][1] - e[0][1]) * t / 40) for t in range(41)]
        for p, q in zip(pts[::2], pts[1::2]): c.line([p, q], 1.4, grey(0.55), 200, 0.2)
    mouth = catmull([(96, 362), (280, 330), (474, 352), (280, 400)], 10)
    c.poly(mouth, INK)
    c.line(catmull([(96, 362), (280, 330), (474, 352)], 10, False), 2.4, grey(0.55), 220)
    flap = [(80, 300), (486, 288), (482, 338), (84, 350)]
    c.shadow(flap, 6, 10, 6, 220); c.poly(flap, INK); c.lit(flap, 180, 290, 360, 5, -62, 1.1, grey(0.7)); c.outline(flap, 2.2, PAPER)
    c.line([(88, 306), (478, 294)], 1.6, grey(0.6), 200, 0.4)
    c.poly(ellipse_pts(282, 330, 10, 6), grey(0.6))
    keyring(c, 300, 470, 1.25)
    # RIGHT pocket: a folded ticket stub poking up out of the mouth
    stub = [(700, 250), (930, 226), (944, 420), (712, 440)]
    c.shadow(stub, 10, 14, 7, 170)
    c.poly(stub, PAPER); c.stipple(stub, 400, grey(0.7), (0.4, 0.9), 140)
    c.poly([(712, 440), (944, 420), (946, 446), (714, 464)], PAPER2)        # the folded half, just showing
    c.line([(818, 256), (830, 432)], 1.6, grey(0.55), 220, 0.3)               # the fold
    c.outline(stub, 2.0, INK, 255, 0.5)
    c.text((762, 312), "BUS", "mono", 34, INK, rot=5.5)
    c.text((764, 350), "ONE WAY", "mono", 18, INK, rot=5.5)
    c.text((884, 296), "No. 0417", "mono_r", 17, INK, rot=5.5)
    c.poly(ellipse_pts(886, 360, 13, 13), YEL); c.outline(ellipse_pts(886, 360, 13, 13), 1.6, INK)
    rp = [(640, 380), (990, 372), (998, 716), (650, 724)]
    c.shadow(rp, 8, 10, 8, 200); c.poly(rp, INK); c.lit(rp, 640, 380, 220, 6, -62, 1.0, grey(0.5)); c.outline(rp, 2.2, grey(0.6))
    for e in ([(654, 392), (662, 712)], [(978, 384), (986, 704)], [(662, 710), (986, 702)]):
        pts = [(e[0][0] + (e[1][0] - e[0][0]) * t / 40, e[0][1] + (e[1][1] - e[0][1]) * t / 40) for t in range(41)]
        for p, q in zip(pts[::2], pts[1::2]): c.line([p, q], 1.4, grey(0.45), 200, 0.2)
    c.poly([(640, 380), (990, 372), (992, 396), (642, 404)], grey(0.12))       # the pocket's lip over the stub
    c.line([(642, 404), (992, 396)], 2.0, grey(0.5), 200)
    return c.finish("cu_c06_jacket_pockets")

def planks(c, quad, n, lit=(300, 120, 600), col=PAPER, ang_grain=None):
    """Boards on a surface in perspective: seams as ink lines across the quad, lit grain strokes."""
    c.poly(quad, INK)
    c.lit(quad, *lit, 7, -20 if ang_grain is None else ang_grain, 1.2, grey(0.62))
    for i in range(1, n):
        a = quad_pt(quad, 0, i / n); b = quad_pt(quad, 1, i / n)
        c.line([a, b], 3.0, INK, 255, 0.4)
        c.broken([quad_pt(quad, t / 30, i / n + 0.008) for t in range(31)], 1.2, grey(0.7), 200, 0.4)

def box3d(c, top, h, top_col=INK, front_col=INK, lit_top=None, edge=PAPER):
    """A box seen from above-front: top quad, and the front face hanging h below its near edge."""
    tl, tr, br, bl = top
    front = [bl, br, (br[0], br[1] + h), (bl[0], bl[1] + h)]
    c.shadow([tl, tr, (tr[0], tr[1] + h), (br[0], br[1] + h), (bl[0], bl[1] + h)], 20, 22, 14, 220)
    c.poly(front, front_col); c.poly(top, top_col)
    if lit_top: c.lit(top, *lit_top)
    c.outline(top, 2.0, edge, 230, 0.5); c.line([bl, (bl[0], bl[1] + h), (br[0], br[1] + h), br], 2.0, edge, 200, 0.5)
    return front

# ---------------------------------------------------------------- C01 the key under the mat
def c01():
    c = Canvas(101)
    # the porch boards, receding to the door
    planks(c, [(150, 250), (906, 250), (1100, 800), (-44, 800)], 7, (260, 300, 620))
    # the door: black, a kick plate, the threshold lit
    c.poly([(150, -10), (906, -10), (906, 238), (150, 238)], INK)
    c.lit([(150, -10), (906, -10), (906, 238), (150, 238)], 200, 0, 300, 9, 90, 1.0, grey(0.45))
    c.poly([(220, 150), (836, 150), (836, 226), (220, 226)], INK); c.outline([(220, 150), (836, 150), (836, 226), (220, 226)], 2.0, grey(0.7))
    c.poly([(140, 236), (916, 236), (930, 258), (126, 258)], grey(0.8)); c.line([(126, 258), (930, 258)], 2.4, INK)
    # the mat: coir bristles, a dark border, the near-right corner flipped back over itself
    mat = [(250, 330), (800, 330), (860, 650), (190, 650)]
    c.shadow(mat, 10, 12, 8, 230)
    c.poly(mat, grey(0.3))
    c.lit(mat, 420, 380, 420, 2.4, 84, 1.3, grey(0.78))
    c.hatch(mat, 3.0, 96, 1.0, INK, 160, 0.5)
    c.stipple(mat, 2500, INK, (0.5, 1.4), 255)
    inner = [quad_pt(mat, .05, .08), quad_pt(mat, .95, .08), quad_pt(mat, .95, .92), quad_pt(mat, .05, .92)]
    c.outline(inner, 6.0, INK, 200, 0.8)
    c.outline(mat, 3.0, INK)
    for i, ch in enumerate("WELCOME"):
        x, y = quad_pt(mat, 0.12 + i * 0.1, 0.3)
        c.text((x, y), ch, "marker", 50, INK)
    # the flipped corner: bare boards and the key where it used to lie
    C = (860, 650); A = (630, 650); B = (828, 480)
    ax, ay = B[0] - A[0], B[1] - A[1]; L2 = ax * ax + ay * ay
    t = ((C[0] - A[0]) * ax + (C[1] - A[1]) * ay) / L2; px, py = A[0] + ax * t, A[1] + ay * t
    R_ = (2 * px - C[0], 2 * py - C[1])
    hole = [A, C, B]
    c.poly(hole, INK); c.lit(hole, 780, 600, 260, 7, -20, 1.2, grey(0.7))
    c.line([(640, 602), (860, 600)], 3.0, INK)
    kx, ky = 760, 596
    shaft = [(kx - 10, ky - 6), (kx + 64, ky + 18), (kx + 61, ky + 28), (kx + 48, ky + 24), (kx + 45, ky + 33), (kx + 35, ky + 28), (kx - 14, ky + 4)]
    c.shadow(shaft, 6, 8, 3, 220); c.poly(shaft, YEL); c.outline(shaft, 1.6, INK)
    head = ellipse_pts(kx - 16, ky - 4, 18, 14, 18)
    c.shadow(head, 6, 8, 3, 220); c.poly(head, YEL); c.outline(head, 1.8, INK); c.dot(kx - 16, ky - 4, 5, INK)
    c.line([(kx - 2, ky - 2), (kx + 56, ky + 16)], 1.6, (255, 240, 170), 230)
    flap = [A, B, R_]
    c.shadow(flap, 8, 10, 6, 230)
    c.poly(flap, grey(0.13)); c.hatch(flap, 5, 30, 1.0, grey(0.45), 200)
    c.outline(flap, 2.4, grey(0.8))
    # the far boards falling away into dark
    c.darken([(860, 300), (1100, 300), (1100, 800), (900, 800)], 120, 40)
    return c.finish("cu_c01_key_mat")

# ---------------------------------------------------------------- C02 the answering machine
def c02():
    c = Canvas(202)
    # the wall: dark, a faint striped paper
    c.poly([(-10, -10), (1066, -10), (1066, 420), (-10, 420)], INK)
    for x in range(-20, 1080, 38): c.broken([(x, y) for y in range(0, 420, 30)], 1.0, grey(0.3), 200, 0.3)
    c.lit([(-10, -10), (1066, -10), (1066, 420), (-10, 420)], 200, 120, 420, 10, 90, 1.0, grey(0.45))
    # the console top: wood, lit
    top = [(-20, 420), (1076, 420), (1076, 800), (-20, 800)]
    c.poly(top, INK); c.lit(top, 260, 520, 560, 6, -8, 1.2, grey(0.6))
    c.line([(-20, 420), (1076, 420)], 3.0, grey(0.85))
    # the machine, 3/4 from above
    T = [(170, 150), (880, 150), (980, 420), (80, 420)]
    front = box3d(c, T, 210, grey(0.72), grey(0.56), None, INK)
    c.stipple(T, 5000, INK, (0.5, 1.2), 200, bias=(900, 420, 900))
    c.stipple(front, 7000, INK, (0.5, 1.3), 220, bias=(980, 630, 900))
    c.hatch(front, 5, 90, 1.0, INK, 90)
    # the cassette well in the top, the micro-cassette inside
    well = [quad_pt(T, .08, .2), quad_pt(T, .5, .2), quad_pt(T, .5, .85), quad_pt(T, .08, .85)]
    c.poly(well, INK); c.outline(well, 2.0, grey(0.7))
    mc = [quad_pt(T, .12, .3), quad_pt(T, .46, .3), quad_pt(T, .46, .78), quad_pt(T, .12, .78)]
    c.poly(mc, grey(0.82)); c.outline(mc, 1.6, INK)
    for u in (.2, .38):
        x, y = quad_pt(T, u, .54); c.poly(ellipse_pts(x, y, 20, 12), INK); c.poly(ellipse_pts(x, y, 8, 5), grey(0.82))
    # buttons on the top, right side
    for i in range(4):
        b = [quad_pt(T, .56 + i * .1, .25), quad_pt(T, .64 + i * .1, .25), quad_pt(T, .64 + i * .1, .5), quad_pt(T, .56 + i * .1, .5)]
        c.poly(b, grey(0.8)); c.outline(b, 1.4, INK)
    x, y = quad_pt(T, .9, .72); c.poly(ellipse_pts(x, y, 10, 6), INK); c.line(ellipse_pts(x, y, 10, 6), 1.6, grey(0.8))   # the dead light
    # the masking-tape label on the front, lower left
    lab = [(150, 560), (470, 552), (472, 600), (152, 608)]
    c.shadow(lab, 2, 3, 2, 120); c.poly(lab, TAPE); c.stipple(lab, 200, grey(0.5), (0.4, 0.8), 120); c.outline(lab, 1.2, grey(0.35))
    c.text((311, 580), "DO NOT ERASE. B.", "marker", 24, INK, rot=1.2)
    # the speaker slots on the front
    for i in range(9): c.line([(640 + i * 30, 456), (640 + i * 30, 600)], 4.0, INK, 230, 0.3)
    c.text((250, 470), "AUTO-ANSWER  2000", "mono", 20, INK)
    c.text((250, 498), "INCOMING  ·  OUTGOING", "mono_r", 13, grey(0.25))
    # the cord, unplugged: a coil lying on the wood, the plug at the end
    # the coiled cord: a helix seen from the side, back strokes dim, front strokes bright
    c.line([(120, 600), (100, 650), (120, 700)], 3.0, grey(0.8))
    path = catmull([(120, 700), (300, 730), (520, 716), (720, 740), (860, 720)], 20, False)
    for k in range(len(path) - 1):
        (x0, y0), (x1, y1) = path[k], path[k + 1]
        for f in range(4):
            t = f / 4; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
            ph = (k * 4 + f) / 4.0 * math.tau / 2.2
            xa, ya = x + math.cos(ph) * 7, y + math.sin(ph) * 16
            xb, yb = x + math.cos(ph + 0.6) * 7 + 3, y + math.sin(ph + 0.6) * 16
            front_side = math.cos(ph) > 0
            c.line([(xa, ya), (xb, yb)], 2.6, grey(0.85) if front_side else grey(0.4), 255, 0.1)
    c.line([(860, 720), (920, 706), (960, 690)], 3.0, grey(0.8))
    plug = [(960, 676), (1000, 672), (1002, 704), (962, 708)]
    c.shadow(plug, 6, 8, 4, 200); c.poly(plug, grey(0.85)); c.outline(plug, 1.6, INK)
    c.line([(1002, 682), (1020, 682)], 2.4, grey(0.9)); c.line([(1002, 696), (1020, 696)], 2.4, grey(0.9))
    return c.finish("cu_c02_answering_machine_off")

# ---------------------------------------------------------------- C05 the calendar
def c05():
    c = Canvas(505)
    wall = [(-10, -10), (1066, -10), (1066, 802), (-10, 802)]
    c.lit(wall, 300, 200, 600, 12, 90, 1.0, grey(0.4))
    for x in range(-20, 1080, 44): c.broken([(x, y) for y in range(0, 800, 30)], 1.0, grey(0.25), 200, 0.3)
    x0, y0, w = 300, 50, 456
    page = [(x0, y0), (x0 + w, y0), (x0 + w + 4, 760), (x0 - 2, 764)]
    c.shadow(page, 14, 18, 10, 230)
    c.poly(page, PAPER); c.stipple(page, 900, grey(0.72), (0.4, 1.0), 120)
    # the header band, black with the month in paper, as on Rose's wall
    band = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + 120), (x0, y0 + 120)]
    c.poly(band, INK)
    # the binding nail and the stubs of torn-off months
    c.dot(x0 + w / 2, y0 - 8, 7, grey(0.8)); c.dot(x0 + w / 2, y0 - 8, 3, INK)
    for k in range(9):
        xx = x0 + 10 + k * 50
        c.poly([(xx, y0 - 2), (xx + 40, y0 - 2), (xx + 36 + c.r.uniform(-4, 4), y0 + 8), (xx + 4, y0 + 7)], PAPER2)
    c.text((x0 + w / 2, y0 + 64), "OCTOBER 1991", "mono", 40, PAPER)
    gx, gy, cw, ch = x0 + 20, y0 + 190, (w - 40) / 7, 100
    for i, d in enumerate("SMTWTFS"): c.text((gx + cw * (i + .5), gy - 30), d, "mono", 18, grey(0.3))
    for r in range(6): c.line([(gx, gy + r * ch), (gx + 7 * cw, gy + r * ch)], 1.2, grey(0.45), 255, 0.3)
    for k in range(8): c.line([(gx + k * cw, gy), (gx + k * cw, gy + 5 * ch)], 1.2, grey(0.45), 255, 0.3)
    pos = {}
    for d in range(1, 32):
        idx = 2 + d - 1; r, k = divmod(idx, 7); pos[d] = (gx + k * cw, gy + r * ch)
        c.text((gx + k * cw + 16, gy + r * ch + 16), str(d), "mono", 17, INK)
    # Rose's marks: a red ballpoint loop gone round twice on the 18th, a red star on the 23rd, pencil on the 25th
    cx, cy = pos[18][0] + cw / 2, pos[18][1] + ch / 2
    c.line(ellipse_pts(cx + 2, cy + 2, 34, 36, -8, 40, -60, 330), 2.6, RED, 240, 0.8)
    c.line(ellipse_pts(cx, cy + 4, 30, 38, 10, 40, 20, 400), 1.8, RED, 220, 0.8)
    sx, sy = pos[23][0] + cw / 2, pos[23][1] + ch * 0.62
    st = []
    for k in range(10):
        rr = 15 if k % 2 == 0 else 6.5; a = -math.pi / 2 + k * math.pi / 5
        st.append((sx + math.cos(a) * rr, sy + math.sin(a) * rr))
    c.poly(st, RED, 235, 0.6)
    hx, hy = pos[25][0] + cw / 2, pos[25][1] + ch * 0.7
    c.text((hx, hy), "hide it", "hand", 18, grey(0.5), rot=6, a=150)
    # the bottom corner curling off the wall
    curl = [(x0 + w + 4, 690), (x0 + w + 4, 760), (x0 + w - 60, 764)]
    c.poly(curl, INK); c.poly([(x0 + w + 4, 690), (x0 + w - 60, 764), (x0 + w - 30, 700)], PAPER2)
    c.outline([(x0 + w + 4, 690), (x0 + w - 60, 764), (x0 + w - 30, 700)], 1.4, grey(0.4))
    c.outline(page[:2] + [(x0 + w + 4, 690), (x0 + w - 60, 764)] + page[3:], 1.6, grey(0.4), 255, 0.4)
    return c.finish("cu_c05_calendar_oct1991")

def note(c, quad, lines, font="type", size=17, col=INK, lh=26, pad=(22, 44), rot=0.0, paper=PAPER, ruled=False):
    c.paper_sheet(quad, paper)
    if ruled:
        for i in range(len(lines) + 2):
            a = quad_pt(quad, 0.04, (pad[1] - 8 + i * lh) / 360); b = quad_pt(quad, 0.96, (pad[1] - 8 + i * lh) / 360)
            c.line([a, b], 1.0, (150, 170, 190), 160, 0.2)
    (x0, y0) = quad[0]
    for i, ln in enumerate(lines):
        w = c.r.uniform(-1, 1)
        # follow the sheet's own slant: step down its left edge
        (lx, ly) = quad_pt(quad, 0, 0)
        ang = math.atan2(quad[1][1] - quad[0][1], quad[1][0] - quad[0][0])
        dx, dy = pad[0], pad[1] + i * lh
        x = lx + dx * math.cos(ang) - dy * math.sin(ang) + w; y = ly + dx * math.sin(ang) + dy * math.cos(ang)
        c.text((x, y), ln, font, size, col, rot=-math.degrees(ang) + w * 0.2, left=True)

# ---------------------------------------------------------------- C07 the tackle box
def c07():
    c = Canvas(707)
    planks(c, [(-40, -20), (1100, -20), (1100, 820), (-40, 820)], 6, (300, 120, 700))
    # the lid, flipped open and away from us
    lid = [(130, 40), (926, 40), (900, 170), (156, 170)]
    c.shadow(lid, 10, 12, 8, 220); c.poly(lid, grey(0.16)); c.lit(lid, 300, 60, 400, 6, 0, 1.0, grey(0.55)); c.outline(lid, 2.4, grey(0.8))
    c.line([(156, 170), (900, 170)], 4.0, grey(0.7))
    # the box body: an open tray seen from above, its front face toward us
    T = [(156, 170), (900, 170), (950, 640), (106, 640)]
    front = [(106, 640), (950, 640), (950, 730), (106, 730)]
    c.shadow(T[:2] + front[2:], 22, 24, 14, 230)
    c.poly(front, grey(0.18)); c.lit(front, 300, 640, 420, 7, 90, 1.0, grey(0.5)); c.outline(front, 2.4, grey(0.8))
    c.poly(T, INK); c.outline(T, 2.6, grey(0.85))
    # the label on the front face, as the boathouse shows it
    lab = [(380, 660), (676, 656), (678, 700), (382, 704)]
    c.shadow(lab, 3, 4, 2, 150); c.poly(lab, TEAL); c.outline(lab, 1.4, INK)
    c.text((529, 680), "ROSE: DON'T TOUCH", "marker", 22, INK)
    c.poly([(470, 726), (586, 726), (590, 748), (466, 748)], grey(0.6)); c.outline([(470, 726), (586, 726), (590, 748), (466, 748)], 1.4, INK)  # the latch
    # compartments: each a well with a lit far wall and a shadowed near wall
    rows = [(0.03, 0.32), (0.36, 0.64), (0.68, 0.97)]; cols = [(0.03, 0.34), (0.37, 0.63), (0.66, 0.97)]
    cells = {}
    for ri, (v0, v1) in enumerate(rows):
        for ci, (u0, u1) in enumerate(cols):
            q = [quad_pt(T, u0, v0), quad_pt(T, u1, v0), quad_pt(T, u1, v1), quad_pt(T, u0, v1)]
            cells[(ri, ci)] = q
            c.poly(q, grey(0.1))
            wall = [q[0], q[1], quad_pt(q, 1, .16), quad_pt(q, 0, .16)]
            c.poly(wall, grey(0.55)); c.hatch(wall, 3, 90, 1.0, INK, 120)
            c.outline(q, 2.0, grey(0.85), 230, 0.4)
    def hook(x, y, s=1.0):
        c.line([(x, y), (x, y + 34 * s), (x + 4 * s, y + 46 * s), (x + 16 * s, y + 46 * s), (x + 20 * s, y + 34 * s)], 2.6, grey(0.85))
        c.line([(x + 20 * s, y + 34 * s), (x + 14 * s, y + 38 * s)], 2.0, grey(0.85))
        c.dot(x, y - 3, 4, grey(0.85))
    for (ri, ci), pts in (((0, 0), ((240, 72), (280, 92), (320, 64))), ((0, 1), ((470, 76), (530, 96))), ((0, 2), ((700, 70), (760, 96), (820, 78)))):
        q = cells[(ri, ci)]
        for (u, v) in pts:
            x, y = q[0][0] + (u - 200) * 0.9 + 40, q[0][1] + v - 40
            hook(x, y)
    # a red-and-white bobber, a spinner, lead sinkers
    q = cells[(1, 0)]; bx, by = quad_pt(q, .5, .55)
    c.shadow(ellipse_pts(bx, by, 34, 34), 8, 10, 5, 220); c.poly(ellipse_pts(bx, by, 34, 34), PAPER)
    c.poly(ellipse_pts(bx, by, 34, 34, 0, 40, 180, 360), SALMON); c.outline(ellipse_pts(bx, by, 34, 34), 2.0, INK)
    c.line([(bx - 34, by), (bx + 34, by)], 2.0, INK); c.line([(bx, by - 34), (bx, by - 50)], 3.0, grey(0.8))
    q = cells[(1, 2)]; sx, sy = quad_pt(q, .45, .55)
    sp = [(sx - 50, sy - 16), (sx + 40, sy), (sx - 50, sy + 18)]
    c.shadow(sp, 6, 8, 4, 220); c.poly(sp, grey(0.85)); c.outline(sp, 1.8, INK); c.line([(sx - 40, sy - 6), (sx + 20, sy)], 1.4, PAPER)
    for (ri, ci) in ((2, 0), (2, 2)):
        q = cells[(ri, ci)]
        for k in range(3):
            x, y = quad_pt(q, .25 + k * .25, .4 + (k % 2) * .25)
            e = ellipse_pts(x, y, 20, 9, c.r.uniform(-20, 20))
            c.shadow(e, 5, 6, 3, 220); c.poly(e, grey(0.6)); c.outline(e, 1.4, INK); c.line(ellipse_pts(x - 4, y - 2, 12, 4, 0, 12, 200, 300), 1.4, PAPER)
    # the centre: the micro-cassette marked Oct 18, a rubber worm draped over it
    q = cells[(1, 1)]; mx, my = quad_pt(q, .5, .55)
    mc = [(mx - 86, my - 44), (mx + 86, my - 54), (mx + 92, my + 42), (mx - 80, my + 52)]
    c.shadow(mc, 8, 10, 5, 230); c.poly(mc, PAPER); c.stipple(mc, 200, grey(0.6), (0.4, 0.8), 120); c.outline(mc, 2.0, INK)
    lab = [(mx - 66, my - 36), (mx + 66, my - 44), (mx + 68, my - 6), (mx - 64, my + 2)]
    c.outline(lab, 1.4, INK); c.text((mx, my - 20), "Oct 18", "hand", 30, INK, rot=3)
    for dx in (-36, 40):
        c.poly(ellipse_pts(mx + dx, my + 22 - dx * 0.05, 15, 13), INK); c.poly(ellipse_pts(mx + dx, my + 22 - dx * 0.05, 6, 5), grey(0.8))
    worm = catmull([(mx - 130, my - 90), (mx - 60, my - 66), (mx + 10, my - 74), (mx + 70, my - 56), (mx + 110, my - 20), (mx + 140, my + 10)], 8, False)
    c.line([(x + 6, y + 8) for x, y in worm], 26, INK, 160, 0.3)
    c.line(worm, 22, SALMON, 255, 0.3); c.line([(x - 3, y - 5) for x, y in worm], 5, (246, 170, 150), 220, 0.3)
    for i in range(3, len(worm) - 3, 3):
        x, y = worm[i]; c.line([(x - 3, y - 9), (x + 3, y + 9)], 1.6, INK, 180, 0.2)
    return c.finish("cu_c07_tackle_box")

# ---------------------------------------------------------------- C08 the sewing tin
def c08():
    c = Canvas(808)
    planks(c, [(-40, -20), (1100, -20), (1100, 820), (-40, 820)], 5, (250, 140, 700))
    cx, cy, rx, ry, dep = 470, 380, 400, 300, 46
    # outside wall, rim, inside wall, floor
    outer = ellipse_pts(cx, cy, rx, ry, 0, 96)
    side = ellipse_pts(cx, cy, rx, ry, 0, 48, 0, 180) + ellipse_pts(cx, cy + dep, rx, ry, 0, 48, 180, 0)
    c.shadow(ellipse_pts(cx, cy + dep, rx, ry), 24, 26, 16, 240)
    c.poly(side, (58, 120, 84)); c.hatch(side, 5, 90, 1.2, INK, 120)
    for k in range(60):
        a = math.radians(k * 3); x = cx + math.cos(a) * rx; y = cy + math.sin(a) * ry
        c.line([(x, y + 4), (x, y + dep - 4)], 1.2, INK, 150, 0.2)
    c.poly(outer, GREEN); c.outline(outer, 2.6, INK)
    inner = ellipse_pts(cx, cy, rx - 20, ry - 16, 0, 96)
    c.poly(inner, (44, 92, 64))
    floor = ellipse_pts(cx, cy + 22, rx - 30, ry - 26, 0, 96)
    c.poly(floor, grey(0.08)); c.lit(floor, cx - 160, cy - 100, 360, 6, -30, 1.0, grey(0.4))
    c.line(ellipse_pts(cx, cy, rx - 6, ry - 5, 0, 48, 190, 300), 2.0, (200, 240, 210), 230)    # the rim catching the light
    # the lid leaning at the right, A.M. pressed into it
    lx, ly = 930, 520
    lidp = ellipse_pts(lx, ly, 110, 250, 8, 96)
    c.shadow(lidp, 18, 20, 12, 240); c.poly(lidp, GREEN); c.outline(lidp, 2.4, INK)
    c.line(ellipse_pts(lx, ly, 92, 226, 8, 96), 2.0, (58, 120, 84), 255, 0.4)
    c.hatch(lidp, 6, 100, 1.0, INK, 90)
    c.text((lx + 4, ly - 20), "A.M.", "mono", 40, (40, 86, 60), rot=-80)
    # inside: the micro recorder, the index card, thread, buttons, needles, a rubber band
    rc = [(190, 200), (420, 184), (430, 320), (198, 336)]
    c.shadow(rc, 10, 12, 6, 230); c.poly(rc, grey(0.82)); c.lit(rc, 230, 200, 140, 4, -40, 1.0, PAPER); c.outline(rc, 2.0, INK)
    win = [(208, 212), (330, 204), (334, 270), (212, 278)]
    c.poly(win, INK)
    for x in (244, 300):
        c.poly(ellipse_pts(x, 242, 18, 16), grey(0.8)); c.poly(ellipse_pts(x, 242, 6, 6), INK)
    for i in range(3):
        b = [(214 + i * 40, 288), (246 + i * 40, 286), (248 + i * 40, 312), (216 + i * 40, 314)]
        c.poly(b, INK if i != 1 else GREEN); c.outline(b, 1.2, INK)
    for k in range(5): c.line([(350, 220 + k * 12), (414, 216 + k * 12)], 1.6, INK, 200, 0.3)
    card = [(470, 150), (800, 176), (778, 470), (448, 444)]
    note(c, card, ["If you're reading this", "I'm either in trouble or", "I was right.", "The tapes tell it.", "Start with the one", "in the machine.", "Whatever they say I did,", "I didn't.", "R."], "hand", 25, INK, 30, (22, 40), rot=0, ruled=False)
    sp = [(220, 470), (300, 466), (302, 560), (222, 564)]
    c.shadow(sp, 8, 10, 5, 230); c.poly(sp, PAPER); c.hatch(sp, 4, 4, 1.4, grey(0.4), 230); c.outline(sp, 1.6, INK)
    c.poly([(210, 456), (312, 452), (314, 470), (212, 474)], grey(0.5)); c.poly([(212, 558), (314, 554), (316, 572), (214, 576)], grey(0.5))
    for (bx, by) in ((350, 520), (396, 548), (360, 580)):
        e = ellipse_pts(bx, by, 17, 15); c.shadow(e, 4, 5, 3, 220); c.poly(e, PAPER); c.outline(e, 1.6, INK)
        c.dot(bx - 4, by - 3, 2.6, INK); c.dot(bx + 4, by + 3, 2.6, INK)
    for k in range(3): c.line([(520, 540 + k * 14), (700, 520 + k * 14)], 2.0, grey(0.85), 230, 0.2)
    band = ellipse_pts(300, 400, 120, 40, -6)
    c.line(band, 7, INK, 160, 0.5); c.line(band, 5, (150, 90, 70), 255, 0.5)
    return c.finish("cu_c08_sewing_tin")

# ---------------------------------------------------------------- C10 the walkman
def c10():
    c = Canvas(1010)
    # Lily's bedspread: a quilt, diamond stitching, lamplight
    bed = [(-20, -20), (1076, -20), (1076, 812), (-20, 812)]
    c.lit(bed, 260, 200, 640, 8, -30, 1.1, grey(0.55))
    for k in range(-20, 30):
        c.broken([(k * 60 + y * 0.6, y) for y in range(-20, 820, 20)], 1.2, grey(0.6), 200, 0.35)
        c.broken([(k * 60 - y * 0.6 + 400, y) for y in range(-20, 820, 20)], 1.2, grey(0.6), 200, 0.35)
    c.darken([(700, 400), (1100, 300), (1100, 820), (500, 820)], 140, 60)
    # the player, lying a little turned
    T = [(300, 170), (700, 150), (740, 620), (330, 640)]
    front = [T[3], T[2], (T[2][0], T[2][1] + 30), (T[3][0], T[3][1] + 30)]
    c.shadow(T + front[2:], 22, 24, 14, 240)
    c.poly(front, grey(0.25)); c.outline(front, 1.6, grey(0.7))
    c.poly(T, INK); c.lit(T, 340, 180, 260, 5, -60, 1.0, grey(0.45)); c.outline(T, 2.6, grey(0.85))
    # the window and the tape inside
    win = [quad_pt(T, .1, .08), quad_pt(T, .9, .08), quad_pt(T, .9, .58), quad_pt(T, .1, .58)]
    c.poly(win, grey(0.1)); c.outline(win, 2.0, grey(0.8))
    tp = [quad_pt(T, .14, .12), quad_pt(T, .86, .12), quad_pt(T, .86, .54), quad_pt(T, .14, .54)]
    c.poly(tp, grey(0.85)); c.stipple(tp, 300, grey(0.6), (0.4, 0.9), 120); c.outline(tp, 1.6, INK)
    lab = [quad_pt(T, .18, .15), quad_pt(T, .82, .15), quad_pt(T, .82, .3), quad_pt(T, .18, .3)]
    c.poly(lab, PAPER); c.outline(lab, 1.2, grey(0.5))
    x, y = quad_pt(T, .5, .2); c.text((x, y), "LILY: SUMMER MIX", "hand", 34, BLUE, rot=3)
    x, y = quad_pt(T, .5, .27); c.text((x, y), "summer '91", "hand", 20, BLUE, rot=3)
    hub = [quad_pt(T, .3, .42), quad_pt(T, .7, .42)]
    c.poly([quad_pt(T, .22, .35), quad_pt(T, .78, .35), quad_pt(T, .78, .5), quad_pt(T, .22, .5)], INK)
    for (x, y) in hub:
        c.poly(ellipse_pts(x, y, 22, 20), grey(0.85)); c.poly(ellipse_pts(x, y, 9, 8), INK)
        for k in range(6):
            a = k * math.pi / 3; c.line([(x + math.cos(a) * 9, y + math.sin(a) * 8), (x + math.cos(a) * 13, y + math.sin(a) * 12)], 2, grey(0.85))
    # the button row on the near edge, play pressed down
    for i, g in enumerate(("▶", "■", "◀◀", "▶▶", "▲")):
        b = [quad_pt(T, .08 + i * .17, .66), quad_pt(T, .22 + i * .17, .66), quad_pt(T, .22 + i * .17, .78), quad_pt(T, .08 + i * .17, .78)]
        c.poly(b, grey(0.7 if i else 0.45)); c.outline(b, 1.4, INK)
    x, y = quad_pt(T, .5, .9); c.text((x, y), "STEREO CASSETTE PLAYER", "mono", 18, grey(0.75), rot=-3)
    # the headphones: foam pads, a thin band, the cord curling off the bed
    for (hx, hy) in ((160, 600), (420, 740)):
        e = ellipse_pts(hx, hy, 70, 54, -20); c.shadow(e, 10, 12, 8, 240)
        c.poly(e, grey(0.3)); c.stipple(e, 900, grey(0.7), (0.6, 1.4), 255); c.outline(e, 2.0, INK)
        c.poly(ellipse_pts(hx, hy, 26, 20, -20), INK)
    c.line(catmull([(160, 546), (150, 420), (250, 380), (300, 520), (420, 686)], 10, False), 5, grey(0.75), 255, 0.4)
    c.line(catmull([(700, 360), (820, 380), (880, 520), (760, 600), (840, 700), (1000, 760)], 12, False), 2.4, grey(0.8), 230, 0.6)
    return c.finish("cu_c10_walkman")

# ---------------------------------------------------------------- C11 Dana's box
def c11():
    c = Canvas(1111)
    table = [(-20, 400), (1076, 400), (1076, 812), (-20, 812)]
    c.poly([(-20, -20), (1076, -20), (1076, 400), (-20, 400)], INK)
    c.lit([(-20, -20), (1076, -20), (1076, 400), (-20, 400)], 300, 100, 360, 14, 90, 1.0, grey(0.3))
    c.poly(table, INK); c.grain(table, 2, 11, grey(0.55), 200, 3, 1.2); c.lit(table, 300, 460, 520, 6, -4, 1.0, grey(0.55))
    c.line([(-20, 400), (1076, 400)], 3, grey(0.8))
    # the box: kraft cardboard, a hand-hole, lid off and leaning on its back
    lid = [(150, 50), (690, 30), (700, 110), (160, 130)]
    c.shadow(lid, 10, 10, 8, 220); c.poly(lid, grey(0.2)); c.lit(lid, 200, 40, 300, 5, 2, 1.0, grey(0.55)); c.outline(lid, 2, grey(0.8))
    T = [(130, 120), (700, 108), (730, 200), (110, 214)]
    front = [T[3], T[2], (730, 620), (110, 634)]
    c.shadow(T[:2] + front[2:], 22, 24, 16, 240)
    c.poly(front, grey(0.16)); c.hatch(front, 6, 92, 1.2, INK, 160)       # corrugation
    c.lit(front, 160, 260, 380, 6, -50, 1.1, grey(0.6))
    c.darken([(560, 200), (740, 190), (740, 640), (560, 640)], 110, 40)
    c.poly(T, INK); c.poly([quad_pt(T, .03, .1), quad_pt(T, .97, .1), quad_pt(T, .97, .9), quad_pt(T, .03, .9)], grey(0.12))
    # folders standing up inside, their tabs
    for i in range(6):
        u = .08 + i * .14
        tab = [quad_pt(T, u, .2), quad_pt(T, u + .1, .2), quad_pt(T, u + .1, .55), quad_pt(T, u, .55)]
        tab = [(x, y - 26) for x, y in tab[:2]] + tab[2:]
        c.poly(tab, PAPER2 if i % 2 else (206, 192, 150)); c.outline(tab, 1.2, INK)
    c.outline(T, 2.0, grey(0.8)); c.outline(front, 2.4, grey(0.8))
    hh = ellipse_pts(420, 250, 60, 14); c.poly(hh, INK)
    # the note taped to the front, the label below it
    nq = [(160, 290), (470, 276), (480, 540), (170, 552)]
    note(c, nq, ["To whoever picks this up,", "I have left everything I", "have. It isn't much, and it", "isn't finished. Listen to", "tape one before you open", "the box. The order matters.", "Don't call Whitcomb &", "Pryor. I did.  - D.O."], "type", 15.5, INK, 30, (20, 34), rot=-2.5)
    tp = [(280, 272), (360, 268), (362, 292), (282, 296)]
    c.poly(tp, TAPE, 210); c.outline(tp, 1.0, grey(0.45))
    lb = [(500, 520), (712, 512), (716, 586), (504, 594)]
    c.poly(lb, TAPE); c.outline(lb, 1.4, INK)
    c.text((608, 540), "DANA O. - 1996", "marker", 22, INK, rot=-2)
    c.text((610, 570), "DO NOT THROW OUT", "marker", 15, INK, rot=-2)
    # the portable recorder beside it
    R = [(790, 420), (1010, 410), (1030, 520), (800, 530)]
    front2 = [R[3], R[2], (1030, 690), (800, 700)]
    c.shadow(R[:2] + front2[2:], 18, 20, 12, 240)
    c.poly(front2, INK); c.lit(front2, 820, 540, 200, 6, -60, 1.0, grey(0.4)); c.outline(front2, 2, grey(0.8))
    c.poly(R, grey(0.25)); c.outline(R, 2, grey(0.85))
    for i in range(5):
        b = [quad_pt(R, .06 + i * .18, .25), quad_pt(R, .2 + i * .18, .25), quad_pt(R, .2 + i * .18, .75), quad_pt(R, .06 + i * .18, .75)]
        c.poly(b, grey(0.8)); c.outline(b, 1.2, INK)
    w2 = [(830, 560), (990, 556), (992, 640), (832, 644)]
    c.poly(w2, grey(0.85)); c.outline(w2, 1.6, INK)
    for x in (870, 950): c.poly(ellipse_pts(x, 600, 20, 18), INK); c.poly(ellipse_pts(x, 600, 7, 6), grey(0.85))
    c.text((915, 676), "PORTABLE", "mono", 15, grey(0.8))
    c.line(catmull([(1030, 640), (1050, 700), (980, 760), (860, 770), (700, 750)], 10, False), 2.4, grey(0.8))
    # a coffee ring on the table
    c.line(ellipse_pts(250, 720, 60, 22, 0, 40, 10, 300), 3, (120, 90, 60), 200, 0.6)
    return c.finish("cu_c11_deck_box_note")

# ---------------------------------------------------------------- C14 the study drawer
def c14():
    c = Canvas(1414)
    # the desk front around the drawer, dark wood
    c.grain([(-20, -20), (1076, -20), (1076, 812), (-20, 812)], 0, 12, grey(0.45), 200, 4, 1.2)
    c.lit([(-20, -20), (1076, -20), (1076, 812), (-20, 812)], 260, 60, 500, 8, 0, 1.0, grey(0.5))
    # the drawer pulled toward us: sides, inside floor, the front panel at the bottom
    T = [(220, 40), (836, 40), (946, 590), (110, 590)]
    c.shadow(T, 16, 18, 12, 240)
    c.poly(T, INK)
    floor = [quad_pt(T, .04, .06), quad_pt(T, .96, .06), quad_pt(T, .96, .97), quad_pt(T, .04, .97)]
    c.poly(floor, (40, 32, 26)); c.grain(floor, 82, 14, grey(0.42), 200, 2, 1.0); c.lit(floor, 300, 80, 420, 7, 0, 1.0, grey(0.45))
    lw = [T[0], quad_pt(T, .04, .06), quad_pt(T, .04, .97), T[3]]
    rw = [T[1], quad_pt(T, .96, .06), quad_pt(T, .96, .97), T[2]]
    c.poly(lw, grey(0.55)); c.grain(lw, 82, 6, INK, 160, 1.5, 1.0)
    c.poly(rw, grey(0.2)); c.grain(rw, 98, 6, INK, 160, 1.5, 1.0)
    c.outline(T, 2.4, grey(0.85))
    fp = [(100, 590), (956, 590), (956, 780), (100, 780)]
    c.poly(fp, (30, 24, 20)); c.grain(fp, 0, 9, grey(0.5), 200, 2.5, 1.2); c.lit(fp, 200, 590, 420, 6, 0, 1.0, grey(0.55))
    c.line([(100, 590), (956, 590)], 3.4, PAPER); c.outline(fp, 2.2, grey(0.7))
    esc = ellipse_pts(528, 690, 30, 38); c.poly(esc, YEL); c.outline(esc, 1.8, INK)
    c.poly([(522, 672), (534, 672), (536, 700), (540, 716), (516, 716), (520, 700)], INK)
    c.dot(528, 676, 8, INK)
    # the receipts, a bundle in a yellow string
    rq = [(220, 110), (470, 96), (484, 270), (234, 284)]
    for k in range(4):
        q = [(x + k * 4, y + k * 5) for x, y in rq]
        c.paper_sheet(q, PAPER if k == 0 else PAPER2, shade=(k == 3))
    note(c, rq, ["RECEIPT", "Dale's Auto Body"], "mono", 20, INK, 30, (40, 70), rot=3)
    c.line(catmull([(200, 200), (330, 150), (500, 130), (480, 230), (300, 260), (210, 210)], 10, False), 3.0, YEL, 255, 0.6)
    # the newspaper clipping
    nq = [(520, 90), (720, 110), (706, 300), (506, 282)]
    c.paper_sheet(nq, (222, 206, 160))
    c.text((620, 128), "COUNTY COURIER", "mono", 18, INK, rot=-5.5)
    c.text((618, 152), "Oct. 22, 1991", "mono_r", 14, INK, rot=-5.5)
    for k in range(7): c.line([quad_pt(nq, .1, .4 + k * .08), quad_pt(nq, .9, .4 + k * .08)], 2.0, grey(0.4), 200, 0.3)
    # the envelope with the spare ribbon
    eq = [(560, 330), (860, 300), (890, 520), (590, 552)]
    c.paper_sheet(eq, PAPER)
    c.line([eq[0], quad_pt(eq, .5, .45), eq[1]], 2.0, grey(0.4))
    c.text((728, 466), "TYPEWRITER RIBBON", "mono", 19, INK, rot=5.5)
    c.text((730, 492), "SPARE - BLACK", "mono_r", 14, INK, rot=5.5)
    # the letter opener, its brass handle
    bl = [(240, 400), (520, 360), (522, 372), (246, 416)]
    c.shadow(bl, 8, 10, 5, 230); c.poly(bl, grey(0.85)); c.outline(bl, 1.6, INK); c.line([(250, 404), (510, 366)], 1.2, PAPER)
    hd = [(160, 400), (246, 388), (250, 424), (164, 436)]
    c.shadow(hd, 8, 10, 5, 230); c.poly(hd, YEL); c.outline(hd, 1.6, INK); c.hatch(hd, 4, 80, 1.0, INK, 140)
    return c.finish("cu_c14_study_drawer")

ALL = {"c01": c01, "c02": c02, "c05": c05, "c06": c06, "c07": c07, "c08": c08, "c10": c10, "c11": c11, "c14": c14}
if __name__ == "__main__":
    for k in (sys.argv[1:] or list(ALL)): ALL[k]()

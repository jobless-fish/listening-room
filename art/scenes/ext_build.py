"""S01 Exterior builder. build(s, mode) with mode in 'day' | 'dusk' | 'epi'."""
from inkx import *

def G(i, body): return f'<g id="{i}">{body}</g>'
HZ = 446  # horizon / eye level

def tree(s, x, y, ln, ang, depth, w, col, out, rng, op=1):
    if depth == 0 or ln < 6: return
    ex = x + math.sin(ang) * ln; ey = y - math.cos(ang) * ln
    mx, my = (x + ex) / 2 + rng.uniform(-ln * .08, ln * .08), (y + ey) / 2
    out.append(taper([(x, y), (mx, my), (ex, ey)], w, w * .85, w * .6, col, op))
    n = 2 if depth > 2 else rng.choice([2, 3])
    for k in range(n):
        da = rng.uniform(.25, .7) * (1 if k % 2 else -1) + rng.uniform(-.1, .1)
        tree(s, ex, ey, ln * rng.uniform(.62, .8), ang + da, depth - 1, max(w * .62, .9), col, out, rng, op)
    if depth <= 3 and rng.random() < .5:
        da = rng.uniform(-.5, .5); tree(s, mx, my, ln * .5, ang + da, depth - 1, max(w * .5, .8), col, out, rng, op)

def build(s, mode="day"):
    ACC = s.ACC; rng = random.Random(7); random.seed(14)
    day = mode == "day"; dusk = mode == "dusk"; epi = mode == "epi"
    sky_light = day or epi
    HB = PAPER if epi else INK          # house body fill
    LN = INK if epi else PAPER          # house line colour
    GB = PAPER if epi else INK          # ground fill
    GL = INK if epi else PAPER          # ground line colour
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    s.defs.append(f'<linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{INK}" stop-opacity="1"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient>')
    s.defs.append(f'<radialGradient id="hlg"><stop offset="0" stop-color="{ACC}" stop-opacity=".85"/><stop offset=".4" stop-color="{ACC}" stop-opacity=".3"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>')
    s.defs.append(f'<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{ACC}" stop-opacity=".0"/><stop offset=".25" stop-color="{ACC}" stop-opacity=".5"/><stop offset="1" stop-color="{ACC}" stop-opacity=".0"/></linearGradient>')

    # ------------------------------------------------ SKY
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    sky = [(0, 0), (W, 0), (W, HZ), (0, HZ)]
    if sky_light:
        bg.append(s.P(sky, PAPER, 0))
        if day:
            # heavy overcast: dense halftone dark at top, streak clouds
            bg.append(s.dots([(0, 0), (W, 0), (W, 150), (0, 150)], 6, 2.6, INK, 20, .95))
            bg.append(s.dots([(0, 150), (W, 150), (W, 260), (0, 260)], 7, 1.9, INK, 20, .85))
            bg.append(s.dots([(0, 260), (W, 260), (W, 360), (0, 360)], 9, 1.3, INK, 20, .6))
            for _ in range(46):
                y = random.uniform(10, 380); x = random.uniform(-100, 1000); l = random.uniform(80, 360)
                bg.append(taper(wob((x, y), (x + l, y + random.uniform(-6, 6)), 6, 2), .6, random.uniform(2, 6), .3, INK if y > 180 else PAPER, random.uniform(.5, .9)))
        else:
            bg.append(s.dots([(0, 0), (W, 0), (W, 90), (0, 90)], 12, 1.0, INK, 20, .35))
            for _ in range(10):
                y = random.uniform(20, 300); x = random.uniform(-100, 1000); l = random.uniform(120, 300)
                bg.append(taper(wob((x, y), (x + l, y), 5, 1), .5, 2, .3, INK, .35))
    else:
        bg.append(s.P(sky, INK, 0))
        # dusk glow band at the horizon (accent), black cloud bars on top of it
        gl = [(0, 300), (W, 300), (W, HZ), (0, HZ)]
        bg.append(s.P(gl, ACC, 0, op=.9))
        bg.append(s.dots([(0, 190), (W, 190), (W, 300), (0, 300)], 7, 2.2, ACC, 20, .75))
        bg.append(s.dots([(0, 150), (W, 150), (W, 190), (0, 190)], 10, 1.5, ACC, 20, .5))
        for _ in range(26):
            y = random.uniform(210, 440); x = random.uniform(-200, 1000); l = random.uniform(150, 480)
            bg.append(taper(wob((x, y), (x + l, y), 6, 1.5), .8, random.uniform(5, 14), .6, INK, .96))
        for _ in range(40):
            y = random.uniform(10, 300); x = random.uniform(-100, 1000); l = random.uniform(60, 250)
            bg.append(taper(wob((x, y), (x + l, y), 5, 1), .5, 1.6, .3, PAPER, random.uniform(.15, .4)))
    # ------------------------------------------------ LAKE strip + far shore
    lk = [(0, HZ - 22), (W, HZ - 22), (W, HZ + 22), (0, HZ + 22)]
    if dusk:
        bg.append(s.P(lk, INK, 0)); bg.append(s.dots(lk, 6, 1.6, ACC, 20, .8))
        for _ in range(26):
            x = random.uniform(0, W); bg.append(s.L((x, HZ + random.uniform(-16, 16)), (x + random.uniform(20, 90), HZ + random.uniform(-16, 16)), 1.4, ACC, .8))
    else:
        bg.append(s.P(lk, ACC if not epi else PAPER, 0))
        if epi: bg.append(s.dots(lk, 5, 1.7, INK, 20, .8))
        for _ in range(34):
            x = random.uniform(-40, W); y = HZ + random.uniform(-17, 19)
            bg.append(s.L((x, y), (x + random.uniform(30, 110), y), random.choice([1, 1.4, 2]), PAPER if day else INK, .7))
    shore = [(0, HZ - 22)]
    x = 0
    while x < W:
        shore.append((x, HZ - 22 - random.uniform(4, 22) - 10 * math.sin(x / 90))); x += random.uniform(8, 22)
    shore += [(W, HZ - 22)]
    bg.append(f'<polygon points="{pts(shore)}" fill="{INK}" filter="url(#ink)"/>')
    bg.append(s.dots(shore, 5, 1.2, PAPER if not dusk else ACC, 20, .0))
    # far treeline of bare trees (thin)
    for xx in range(-20, W + 40, 38):
        out = []; tree(s, xx + rng.uniform(-8, 8), HZ - 20, rng.uniform(34, 62), rng.uniform(-.15, .15), 4, 2.2, INK, out, rng, .95); bg.append("".join(out))

    # ------------------------------------------------ GROUND
    gr = [(0, HZ + 22), (W, HZ + 22), (W, H), (0, H)]
    bg.append(s.P(gr, GB, 0))
    if epi: bg.append(s.dots(gr, 8, 1.7, INK, 20, .22))
    # dead lawn: upward ticks, dense near horizon, sparser close
    for _ in range(900):
        y = random.uniform(HZ + 24, 770); x = random.uniform(0, W); sc = (y - HZ) / 330
        h = 4 + 14 * sc; bg.append(s.L((x, y), (x + random.uniform(-3, 3) * sc, y - h), .8 + 1.0 * sc, GL, random.uniform(.25, .7)))
    # ground bands (mown strip, frost patches)
    for i in range(7):
        y = HZ + 40 + i * i * 7 + i * 8; bg.append(taper(wob((0, y), (W, y + random.uniform(-6, 6)), 18, 3), .6, 1.8, .6, GL, .3))
    # ------------------------------------------------ DRIVE (gravel, ruts, perspective to VP)
    vp = (530, HZ)
    dr = [(450, 592), (610, 592), (1000, 792), (60, 792)]
    drv = [(412, 590), (648, 590)]
    drive = [(420, 592), (640, 592), (700, 640), (860, 720), (1010, 792), (40, 792), (200, 720), (360, 640)]
    bg.append(f'<path d="{cr(drive, True)}" fill="{GB if epi else INK}" stroke="{GL}" stroke-width="2" filter="url(#ink)"/>')
    dc = s.clip(drive)
    gv = []
    for _ in range(1700):
        y = random.uniform(592, 792); t = (y - 592) / 200; xl = 420 - 380 * t; xr = 640 + 370 * t
        x = random.uniform(xl, xr); r = .7 + 1.9 * t * random.random() + .4
        gv.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r:.1f}"/>')
    bg.append(f'<g clip-path="url(#{dc})" fill="{GL}" fill-opacity=".72">{"".join(gv)}</g>')
    # tire ruts (converge to vp), grass hump in the middle
    for sx in (-1, 1):
        a = (530 + sx * 46, 594); b = (530 + sx * 300, 792)
        bg.append(f'<g clip-path="url(#{dc})">' + taper([a, ((a[0] + b[0]) / 2 + sx * 4, (a[1] + b[1]) / 2), b], 3, 20, 26, GB if not epi else PAPER, 1) + '</g>')
        bg.append(f'<g clip-path="url(#{dc})">' + s.L((530 + sx * 34, 594), (530 + sx * 250, 792), 1.4, GL, .8) + s.L((530 + sx * 66, 594), (530 + sx * 360, 792), 1.4, GL, .8) + '</g>')
    bg.append(f'<g clip-path="url(#{dc})">' + "".join(s.L((530 + random.uniform(-40, 40), y), (530 + random.uniform(-40, 40) + 6, y - 12), 1.2, GL, .7) for y in range(610, 790, 9)) + '</g>')
    # puddle ice sheet left of the drive
    pud = [(250, 700), (330, 688), (400, 700), (380, 722), (290, 726)]
    bg.append(f'<path d="{cr(pud, True)}" fill="{GB}" stroke="{GL}" stroke-width="1.6" filter="url(#ink)"/>')
    bg.append(s.L((280, 704), (360, 700), 1, GL, .6)); bg.append(s.L((296, 714), (350, 712), 1, GL, .6))

    # ------------------------------------------------ BIG TREES behind house corners
    side_trees = []
    for (x, y, ln, w, seed) in ((92, 560, 190, 15, 3), (950, 560, 200, 16, 4), (180, 520, 130, 8, 5), (880, 520, 130, 8, 6)):
        r2 = random.Random(seed); out = []
        tree(s, x, y, ln, r2.uniform(-.08, .08), 6, w, GL if not sky_light else INK, out, r2, 1)
        side_trees.append("".join(out))
    # keep the pale-sky trees black; dusk trees black silhouettes with paper rim (second stroke offset)
    # ------------------------------------------------ HOUSE
    HX0, HX1 = 232, 828
    rf = []  # roof
    ridge_y = 62; eave_y = 176
    gable = [(HX0 - 36, eave_y), (530, ridge_y), (HX1 + 36, eave_y)]
    hse = []
    # main walls
    wall_up = [(HX0, eave_y), (HX1, eave_y), (HX1, 330), (HX0, 330)]
    wall_dn = [(HX0, 330), (HX1, 330), (HX1, 560), (HX0, 560)]
    # chimney (behind roof)
    ch = [(690, 40), (748, 40), (748, 150), (690, 150)]
    mid.append(s.P(ch, HB, 3, LN))
    for yy in range(48, 146, 9): mid.append(s.L((690, yy), (748, yy), 1, LN, .6));
    for yy in range(48, 146, 18):
        for xx in range(698, 748, 18): mid.append(s.L((xx, yy), (xx, yy + 9), 1, LN, .5))
    mid.append(s.P([(682, 30), (756, 30), (756, 42), (682, 42)], HB, 3, LN))
    # roof planes
    roof = [(HX0 - 36, eave_y + 8), (530, ridge_y), (HX1 + 36, eave_y + 8), (HX1 + 36, eave_y + 22), (HX0 - 36, eave_y + 22)]
    mid.append(s.P(roof, HB, 3.4, LN))
    # shingle courses: rows of broken horizontal lines + diagonal gable edge
    rp = [(HX0 - 30, eave_y + 6), (530, ridge_y + 6), (HX1 + 30, eave_y + 6)]
    mid.append(s.ang_lines(rp, 0, 7, LN, 1.1, .6, .12))
    mid.append(s.L((HX0 - 36, eave_y + 8), (530, ridge_y), 4.4, LN)); mid.append(s.L((530, ridge_y), (HX1 + 36, eave_y + 8), 4.4, LN))
    mid.append(s.L((HX0 - 36, eave_y + 22), (HX1 + 36, eave_y + 22), 3, LN))
    # walls
    mid.append(s.P(wall_up, HB, 3.2, LN)); mid.append(s.P(wall_dn, HB, 3.2, LN))
    mid.append(s.ang_lines(wall_up, 0, 9, LN, 1.2, .5, .1)); mid.append(s.ang_lines(wall_dn, 0, 9, LN, 1.2, .5, .1))
    # corner boards
    for x in (HX0, HX1):
        mid.append(s.L((x + (6 if x == HX0 else -6), eave_y), (x + (6 if x == HX0 else -6), 560), 2, LN, .9))
    # eaves shadow under the roof on the upper wall
    mid.append(s.P([(HX0, eave_y + 22), (HX1, eave_y + 22), (HX1, eave_y + 40), (HX0, eave_y + 40)], INK if not epi else INK, 0, op=.0 if epi else .75))
    if epi: mid.append(s.dots([(HX0, eave_y + 22), (HX1, eave_y + 22), (HX1, eave_y + 44), (HX0, eave_y + 44)], 5, 2, INK, 20, .9))
    # stains: water streaks from gutters, mildew blots
    for _ in range(12):
        x = random.uniform(HX0 + 14, HX1 - 14); y0 = random.uniform(eave_y + 30, 300)
        mid.append(taper(wob((x, y0), (x + random.uniform(-3, 3), y0 + random.uniform(30, 100)), 6, 1.5), .5, 2.2, .3, LN, random.uniform(.3, .6)))
    mid.append(blot_svg(s, 300, 520, 34, dots=True, col=LN)); mid.append(blot_svg(s, 780, 300, 26, dots=True, col=LN))
    # foundation stonework
    fnd = [(HX0, 540), (HX1, 540), (HX1, 572), (HX0, 572)]
    mid.append(s.P(fnd, HB, 3, LN))
    xx = HX0
    while xx < HX1:
        w = random.uniform(18, 40); mid.append(s.L((xx, 540), (xx, 572), 1.4, LN, .7)); mid.append(s.L((xx, 556 + random.uniform(-3, 3)), (xx + w, 556 + random.uniform(-3, 3)), 1.2, LN, .5)); xx += w
    # gutters + downspout
    mid.append(s.L((HX0 - 36, eave_y + 22), (HX0 - 36, 300), 2.4, LN, .8))
    # ---- windows
    def window(x0, y0, w, h, lit=False, shut=True, open_shutter=None, tag=None):
        out = []
        fr = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        out.append(s.P([(x0 - 7, y0 - 7), (x0 + w + 7, y0 - 7), (x0 + w + 7, y0 + h + 7), (x0 - 7, y0 + h + 7)], HB, 3, LN))
        if lit:
            out.append(s.P(fr, ACC, 0))
            out.append(s.dots(fr, 5, 1.3, INK, 25, .25))
        else:
            out.append(s.P(fr, INK, 2))
            # a glint of sky on the glass, dark panes
            out.append(s.P([(x0 + 6, y0 + 6), (x0 + 22, y0 + 6), (x0 + 6, y0 + 28)], LN if not epi else PAPER, 0, op=.28 if not epi else .5))
        out.append(s.L((x0 + w / 2, y0), (x0 + w / 2, y0 + h), 3, LN)); out.append(s.L((x0, y0 + h * .5), (x0 + w, y0 + h * .5), 3, LN))
        out.append(s.L((x0 - 9, y0 + h + 7), (x0 + w + 9, y0 + h + 7), 4, LN))
        return "".join(out)
    def shutter(x0, y0, w, h, closed_x=None):
        """shutter leaf with louvers"""
        out = [s.P([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], INK, 2.4, PAPER if not epi else INK)]
        if epi:
            out.append(s.P([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], INK, 0))
        for yy in range(int(y0 + 6), int(y0 + h - 3), 7):
            out.append(s.L((x0 + 3, yy), (x0 + w - 3, yy + 3), 1.4, PAPER, .75))
        return "".join(out)
    # upper windows (closed shutters)
    for wx in (300, 430, 560, 690):
        pass
    for wx in (300, 430, 596, 726):
        mid.append(window(wx, 210, 54, 84))
        mid.append(shutter(wx - 36, 205, 24, 94)); mid.append(shutter(wx + 66, 205, 24, 94))
    # ground-floor left window
    WLx = 290
    mid.append(window(WLx, 370, 84, 100))
    if epi:
        # left shutter open (swung out), right one being pulled shut by Beth: draw right leaf half closed
        mid.append(shutter(WLx - 40, 365, 28, 110)); mid.append(shutter(WLx + 94, 365, 12, 110))
    else:
        mid.append(shutter(WLx - 38, 365, 26, 110)); mid.append(shutter(WLx + 96, 365, 26, 110))
    # study window (hotspot)
    SX = 690
    sw = []
    sw.append(window(SX, 370, 84, 100, lit=dusk))
    sw.append(shutter(SX - 38, 365, 26, 110)); sw.append(shutter(SX + 96, 365, 26, 110))
    if dusk:
        sw.append(f'<ellipse cx="{SX+42}" cy="420" rx="120" ry="100" fill="url(#hlg)" opacity=".6"/>')
        sw.append(s.P([(SX + 6, 470), (SX + 78, 470), (SX + 150, 560), (SX - 40, 560)], ACC, 0, op=.18))
    props.append(G("hs_window_study", "".join(sw)))
    # attic round vent
    mid.append(f'<circle cx="530" cy="128" r="17" fill="{INK}" stroke="{LN}" stroke-width="3" filter="url(#ink)"/>')
    for a in range(0, 180, 30): mid.append(s.L((530 - 17 * math.cos(math.radians(a)), 128 - 17 * math.sin(math.radians(a))), (530 + 17 * math.cos(math.radians(a)), 128 + 17 * math.sin(math.radians(a))), 1.2, PAPER if epi else LN, .8))

    # ---- porch (full width, shed roof) ----
    py = 330
    pr = [(HX0 - 24, 318), (HX1 + 24, 318), (HX1 + 36, 344), (HX0 - 36, 344)]
    mid.append(s.P(pr, HB, 3.4, LN))
    mid.append(s.ang_lines(pr, 0, 6, LN, 1.0, .5, .1))
    mid.append(s.P([(HX0 - 36, 344), (HX1 + 36, 344), (HX1 + 36, 356), (HX0 - 36, 356)], INK, 2.4, LN))
    # frieze shadow dots under porch roof
    mid.append(s.dots([(HX0, 356), (HX1, 356), (HX1, 378), (HX0, 378)], 5, 1.7, INK if epi else PAPER, 20, .0 if not epi else .8))
    # deck
    deck = [(HX0 - 36, 560), (HX1 + 36, 560), (HX1 + 54, 592), (HX0 - 54, 592)]
    mid.append(s.P(deck, HB, 3, LN))
    for i in range(-14, 15):
        x = 530 + i * 42; mid.append(s.L((530 + (x - 530) * .91, 560), (530 + (x - 530) * 1.0, 592), 1.2, LN, .55))
    mid.append(s.L((HX0 - 54, 592), (HX1 + 54, 592), 3.4, LN))
    # posts + railing (gap for steps)
    for px in (HX0 - 26, 392, 668, HX1 + 26):
        mid.append(s.P([(px - 8, 344), (px + 8, 344), (px + 8, 584), (px - 8, 584)], HB, 3, LN))
        mid.append(s.L((px - 3, 350), (px - 3, 580), 1, LN, .5))
    for (a, b) in ((HX0 - 18, 384), (676, HX1 + 18)):
        mid.append(s.L((a, 500), (b, 500), 4, LN)); mid.append(s.L((a, 568), (b, 568), 3, LN))
        x = a + 12
        while x < b - 6:
            mid.append(s.L((x, 504), (x, 568), 2.6, LN, .9)); x += 17
    # ---- front door (hotspot) ----
    DX0, DX1, DY0 = 478, 582, 380
    door = []
    door.append(s.P([(DX0 - 12, DY0 - 24), (DX1 + 12, DY0 - 24), (DX1 + 12, 562), (DX0 - 12, 562)], HB, 3.2, LN))
    # transom with fan lines
    door.append(s.P([(DX0, DY0 - 14), (DX1, DY0 - 14), (DX1, DY0 + 4), (DX0, DY0 + 4)], INK, 2.2, LN))
    for i in range(1, 6): door.append(s.L((DX0 + i * (DX1 - DX0) / 6, DY0 - 14), (DX0 + i * (DX1 - DX0) / 6, DY0 + 4), 1.2, LN, .8))
    door.append(s.P([(DX0, DY0 + 6), (DX1, DY0 + 6), (DX1, 560), (DX0, 560)], INK, 2.6, LN))
    if epi: door.append(s.dots([(DX0, DY0 + 6), (DX1, DY0 + 6), (DX1, 560), (DX0, 560)], 5, 1.6, PAPER, 20, .55))
    for (a, b, c2, d2) in ((8, 14, 44, 70), (60, 14, 94, 70), (8, 82, 94, 106), (8, 118, 94, 166)):
        pass
    for (xa, xb, ya, yb) in ((10, 94, 18, 74), (10, 94, 86, 108), (10, 94, 120, 172)):
        q = [(DX0 + xa, DY0 + ya), (DX0 + xb, DY0 + ya), (DX0 + xb, DY0 + yb), (DX0 + xa, DY0 + yb)]
        door.append(s.P(q, INK, 1.8, LN)); door.append(s.ang_lines(q, 80, 5, LN, 1, .3, .3))
    door.append(f'<circle cx="{DX1-14}" cy="{DY0+104}" r="6" fill="{ACC if epi or day else PAPER}" stroke="{LN}" stroke-width="1.6" filter="url(#ink)"/>')
    door.append(s.L((DX1 - 14, DY0 + 112), (DX1 - 14, DY0 + 124), 3, LN)); door.append(f'<circle cx="{DX1-14}" cy="{DY0+130}" r="3.4" fill="{INK}" stroke="{LN}" stroke-width="1.4"/>')
    door.append(s.L((DX0 + 14, DY0 + 4), (DX0 + 14, 560), 1, LN, .3))
    # porch lantern
    door.append(s.L((530, 362), (530, 378), 2, LN)); door.append(s.P([(522, 378), (538, 378), (540, 398), (520, 398)], INK if not epi else PAPER, 2.2, LN))
    door.append(s.L((521, 399), (539, 399), 3, LN))
    # steps + welcome mat
    for i in range(3):
        y0 = 592 + i * 16; hw = 90 + i * 14
        door.append(s.P([(530 - hw - 8, y0 + 16), (530 + hw + 8, y0 + 16), (530 + hw + 8, y0 + 16), (530 - hw - 8, y0 + 16)], INK, 0))
        door.append(s.P([(530 - hw, y0), (530 + hw, y0), (530 + hw + 4, y0 + 7), (530 - hw - 4, y0 + 7)], PAPER if not epi else INK, 2, LN))
        door.append(s.P([(530 - hw - 4, y0 + 7), (530 + hw + 4, y0 + 7), (530 + hw + 8, y0 + 16), (530 - hw - 8, y0 + 16)], INK if not epi else PAPER, 2, LN))
        door.append(s.L((530 - hw + 20, y0 + 11), (530 + hw - 30, y0 + 11), 1, LN, .35))
    mat = [(468, 574), (592, 574), (600, 590), (460, 590)]
    door.append(s.P(mat, INK if not epi else PAPER, 2.4, LN)); door.append(s.dots(mat, 4, 1.0, LN, 20, .5))
    door.append(s.L((472, 579), (588, 579), 1, LN, .7)); door.append(s.L((466, 585), (594, 585), 1, LN, .7))
    for i in range(7): door.append(s.L((488 + i * 14, 580), (490 + i * 14, 586), 1.8, LN, .95))   # worn WELCOME marks (illegible)
    props.append(G("hs_door_front", "".join(door)))

    # ---- mailbox (right, near the drive) ----
    mb = []
    mb.append(s.P([(938, 590), (950, 590), (952, 700), (936, 700)], INK, 2.6, LN))
    mb.append(s.ang_lines([(938, 590), (950, 590), (952, 700), (936, 700)], 85, 4, LN, .9, .5, .2))
    mbf = INK if not epi else PAPER
    mb.append(f'<path d="M894,594 L894,568 Q894,546 918,546 L964,546 Q988,546 988,568 L988,594 Z" fill="{mbf}" stroke="{LN}" stroke-width="3" filter="url(#ink)"/>')
    mb.append(s.dots([(896, 548), (986, 548), (986, 594), (896, 594)], 5, 1.1, LN, 20, .45))
    mb.append(f'<ellipse cx="991" cy="572" rx="7" ry="22" fill="{mbf}" stroke="{LN}" stroke-width="2.6" filter="url(#ink)"/>')
    mb.append(s.L((985, 570), (997, 570), 2, LN)); mb.append(s.L((914, 560), (960, 560), 1.2, LN, .6))
    mb.append(s.P([(964, 540), (974, 540), (974, 570), (964, 570)], ACC if day or epi else PAPER, 1.8, INK))
    mb.append(s.L((944, 596), (944, 626), 1, LN, .0))
    mb.append(s.L((934, 595), (954, 595), 3, LN))
    for i, ch_ in enumerate("MARLOW"): pass
    mb.append(s.L((914, 566), (924, 566), 1.6, LN, .9)); mb.append(s.L((928, 566), (942, 566), 1.6, LN, .9)); mb.append(s.L((946, 566), (968, 566), 1.6, LN, .9))
    props.append(G("hs_mailbox", "".join(mb)))

    # ---- path to outbuildings (left): worn track through dead grass to a gap in the trees ----
    pt = [(250, 664), (200, 620), (150, 586), (116, 560), (92, 540), (112, 520), (160, 512)]
    path = []
    left = [(278, 668), (214, 630), (166, 604), (128, 582), (102, 566)]
    right = [(220, 676), (180, 640), (130, 612), (92, 588), (70, 572)]
    cl = [(330, 706), (262, 646), (196, 596), (142, 552), (108, 514), (96, 488)]
    hw_ = lambda y: 5 + (y - HZ) * .17
    pp = [(x - hw_(y), y) for x, y in cl] + [(x + hw_(y), y) for x, y in cl[::-1]]
    path.append(f'<path d="{cr(pp, True)}" fill="{GB}" stroke="{GL}" stroke-width="2.4" filter="url(#ink)"/>')
    path.append(s.dots(pp, 5, 1.5, GL, 20, .85))
    for (x, y) in cl[:-1]:
        r = hw_(y) * .5
        path.append(f'<ellipse cx="{x}" cy="{y}" rx="{r*1.5:.1f}" ry="{r*.55:.1f}" fill="{INK if not epi else PAPER}" stroke="{GL}" stroke-width="1.8" filter="url(#ink)"/>')
    # hand-lettered sign on a stake + a crooked gatepost, a hint of the garage roof beyond
    path.append(s.P([(66, 470), (76, 470), (78, 540), (64, 540)], INK if not epi else PAPER, 2.4, LN if not sky_light else INK))
    path.append(s.P([(36, 462), (112, 458), (114, 486), (38, 490)], INK if not epi else PAPER, 2.2, LN if not sky_light else INK))
    path.append(s.L((48, 474), (100, 472), 1.8, PAPER if not epi else INK, .9)); path.append(s.L((52, 481), (90, 480), 1.4, PAPER if not epi else INK, .7))
    gar = [(10, 430), (64, 408), (118, 430), (118, 462), (10, 462)]
    path.append(s.P(gar, INK, 2.4, LN if not sky_light else INK)); path.append(s.ang_lines(gar, 15, 5, PAPER if not epi else INK, .9, .5, .1))
    path.append(s.P([(30, 436), (64, 434), (64, 462), (30, 462)], INK, 1.6, PAPER if not epi else INK))
    props.append(G("hs_path_outbuildings", "".join(path)))
    bg.append(f'<g id="trees_side">{"".join(side_trees)}</g>')

    # ---- dusk: headlight glow overlay (in fg so it can be dropped/faded by the engine) ----
    if dusk:
        L1, L2 = (330, 780), (730, 780)
        fg.append(s.P([(300, 800), (360, 800), (640, 330), (420, 330)], ACC, 0, op=.0))
        fg.append(f'<polygon points="{pts([(250,800),(430,800),(700,560),(380,380)])}" fill="url(#beam)" opacity=".55"/>')
        fg.append(f'<polygon points="{pts([(620,800),(820,800),(700,380),(520,420)])}" fill="url(#beam)" opacity=".55"/>')
        fg.append(f'<ellipse cx="400" cy="610" rx="200" ry="150" fill="url(#hlg)" opacity=".5"/>')
        fg.append(f'<ellipse cx="640" cy="560" rx="170" ry="130" fill="url(#hlg)" opacity=".45"/>')
        fg.append(f'<circle cx="300" cy="792" r="92" fill="url(#hlg)"/><circle cx="760" cy="792" r="92" fill="url(#hlg)"/>')
        # branch shadows swept across the facade by the moving lights
        for k in range(5):
            x0 = 300 + k * 80; fg.append(taper(wob((x0, 330), (x0 + 120 + k * 10, 560), 6, 6), 2, 6, 1, INK, .55))
    # ---- epilogue: Beth, small, seen from behind, closing the shutter ----
    if epi:
        bx, by = 436, 560   # feet position on the deck
        bth = []
        hair = INK; sweater = ACC
        # legs / trousers
        bth.append(f'<path d="M{bx-13},{by-58} L{bx-15},{by} L{bx-3},{by} L{bx},{by-40} L{bx+3},{by} L{bx+15},{by} L{bx+13},{by-58} Z" fill="{INK}" stroke="{INK}" stroke-width="2" filter="url(#ink)"/>')
        # sweater torso (back), raised right arm toward the shutter
        bth.append(f'<path d="M{bx-18},{by-60} Q{bx-22},{by-98} {bx-12},{by-106} L{bx+12},{by-106} Q{bx+22},{by-98} {bx+20},{by-60} Q{bx},{by-52} {bx-18},{by-60} Z" fill="{sweater}" stroke="{INK}" stroke-width="2.6" filter="url(#ink)"/>')
        bth.append(f'<path d="M{bx+14},{by-100} Q{bx+34},{by-112} {bx+44},{by-134} L{bx+52},{by-132} Q{bx+42},{by-104} {bx+22},{by-84} Z" fill="{sweater}" stroke="{INK}" stroke-width="2.4" filter="url(#ink)"/>')
        bth.append(f'<path d="M{bx-16},{by-98} Q{bx-26},{by-84} {bx-24},{by-62} L{bx-17},{by-62} Q{bx-16},{by-82} {bx-8},{by-94} Z" fill="{sweater}" stroke="{INK}" stroke-width="2.2" filter="url(#ink)"/>')
        bth.append(s.ang_lines([(bx - 18, by - 100), (bx + 20, by - 100), (bx + 20, by - 58), (bx - 18, by - 58)], 70, 4, INK, 1, .55, .1))
        bth.append(taper([(bx - 8, by - 104), (bx - 6, by - 78), (bx - 8, by - 58)], 1, 2.6, .6, INK, .8))
        # head and hair (back of the head, bun)
        bth.append(f'<ellipse cx="{bx}" cy="{by-120}" rx="11" ry="13" fill="{hair}" filter="url(#ink)"/>')
        bth.append(f'<circle cx="{bx+2}" cy="{by-135}" r="6" fill="{hair}" filter="url(#ink)"/>')
        bth.append(taper([(bx - 6, by - 126), (bx - 4, by - 116), (bx - 6, by - 108)], .6, 2, .4, PAPER, .6))
        bth.append(f'<ellipse cx="{bx+48}" cy="{by-136}" rx="4" ry="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')   # hand on the shutter
        props.append(f'<g id="beth_back" transform="translate({2*bx},0) scale(-1,1)">' + "".join(bth) + "</g>")
        # her shadow on the deck
        mid.append(s.P([(bx - 70, by + 8), (bx + 16, by + 4), (bx + 20, by + 14), (bx - 80, by + 18)], INK, 0, op=.5))

    # ---- foreground: hanging branches, gravel edge, grain ----
    for (x, y, ang, ln, w, seed) in ((-30, -20, 2.35, 380, 14, 11), (60, -20, 2.7, 260, 9, 12), (1090, -20, -2.4, 400, 15, 13), (990, -20, -2.75, 260, 9, 14), (330, -20, 2.9, 140, 5, 15), (760, -10, -2.9, 150, 5, 16)):
        r3 = random.Random(seed); out = []
        # hang from top: angle measured from vertical down
        def hang(x, y, ln, a, depth, w):
            if depth == 0 or ln < 8: return
            ex = x + math.sin(a) * ln; ey = y + math.cos(a) * ln * .8
            mx, my = (x + ex) / 2 + r3.uniform(-8, 8), (y + ey) / 2
            out.append(taper([(x, y), (mx, my), (ex, ey)], w, w * .8, w * .5, INK if sky_light else INK, 1))
            for k in range(2):
                hang(ex, ey, ln * r3.uniform(.55, .75), a + r3.uniform(.3, .8) * (1 if k else -1), depth - 1, max(w * .6, 1))
        hang(x, y, ln * .5, (.55 if x < 500 else -.55), 5, w)
        fg.append("".join(out))
        if not sky_light:
            fg.append("".join(out).replace(f'fill="{INK}"', f'fill="{PAPER}" fill-opacity=".0"'))
    # gravel edge
    gv = []
    for _ in range(110):
        x = random.uniform(0, W); y = random.uniform(760, 792); r = random.uniform(1.2, 4.2)
        gv.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{r:.1f}" ry="{r*.6:.1f}"/>')
    fg.append(f'<g fill="{INK}" stroke="{GL}" stroke-width="1">{"".join(gv)}</g>')
    # a few dead leaves on the porch deck and drive
    for _ in range(14):
        x = random.uniform(100, 960); y = random.uniform(620, 780)
        fg.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{random.uniform(4,8):.1f}" ry="2.4" fill="{GL}" fill-opacity=".8" transform="rotate({random.randint(0,180)} {f(x)} {f(y)})"/>')
    fg.append(s.dust(40, (0, 100, 1056, 780)))
    fg.append(s.grain(.3 if not epi else .2))

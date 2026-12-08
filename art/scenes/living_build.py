"""S03 Living room builder. build(s, night=False)."""
from inkx import *

C = Cam()
HX, HY = 150, 120
def LW(Z, Y): return C(-HX, Y, Z)
def RW(Z, Y): return C(HX, Y, Z)
def G(i, body): return f'<g id="{i}">{body}</g>'
ZN = .2
K = 1 / 400.0

def dotsq(s, poly, gap, r, col=PAPER, op=.6): return s.dots(poly, gap, r, col, 25, op)

def sheet_chair(s, x0, x1, z0, z1, flip, out):
    """armchair under a dust sheet: boxy silhouette, dotted cloth, fold lines, hem, little feet"""
    for (lx, lz) in ((x0 + 3, z0 + .012), (x1 - 8, z0 + .012), (x0 + 3, z1 - .045), (x1 - 8, z1 - .045)):
        out.append(box(C, lx, lx + 5, 106, 120, lz, lz + .02, INK, INK, INK, 2, PAPER))
    sx = x1 if x1 < 0 else x0
    out.append(box(C, x0, x1, 62, 112, z0, z1, INK, INK, INK, 3, PAPER))
    out.append(box(C, x0, x1, 12, 66, z1 - .075, z1, INK, INK, INK, 3, PAPER))
    # sheet halftone on all visible faces
    out.append(s.dots([C(sx, 62, z0), C(sx, 62, z1), C(sx, 112, z1), C(sx, 112, z0)], 5, 1.5, PAPER, 25, .6))
    out.append(s.dots([C(x0, 62, z0), C(x1, 62, z0), C(x1, 112, z0), C(x0, 112, z0)], 5, 1.7, PAPER, 25, .62))
    out.append(s.dots([C(x0, 62, z0), C(x1, 62, z0), C(x1, 62, z1 - .075), C(x0, 62, z1 - .075)], 6, 1.4, PAPER, 25, .4))
    out.append(s.dots([C(x0, 12, z1 - .075), C(x1, 12, z1 - .075), C(x1, 66, z1 - .075), C(x0, 66, z1 - .075)], 5, 1.5, PAPER, 25, .5))
    # sheet slumped over the front edge: uneven hem + deep folds
    hem = [C(x0 + k * (x1 - x0) / 10, 112 + 5 * math.sin(k * 1.9 + x0) + random.uniform(-2, 2), z0) for k in range(11)]
    out.append(taper(hem, 2.4, 3.4, 2.4, PAPER, 1))
    hem2 = [C(sx, 112 + 4 * math.sin(k * 1.6), z0 + (z1 - z0) * k / 8) for k in range(9)]
    out.append(taper(hem2, 2.2, 3, 2.2, PAPER, 1))
    for k in range(5):
        xa = x0 + 8 + k * (x1 - x0 - 16) / 4 + random.uniform(-3, 3)
        pl = [C(xa, 64, z0), C(xa + random.uniform(-4, 4), 84, z0), C(xa + random.uniform(-7, 7), 110, z0)]
        out.append(taper(pl, .8, 3.2, .6, PAPER, .9))
    for k in range(3):
        zz = z0 + (z1 - z0) * (.2 + k * .28)
        out.append(taper([C(sx, 64, zz), C(sx, 88, zz + .01), C(sx, 110, zz - .005)], .8, 3, .6, PAPER, .9))
    for k in range(4):
        xa = x0 + 8 + k * (x1 - x0 - 16) / 3
        out.append(taper([C(xa, 14, z1 - .075), C(xa + random.uniform(-3, 3), 40, z1 - .075), C(xa, 64, z1 - .075)], .8, 2.6, .6, PAPER, .8))
    # a corner of the sheet slid off and lying on the floor
    out.append(s.P([C(sx, 112, z0 - .01), C(sx + (14 if sx < 0 else -14), 119, z0 - .02), C(sx + (30 if sx < 0 else -30), 120, z0 + .02), C(sx, 112, z0 + .04)], INK, 2, PAPER))

def build(s, night=False):
    ACC = s.ACC
    random.seed(33)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    d = s.defs
    d.append(f'<radialGradient id="lampglow"><stop offset="0" stop-color="{ACC}" stop-opacity=".75"/><stop offset=".45" stop-color="{ACC}" stop-opacity=".28"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>')
    d.append(f'<linearGradient id="cone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ACC}" stop-opacity=".55"/><stop offset="1" stop-color="{ACC}" stop-opacity=".0"/></linearGradient>')
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    Lw = [LW(ZN, -HY), LW(1, -HY), LW(1, HY), LW(ZN, HY)]
    Rw = [RW(ZN, -HY), RW(1, -HY), RW(1, HY), RW(ZN, HY)]
    ceil = [LW(ZN, -HY), LW(1, -HY), RW(1, -HY), RW(ZN, -HY)]
    flr = [LW(ZN, HY), LW(1, HY), RW(1, HY), RW(ZN, HY)]
    back = [LW(1, -HY), RW(1, -HY), RW(1, HY), LW(1, HY)]
    for p in (Lw, Rw, ceil, flr, back): bg.append(s.P(p, INK))

    def side(fn, seedo):
        random.seed(seedo)
        for _ in range(40):
            y = random.uniform(-118, 20); z0 = random.uniform(ZN, .9); z1 = z0 + random.uniform(.04, .3)
            bg.append(s.L(fn(z0, y), fn(min(z1, 1), y), random.choice([.8, 1, 1.4, 2]), PAPER, random.uniform(.2, .7)))
        z = ZN + .01
        while z < 1:
            if random.random() > .3: bg.append(s.L(fn(z, random.uniform(-116, -60)), fn(z, random.uniform(0, 40)), .9, PAPER, .22))
            z += .022 + z * .035
        bg.append(taper([fn(ZN, 34), fn(1, 34)], 5, 4, 2.4, PAPER, .95)); bg.append(taper([fn(ZN, 40), fn(1, 40)], 1.2, 1.4, 1, PAPER, .5))
        z = ZN
        while z < 1:
            if random.random() > .08: bg.append(s.L(fn(z, 42), fn(z, 106), random.choice([.8, 1, 1.4]), PAPER, random.uniform(.3, .65)))
            z += .0125 + z * .018
        bg.append(taper([fn(ZN, 108), fn(1, 108)], 3, 3, 3, PAPER, .95)); bg.append(taper([fn(ZN, 120), fn(1, 120)], 2.4, 2.4, 2.4, PAPER, .75))
        bg.append(taper([fn(ZN, -108), fn(1, -108)], 3, 2.4, 1.8, PAPER, .8)); bg.append(taper([fn(ZN, -114), fn(1, -114)], 1.4, 1.4, 1, PAPER, .5))
    side(LW, 4); side(RW, 9)
    # back wall: horizontal courses + vertical wallpaper stripes + wainscot
    random.seed(12)
    for _ in range(30):
        y = random.uniform(-116, 20); x = random.uniform(-150, 100)
        bg.append(s.L(C(x, y, 1), C(x + random.uniform(20, 120), y, 1), random.choice([.8, 1, 1.4]), PAPER, random.uniform(.2, .6)))
    x = -148
    while x < 150:
        bg.append(s.L(C(x, -112, 1), C(x, random.uniform(-10, 30), 1), .9, PAPER, .22)); x += random.uniform(9, 16)
    bg.append(taper([C(-150, 34, 1), C(150, 34, 1)], 4, 4, 3, PAPER, .95))
    x = -150
    while x < 150:
        bg.append(s.L(C(x, 42, 1), C(x, 106, 1), 1, PAPER, random.uniform(.3, .6))); x += 6
    bg.append(taper([C(-150, 108, 1), C(150, 108, 1)], 3, 3, 3, PAPER, .95))
    # stains / cracks / cobwebs
    for (fn, zc, yc, r) in ((LW, .6, -90, 20), (RW, .45, -100, 18), (RW, .9, -50, 12)):
        pl = [fn(zc + math.cos(a) * r * K * 1.2, yc + math.sin(a) * r * random.uniform(.7, 1.2)) for a in [i / 10 * 6.283 for i in range(10)]]
        bg.append(s.dots(pl, 5, 1.2, PAPER, 25, .7))
    bg.append(blot_svg(s, 560, 262, 30, dots=True))
    bg.append(crack(s, LW(.8, -114), LW(.7, -40))); bg.append(crack(s, RW(.3, -112), RW(.38, -44))); bg.append(crack(s, C(-60, -120, 1), C(-70, -50, 1), PAPER, 1.6))
    bg.append(cobweb(s, C(-HX, -HY, 1), (-.68, -.74), (1, 0))); bg.append(cobweb(s, C(HX, -HY, 1), (.68, -.74), (-1, 0)))
    # ceiling beams + plaster rose
    for z in (.3, .44, .6, .8, .98):
        a, b = LW(z, -HY), RW(z, -HY); w = 7 - 5 * z
        bg.append(s.L(a, b, w, PAPER, .85)); bg.append(s.L((a[0], a[1] + 9 / z * .3 + 3), (b[0], b[1] + 9 / z * .3 + 3), 1.3, PAPER, .5))
    for _ in range(26):
        x = random.uniform(-140, 140); z0 = random.uniform(ZN, .9)
        bg.append(s.L(C(x, -HY, z0), C(x + random.uniform(-6, 6), -HY, z0 + random.uniform(.05, .22)), random.choice([.8, 1.2, 1.8]), PAPER, random.uniform(.3, .7)))
    bg.append(crack(s, C(-80, -HY, .35), C(60, -HY, .6)))
    # floor planks
    for xi in range(-150, 151, 26):
        bg.append(s.L(C(xi, HY, ZN), C(xi, HY, 1), 1.5, PAPER, .68))
        z = random.uniform(.2, .35)
        while z < 1:
            bg.append(s.L(C(xi, HY, z), C(xi + 26, HY, z), 1.1, PAPER, .42)); z += random.uniform(.12, .3) * (1 + z)

    # ---------------- shuttered window on the back wall
    wx0, wx1, wy0, wy1 = 18, 112, -78, 6
    win = [C(wx0, wy0, 1), C(wx1, wy0, 1), C(wx1, wy1, 1), C(wx0, wy1, 1)]
    wn = []
    wn.append(s.P([C(wx0 - 8, wy0 - 8, 1), C(wx1 + 8, wy0 - 8, 1), C(wx1 + 8, wy1 + 8, 1), C(wx0 - 8, wy1 + 8, 1)], INK, 3, PAPER))
    if night:
        wn.append(s.P(win, INK, 0))
        for yy in range(wy0 + 4, wy1, 8): wn.append(s.L(C(wx0, yy, 1), C(wx1, yy + 2, 1), 1.2, PAPER, .45))
    else:
        wn.append(s.P(win, PAPER, 0))
        for yy in range(wy0 + 3, wy1 - 2, 7): wn.append(s.P([C(wx0, yy, 1), C(wx1, yy, 1), C(wx1, yy + 4.2, 1), C(wx0, yy + 4.2, 1)], INK, 0))
    wn.append(s.L(C((wx0 + wx1) / 2, wy0, 1), C((wx0 + wx1) / 2, wy1, 1), 3.4, PAPER if night else INK))
    wn.append(s.L(C(wx0 - 8, wy1 + 8, 1), C(wx1 + 8, wy1 + 8, 1), 4, PAPER))
    bg.append("".join(wn))
    if not night:
        # shutter light spilling down onto the floor and sofa: hard-cut bars
        lp = [C(wx0, 120, .99), C(wx1, 120, .99), C(wx1 - 100, 120, .42), C(wx0 - 110, 120, .42)]
        bg.append(s.P(lp, PAPER, 0, op=.92))
        for i in range(9):
            t = .02 + i * .11; za = .99 - (.99 - .42) * t
            q = [C(wx0 - 110 * t, 120, za), C(wx1 - 100 * t, 120, za), C(wx1 - 100 * t - 3, 120, za - .018 - .01 * i), C(wx0 - 110 * t - 3, 120, za - .018 - .01 * i)]
            bg.append(s.P(q, INK, 0))
        for xi in range(wx0, wx1, 22): bg.append(s.L(C(xi, 120, .99), C(xi - 105, 120, .42), 1.2, INK, .8))
        # sunlit wedge on the right wall: stepped slats
        for k in range(5):
            z = .66 + k * .06; bg.append(s.P([RW(z, -70 + k * 8), RW(z + .03, -70 + k * 8), RW(z + .03, 40 + k * 8), RW(z, 40 + k * 8)], PAPER, 0, op=.0))

    # ---------------- door to the hall (left wall)
    dz0, dz1 = .5, .72
    dr = []
    dr.append(s.P([LW(dz0 - .02, -92), LW(dz1 + .02, -92), LW(dz1 + .02, 120), LW(dz0 - .02, 120)], INK, 3, PAPER))
    dr.append(s.P([LW(dz0, -84), LW(dz1, -84), LW(dz1, 120), LW(dz0, 120)], INK, 0))
    # beyond: the hall (faint stair strip + bulb light)
    dr.append(s.dots([LW(dz0, -84), LW(dz1, -84), LW(dz1, 120), LW(dz0, 120)], 5, 1.0, PAPER, 25, .25))
    for i in range(5):
        y = 20 + i * 18; dr.append(s.L(LW(dz0 + .02, y), LW(dz1 - .01, y + 3), 3 - i * .3, PAPER, .9))
    dr.append(s.P([LW(dz0 + .06, -70), LW(dz0 + .075, -70), LW(dz0 + .075, 20), LW(dz0 + .06, 20)], PAPER, 0))
    props.append(G("hs_door_hall", "".join(dr)))
    # sheeted picture on the left wall above the sofa end
    pic = [LW(.8, -70), LW(.93, -70), LW(.93, -18), LW(.8, -18)]
    mid.append(s.P(pic, INK, 3, PAPER)); mid.append(s.dots(pic, 5, 1.4, PAPER, 25, .6))
    mid.append(taper([LW(.82, -68), LW(.835, -40), LW(.82, -20)], 1, 2.6, .6, PAPER, .9)); mid.append(taper([LW(.88, -68), LW(.895, -44), LW(.885, -20)], 1, 2.6, .6, PAPER, .9))
    mid.append(s.L(LW(.8, -70), LW(.865, -78), 1.4, PAPER, .6)); mid.append(s.L(LW(.93, -70), LW(.865, -78), 1.4, PAPER, .6))

    # ---------------- bookcase on right wall
    bz0, bz1 = .34, .74
    bc = [RW(bz0, -96), RW(bz1, -96), RW(bz1, 114), RW(bz0, 114)]
    mid.append(s.P(bc, INK, 3.2, PAPER))
    for sy in (-96, -48, 0, 48, 100):
        mid.append(s.P([RW(bz0, sy), RW(bz1, sy), RW(bz1, sy + 6), RW(bz0, sy + 6)], INK, 2.2, PAPER))
    for si, sy in enumerate((-48, 0, 48, 100)):
        z = bz0 + .012
        while z < bz1 - .02:
            wd = random.choice([.008, .011, .014, .018]); h = random.uniform(24, 40)
            if random.random() < .12: z += wd * 2; continue
            yb = sy - 0; fill = random.choice([INK, PAPER, INK])
            tilt = random.uniform(-2, 2) if random.random() < .15 else 0
            q = [RW(z, yb - h), RW(z + wd, yb - h + tilt), RW(z + wd, yb), RW(z, yb)]
            mid.append(s.P(q, fill, 1.4, PAPER if fill == INK else INK))
            if random.random() < .5: mid.append(s.L(RW(z + wd / 2, yb - h * .7), RW(z + wd / 2, yb - h * .5), 1, INK if fill == PAPER else PAPER, .8))
            z += wd + .003
    mid.append(s.dots([RW(bz0, 100), RW(bz1, 100), RW(bz1, 114), RW(bz0, 114)], 4, 1.2, PAPER, 25, .4))
    mid.append(s.dots([RW(bz0, -96), RW(bz1, -96), RW(bz1, -88), RW(bz0, -88)], 4, 1.4, PAPER, 25, .8))   # dust on top

    # ---------------- sofa (against the back wall)
    sfx0, sfx1 = -138, 70
    sz0, sz1 = .74, .975
    so = []
    so.append(f'<ellipse cx="{f(C(-30,120,.86)[0])}" cy="{f(C(-30,120,.86)[1]+4)}" rx="170" ry="16" fill="{INK}" filter="url(#soft)"/>')
    so.append(box(C, sfx0, sfx1, 52, 120, sz0, sz1, INK, INK, INK, 3, PAPER))
    so.append(box(C, sfx0 + 22, sfx1 - 22, 14, 56, sz1 - .09, sz1, INK, INK, INK, 3, PAPER))   # back
    so.append(box(C, sfx0, sfx0 + 22, 40, 120, sz0, sz1, INK, INK, INK, 3, PAPER))
    so.append(box(C, sfx1 - 22, sfx1, 40, 120, sz0, sz1, INK, INK, INK, 3, PAPER))
    # seat cushions (top surface visible), seam lines, dust halftone
    seat = [C(sfx0 + 22, 52, sz0), C(sfx1 - 22, 52, sz0), C(sfx1 - 22, 52, sz1 - .09), C(sfx0 + 22, 52, sz1 - .09)]
    so.append(s.dots(seat, 6, 1.5, PAPER, 25, .55))
    for xi in (sfx0 + 22 + (sfx1 - sfx0 - 44) / 3, sfx0 + 22 + 2 * (sfx1 - sfx0 - 44) / 3):
        so.append(s.L(C(xi, 52, sz0), C(xi, 52, sz1 - .09), 2.2, PAPER, .9))
    fr_ = [C(sfx0 + 22, 56, sz0), C(sfx1 - 22, 56, sz0), C(sfx1 - 22, 100, sz0), C(sfx0 + 22, 100, sz0)]
    so.append(s.ang_lines(fr_, 80, 6, PAPER, 1, .45, .2))
    for xi in (sfx0 + 22 + (sfx1 - sfx0 - 44) / 3, sfx0 + 22 + 2 * (sfx1 - sfx0 - 44) / 3): so.append(s.L(C(xi, 54, sz0), C(xi, 100, sz0), 1.8, PAPER, .8))
    so.append(s.L(C(sfx0 + 22, 100, sz0), C(sfx1 - 22, 100, sz0), 2, PAPER, .7))
    for xi in (sfx0 + 22 + (sfx1 - sfx0 - 44) * .5,): pass
    # throw pillow slumped in a corner
    pl = [C(sfx0 + 28, 50, sz0 + .05), C(sfx0 + 52, 46, sz0 + .05), C(sfx0 + 56, 50, sz0 + .1), C(sfx0 + 26, 52, sz0 + .1)]
    so.append(f'<path d="{cr(pl, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="2.2" filter="url(#ink)"/>')
    # back cushions
    for i in range(3):
        xa = sfx0 + 22 + i * (sfx1 - sfx0 - 44) / 3; xb = xa + (sfx1 - sfx0 - 44) / 3
        so.append(s.L(C(xa, 14, sz1 - .09), C(xa, 56, sz1 - .09), 2, PAPER, .8))
    mid.append(G("sofa", "".join(so)))

    # ---------------- sheeted chairs
    random.seed(77)
    ch1 = []; sheet_chair(s, -146, -90, .28, .46, False, ch1); mid.append(G("chair_sheet_l", "".join(ch1)))
    ch2 = []; sheet_chair(s, 90, 146, .30, .48, True, ch2); mid.append(G("chair_sheet_r", "".join(ch2)))

    # ---------------- rug + coffee table desk (props)
    rug = [C(-112, HY, .2), C(112, HY, .2), C(112, HY, .74), C(-112, HY, .74)]
    mid.append(s.P(rug, INK, 2.4, PAPER)); mid.append(s.dots(rug, 8, 1.8, PAPER, 25, .42))
    ri = [C(-100, HY, .21), C(100, HY, .21), C(100, HY, .72), C(-100, HY, .72)]
    mid.append(f'<polygon points="{pts(ri)}" fill="none" stroke="{PAPER}" stroke-width="1.6" stroke-dasharray="9 4" filter="url(#ink)"/>')
    for k in range(1, 6):
        mid.append(s.L(C(-96 + k * 32, HY, .72), C(-96 + k * 32, HY, .72), 0, PAPER, 0))
    # medallion
    cm = C(0, HY, .5); mid.append(f'<ellipse cx="{f(cm[0])}" cy="{f(cm[1])}" rx="70" ry="22" fill="none" stroke="{PAPER}" stroke-width="1.6" stroke-opacity=".7" filter="url(#ink)"/>')
    for i in range(0, 20, 1):
        a = i / 20 * 6.283; mid.append(s.L((cm[0] + math.cos(a) * 52, cm[1] + math.sin(a) * 16), (cm[0] + math.cos(a) * 66, cm[1] + math.sin(a) * 20), 1, PAPER, .6))
    for k in range(-5, 6):
        a = C(k * 17, HY, .2); mid.append(s.L(a, (a[0] + random.uniform(-3, 3), a[1] + 16), 1.6, PAPER, .8))

    tb = []
    tx0, tx1, tz0, tz1, ty = -52, 52, .38, .60, 76
    tb.append(f'<ellipse cx="{f(C(0,HY,.49)[0])}" cy="{f(C(0,HY,.49)[1]+4)}" rx="170" ry="30" fill="{INK}" filter="url(#soft)"/>')
    for (lx, lz) in ((tx0 + 4, tz0 + .006), (tx1 - 11, tz0 + .006), (tx0 + 4, tz1 - .03), (tx1 - 11, tz1 - .03)):
        tb.append(box(C, lx, lx + 7, ty + 6, HY, lz, lz + .028, INK, INK, INK, 2.6, PAPER))
    tb.append(box(C, tx0 + 6, tx1 - 6, 100, 105, tz0 + .02, tz1 - .02, INK, INK, INK, 2.4, PAPER))
    tb.append(box(C, tx0, tx1, ty, ty + 6, tz0, tz1, INK, INK, INK, 3.4, PAPER))
    tab = [C(tx0, ty, tz0), C(tx1, ty, tz0), C(tx1, ty, tz1), C(tx0, ty, tz1)]
    for xi in range(tx0 + 6, tx1, 9): tb.append(s.L(C(xi, ty, tz0 + .004), C(xi + random.uniform(-2, 2), ty, tz1 - .004), .9, PAPER, .4))
    # coffee ring + scratches
    cr_ = C(30, ty, .56); tb.append(f'<ellipse cx="{f(cr_[0])}" cy="{f(cr_[1])}" rx="12" ry="3.4" fill="none" stroke="{PAPER}" stroke-width="1.2" stroke-opacity=".6"/>')
    # dust film on the table top (not on the objects)
    tb.append(s.dots(tab, 8, 1.2, PAPER, 25, .28))
    # banker's box
    bb = []
    bx0, bx1, bz_0, bz_1, bt, bb_ = -42, -4, .42, .54, ty - 32, ty
    bb.append(f'<ellipse cx="{f(C(-24,ty,.47)[0])}" cy="{f(C(-24,ty,.47)[1]+3)}" rx="66" ry="9" fill="{INK}" filter="url(#soft)"/>')
    bb.append(box(C, bx0, bx1, bt, bb_, bz_0, bz_1, PAPER, PAPER, PAPER, 3, INK))
    fA = C(bx0, bt, bz_0); fB = C(bx1, bt, bz_0); fC = C(bx1, bb_, bz_0); fD = C(bx0, bb_, bz_0)
    def fp(u, v): return (fA[0] + (fB[0] - fA[0]) * u + (fD[0] - fA[0]) * v, fA[1] + (fB[1] - fA[1]) * u + (fD[1] - fA[1]) * v)
    # lid line, handle holes, label
    bb.append(s.L(fp(0, .22), fp(1, .22), 2.2, INK))
    bb.append(s.dots([fA, fB, fC, fD], 4, 1.0, INK, 30, .25))
    for u in (.05, .95):
        h = fp(u, .12); bb.append(f'<ellipse cx="{f(h[0])}" cy="{f(h[1])}" rx="2.5" ry="1.6" fill="{INK}"/>')
    sd = C(bx1, bt + 12, (bz_0 + bz_1) / 2); bb.append(f'<ellipse cx="{f(sd[0])}" cy="{f(sd[1])}" rx="4" ry="9" fill="{INK}"/>')
    lab = [fp(.3, .5), fp(.7, .5), fp(.7, .82), fp(.3, .82)]
    bb.append(s.P(lab, PAPER, 1.4, INK))
    bb.append(s.L(fp(.34, .6), fp(.66, .6), 1.4, INK, .9)); bb.append(s.L(fp(.34, .7), fp(.54, .7), 1.4, INK, .8))
    
    # sagging corner and scuffs
    bb.append(crack(s, fp(.02, .9), fp(.18, .98), INK, 1.4, .8, False))
    tt = [C(bx0, bt, bz_0), C(bx1, bt, bz_0), C(bx1, bt, bz_1), C(bx0, bt, bz_1)]
    bb.append(s.ang_lines(tt, 18, 3.5, INK, .8, .5, .15))
    # Dana's note taped on the lid
    nt = [C(-35, bt, .435), C(-14, bt, .43), C(-12, bt, .5), C(-33, bt, .51)]
    bb.append(s.P(nt, PAPER, 1.6, INK))
    for k in range(5):
        a = k / 5.0; bb.append(s.L(C(-32 + 2 * a, bt, .445 + .012 * k), C(-16 + 2 * a, bt, .44 + .012 * k), 1, INK, .85))
    bb.append(s.P([C(-37, bt, .428), C(-31, bt, .427), C(-31, bt, .437), C(-37, bt, .438)], PAPER, 0, op=.75))
    bb.append(s.P([C(-17, bt, .5), C(-10, bt, .5), C(-10, bt, .512), C(-17, bt, .512)], PAPER, 0, op=.75))
    tb.append(G("obj_banker_box", "".join(bb)))
    # cassette deck
    dk = []
    dx0, dx1, dz0_, dz1_, dt = 8, 50, .415, .53, ty - 13
    dk.append(f'<ellipse cx="{f(C(30,ty,.47)[0])}" cy="{f(C(30,ty,.47)[1]+3)}" rx="54" ry="8" fill="{INK}" filter="url(#soft)"/>')
    dk.append(box(C, dx0, dx1, dt, ty, dz0_, dz1_, PAPER, PAPER, PAPER, 3, INK))
    a_ = C(dx0, dt, dz0_); b_ = C(dx1, dt, dz0_); d_ = C(dx0, ty, dz0_)
    def dp(u, v): return (a_[0] + (b_[0] - a_[0]) * u + (d_[0] - a_[0]) * v, a_[1] + (b_[1] - a_[1]) * u + (d_[1] - a_[1]) * v)
    # speaker grille
    for i in range(6): dk.append(s.L(dp(.06, .14 + i * .1), dp(.36, .14 + i * .1), 1.4, INK, .9))
    # tape counter + buttons
    ctr = [dp(.46, .16), dp(.6, .16), dp(.6, .34), dp(.46, .34)]
    dk.append(s.P(ctr, INK, 1.2, INK)); dk.append(s.L(dp(.48, .25), dp(.58, .25), 2, PAPER, 1))
    for i in range(5):
        a = dp(.42 + i * .1, .58); b = dp(.49 + i * .1, .58); c2 = dp(.49 + i * .1, .86); e = dp(.42 + i * .1, .86)
        dk.append(s.P([a, b, c2, e], INK if i != 1 else ACC, 1.2, INK))
    dk.append(s.L(dp(.04, .92), dp(.96, .92), 1.2, INK, .6))
    # top: cassette door with tape inside
    tp = [C(dx0 + 4, dt, dz0_ + .01), C(dx1 - 4, dt, dz0_ + .01), C(dx1 - 4, dt, dz1_ - .01), C(dx0 + 4, dt, dz1_ - .01)]
    dk.append(s.P(tp, INK, 2, INK))
    ct = [C(dx0 + 9, dt, dz0_ + .018), C(dx1 - 9, dt, dz0_ + .018), C(dx1 - 9, dt, dz1_ - .018), C(dx0 + 9, dt, dz1_ - .018)]
    dk.append(s.P(ct, PAPER, 1.4, INK));
    lb = [C(dx0 + 14, dt, dz0_ + .03), C(dx1 - 14, dt, dz0_ + .03), C(dx1 - 14, dt, dz0_ + .062), C(dx0 + 14, dt, dz0_ + .062)]
    dk.append(s.P(lb, ACC, 1, INK))
    for xr in (dx0 + 18, dx1 - 18):
        c0 = C(xr, dt, dz0_ + .085); dk.append(f'<ellipse cx="{f(c0[0])}" cy="{f(c0[1])}" rx="5.5" ry="2.2" fill="{INK}" stroke="{PAPER}" stroke-width="1"/>')
    # carry handle (arched strap, folded back)
    h0 = C(dx0 + 4, dt, dz1_ - .01); h1 = C(dx1 - 4, dt, dz1_ - .01)
    dk.append(f'<path d="M{f(h0[0])},{f(h0[1])} Q{f((h0[0]+h1[0])/2)},{f(h0[1]-30)} {f(h1[0])},{f(h1[1])}" fill="none" stroke="{INK}" stroke-width="6" filter="url(#ink)"/>')
    dk.append(f'<path d="M{f(h0[0])},{f(h0[1])} Q{f((h0[0]+h1[0])/2)},{f(h0[1]-30)} {f(h1[0])},{f(h1[1])}" fill="none" stroke="{PAPER}" stroke-width="2" filter="url(#ink)"/>')
    # cord coiled
    cp = C(dx1, dt + 8, dz0_ + .02)
    dk.append(f'<path d="M{f(cp[0])},{f(cp[1])} c20,-2 28,10 18,16 c-10,6 -26,-2 -18,-12 c8,-8 30,0 22,12" stroke="{PAPER}" stroke-width="2.4" fill="none" filter="url(#ink)"/>')
    tb.append(G("obj_cassette_deck", "".join(dk)))
    tb.append(s.L(C(tx0, ty + 6, tz0), C(tx1, ty + 6, tz0), 1.2, PAPER, .5))
    props.append(G("hs_coffee_table_desk", "".join(tb)))

    # ---------------- lighting: night lamp pool / day dust shafts
    if night:
        # one lamp lit at the left foreground; warm pool across table and rug, shadowed room
        lx, ly = 120, 140
        fg.append(f'<ellipse cx="300" cy="640" rx="360" ry="190" fill="url(#lampglow)" opacity=".55"/>')
        fg.append(f'<polygon points="{pts([(150,206),(190,150),(560,300),(520,790),(150,790)])}" fill="url(#cone)" opacity=".18"/>')
        # hard-edged light wedges on the left wall above/below the shade
        
        # dotted floor pool
        pool = [(120, 790), (560, 790), (680, 640), (230, 640)]
        fg.append(s.dots(pool, 7, 2.0, ACC, 25, .5))
    else:
        for _ in range(0): pass

    # ---------------- foreground: floor lamp edge (left), curtain (right), frame, dust
    lampfill = ACC if night else INK
    shade = [(60, 214), (112, 108), (210, 108), (270, 214)]
    # floor lamp: pole, base and shade (partly cut by the left edge)
    fg.append(taper([(158, 214), (160, 500), (158, 770)], 8, 8, 8, INK, 1)); fg.append(taper([(158, 214), (160, 500), (158, 770)], 2.4, 2.4, 2.4, PAPER, .95))
    fg.append(f'<ellipse cx="158" cy="778" rx="52" ry="12" fill="{INK}" stroke="{PAPER}" stroke-width="2.6" filter="url(#ink)"/>')
    fg.append(f'<path d="M{shade[0][0]},{shade[0][1]} L{shade[1][0]},{shade[1][1]} L{shade[2][0]},{shade[2][1]} L{shade[3][0]},{shade[3][1]} Z" fill="{lampfill}" stroke="{PAPER}" stroke-width="3.4" filter="url(#ink)"/>')
    if night:
        fg.append(s.dots(shade, 5, 1.3, INK, 20, .35))
        fg.append(f'<ellipse cx="165" cy="214" rx="104" ry="12" fill="{PAPER}" fill-opacity=".85" filter="url(#ink)"/>')
        fg.append(f'<circle cx="165" cy="214" r="150" fill="url(#lampglow)"/>')
    else:
        fg.append(s.dots(shade, 5, 1.5, PAPER, 25, .5))
        fg.append(f'<ellipse cx="165" cy="214" rx="104" ry="12" fill="{INK}" stroke="{PAPER}" stroke-width="2" filter="url(#ink)"/>')
    for k in range(6):
        x = 76 + k * 34; fg.append(s.L((x, 120 + (k % 3)), (x - 4 + k * 3, 208), 1, PAPER, .5))
    
    # curtain on the right edge
    cur = f'M{W},0 L{W-110},0 Q{W-124},300 {W-108},560 Q{W-96},700 {W-118},792 L{W},792 Z'
    fg.append(f'<path d="{cur}" fill="{INK}" stroke="{PAPER}" stroke-width="2.4" filter="url(#ink)"/>')
    for k in range(7):
        x = W - 16 - k * 14 + random.uniform(-3, 3)
        fg.append(taper([(x, 0), (x - 10 - k * 2, 300), (x - 6 - k * 3, 560), (x - 14 - k * 3, 792)], 1.2, 3.4, 1, PAPER, .75))
    fg.append(s.dots([(W - 150, 120), (W, 120), (W, 700), (W - 160, 700)], 7, 1.3, PAPER, 25, .0 if True else 0))
    # moth-eaten hem + tieback cord
    fg.append(taper([(W - 160, 780), (W - 100, 770), (W - 40, 788), (W, 780)], 3, 3, 3, PAPER, .9))
    fg.append(taper([(W - 150, 470), (W - 100, 486), (W - 40, 478)], 4, 5, 3, PAPER, .9))
    # left frame
    fg.append(s.P([(0, 0), (40, 0), (14, 792), (0, 792)], INK, 0))
    fg.append(s.dust(46))
    fg.append(s.grain())

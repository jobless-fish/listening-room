"""S02 Hall builder (ink style). build(s, machine_on=False). s = Scene with accent set."""
from inkx import *

C = Cam()
def LW(Z, Y): return C(-110, Y, Z)
def RW(Z, Y): return C(110, Y, Z)
def G(i, body): return f'<g id="{i}">{body}</g>'
ZN = .185  # nearest drawn depth
K = 1 / 400.0  # world unit -> Z

def wall_pts(fn, zs, ys):
    return [fn(z, y) for z, y in zip(zs, ys)]

def wall_quad(fn, z0, z1, y0, y1):
    return [fn(z0, y0), fn(z1, y0), fn(z1, y1), fn(z0, y1)]

# ---------------------------------------------------------------- coats
def coat_outline(hw, h, rng, kind):
    r = lambda a: rng.uniform(-a, a)
    sh = 1.0 if kind == "rain" else 1.08
    R = [(5, 1), (12, 5 + r(1)), (hw * .86 * sh, 12 + r(1)), (hw * 1.00 * sh, 22), (hw * 1.07 * sh, 56 + r(3)),
         (hw * 1.03 * sh, 96 + r(3)), (hw * 1.0 * sh, 104 + r(2)), (hw * .74 * sh, 105 + r(2)), (hw * .72, 72), (hw * .62, 40),
         (hw * .64, 66), (hw * .72, h * .78), (hw * .88 + r(2), h - 2), (hw * .5, h + 2 + r(2)), (0, h - 1)]
    return R

def mk_coat(map_, hw, h, seed, kind, ACC):
    rng = random.Random(seed)
    R = coat_outline(hw, h, rng, kind)
    Lh = [(-x * (1 + rng.uniform(-.04, .04)), y + rng.uniform(-3, 3)) for x, y in R[::-1]]
    body = [(x, y) for x, y in R] + [(x, y) for x, y in Lh[1:]]
    # fix: right side goes down then left side reversed comes up; build closed outline
    outline = [map_(x, y) for x, y in R + [(-x * (1 + rng.uniform(-.05, .05)), y + rng.uniform(-3, 3)) for x, y in R[::-1]][1:]]
    d = cr(outline, True)
    out = []
    if kind == "rain":
        # hood bunched at the back of the neck
        hood = [map_(-12, 0), map_(-15, -7), map_(-3, -12), map_(9, -9), map_(14, -2), map_(8, 4), map_(-4, 6)]
        pap = (ACC == PAPER); fl = INK if pap else ACC; ec = PAPER if pap else INK
        out.append(f'<path d="{cr(hood, True)}" fill="{fl}" stroke="{ec}" stroke-width="2.2" filter="url(#ink)"/>')
        out.append(f'<path d="{d}" fill="{fl}" stroke="{ec}" stroke-width="2.6" stroke-linejoin="round" filter="url(#ink)"/>')
        cid = s_clip[0].clip(outline)
        if pap: out.append(s_clip[0].dots(outline, 5, 1.7, PAPER, 25, .75));
        # shade side (left half) hatched
        half = [map_(-hw * 1.2, -10), map_(-2, -10), map_(-6, h + 8), map_(-hw * 1.2, h + 8)]
        out.append(f'<g clip-path="url(#{cid})">' + s_clip[0].ang_lines(half, 62, 5, INK, 1.0, .55, .18) + '</g>')
        # folds
        for (a, b, c) in ((8, 14, 50), (-10, 20, 100), (12, 60, 120), (-6, 40, 130), (-16, 30, 70)):
            pl = [map_(a + math.sin(i / 3.) * 3, b + (c - b) * i / 6) for i in range(7)]
            out.append(taper(pl, 1.2, 3.2, .4, INK, .9))
        # front placket and buttons
        pl = [map_(0, 6), map_(1.5, 40), map_(-1, 80), map_(0, h - 1)]
        out.append(f'<path d="{cr(pl)}" stroke="{INK}" stroke-width="2.4" fill="none" filter="url(#ink)"/>')
        for by in (28, 54, 80, 106):
            p = map_(3, by); out.append(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="2.6" fill="{INK}" stroke="{PAPER}" stroke-width=".8"/>')
        # collar V and pocket flap
        col = [map_(-9, 3), map_(0, 26), map_(9, 3), map_(14, 8), map_(0, 34), map_(-14, 8)]
        out.append(f'<polygon points="{pts(col)}" fill="{INK}" stroke="{PAPER}" stroke-width="1.2" filter="url(#ink)"/>')
        for sx in (-1, 1):
            fl = [map_(sx * 6, 88), map_(sx * 17, 86), map_(sx * 17, 98), map_(sx * 6, 100)]
            out.append(f'<polygon points="{pts(fl)}" fill="none" stroke="{INK}" stroke-width="2" filter="url(#ink)"/>')
        # sleeve seams + cuffs
        for sx in (-1, 1):
            out.append(taper([map_(sx * hw * .62, 40), map_(sx * hw * .72, 70), map_(sx * hw * .74, 104)], 2.4, 3.4, 1.8, INK, 1))
            out.append(taper([map_(sx * hw * .98, 98), map_(sx * hw * .74, 100)], 2, 2.4, 2, INK, 1))
            out.append(taper([map_(sx * hw * .88, 14), map_(sx * hw * .62, 40)], 1.6, 2.6, 1.2, INK, .9))
        # stitched hem
        pl = [map_(-hw * .8 + i * hw * .2, h - 7 + math.sin(i) * 1.5) for i in range(9)]
        out.append(f'<path d="{cr(pl)}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 3" fill="none" filter="url(#ink)"/>')
        # wet sheen: paper highlights
        out.append(taper([map_(hw * .5, 18), map_(hw * .55, 50), map_(hw * .5, 80)], .6, 2.2, .3, PAPER, .55))
    else:
        out.append(f'<path d="{d}" fill="{INK}" stroke="{PAPER}" stroke-width="2.6" stroke-linejoin="round" filter="url(#ink)"/>')
        out.append(s_clip[0].dots(outline, 6, 1.45, PAPER, 25, .62))
        out.append(f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="2.6" stroke-linejoin="round" filter="url(#ink)"/>')
        # dust: lighter shoulder band (dust settles on shoulders)
        for k in range(5):
            a = map_(-hw * .9, 12 + k * 1.6); b = map_(hw * .9, 12 + k * 1.6)
            out.append(s_clip[0].L(a, b, 1.1, PAPER, .8))
        # lapels, collar, buttons
        lap = [map_(-8, 2), map_(-2, 60), map_(0, 70)]
        out.append(taper([map_(-9, 3), map_(-4, 40), map_(0, 80)], 3, 3.4, 2, PAPER, 1))
        out.append(taper([map_(9, 3), map_(4, 40), map_(0, 80)], 3, 3.4, 2, PAPER, 1))
        out.append(taper([map_(-10, 2), map_(-20, 12), map_(-8, 36)], 2.6, 3, 1.6, PAPER, 1))
        out.append(taper([map_(10, 2), map_(20, 12), map_(8, 36)], 2.6, 3, 1.6, PAPER, 1))
        out.append(f'<polygon points="{pts([map_(-10,3),map_(0,5),map_(10,3),map_(0,22)])}" fill="{INK}" stroke="{PAPER}" stroke-width="1.6" filter="url(#ink)"/>')
        for by in (52, 74, 96, 118):
            for sx in (-3.5, 3.5):
                p = map_(sx, by); out.append(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="2.4" fill="{PAPER}" stroke="{INK}" stroke-width=".8"/>')
        for (a, b, c) in ((14, 40, 120), (-14, 30, 135), (8, 70, 148), (-6, 90, 150)):
            pl = [map_(a + math.sin(i / 2.) * 2.5, b + (c - b) * i / 6) for i in range(7)]
            out.append(taper(pl, .6, 2.6, .3, PAPER, .85))
        for sx in (-1, 1):
            out.append(taper([map_(sx * hw * .62, 40), map_(sx * hw * .72, 72), map_(sx * hw * .74, 104)], 2, 3, 1.6, PAPER, 1))
            out.append(taper([map_(sx * hw * .98, 98), map_(sx * hw * .74, 101)], 2, 2.4, 2, PAPER, 1))
            fl = [map_(sx * 8, 104), map_(sx * 19, 102), map_(sx * 19, 114), map_(sx * 8, 116)]
            out.append(f'<polygon points="{pts(fl)}" fill="none" stroke="{PAPER}" stroke-width="1.8" filter="url(#ink)"/>')
    return "".join(out)

s_clip = [None]

# ---------------------------------------------------------------- main
def build(s, machine_on=False):
    s_clip[0] = s
    ACC = s.ACC
    random.seed(21)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    d = s.defs
    d.append(f'<radialGradient id="bulbglow"><stop offset="0" stop-color="{PAPER}" stop-opacity=".55"/><stop offset=".5" stop-color="{PAPER}" stop-opacity=".16"/><stop offset="1" stop-color="{PAPER}" stop-opacity="0"/></radialGradient>')
    d.append(f'<radialGradient id="ledglow"><stop offset="0" stop-color="{ACC}" stop-opacity=".95"/><stop offset=".25" stop-color="{ACC}" stop-opacity=".45"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>')
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')

    Lw = [LW(ZN, -120), LW(1, -120), LW(1, 120), LW(ZN, 120)]
    Rw = [RW(ZN, -120), RW(1, -120), RW(1, 120), RW(ZN, 120)]
    ceil = [LW(ZN, -120), LW(1, -120), RW(1, -120), RW(ZN, -120)]
    flr = [LW(ZN, 120), LW(1, 120), RW(1, 120), RW(ZN, 120)]
    back = [LW(1, -120), RW(1, -120), RW(1, 120), LW(1, 120)]
    for p in (Lw, Rw, ceil, flr, back): bg.append(s.P(p, INK))

    # ---- side walls: wainscot + upper wall, both sides share a routine
    def side(fn, sign, seedo):
        random.seed(seedo)
        # upper wall: sparse converging scratches (not radial: laid along room depth, varied)
        for _ in range(46):
            y = random.uniform(-118, 34); z0 = random.uniform(ZN, .9); z1 = z0 + random.uniform(.04, .25)
            w = random.choice([.8, 1, 1.2, 1.6, 2.2]); op = random.uniform(.25, .8)
            bg.append(s.L(fn(z0, y), fn(min(z1, 1), y), w, PAPER, op))
        # wallpaper stripes: vertical ticks at world-spaced Z, broken
        z = ZN + .01
        while z < 1:
            if random.random() > .35:
                ya = random.uniform(-118, -70); yb = random.uniform(-20, 36)
                bg.append(s.L(fn(z, ya), fn(z, yb), .9, PAPER, .22))
            z += .021 + z * .03
        # dado / chair rail
        bg.append(taper([fn(ZN, 40), fn(.5, 40), fn(1, 40)], 4.5, 4, 2.4, PAPER, .95))
        bg.append(taper([fn(ZN, 46), fn(1, 46)], 1.2, 1.4, 1, PAPER, .5))
        # beadboard
        z = ZN
        while z < 1:
            if random.random() > .08:
                bg.append(s.L(fn(z, 48), fn(z, 106), random.choice([.8, 1, 1.4]), PAPER, random.uniform(.35, .7)))
            z += .0125 + z * .018
        # baseboard
        bg.append(taper([fn(ZN, 108), fn(1, 108)], 3, 3, 3, PAPER, .95))
        bg.append(taper([fn(ZN, 120), fn(1, 120)], 2.4, 2.4, 2.4, PAPER, .75))
        # crown
        bg.append(taper([fn(ZN, -112), fn(1, -112)], 2.6, 2.2, 1.6, PAPER, .7))
    side(LW, -1, 3); side(RW, 1, 8)

    # ---- wall damage: stains, peel, cracks (side walls)
    for (fn, zc, yc, r) in ((LW, .73, -76, 18), (RW, .5, -96, 14), (RW, .93, -60, 14)):
        pl = [fn(zc + math.cos(a) * r * K * 1.2, yc + math.sin(a) * r * random.uniform(.7, 1.2)) for a in [i / 10 * 6.283 for i in range(10)]]
        bg.append(s.dots(pl, 5, 1.2, PAPER, 25, .7))
        bg.append(f'<path d="{cr(pl, True)}" fill="none" stroke="{PAPER}" stroke-opacity=".5" stroke-width="1" stroke-dasharray="5 3" filter="url(#ink)"/>')
    bg.append(crack(s, LW(.62, -118), LW(.5, -30)))
    bg.append(crack(s, RW(.3, -110), RW(.4, -52)))
    bg.append(crack(s, LW(.9, -110), LW(.86, -70), w=1.6))
    # peeled wallpaper curl (white sliver)
    bg.append(s.P([LW(.34, -60), LW(.37, -58), LW(.355, -30)], PAPER, 0, op=.9))

    # ---- ceiling: beams across + plaster cracks
    for z in (.26, .36, .48, .62, .8, .98):
        a, b = LW(z, -120), RW(z, -120); w = 7 - 5 * z
        bg.append(s.P([a, b, (b[0], b[1] + 14 / z * .3 + 4), (a[0], a[1] + 14 / z * .3 + 4)], INK, 0))
        bg.append(s.L(a, b, w, PAPER, .85)); bg.append(s.L((a[0], a[1] + 9 / z * .3 + 3), (b[0], b[1] + 9 / z * .3 + 3), 1.4, PAPER, .55))
    for _ in range(26):
        x = random.uniform(-100, 100); z0 = random.uniform(ZN, .9)
        bg.append(s.L(C(x, -120, z0), C(x + random.uniform(-6, 6), -120, z0 + random.uniform(.05, .22)), random.choice([.8, 1.2, 1.8]), PAPER, random.uniform(.3, .7)))
    bg.append(crack(s, C(-60, -120, .3), C(30, -120, .52)))
    bg.append(blot_svg(s, 640, 40, 36, dots=True))

    # ---- floor: planks, seams, worn centre
    for xi in range(-110, 111, 22):
        bg.append(s.L(C(xi, 120, ZN), C(xi, 120, 1), 1.5, PAPER, .72))
        z = random.uniform(.2, .35)
        while z < 1:
            a, b = C(xi, 120, z), C(xi + 22, 120, z)
            bg.append(s.L(a, b, 1.1, PAPER, .45)); z += random.uniform(.12, .3) * (1 + z)
    # --- light from living-room door
    spill = [C(-110, 120, .47), C(-110, 120, .65), C(30, 120, .92), C(30, 120, .64)]
    bg.append(s.P(spill, PAPER, 0))
    for xi in range(-110, 40, 22):
        pass
    for i in range(0, 8):  # shutter-slat shadows across the spill
        t = .1 + i * .115 + random.uniform(-.01, .01)
        a = C(-110 + 140 * t * 0 - 0, 120, .38 + .2 * 0)  # placeholder (unused)
        pa = (-110 + 140 * t, .38 + .18 * t * 0 + 0)
        p0 = C(-110 + 140 * t, 120, .47 + (.64 - .47) * t); p1 = C(-110 + 140 * t, 120, .65 + (.92 - .65) * t)
        bg.append(s.P([p0, (p0[0] + 5, p0[1]), (p1[0] + 9, p1[1]), p1], INK, 0, op=.92)) if i % 2 == 0 else None
    for xi in range(-110, 41, 22):
        bg.append(s.L(C(xi, 120, .47), C(xi, 120, .93), 1.3, INK, .85))
    for zz in (.55, .68, .82):
        bg.append(s.L(C(-110, 120, zz), C(30, 120, zz + .06), 1.1, INK, .6))
    # light wedge on the opposite (right) wall: hard white cut
    wedge = [RW(.60, -30), RW(.78, -42), RW(.78, 32), RW(.60, 46)]

    # ---- back wall: landing window and kitchen passage
    bg.append(s.P(back, INK))
    win = [C(-42, -112, 1), C(42, -112, 1), C(42, -56, 1), C(-42, -56, 1)]
    bg.append(s.P(win, PAPER, 3))
    bg.append(s.dots(win, 6, 1.2, INK, 30, .22))
    bg.append(s.L(C(0, -112, 1), C(0, -56, 1), 3, INK)); bg.append(s.L(C(-42, -84, 1), C(42, -84, 1), 3, INK))
    # light beam hints down the stair wall
    bg.append(s.P([C(-42, -56, 1), C(42, -56, 1), C(60, 8, .93), C(-60, 8, .93)], PAPER, 0, op=.12))
    kp = [C(76, -70, 1), C(106, -70, 1), C(106, 120, 1), C(76, 120, 1)]
    bg.append(s.P(kp, INK, 2.4, PAPER))
    for i in range(7): bg.append(s.L(C(78 + i * 4, -66, 1), C(78 + i * 4, 120, 1), .9, PAPER, .3))
    bg.append(s.L(C(-110, 108, 1), C(110, 108, 1), 3, PAPER, .8))
    bg.append(cobweb(s, C(-110, -120, 1), (-.68, -.74), (1, 0)))
    bg.append(cobweb(s, C(110, -120, 1), (.68, -.74), (-1, 0)))

    # ---- stairs (hotspot) ----
    st = []
    steps = 8; z0 = .66; dz = (1 - z0) / steps; rise = 15.5
    xl, xr = -110, 70
    for i in range(steps - 1, -1, -1):
        zf = z0 + dz * i; zb = zf + dz; yb = 120 - rise * i; yt = 120 - rise * (i + 1)
        riser = [C(xl, yt, zf), C(xr, yt, zf), C(xr, yb, zf), C(xl, yb, zf)]
        st.append(s.P(riser, INK, 2.2, PAPER))
        if yt > 0:  # tread top visible
            tread = [C(xl, yt, zf), C(xr, yt, zf), C(xr, yt, zb), C(xl, yt, zb)]
            st.append(s.P(tread, PAPER, 2))
            for gx in range(xl + 18, xr, 24):
                st.append(s.L(C(gx, yt, zf), C(gx + random.uniform(-3, 3), yt, zb), 1, INK, .55))
        # tread nosing
        st.append(s.L(C(xl, yt, zf), C(xr, yt, zf), 3.2, PAPER, 1))
        for k in range(3):
            a = random.uniform(xl + 6, xr - 40); st.append(s.L(C(a, yt + 5, zf), C(a + random.uniform(10, 30), yt + 5, zf), 1, PAPER, .45))
    # stringer on open side
    st.append(s.P([C(xr, 120, z0), C(xr, 120 - rise * steps, 1), C(xr, 120 - rise * steps + 14, 1), C(xr, 134, z0)], INK, 2.6, PAPER))
    # banister: newel, rail and balusters
    rh = 82
    rail = [C(xr, 120 - rise * i - rh, z0 + dz * i) for i in range(steps + 1)]
    for i in range(steps + 1):
        zf = z0 + dz * i; yt = 120 - rise * i
        for fr in (0, .5):
            if i + fr > steps: continue
            zz = zf + dz * fr; yy = yt - rise * fr
            st.append(s.L(C(xr, yy, zz), C(xr, yy - rh, zz), 2.0, PAPER, .9))
    st.append(taper(rail, 6, 6, 4, INK, 1)); st.append(taper(rail, 3.2, 3.2, 2.2, PAPER, 1))
    nw = box(C, xr - 5, xr + 5, 120 - rh - 12, 124, z0 - .004, z0 + .01, INK, INK, INK, 2.8, PAPER)
    st.append(nw)
    p = C(xr, 120 - rh - 18, z0 - .004); st.append(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="6.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.6" filter="url(#ink)"/>')
    # creaking third step marker: subtle crack on step 3 tread
    zf3 = z0 + dz * 2; yt3 = 120 - rise * 3
    st.append(crack(s, C(-40, yt3, zf3), C(30, yt3, zf3 + dz * .8), INK, 1.8, .9, False))
    props.append(G("hs_stairs", "".join(st)))

    # ---- left doorway to living room ----
    dz0, dz1 = .47, .65
    dop = [LW(dz0, -82), LW(dz1, -82), LW(dz1, 120), LW(dz0, 120)]
    ob = []
    ob.append(s.P(dop, INK, 0))
    # shutter light: bright slats from the closed shutters beyond, fading with halftone toward the floor
    z = dz0 + .02
    while z < dz1 - .015:
        wd = random.choice([.012, .016, .02])
        ob.append(s.P([LW(z, -76), LW(z + wd, -76), LW(z + wd, 30), LW(z, 30)], PAPER, 0))
        z += wd + random.choice([.014, .02])
    ob.append(s.dots([LW(dz0, 30), LW(dz1, 30), LW(dz1, 120), LW(dz0, 120)], 5, 1.6, PAPER, 30, .8))
    ob.append(s.L(LW(dz0, 44), LW(dz1, 44), 3, PAPER, 1))
    sheet = [LW(dz0 + .02, 120), LW(dz0 + .025, 62), LW(dz0 + .06, 44), LW(dz0 + .1, 44), LW(dz0 + .13, 62), LW(dz0 + .14, 120)]
    ob.append(f'<path d="{cr(sheet, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="2.4" filter="url(#ink)"/>')
    ob.append(taper([LW(dz0 + .05, 60), LW(dz0 + .052, 100)], 1, 2, .4, PAPER, .9))
    ob.append(taper([LW(dz0 + .095, 60), LW(dz0 + .1, 100)], 1, 2, .4, PAPER, .9))
    # frame casing
    cs = 7
    cas = [LW(dz0 - .018, -92), LW(dz1 + .018, -92), LW(dz1 + .018, 120), LW(dz1, 120), LW(dz1, -82), LW(dz0, -82), LW(dz0, 120), LW(dz0 - .018, 120)]
    ob.append(s.P(cas, INK, 3, PAPER))
    ob.append(s.L(LW(dz0 - .01, -87), LW(dz1 + .01, -87), 1.4, PAPER, .7))
    # open door leaf edge (a thin slab standing open toward us)
    props.append(G("hs_door_living", "".join(ob)))

    # ---- right: study door ----
    sz0, sz1 = .70, .87
    dr = []
    dr.append(s.P([RW(sz0 - .02, -92), RW(sz1 + .02, -92), RW(sz1 + .02, 120), RW(sz0 - .02, 120)], INK, 3, PAPER))
    dr.append(s.P([RW(sz0, -84), RW(sz1, -84), RW(sz1, 120), RW(sz0, 120)], INK, 2.2, PAPER))
    # panels
    for (za, zb, ya, yb) in ((.03, .62, -76, -20), (.66, 1.0, -76, -20), (.03, .62, -6, 44), (.66, 1.0, -6, 44)):
        pass
    pw = (sz1 - sz0)
    for (a, b, ya, yb) in ((.14, .86, -74, -22), (.14, .86, -10, 38), (.14, .86, 56, 108)):
        q = [RW(sz0 + pw * a, ya), RW(sz0 + pw * b, ya), RW(sz0 + pw * b, yb), RW(sz0 + pw * a, yb)]
        dr.append(s.P(q, INK, 1.8, PAPER))
        q2 = [RW(sz0 + pw * (a + .08), ya + 6), RW(sz0 + pw * (b - .08), ya + 6), RW(sz0 + pw * (b - .08), yb - 6), RW(sz0 + pw * (a + .08), yb - 6)]
        dr.append(s.L(q2[0], q2[1], 1, PAPER, .5)); dr.append(s.L(q2[3], q2[2], 1, PAPER, .5))
    kp_ = RW(sz0 + pw * .1, 28); dr.append(f'<circle cx="{f(kp_[0])}" cy="{f(kp_[1])}" r="5.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.6" filter="url(#ink)"/>')
    dr.append(s.P([RW(sz0 + pw * .1 - .004, 22), RW(sz0 + pw * .1 + .004, 22), RW(sz0 + pw * .1 + .004, 40), RW(sz0 + pw * .1 - .004, 40)], PAPER, 0, op=.5))
    # cold light strip under the door
    dr.append(s.P([RW(sz0 + .005, 116), RW(sz1 - .005, 116), RW(sz1 - .005, 120), RW(sz0 + .005, 120)], PAPER, 0))
    dr.append(s.dots([RW(sz0 - .06, 120), RW(sz1 + .06, 120), C(60, 120, sz1 + .1), C(30, 120, sz0 - .1)], 6, 1.2, PAPER, 30, .45))
    props.append(G("hs_door_study", "".join(dr)))

    # ---- left wall: family photograph + small frame + clock ----
    ph = []
    fz0, fz1, fy0, fy1 = .235, .315, -66, -10
    fr = wall_quad(LW, fz0, fz1, fy0, fy1)
    ph.append(s.P(fr, PAPER, 3.4))
    inner = wall_quad(LW, fz0 + .008, fz1 - .008, fy0 + 6, fy1 - 6)
    ph.append(s.P(inner, INK, 2))
    # photo content: dock plank lines, horizon, three small faceless figures (girls together, boy apart)
    hy = (fy0 + fy1) / 2 + 3
    ph.append(s.L(LW(fz0 + .008, hy), LW(fz1 - .008, hy), 1.6, PAPER, .9))
    pz = fz0 + .008; pwid = (fz1 - fz0 - .016)
    for u, hh, ww in ((.18, 22, 3.2), (.34, 17, 2.6), (.76, 19, 2.8)):
        z = pz + pwid * u
        pl = [LW(z - ww * K, hy + 14), LW(z - ww * K * .7, hy + 14 - hh), LW(z + ww * K * .7, hy + 14 - hh), LW(z + ww * K, hy + 14)]
        ph.append(s.P(pl, PAPER, 0))
        hd = LW(z, hy + 14 - hh - 3); ph.append(f'<ellipse cx="{f(hd[0])}" cy="{f(hd[1])}" rx="2.4" ry="3" fill="{PAPER}"/>')
    for u in (.1, .3, .5, .7, .9):
        ph.append(s.L(LW(pz + pwid * u, hy + 14), LW(pz + pwid * u + .006, fy1 - 8), 1, PAPER, .55))
    ph.append(s.dots(inner, 5, 1.1, PAPER, 25, .35))
    ph.append(s.L(LW(fz0 + .02, fy0 + 10), LW(fz0 + .05, fy0 + 30), 1.5, INK, .55))  # glass glint
    # wire + nail
    ph.append(taper([LW((fz0 + fz1) / 2, fy0 - 14), LW(fz0 + .01, fy0), ], 1, 1.4, 1, PAPER, .5))
    ph.append(taper([LW((fz0 + fz1) / 2, fy0 - 14), LW(fz1 - .01, fy0)], 1, 1.4, 1, PAPER, .5))
    props.append(G("hs_photo_family", "".join(ph)))
    fr2 = wall_quad(LW, .345, .39, -56, -22)
    mid.append(s.P(fr2, PAPER, 2.6)); mid.append(s.P(wall_quad(LW, .353, .382, -50, -28), INK, 1.6))
    mid.append(s.L(LW(.353, -34), LW(.382, -40), 1.4, PAPER, .8)); mid.append(s.L(LW(.353, -39), LW(.382, -43), 1, PAPER, .6))
    # clock on right wall
    cz, cy = .43, -98
    ring = [RW(cz + math.cos(a) * 14 * K, cy + math.sin(a) * 14) for a in [i / 24 * 6.283 for i in range(24)]]
    mid.append(f'<path d="{cr(ring, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3" filter="url(#ink)"/>')
    c0 = RW(cz, cy); mid.append(s.L(c0, RW(cz + 1 * K, cy - 10), 1.8, PAPER)); mid.append(s.L(c0, RW(cz + 8 * K, cy + 3), 1.6, PAPER))

    # ---- console table (mid) ----
    cz0, cz1 = .20, .43
    cx0, cx1 = -110, -72
    cy_top = 35
    for (lx, lz) in ((cx1 - 5, cz0 + .004), (cx1 - 5, cz1 - .02), (cx0, cz0 + .004), (cx0, cz1 - .02)):
        mid.append(box(C, lx, lx + 5, cy_top + 6, 120, lz, lz + .016, INK, INK, INK, 2.2, PAPER))
    mid.append(box(C, cx0 + 4, cx1 - 3, 96, 101, cz0 + .01, cz1 - .01, INK, INK, INK, 2, PAPER))
    mid.append(box(C, cx0, cx1, cy_top, cy_top + 6, cz0, cz1, INK, INK, INK, 3.2, PAPER))
    # wood grain on top
    for xi in range(-106, -74, 5):
        mid.append(s.L(C(xi, cy_top, cz0 + .005), C(xi + random.uniform(-1, 1), cy_top, cz1 - .005), .9, PAPER, .45))
    # apron + drawer front on the +X side
    ap = [C(cx1, cy_top + 6, cz0), C(cx1, cy_top + 6, cz1), C(cx1, cy_top + 26, cz1), C(cx1, cy_top + 26, cz0)]
    mid.append(s.P(ap, INK, 2.4, PAPER))
    dwr = []
    dq = [C(cx1, cy_top + 9, cz0 + .03), C(cx1, cy_top + 9, cz1 - .03), C(cx1, cy_top + 23, cz1 - .03), C(cx1, cy_top + 23, cz0 + .03)]
    dwr.append(s.P(dq, INK, 2.6, PAPER)); dwr.append(s.ang_lines(dq, 5, 4, PAPER, .8, .35))
    kn = C(cx1, cy_top + 16, (cz0 + cz1) / 2 + .01); dwr.append(f'<circle cx="{f(kn[0])}" cy="{f(kn[1])}" r="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.6" filter="url(#ink)"/>')
    dwr.append(s.L((kn[0] - 6, kn[1] + 6), (kn[0] + 6, kn[1] + 7), 1, INK, .8))
    props.append(G("hs_console_drawer", "".join(dwr)))
    mid.append(s.L(C(cx1, cy_top + 26, cz0), C(cx1, cy_top + 26, cz1), 1.2, PAPER, .5))

    # ---- rotary phone (hotspot) ----
    pz0, pz1 = .335, .415
    ph_ = []
    ph_.append(box(C, -100, -76, cy_top - 11, cy_top, pz0, pz1, INK, INK, INK, 2.6, PAPER))
    ph_.append(s.dots([C(-100, cy_top - 11, pz0), C(-76, cy_top - 11, pz0), C(-76, cy_top, pz0), C(-100, cy_top, pz0)], 4, 1.5, PAPER, 20, .8))
    topc = [C(-100, cy_top - 11, pz0), C(-76, cy_top - 11, pz0), C(-76, cy_top - 11, pz1), C(-100, cy_top - 11, pz1)]
    ph_.append(s.dots(topc, 5, 1.0, PAPER, 30, .35))
    cn = C(-88, cy_top - 11, (pz0 + pz1) / 2); ds = [(cn[0] + math.cos(a) * 15, cn[1] + math.sin(a) * 7) for a in [i / 24 * 6.283 for i in range(24)]]
    ph_.append(f'<path d="{cr(ds, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="2.2" filter="url(#ink)"/>')
    for i in range(10):
        a = 1.0 + i * .55; ph_.append(f'<circle cx="{f(cn[0]+math.cos(a)*10.5)}" cy="{f(cn[1]+math.sin(a)*4.6)}" r="1.5" fill="{PAPER}"/>')
    hs = C(-88, cy_top - 17, pz0 + .005); he = C(-88, cy_top - 17, pz1 - .005)
    ph_.append(taper([(hs[0] - 14, hs[1] + 2), (hs[0] - 8, hs[1] - 7), (he[0] + 8, he[1] - 7), (he[0] + 14, he[1] + 1)], 5, 8, 5, PAPER, 1))
    for q in (hs, he): ph_.append(f'<ellipse cx="{f(q[0] + (-14 if q is hs else 14))}" cy="{f(q[1] + 1)}" rx="6" ry="4.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.4" filter="url(#ink)"/>')
    ph_.append(f'<path d="M{f(hs[0] - 20)},{f(hs[1] + 6)} q-10,26 4,36 q14,8 6,22" stroke="{PAPER}" stroke-width="2.4" fill="none" stroke-dasharray="2 2" filter="url(#ink)"/>')
    props.append(G("hs_phone_hall", "".join(ph_)))

    # ---- answering machine (hotspot) ----
    mz0, mz1 = .232, .305
    mx0, mx1 = -102, -70
    my0, my1 = cy_top - 15, cy_top
    am = []
    am.append(f'<ellipse cx="{f(C(-86, cy_top, .26)[0])}" cy="{f(C(-86, cy_top, .26)[1] + 3)}" rx="70" ry="12" fill="{INK}" filter="url(#soft)"/>')
    am.append(box(C, mx0, mx1, my0, my1, mz0, mz1, PAPER, PAPER, PAPER, 2.8, INK))
    # top face detail: tape lid + hatching
    topf = [C(mx0, my0, mz0), C(mx1, my0, mz0), C(mx1, my0, mz1), C(mx0, my0, mz1)]
    am.append(s.ang_lines(topf, -12, 3.5, INK, .9, .55, .1))
    lid = [C(mx0 + 14, my0, mz0 + .012), C(mx1 - 4, my0, mz0 + .012), C(mx1 - 4, my0, mz1 - .012), C(mx0 + 14, my0, mz1 - .012)]
    am.append(s.P(lid, INK, 1.8, PAPER, .9))
    # front face geometry (screen-space from corners)
    fA = C(mx0, my0, mz0); fB = C(mx1, my0, mz0); fC = C(mx1, my1, mz0); fD = C(mx0, my1, mz0)
    def fp(u, v): return (fA[0] + (fB[0] - fA[0]) * u + (fD[0] - fA[0]) * v, fA[1] + (fB[1] - fA[1]) * u + (fD[1] - fA[1]) * v)
    # speaker grille (left)
    for i in range(7): am.append(s.L(fp(.07, .16 + i * .09), fp(.37, .16 + i * .09), 1.6, INK, .95))
    # cassette window
    win = [fp(.45, .14), fp(.88, .14), fp(.88, .52), fp(.45, .52)]
    am.append(s.P(win, INK, 1.6, INK))
    for u in (.55, .78):
        c0 = fp(u, .33); am.append(f'<circle cx="{f(c0[0])}" cy="{f(c0[1])}" r="5" fill="none" stroke="{PAPER}" stroke-width="1.6"/>'); am.append(f'<circle cx="{f(c0[0])}" cy="{f(c0[1])}" r="1.4" fill="{PAPER}"/>')
    am.append(s.L(fp(.6, .46), fp(.73, .46), 1, PAPER, .8))
    # buttons row
    for i in range(5):
        a = fp(.1 + i * .075, .70); b = fp(.15 + i * .075, .70); c2 = fp(.15 + i * .075, .88); d2 = fp(.1 + i * .075, .88)
        am.append(s.P([a, b, c2, d2], INK, 1.2, INK))
    # message counter
    cnt = [fp(.55, .66), fp(.74, .66), fp(.74, .88), fp(.55, .88)]
    am.append(s.P(cnt, INK, 1.2, INK))
    ctr = fp(.645, .78)
    if machine_on:
        am.append(f'<text x="{f(ctr[0])}" y="{f(ctr[1] + 2.8)}" font-family="monospace" font-size="8" fill="{ACC}" text-anchor="middle" font-weight="bold">1</text>')
    else:
        am.append(f'<text x="{f(ctr[0])}" y="{f(ctr[1] + 2.8)}" font-family="monospace" font-size="8" fill="{PAPER}" fill-opacity=".35" text-anchor="middle">--</text>')
    # indicator lens
    led = fp(.88, .78)
    if machine_on:
        am.append(f'<circle cx="{f(led[0])}" cy="{f(led[1])}" r="64" fill="url(#ledglow)"/>')
        am.append(f'<circle cx="{f(led[0])}" cy="{f(led[1])}" r="5" fill="{ACC}" stroke="{INK}" stroke-width="1.4" filter="url(#ink)"/>')
        am.append(f'<circle cx="{f(led[0]-1.2)}" cy="{f(led[1]-1.2)}" r="1.6" fill="{PAPER}"/>')
    else:
        am.append(f'<circle cx="{f(led[0])}" cy="{f(led[1])}" r="4" fill="{INK}" stroke="{INK}" stroke-width="1.2"/>')
        am.append(f'<circle cx="{f(led[0]-1)}" cy="{f(led[1]-1)}" r="1" fill="{PAPER}" fill-opacity=".8"/>')
    # taped label: DO NOT ERASE. B.  (scribble, readable at close-up)
    lb = [(fD[0] + 6, fD[1] - 13), (fD[0] + 40, fD[1] - 15), (fD[0] + 40, fD[1] - 3), (fD[0] + 6, fD[1] - 1)]
    am.append(s.P(lb, PAPER, 1.2))
    am.append(f'<text x="{f(fD[0] + 8)}" y="{f(fD[1] - 6)}" font-family="monospace" font-size="4.2" font-weight="bold" fill="{INK}" transform="rotate(-2 {f(fD[0])} {f(fD[1])})">DO NOT ERASE. B.</text>')
    # rubber feet
    for u in (.08, .92):
        p = fp(u, 1.0); am.append(f'<ellipse cx="{f(p[0])}" cy="{f(p[1] + 2)}" rx="4" ry="1.8" fill="{INK}"/>')
    # cord
    cp = fp(1.0, .6)
    if machine_on:
        pts_c = [(cp[0], cp[1]), (cp[0] + 12, cp[1] + 6), (cp[0] + 18, cp[1] + 24), (cp[0] + 14, cp[1] + 50), (cp[0] + 18, cp[1] + 90), (cp[0] + 10, cp[1] + 140)]
        am.append(taper(pts_c, 2.6, 2.6, 2.6, PAPER, 1))
    else:
        loop = f'M{f(cp[0])},{f(cp[1])} c18,2 26,12 18,20 c-10,8 -26,2 -22,-8 c4,-10 28,-4 28,8 c0,12 -24,16 -26,6'
        am.append(f'<path d="{loop}" stroke="{PAPER}" stroke-width="2.6" fill="none" filter="url(#ink)"/>')
        am.append(f'<path d="{loop}" stroke="{INK}" stroke-width="1" stroke-dasharray="2 3" fill="none"/>')
    props.append(G("hs_answering_machine", "".join(am)))
    if machine_on:
        # wall outlet near baseboard with plug, red glow on the console top
        o = LW(.205, 92); mid.append(s.P([(o[0] - 8, o[1] - 6), (o[0] + 8, o[1] - 5), (o[0] + 9, o[1] + 22), (o[0] - 7, o[1] + 22)], PAPER, 2))
        mid.append(s.L((o[0] - 2, o[1]), (o[0] - 2, o[1] + 7), 2, INK)); mid.append(s.L((o[0] + 3, o[1]), (o[0] + 3, o[1] + 7), 2, INK))

    # ---- coat hooks (hotspot) ----
    ch = []
    rz0, rz1, ry = .22, .62, -52
    ch.append(s.P(wall_quad(RW, rz0, rz1, ry - 4, ry + 3), INK, 2.6, PAPER)); ch.append(s.dots(wall_quad(RW, rz0, rz1, ry - 4, ry + 3), 4, 1.0, PAPER, 20, .7))
    ch.append(s.L(RW(rz0, ry + 6), RW(rz1, ry + 6), 1.2, PAPER, .5))
    hooks = (.275, .385, .535)
    # clean circle behind the empty hook (hook 3)
    cc = [RW(hooks[2] + math.cos(a) * 20 * K, 6 + math.sin(a) * 36) for a in [i / 28 * 6.283 for i in range(28)]]
    ch.append(f'<path d="{cr(cc, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="2.4" filter="url(#ink)"/>')
    ch.append(s.dots(cc, 6, 1.2, PAPER, 20, .0))
    cc2 = [RW(hooks[2] + math.cos(a) * 20 * K, 6 + math.sin(a) * 36) for a in [i / 28 * 6.283 for i in range(28)]]
    ch.append(s.dots(cc2, 5, 1.05, PAPER, 25, .55))
    ch.append(taper([RW(hooks[2] - 17 * K, -26), RW(hooks[2] - 22 * K, 6), RW(hooks[2] - 15 * K, 36)], 1, 2, .6, PAPER, .9))
    # dust halo outside the clean circle (surroundings dirtier)
    halo = [RW(hooks[2] + math.cos(a) * 32 * K, 6 + math.sin(a) * 52) for a in [i / 24 * 6.283 for i in range(24)]]
    ch.append(f'<path d="{cr(halo, True)}" fill="none" stroke="{PAPER}" stroke-opacity=".35" stroke-width="1" stroke-dasharray="3 5" filter="url(#ink)"/>')
    # hooks
    for hz in hooks:
        a = RW(hz, ry); b = (a[0] - 10 / hz * .3, a[1] - 6)
        ch.append(taper([a, ((a[0] + b[0]) / 2, a[1] - 3), b], 5, 4, 3, PAPER, 1))
        ch.append(f'<circle cx="{f(b[0])}" cy="{f(b[1])}" r="4.2" fill="{PAPER}" stroke="{INK}" stroke-width="1.4" filter="url(#ink)"/>')
    # coats: map local coat coords to the wall plane, slightly proud of the wall
    def mk_map(hz, top):
        def m(lx, ly): return C(100, top + ly, hz + lx * K)
        return m
    ch.append(mk_coat(mk_map(hooks[0], ry + 4), 23, 136, 5, "rain" if not machine_on else "over", ACC) if False else "")
    if machine_on:
        ch.append(mk_coat_paper(mk_map(hooks[0], ry + 4), 20, 128, 5))
    else:
        ch.append(mk_coat(mk_map(hooks[0], ry + 4), 20, 128, 5, "rain", ACC))
    ch.append(mk_coat(mk_map(hooks[1], ry + 4), 21, 144, 9, "over", ACC))
    props.append(G("hs_coat_hooks", "".join(ch)))

    # ---- rug (mid) ----
    rug = [C(-42, 120, .3), C(42, 120, .3), C(42, 120, .62), C(-42, 120, .62)]
    mid.append(s.P(rug, INK, 2.2, PAPER)); mid.append(s.dots(rug, 7, 1.7, PAPER, 25, .45))
    ri = [C(-34, 120, .31), C(34, 120, .31), C(34, 120, .6), C(-34, 120, .6)]
    mid.append(f'<polygon points="{pts(ri)}" fill="none" stroke="{PAPER}" stroke-width="1.4" stroke-dasharray="7 4" filter="url(#ink)"/>')
    for i in range(-4, 5):
        a = C(i * 8, 120, .3); mid.append(s.L(a, (a[0] + random.uniform(-3, 3), a[1] + 14), 1.4, PAPER, .8))
    # frayed corner + boot-mark scuffs
    mid.append(crack(s, C(10, 120, .4), C(30, 120, .5), PAPER, 1.4, .7, False))

    # ---- pendant bulb ----
    bz = .36; b0 = C(0, -120, bz); b1 = C(0, -66, bz)
    mid.append(f'<circle cx="{f(b1[0])}" cy="{f(b1[1] + 12)}" r="64" fill="url(#bulbglow)"/>')
    mid.append(s.L(b0, b1, 2, PAPER, .95))
    mid.append(f'<ellipse cx="{f(b1[0])}" cy="{f(b1[1] + 10)}" rx="9" ry="12" fill="{PAPER}" stroke="{INK}" stroke-width="2" filter="url(#ink)"/>')
    mid.append(f'<path d="M{f(b1[0]-9)},{f(b1[1]-2)} q9,-8 18,0" stroke="{INK}" stroke-width="2" fill="none"/>')

    # ---- foreground ----
    fg.append(s.P([(0, 0), (70, 0), (30, 792), (0, 792)], INK, 0)); fg.append(s.P([(W, 0), (W - 58, 0), (W - 16, 792), (W, 792)], INK, 0))
    fg.append(taper([(52, 20), (40, 400), (30, 780)], 1.2, 2.6, 1, PAPER, .5)); fg.append(taper([(W - 44, 20), (W - 30, 400), (W - 16, 780)], 1.2, 2.2, 1, PAPER, .45))
    # coat shadow cast from the near edge (right) across the floor
    
    fg.append(s.dust(46))
    fg.append(s.grain())

def mk_coat_paper(map_, hw, h, seed):
    """raincoat in paper-white (used when the accent is taken by the red light)"""
    return mk_coat(map_, hw, h, seed, "rain", PAPER)

"""S10 Dock at night, noir pass. build(outdir).
ONE hard light: the moon, low (about 17 degrees) and ahead-left over the lake.
- plank tops face the sky -> paper; the gaps between planks stay black
- posts are black silhouettes (their camera-facing sides are away from the moon) with paper rims on the
  moon (left) side and lit top caps; each throws a long black shadow back toward the camera, to the right
- the boathouse wall takes the light at a grazing angle: black, only the lips of the clapboards catch it
- black water; the moon path is a broken column of paper dashes under the moon
Accent (cold red), used twice and small: a ribbon tied to the near post, a reflector on the far end post."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *

ACC = "#c8202a"
HZ, VPX, FOC = 350, 520, 700
MOON = (196, 132, 46)
DL, DR = -0.9, 1.6          # deck edges (world X, camera height = 1)
ZEND, ZWALL = 18.0, 11.0     # dock end, far end of the boathouse wall
WATER = -0.5                 # water level below the deck top
SH = (0.41, -0.91)           # shadow direction on the deck (away from the moon), per unit length
SHL = 1 / math.tan(math.radians(17))

def P(X, Y, Z): return (VPX + FOC * X / Z, HZ + FOC * (1 - Y) / Z)
def quad(X0, X1, Y0, Y1, Z):  # face at constant Z
    return [P(X0, Y1, Z), P(X1, Y1, Z), P(X1, Y0, Z), P(X0, Y0, Z)]

def ground_shadow(foot, h):
    """foot: world (X,Z) polygon on the deck; returns screen polygon of its shadow (convex hull of foot + offset foot)"""
    L = h * SHL; out = []
    off = [(x + SH[0] * L, z + SH[1] * L) for x, z in foot]
    off = [(x, max(z, 1.05)) for x, z in off]
    import itertools
    pts_ = [P(x, 0, z) for x, z in foot + off]
    # convex hull (monotone chain)
    pts_ = sorted(set(pts_))
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts_:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts_):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def post(s, X0, X1, Z, ytop, ybot=WATER, d=.22, rimw=3, cap=True):
    """square piling: black front + inner side, paper rim on its moon (left) edge, lit top cap"""
    o = []
    f0, f1 = Z - d / 2, Z + d / 2
    front = quad(X0, X1, ybot, ytop, f0)
    side = [P(X1, ytop, f0), P(X1, ytop, f1), P(X1, ybot, f1), P(X1, ybot, f0)]
    o.append(mass(front + [], r=False)); o.append(mass(side, r=False))
    sc = FOC / Z
    if cap:
        top = [P(X0, ytop, f0), P(X1, ytop, f0), P(X1, ytop, f1), P(X0, ytop, f1)]
        o.append(lit(top, r=False, filt="ink"))
        o.append(rim(P(X0, ytop, f0), P(X1, ytop, f0), max(1.2, rimw * .7)))
    a, b = P(X0, ytop - .02, f0), P(X0, ybot + .05, f0)
    o.append(rimpath(seg(a, b, 8, .6), max(1.2, rimw)))
    # grain scratches on the dark face, sparse, near the rim
    if sc > 120:
        for _ in range(int(sc / 40)):
            yy = random.uniform(ybot + .1, ytop - .1); xx = X0 + random.uniform(.01, .06)
            p0 = P(xx, yy, f0); o.append(taper([p0, (p0[0] + random.uniform(-1, 1), p0[1] + random.uniform(10, 34))], .4, 1.4, .3, PAPER, .8))
    return "".join(o)

def build(outdir):
    s = Scene("dock_night", accent=ACC, vp=(VPX, HZ), seed=1010)
    nk_defs(s, 31); random.seed(1010)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    mx, my, mr = MOON

    # ================================================================ SKY
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    bg.append(speck((0, 0, W, HZ - 50), 55, (.5, 1.3), PAPER, (.5, 1)))
    # long thin cloud bars: only their moon-facing (upper) lips show, brighter close to the moon
    for (x0, x1, y, w) in ((40, 330, 96, 2.2), (250, 420, 80, 1.4), (20, 200, 196, 1.8), (300, 560, 184, 1.2),
                           (90, 300, 232, 1.4), (560, 760, 132, 1.0), (60, 150, 52, 1.0)):
        x = x0
        while x < x1:
            l = random.uniform(30, 110); yy = y + (x - x0) * .02
            if random.random() < .75:
                bg.append(rimpath(seg((x, yy), (min(x1, x + l), yy + random.uniform(-2, 2)), 5, 1), w, PAPER, 1, "ink"))
            x += l + random.uniform(8, 40)

    # ================================================================ FAR SHORE (pines against the sky, rim on top)
    rng = random.Random(4)
    top = []; x = -10
    while x < W + 20:
        base = 16 + 10 * math.sin(x / 120) + 6 * math.sin(x / 47 + 1)
        if rng.random() < .22:   # a pine spire
            top += [(x, HZ - base), (x + 3, HZ - base - rng.uniform(10, 24)), (x + 6, HZ - base)]; x += 6
        else:
            top.append((x, HZ - base - rng.uniform(0, 5))); x += rng.uniform(3, 8)
    # low haze over the far shore: the sky just above the trees holds a little moonlight -> broken drybrush paper
    haze = [(-10, HZ - 50), (W + 10, HZ - 44), (W + 10, HZ - 4), (-10, HZ - 4)]
    bg.append(poly_svg(rag(haze, 30, 3), PAPER, 1, "dryA"))
    for _ in range(30):
        y = random.uniform(HZ - 60, HZ - 34); x = random.uniform(-100, W); l = random.uniform(80, 300)
        bg.append(taper(seg((x, y), (x + l, y + random.uniform(-3, 3)), 6, 1), .4, random.uniform(4, 12), .4, INK, 1, "brush"))
    shore = top + [(W + 20, HZ + 3), (-10, HZ + 3)]
    bg.append(poly_svg(shore, INK, 1, "ink"))
    rims = []
    i = len(top)
    while i < len(top) - 1:
        k = rng.randint(4, 12); run = top[i:i + k]
        if len(run) > 2 and rng.random() < .8:
            rims.append(f'<polyline points="{pts(run)}" fill="none" stroke="{PAPER}" stroke-width="{1.6 if abs(run[0][0] - mx) < 320 else 1.1}" stroke-linejoin="round" filter="url(#ink)"/>')
        i += k + rng.randint(0, 4)
    bg.append("".join(rims))
    # waterline glint under the far shore
    x = 0
    while x < W:
        l = rng.uniform(20, 90)
        if rng.random() < .7: bg.append(taper([(x, HZ + 2), (x + l, HZ + 2)], .3, 1.6, .3, PAPER))
        x += l + rng.uniform(6, 40)

    # ================================================================ WATER
    rip = []
    for _ in range(170):   # sparse ripples everywhere, thicker toward the camera, denser near the moon column
        v = HZ + 6 + (H - HZ) * random.random() ** 1.7; t = (v - HZ) / (H - HZ)
        u = random.uniform(-40, W)
        if random.random() > math.exp(-abs(u - mx) / 380): continue
        l = 10 + 120 * t * random.random() + 8
        rip.append(taper([(u, v), (u + l * .5, v + random.uniform(-1, 1)), (u + l, v)], .2, .8 + 2.2 * t, .2, PAPER, 1))
    bg.append(f'<g>{"".join(rip)}</g>')
    # moon path: a broken column of paper dashes, narrow at the horizon, wide and torn near the camera
    mp = []; v = HZ + 4
    while v < H + 4:
        t = (v - HZ) / (H - HZ); hw = 16 + 120 * t ** 1.1; th = 1.6 + 8 * t ** 1.2
        n = random.randint(2, 4); xs = sorted(random.uniform(-hw, hw) for _ in range(n * 2))
        for k in range(0, len(xs), 2):
            a, b = mx + xs[k], mx + xs[k + 1] + 6
            if b - a < 4: continue
            mp.append(lit([(a, v - th / 2), (b, v - th / 2 + random.uniform(-.8, .8)), (b - th, v + th / 2), (a + th * .6, v + th / 2)], r=(t > .3), filt="ink"))
        v += 1.6 + th * random.uniform(1.1, 2.0)
    bg.append(G("moonpath", "".join(mp)))

    # ================================================================ BOATHOUSE WALL (X = DR), black, clapboard lips catch the moon
    wall = [P(DR, 0, 1.2), P(DR, 0, ZWALL), P(DR, 2.4, ZWALL), P(DR, 2.4, 1.2)]
    w_ = [mass(wall, r=False)]
    lips = []
    Y = .09
    while Y < 2.36:
        z = ZWALL - .05
        while z > 1.3:
            l = random.uniform(.6, 2.6) * (z / 4) ** .6
            z1 = max(1.3, z - l)
            if random.random() < .78:
                a, b = P(DR, Y, z), P(DR, Y, z1)
                sc = FOC / ((z + z1) / 2)
                lips.append(taper([a, lerp(a, b, .5), b], .3, min(3.2, .5 + sc / 140), .3, PAPER, 1))
            z = z1 - random.uniform(.05, .5)
        Y += .115
    w_.append(clipg(s, wall, f'<g filter="url(#dryA)">{"".join(lips)}</g>'))
    # far corner board + eave fascia (the eave edge faces the moon -> solid paper band)
    w_.append(rimpath(seg(P(DR, 0, ZWALL), P(DR, 2.42, ZWALL), 8, .5), 3.6))
    fas = [P(DR - .3, 2.62, ZWALL + .3), P(DR - .3, 2.62, 1.3), P(DR - .3, 2.44, 1.3), P(DR - .3, 2.44, ZWALL + .3)]
    w_.append(lit(fas, r=False))
    soff = [P(DR - .3, 2.44, ZWALL + .3), P(DR - .3, 2.44, 1.3), P(DR, 2.4, 1.3), P(DR, 2.4, ZWALL)]
    w_.append(mass(soff, r=False))
    w_.append(drag(P(DR - .3, 2.44, ZWALL), P(DR - .3, 2.44, 2.2), 95, 22, (6, 26), (1.5, 4)))
    # rafter tails under the eave: black teeth biting the fascia's lower edge
    for z in [ZWALL - .7 * k for k in range(1, 14)]:
        if z < 1.6: break
        a, b = P(DR - .3, 2.44, z), P(DR - .3, 2.44, z - .12)
        w_.append(mass([a, b, (b[0], b[1] + FOC * .06 / z), (a[0], a[1] + FOC * .06 / z)], r=False, filt="ink"))
    # a small high window, black glass, sash cross rimmed
    wz0, wz1, wy0, wy1 = 3.0, 3.9, 1.25, 1.9
    wn = [P(DR, wy1, wz1), P(DR, wy1, wz0), P(DR, wy0, wz0), P(DR, wy0, wz1)]
    w_.append(mass([(x - 0, y) for x, y in wn], r=False))
    w_.append(rimpath(seg(P(DR, wy0 - .03, wz1), P(DR, wy0 - .03, wz0), 6, .5), 4.2))
    w_.append(rimpath(seg(P(DR, (wy0 + wy1) / 2, wz1), P(DR, (wy0 + wy1) / 2, wz0), 6, .5), 2.2))
    w_.append(rimpath(seg(P(DR, wy1, (wz0 + wz1) / 2), P(DR, wy0, (wz0 + wz1) / 2), 6, .5), 2.2))
    w_.append(rimpath(seg(P(DR, wy1 + .03, wz1), P(DR, wy1 + .03, wz0), 6, .5), 2.4))
    w_.append(rimpath(seg(P(DR, wy1, wz1), P(DR, wy0, wz1), 6, .5), 2.4))
    w_.append(clipg(s, wn, taper([P(DR, wy1, 3.7), P(DR, wy0, 3.35)], .4, 2.4, .4, PAPER)))
    mid.append(G("boathouse_wall", "".join(w_)))

    # ================================================================ DECK
    deck = [P(DL, 0, 1.2), P(DL, 0, ZEND), P(DR, 0, ZEND), P(DR, 0, 1.2)]
    d = [lit(deck, r=False)]
    # plank gaps, crosswise; plank pitch .11, gap ~.02
    gaps = []; z = 1.25
    while z < ZEND:
        pitch = .11
        th = FOC * .016 / z / z
        if th > 1.1 or (z < 9 and random.random() < .35):
            a, b = P(DL, 0, z), P(DR, 0, z); th = max(1.1, th)
            gaps.append(taper(seg(a, b, 8, .3), th * .8, th, th * .7, INK, 1, "ink"))
        z += pitch * (1 + .015 * random.uniform(-1, 1))
    d.append(clipg(s, deck, "".join(gaps)))
    # grain and wear: black flicks along the planks (horizontal), denser near the camera
    d.append(clipg(s, deck, flicks(s, [P(DL, 0, 1.25), P(DL, 0, 5), P(DR, 0, 5), P(DR, 0, 1.25)], 70, 0, 2, (10, 40), (1, 1.8), col=INK, op=(.6, 1), clip=False)))
    # nail heads on the joists, near only
    nails = []
    for jx in (-.62, .15, .9, 1.42):
        z = 1.3
        while z < 4:
            if random.random() < .3:
                p = P(jx + random.uniform(-.02, .02), 0, z + .055); nails.append(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="{max(.8, 1.8 * 2 / z):.1f}"/>')
            z += .11
    d.append(clipg(s, deck, f'<g fill="{INK}">{"".join(nails)}</g>'))
    # wall foot: shadow line where the deck meets the boathouse
    d.append(taper(seg(P(DR, 0, ZWALL), P(DR, 0, 1.6), 10, .5), 2, 7, 12, INK, 1, "brush"))
    # the deck's left fascia catches the moon: a paper band, black water below
    fascia = [P(DL, 0, 1.2), P(DL, 0, ZEND), P(DL, -.16, ZEND), P(DL, -.16, 1.2)]
    d.append(lit(fascia, r=False, filt="ink"))
    d.append(mass([P(DL, -.16, 1.2), P(DL, -.16, ZEND), P(DL, -.24, ZEND), P(DL, -.24, 1.2)], r=False, filt="ink"))
    # end face of the dock (faces the lake, away from us): just a black lip at the end
    d.append(mass([P(DL, 0, ZEND), P(DR, 0, ZEND), P(DR, -.2, ZEND), P(DL, -.2, ZEND)], r=False, filt="ink"))
    mid.append(G("deck", "".join(d)))

    # ================================================================ POSTS + their long shadows
    PZ = (2.8, 5.0, 7.8, 11.4, 15.0)
    sh = []
    for z in PZ:
        sh.append(mass(ground_shadow([(DL - .22, z - .11), (DL, z - .11), (DL, z + .11), (DL - .22, z + .11)], .85), r=False, filt="brush"))
    # end posts
    for x0 in (DL, DR - .22):
        sh.append(mass(ground_shadow([(x0, ZEND - .26), (x0 + .22, ZEND - .26), (x0 + .22, ZEND - .04), (x0, ZEND - .04)], .7), r=False, filt="ink"))
    mid.append(G("post_shadows", clipg(s, deck, "".join(sh))))
    ps = []
    for z in PZ[1:]:
        ps.append(post(s, DL - .22, DL, z, .85, rimw=max(1.2, 9 / z)))
        # ripple ring at the waterline
        a = P(DL - .5, WATER, z + .05); b = P(DL + .05, WATER, z - .05)
        ps.append(taper([a, lerp(a, b, .5), b], .2, max(1, 6 / z), .2, PAPER))
    mid.append(G("posts", "".join(ps)))

    # near post with the red ribbon (accent) -- fg-ish but kept in mid so the rope can tie to it
    np_ = [post(s, DL - .22, DL, PZ[0], .85, rimw=4.2)]
    a = P(DL - .5, WATER, PZ[0] + .05); b = P(DL + .02, WATER, PZ[0] - .05)
    np_.append(taper([a, lerp(a, b, .5), b], .2, 3, .2, PAPER))
    # ribbon: a wrap around the post + two tails lifting in the night air (to the right, off the lake)
    z0 = PZ[0] - .11; yr = .6
    wa, wb = P(DL - .22, yr, z0), P(DL, yr, z0); wc = P(DL, yr - .05, PZ[0] + .11)
    np_.append(poly_svg([(wa[0] - 1, wa[1] - 4), (wb[0], wb[1] - 4), (wc[0], wc[1] - 3), (wc[0], wc[1] + 4), (wb[0], wb[1] + 5), (wa[0] - 1, wa[1] + 4)], ACC, 1, "ink"))
    kx, ky = wb[0] + 2, wb[1]
    np_.append(f'<path d="M{f(kx)},{f(ky - 2)} C{f(kx + 14)},{f(ky - 10)} {f(kx + 22)},{f(ky + 8)} {f(kx + 38)},{f(ky + 2)} L{f(kx + 36)},{f(ky + 8)} C{f(kx + 22)},{f(ky + 14)} {f(kx + 12)},{f(ky - 2)} {f(kx)},{f(ky + 3)} Z" fill="{ACC}" filter="url(#ink)"/>')
    np_.append(f'<path d="M{f(kx)},{f(ky + 2)} C{f(kx + 8)},{f(ky + 14)} {f(kx + 20)},{f(ky + 18)} {f(kx + 26)},{f(ky + 34)} L{f(kx + 20)},{f(ky + 34)} C{f(kx + 14)},{f(ky + 22)} {f(kx + 4)},{f(ky + 16)} {f(kx - 2)},{f(ky + 5)} Z" fill="{ACC}" filter="url(#ink)"/>')
    mid.append(G("post_ribbon", "".join(np_)))

    # ================================================================ ROPE (hs_rope): coiled on the moonlit planks, one end tied to the near post
    cx, cy = 600, 642
    r = [hitbox(548, 624, 104, 37)]
    rope_lay = []
    rope_lay.append(f'<ellipse cx="{cx + 20}" cy="{cy + 10}" rx="52" ry="15" fill="{INK}" filter="url(#brush)"/>')   # its shadow, away from the moon
    ty = P(DL, .22, PZ[0]); tx = ty[0] + 34
    tail = f"M{cx - 46},{cy + 3} C{cx - 120},{cy + 16} {cx - 190},{cy - 2} {cx - 250},{cy + 10} S{tx + 30},{f(ty[1] + 30)} {f(tx)},{f(ty[1])}"
    rope_lay.append(f'<path d="{tail}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" filter="url(#ink)"/>')
    rope_lay.append(f'<path d="{tail}" fill="none" stroke="{PAPER}" stroke-width="1.4" stroke-dasharray="5 7" filter="url(#ink)"/>')
    for k, (rx, ry) in enumerate(((50, 16), (40, 12.5), (30, 9.5), (19, 6.5))):
        oy = -k * 2.6
        r.append(f'<ellipse cx="{cx}" cy="{f(cy + oy)}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="7" filter="url(#ink)"/>')
        # rope lay: short paper twists along the upper-left half (the moon side)
        for j in range(14):
            t = math.pi * (.95 + j * .075)
            px, py = cx + rx * math.cos(t), cy + oy + ry * math.sin(t)
            r.append(taper([(px - 2.2, py + 2), (px + 2.2, py - 2)], .4, 2, .4, PAPER))
    r.append(f'<ellipse cx="{cx}" cy="{f(cy - 8)}" rx="9" ry="3.4" fill="{INK}" filter="url(#ink)"/>')
    mid.append(G("rope_tail", "".join(rope_lay)))
    props.append(hs("rope", *r))

    # ================================================================ BOATHOUSE DOOR (hs_door_boathouse)
    dz0, dz1, dy1 = 6.15, 9.2, 1.95
    dr = [hitbox(640, 212, 120, 251)]
    hole = [P(DR, dy1, dz1), P(DR, dy1, dz0), P(DR, 0, dz0), P(DR, 0, dz1)]
    dr.append(mass(hole, r=False))
    # casing boards: lit edges (their faces turn toward the dock)
    dr.append(lit([P(DR - .04, dy1 + .14, dz1 + .14), P(DR - .04, dy1 + .14, dz0 - .14), P(DR - .04, dy1, dz0 - .14), P(DR - .04, dy1, dz1 + .14)], r=False, filt="ink"))
    dr.append(lit([P(DR - .04, dy1, dz0), P(DR - .04, dy1, dz0 - .12), P(DR - .04, 0, dz0 - .12), P(DR - .04, 0, dz0)], r=False, filt="ink"))
    dr.append(lit([P(DR - .04, dy1, dz1 + .12), P(DR - .04, dy1, dz1), P(DR - .04, 0, dz1), P(DR - .04, 0, dz1 + .12)], r=False, filt="dryA"))
    # two leaves, the near one a hand's width ajar: a thin blade of light down the gap
    zm = (dz0 + dz1) / 2
    for (za, zb) in ((dz0, zm - .02), (zm + .02, dz1)):
        # board seams + Z brace, barely caught by the moon
        for k in range(1, 5):
            zz = za + (zb - za) * k / 5
            dr.append(taper([P(DR, dy1 - .05, zz), P(DR, .05, zz)], .3, 1.1, .3, PAPER, 1, "dryB"))
        dr.append(taper([P(DR, .25, za + .1), P(DR, dy1 - .25, zb - .1)], .5, 2.2, .4, PAPER, 1, "dryA"))
        dr.append(taper([P(DR, .25, za + .1), P(DR, .25, zb - .1)], .5, 1.8, .4, PAPER, 1, "dryA"))
        dr.append(taper([P(DR, dy1 - .25, za + .1), P(DR, dy1 - .25, zb - .1)], .5, 1.8, .4, PAPER, 1, "dryA"))
    g0, g1 = P(DR, dy1 - .03, zm), P(DR, .02, zm)
    dr.append(taper(seg(g0, g1, 8, .4), .6, 2.6, 1.2, PAPER))
    # light from the gap spilling as a thin wedge on the deck
    q = P(DR, 0, zm)
    mid.append(G("door_spill", lit([(q[0] - 1, q[1]), (q[0] + 2, q[1]), (q[0] - 60, q[1] + 18), (q[0] - 66, q[1] + 16)], r=False, filt="dryA")))
    # hasp + open padlock hanging
    hp = P(DR, .95, zm + .08)
    dr.append(mass([(hp[0] - 3, hp[1] - 5), (hp[0] + 9, hp[1] - 6), (hp[0] + 9, hp[1] + 1), (hp[0] - 3, hp[1] + 2)], r=False, filt="ink"))
    dr.append(rim((hp[0] - 3, hp[1] - 5), (hp[0] + 9, hp[1] - 6), 1.6))
    dr.append(f'<path d="M{f(hp[0] + 1)},{f(hp[1] + 2)} q-6,4 -2,12" fill="none" stroke="{PAPER}" stroke-width="1.6" filter="url(#ink)"/>')
    dr.append(mass([(hp[0] - 6, hp[1] + 12), (hp[0] + 3, hp[1] + 12), (hp[0] + 3, hp[1] + 22), (hp[0] - 6, hp[1] + 22)], r=False, filt="ink"))
    dr.append(rim((hp[0] - 6, hp[1] + 12), (hp[0] - 6, hp[1] + 22), 1.6))
    # unlit lamp on a bracket above the door
    lamp = []; lb = P(DR, 2.2, zm)
    lamp.append(taper([lb, (lb[0] - 22, lb[1] + 2)], 3, 3, 3, INK)); lamp.append(rim((lb[0], lb[1] - 2), (lb[0] - 22, lb[1]), 1.4))
    lamp.append(mass([(lb[0] - 30, lb[1] + 2), (lb[0] - 14, lb[1] + 2), (lb[0] - 17, lb[1] + 14), (lb[0] - 27, lb[1] + 14)], r=False, filt="ink"))
    lamp.append(rimpath([(lb[0] - 30, lb[1] + 2), (lb[0] - 27, lb[1] + 14)], 1.8))
    mid.append(G("door_lamp", "".join(lamp)))
    props.append(hs("door_boathouse", *dr))

    # ================================================================ MOON (hs_moon)
    mo = []
    disc = [(mx + mr * math.cos(a), my + mr * math.sin(a)) for a in [i / 40 * 6.2832 for i in range(40)]]
    mo.append(lit(disc, r=False, filt="ink"))
    # maria: a few hard black blots, upper right (sparing: the disc must stay paper)
    for (ox, oy, rr) in ((14, -14, 9), (22, 0, 5)):
        blob = [(mx + ox + rr * math.cos(a) * random.uniform(.7, 1.15), my + oy + rr * .8 * math.sin(a) * random.uniform(.7, 1.15)) for a in [i / 9 * 6.2832 for i in range(9)]]
        mo.append(mass(blob, r=False, filt="ink"))
    # a black cloud bar slicing the lower third, paper lip on its top
    cb = [(mx - 90, my + 18), (mx + 30, my + 12), (mx + 96, my + 16), (mx + 90, my + 24), (mx + 10, my + 26), (mx - 96, my + 27)]
    mo.append(mass(cb, filt="brush"))
    mo.append(rimpath(seg((mx - 88, my + 17), (mx + 92, my + 14), 8, .6), 2.4))
    mo.append(taper(seg((mx - 70, my + 34), (mx + 60, my + 33), 6, .6), .3, 4, .3, INK, 1, "brush"))
    # broken ring of dry strokes around the disc: the cold halo, as ink not glow
    for k in range(12):
        a0 = k / 12 * 6.2832 + random.uniform(-.1, .1); a1 = a0 + random.uniform(.12, .3); rr = mr + 14 + random.uniform(-2, 3)
        arc = [(mx + rr * math.cos(a0 + (a1 - a0) * i / 4), my + rr * math.sin(a0 + (a1 - a0) * i / 4)) for i in range(5)]
        if random.random() < .7: mo.append(taper(arc, .2, 1.6, .2, PAPER, 1, "dry"))
    props.append(hs("moon", *mo))

    # ================================================================ DOCK END (hs_end): end posts, red reflector on the far right post
    e = [hitbox(440, 318, 180, 84)]
    for x0 in (DL, DR - .22):
        e.append(post(s, x0, x0 + .22, ZEND - .15, .7, rimw=1.4))
    rp = P(DR - .22 + .02, .5, ZEND - .26)
    e.append(f'<circle cx="{f(rp[0] + 3)}" cy="{f(rp[1])}" r="3.2" fill="{ACC}"/>')
    # a ladder dropping off the far end into the water
    lad = []
    for xx in (.1, .45):
        lad.append(taper([P(xx, .25, ZEND), P(xx, WATER - .1, ZEND)], 1.6, 1.6, 1.4, INK))
        lad.append(taper([P(xx, .25, ZEND - .02), P(xx, -.15, ZEND - .02)], .6, 1.4, .4, PAPER))
    mid.append(G("end_ladder", "".join(lad)))
    props.append(hs("end", *e))

    # ================================================================ REEDS (hs_reeds): near-left, black brush blades with paper rims
    rr = random.Random(77); blades = []; rims_ = []
    for i in range(30):
        bx = rr.uniform(8, 190); by = H - 2
        hgt = rr.uniform(170, 330) * (1.2 - bx / 330); lean = rr.uniform(-.05, .35) + bx / 900
        bend = rr.uniform(.1, .45)
        tip = (bx + math.sin(lean) * hgt + bend * 60, by - math.cos(lean) * hgt)
        mid_ = (bx + math.sin(lean) * hgt * .5 + bend * 10, by - hgt * .5)
        snapped = rr.random() < .18
        if snapped:   # snapped blade, folding over
            tip = (mid_[0] + rr.uniform(30, 70), mid_[1] + rr.uniform(10, 50))
        w0 = rr.uniform(6, 11)
        pl = [(bx, by), mid_, tip]
        blades.append(taper(pl, w0, w0 * .7, .4, INK, 1, "brush"))
        if not snapped and rr.random() < .8:   # moon on the upper-left edge, upper part of the blade only
            a = lerp(mid_, tip, rr.uniform(-.35, .1)); off = -w0 * .35
            rims_.append(rimpath([(a[0] + off, a[1]), (lerp(a, tip, .5)[0] + off * .6, lerp(a, tip, .5)[1]), tip], rr.uniform(1.4, 2.2)))
    heads = []
    for (hx, hy, hl_) in ((150, 470, 40), (184, 512, 34), (206, 548, 30), (60, 520, 38)):
        heads.append(taper([(hx - 1, hy + hl_ + 60), (hx, hy + hl_)], 2.4, 2.4, 2.2, INK))
        heads.append(taper([(hx, hy + hl_), (hx + 1, hy + hl_ / 2), (hx + 2, hy)], 10, 14, 9, INK, 1, "brush"))
        heads.append(taper([(hx + 2, hy), (hx + 2, hy - 14)], 1.6, 1.2, .4, INK))
        heads.append(rimpath([(hx - 6, hy + hl_ - 2), (hx - 6.5, hy + hl_ / 2), (hx - 3, hy + 1)], 3))
        heads.append(rim((hx - 2, hy), (hx + 2, hy - 13), 1.6))
    # water rings at the stems
    for (rx_, ry_) in ((60, 760), (130, 738), (44, 720)):
        heads.append(taper([(rx_ - 40, ry_), (rx_, ry_ + 4), (rx_ + 40, ry_)], .3, 2.2, .3, PAPER))
    fg.append(hs("reeds", "".join(blades), "".join(rims_), "".join(heads)))

    # vignette lips at the frame edges, a few moths of moonlit dust
    fg.append(speck((300, 150, W, 560), 18, (.6, 1.3), PAPER, (.6, 1)))
    finish(s, outdir)

if __name__ == "__main__":
    build("art/scenes/s10_dock_night")

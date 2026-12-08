"""S07 Lily's room, noir pass. build(outdir).
Sealed since October 1991. Neat: bed made, sketchbooks shelved, Walkman on the nightstand.
ONE light: the lake window on the back wall (grey late-afternoon sky). It is projected for real
(simple pinhole room, see P / on_floor / on_right) so the four panes and the mullion cross land on
the floor and climb the right wall; the nightstand blocks part of it and throws a hard shadow
right-front. Everything the beam does not reach is black; edges facing the window get rims.
Accent blue (Lily's colour): Walkman label, one blue pen line on a lake sketch, the tape on the door sign.
Hotspots: shelf_sketchbooks, nightstand, walkman, door_sign, door, window, sketches, bed."""
import sys; sys.path.insert(0, "art/scenes"); sys.path.insert(0, "art/lib")
from noirkit import *

ACC = "#5a8fd6"
VPX, VPY, F = 520, 380, 600          # camera: screen = VP + F * (X, Y) / D
XL, XR, YT, YF, DB, DN = -220, 240, -175, 155, 600, 120   # room: left/right wall, ceiling, floor, back wall, near clip
LD = (0.28, 0.9, -0.9)              # light direction (out of the window: right, down, toward the camera)
WX0, WX1, WY0, WY1 = -50, 140, -125, 75   # window aperture on the back wall
MX0, MX1, MY0, MY1 = 39, 51, -36, -26      # mullion bars


def P(X, Y, D): return (VPX + X * F / D, VPY + Y * F / D)
def on_floor(X, Y, D):
    t = (YF - Y) / LD[1]; return (X + t * LD[0], D + t * LD[2])
def on_right(X, Y, D):
    t = (XR - X) / LD[0]; return (Y + t * LD[1], D + t * LD[2])
FLOOR_R = [(XL, DN), (XR, DN), (XR, DB), (XL, DB)]          # (X, D)
RWALL_R = [(YT, DN), (YF, DN), (YF, DB), (YT, DB)]          # (Y, D)
def floorpoly(q): return [P(x, YF, d) for x, d in q]
def rwpoly(q): return [P(XR, y, d) for y, d in q]

def beam(poly_xy, D=DB):
    """project an aperture polygon (X,Y on plane D) along LD -> (floor screen poly, right-wall screen poly)"""
    fl = clip_convex([on_floor(x, y, D) for x, y in poly_xy], FLOOR_R)
    rw = clip_convex([on_right(x, y, D) for x, y in poly_xy], RWALL_R)
    return (floorpoly(fl) if len(fl) > 2 else None), (rwpoly(rw) if len(rw) > 2 else None)

def hull(ps):
    ps = sorted(set(ps))
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in ps:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(ps):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]

def box_shadow(x0, x1, y0, d0, d1):
    """floor shadow of a box (top at y0, standing on the floor) in screen space"""
    pts_ = []
    for x in (x0, x1):
        for d in (d0, d1):
            pts_.append(on_floor(x, y0, d)); pts_.append((x, d))
    return floorpoly(clip_convex(hull(pts_), FLOOR_R))

def LW(D, Y, inset=0): return P(XL + inset, Y, D)
def RW(D, Y): return P(XR, Y, D)
def BK(X, Y): return P(X, Y, DB)

def wall_text(x, y, t, size, slope, col=INK, filt="ink"):
    """text lying on the right wall: verticals stay vertical, horizontals follow `slope`"""
    return (f'<text x="0" y="0" font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="{size}" fill="{col}" '
            f'text-anchor="middle" transform="matrix(1 {slope:.3f} 0 1 {x:.1f} {y:.1f})" filter="url(#{filt})">{t}</text>')


def build(outdir):
    s = Scene("lily", accent=ACC, vp=(VPX, VPY), seed=71)
    nk_defs(s, 71); random.seed(71)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')

    # ================= LIGHT on floor + right wall (4 panes => mullion cross is the gaps)
    panes = [[(WX0, WY0), (MX0, WY0), (MX0, MY0), (WX0, MY0)], [(MX1, WY0), (WX1, WY0), (WX1, MY0), (MX1, MY0)],
             [(WX0, MY1), (MX0, MY1), (MX0, WY1), (WX0, WY1)], [(MX1, MY1), (WX1, MY1), (WX1, WY1), (MX1, WY1)]]
    flpolys, rwpolys = [], []
    for i, pn in enumerate(panes):
        fl, rw = beam(pn)
        if fl: flpolys.append(fl); bg.append(lit(fl))
        if rw: rwpolys.append(rw); bg.append(lit(rw, filt="dryA"))
    # floorboards: black seams converging on the VP, only visible in the light
    seams = "".join(taper([P(x, YF, DB), P(x, YF, DN + 40)], .8, 2.2, 3.4, INK) for x in range(-210, 240, 34))
    for fl in flpolys: bg.append(clipg(s, fl, seams))
    for fl in flpolys: bg.append(clipg(s, fl, flicks(s, fl, 14, None, 0, (10, 30), (1, 2.4), col=INK, op=(.5, .9), toward=(VPX, VPY))))
    # baseboard: black band along the back wall, with the light catching its top edge where the beam hits
    bg.append(mass([BK(XL, YF - 12), BK(XR, YF - 12), BK(XR, YF + 1), BK(XL, YF + 1)], r=False))
    bg.append(rim(BK(-40, YF - 12), BK(150, YF - 12), 2, PAPER, .8))
    # baseboard on the right wall (seen in the beam)
    rb = [RW(DB, YF - 12), RW(DN + 30, YF - 12), RW(DN + 30, YF + 2), RW(DB, YF + 2)]
    bg.append(mass(rb, r=False))

    # ================= BACK WALL: black; a dry-brush bounce around the window (falls off)
    back = [BK(XL, YT), BK(XR, YT), BK(XR, YF - 12), BK(XL, YF - 12)]
    wc = BK((WX0 + WX1) / 2, (WY0 + WY1) / 2)
    bg.append(flicks(s, back, 45, 90, 4, (12, 40), (.9, 1.8), light=wc, fall=60, op=(.5, .9)))
    # room edges: faint rims where wall planes meet (catch the window's sky)
    bg.append(rim(BK(XR, YT + 30), BK(XR, YF - 14), 1.6, PAPER, .55))
    bg.append(rim(BK(XL + 2, YT + 40), BK(XL + 2, YF - 60), 1.4, PAPER, .45))
    bg.append(rimpath([RW(DB, YT + 8), RW(DN + 120, YT + 8)], 1.4, PAPER, .45))

    # ================= WINDOW (hs_window): the lake, grey sky = paper
    win = []
    fx0, fy0 = BK(WX0, WY0); fx1, fy1 = BK(WX1, WY1)
    win.append(lit([(fx0, fy0), (fx1, fy0), (fx1, fy1), (fx0, fy1)], r=False, filt="ink"))
    # far shore: black wooded ridge with a ragged treeline
    HZ = 326
    ridge = [(fx0, HZ)]
    x = fx0
    while x < fx1:
        x += random.uniform(4, 9)
        ridge.append((x, HZ - 8 - 12 * max(0, math.sin((x - fx0) / 34)) - 9 * max(0, math.sin((x - fx0 - 60) / 22)) * (x > fx0 + 90) + random.uniform(-4, 2)))
    ridge += [(fx1, HZ), (fx0, HZ)]
    win.append(mass(ridge, r=False, filt="ink"))
    win.append(rimpath([(fx0, HZ + 1), (fx1, HZ)], 1.6, PAPER))
    # its reflection: a black band under the shore, broken by paper ripples
    win.append(mass([(fx0, HZ), (fx1, HZ), (fx1, HZ + 10), (fx0, HZ + 12)], r=False, filt="ink"))
    # lake below the sash: paper (grey sky on the water) torn by black ripple drags, denser far away
    sy1 = BK(0, MY1)[1]
    for k in range(46):
        y = sy1 + (fy1 - sy1) * random.random() ** 1.6; xx = random.uniform(fx0 - 10, fx1 - 20)
        ln = random.uniform(14, 60) * (1.4 - (y - sy1) / (fy1 - sy1))
        win.append(taper([(xx, y), (xx + ln, y + random.uniform(-.6, .6))], .4, random.uniform(1.6, 3.6), .3, INK))
    # the jetty running out from the near shore at the frame's left edge (black, its top edge white)
    jy = BK(0, MY1)[1] + 30
    win.append(mass([(fx0, jy), (fx0 + 92, jy + 3), (fx0 + 92, jy + 8), (fx0, jy + 9)], r=False))
    for px_ in (fx0 + 14, fx0 + 44, fx0 + 74, fx0 + 90): win.append(taper([(px_, jy + 6), (px_, jy + 18)], 3, 3, 2, INK))
    win.append(mass([(fx0, jy - 22), (fx0 + 14, jy - 30), (fx0 + 28, jy - 22), (fx0 + 28, jy + 2), (fx0, jy + 2)], r=False))
    # a cloud edge (one dry streak) in the grey sky
    win.append(taper([(fx0 + 96, 280), (fx0 + 160, 276), (fx0 + 200, 281)], .3, 1.8, .3, INK, .8))
    win.append(taper([(fx0 + 16, 292), (fx0 + 74, 289)], .3, 1.4, .3, INK, .7))
    # sash, mullions, frame: heavy black
    sx, sy0 = BK(MX0, 0)[0], BK(0, MY0)[1]
    win.append(mass([(sx, fy0), (BK(MX1, 0)[0], fy0), (BK(MX1, 0)[0], fy1), (sx, fy1)], r=False))
    win.append(mass([(fx0, sy0), (fx1, sy0), (fx1, BK(0, MY1)[1]), (fx0, BK(0, MY1)[1])], r=False))
    win.append(mass([(fx0 - 14, fy0 - 14), (fx1 + 14, fy0 - 14), (fx1 + 14, fy0 + 2), (fx0 - 14, fy0 + 2)], r=False))
    win.append(mass([(fx0 - 14, fy0 - 14), (fx0 + 2, fy0 - 14), (fx0 + 2, fy1 + 4), (fx0 - 14, fy1 + 4)], r=False))
    win.append(mass([(fx1 - 2, fy0 - 14), (fx1 + 14, fy0 - 14), (fx1 + 14, fy1 + 4), (fx1 - 2, fy1 + 4)], r=False))
    # sill: catches the light on top
    win.append(mass([(fx0 - 22, fy1), (fx1 + 22, fy1), (fx1 + 28, fy1 + 14), (fx0 - 28, fy1 + 14)], r=False))
    win.append(rim((fx0 - 24, fy1 + 1), (fx1 + 24, fy1 + 1), 3.2, PAPER, 1))
    # curtains: black drapes tied back, inner edge rim-lit by the window
    lc = [(fx0 - 32, fy0 - 26), (fx0 - 8, fy0 - 26), (fx0 + 4, fy0 + 60), (fx0 - 10, fy0 + 110), (fx0 - 4, fy1 + 30), (fx0 - 30, fy1 + 30), (fx0 - 24, fy0 + 110)]
    rc = [(fx1 + 8, fy0 - 26), (fx1 + 32, fy0 - 26), (fx1 + 24, fy0 + 110), (fx1 + 30, fy1 + 30), (fx1 + 4, fy1 + 30), (fx1 + 10, fy0 + 110), (fx1 - 4, fy0 + 60)]
    win.append(mass(lc)); win.append(mass(rc))
    win.append(rimpath([(fx0 - 8, fy0 - 24), (fx0 + 3, fy0 + 60), (fx0 - 9, fy0 + 110), (fx0 - 3, fy1 + 28)], 2.6, PAPER))
    win.append(rimpath([(fx1 + 8, fy0 - 24), (fx1 - 3, fy0 + 60), (fx1 + 9, fy0 + 110), (fx1 + 3, fy1 + 28)], 2.6, PAPER))
    for cx_ in (fx0 - 14, fx1 + 14):
        win.append(taper([(cx_ - 12, fy0 + 112), (cx_ + 12, fy0 + 108)], 2, 3, 2, PAPER, .9))
    win.append(mass([(fx0 - 60, fy0 - 32), (fx1 + 60, fy0 - 32), (fx1 + 60, fy0 - 26), (fx0 - 60, fy0 - 26)], r=False))
    win.append(rim((fx0 - 60, fy0 - 26), (fx1 + 60, fy0 - 26), 1.6, PAPER, .7))
    props.append(hs("window", *win))

    # ================= SKETCHES pinned left of the window (hs_sketches): pencil lake studies on paper
    sk = []
    def sheet(x, y, w, h, rot, blue=False, kind=0):
        c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        def T(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
        page = [T(0, 0), T(w, 0), T(w, h), T(0, h)]
        sk.append(mass([(px + 5, py + 5) for px, py in page], r=False, filt="ink"))
        sk.append(lit(page, r=False, filt="ink"))
        hz = h * (.42 if kind != 1 else .55)
        # horizon + hill line
        hill = [T(4, hz)] + [T(u, hz - 6 * math.sin(u / w * 3.1) - random.uniform(0, 3)) for u in range(8, int(w) - 3, 6)] + [T(w - 4, hz - 1)]
        sk.append(rimpath(hill, 1.6, INK))
        if kind == 0:    # hatched hill mass
            for u in range(8, int(w) - 6, 5): sk.append(taper([T(u, hz - 4 * math.sin(u / w * 3.1)), T(u + 3, hz)], .6, 1.4, .6, INK, .9))
        for q in range(4 if kind != 2 else 6):
            v = hz + 6 + q * (h - hz - 10) / 5; u0 = random.uniform(6, w * .4)
            sk.append(taper([T(u0, v), T(u0 + random.uniform(10, w * .5), v)], .4, 1.2, .4, INK, .85))
        if kind == 2:    # dock + boathouse study
            sk.append(mass([T(w * .55, hz + 2), T(w * .8, hz + 2), T(w * .8, hz - 8), T(w * .675, hz - 15), T(w * .55, hz - 8)], r=False, filt="ink"))
            sk.append(taper([T(w * .2, hz + 14), T(w * .56, hz + 3)], 1.2, 2, 1.2, INK))
        if blue:         # blue ballpoint: the waterline, gone over twice
            sk.append(taper([T(6, hz + 2), T(w * .5, hz + 3), T(w - 6, hz + 1)], 1, 2.4, .8, ACC))
            sk.append(taper([T(10, hz + 5), T(w * .45, hz + 6)], .6, 1.6, .5, ACC))
        sk.append(f'<circle cx="{T(w / 2, 4)[0]:.1f}" cy="{T(w / 2, 4)[1]:.1f}" r="2.6" fill="{INK}"/>')
    sheet(316, 242, 58, 74, -4, kind=0)
    sheet(382, 232, 50, 66, 3, blue=True, kind=1)
    sheet(334, 330, 72, 56, 2, kind=2)
    props.append(hs("sketches", *sk))

    # ================= BED (hs_bed): neatly made, head at the left wall, against the back wall
    BX0, BX1, BYT, BD0, BD1 = XL, -66, 98, 462, DB
    b = []
    hb = [LW(DB, 40), LW(BD0 - 6, 40), LW(BD0 - 6, YF), LW(DB, YF)]          # headboard on the left wall
    b.append(mass(hb, r=False))
    b.append(rimpath([LW(DB, 40), LW(BD0 - 6, 40)], 2.6, PAPER, 1))
    b.append(rimpath([LW(BD0 - 6, 42), LW(BD0 - 6, BYT)], 2.2, PAPER, .8))
    top = [P(BX0, BYT, DB), P(BX1, BYT, DB), P(BX1, BYT, BD0), P(BX0, BYT, BD0)]
    front = [P(BX0, BYT, BD0), P(BX1, BYT, BD0), P(BX1, YF, BD0), P(BX0, YF, BD0)]
    end = [P(BX1, BYT, DB), P(BX1, BYT, BD0), P(BX1, YF, BD0), P(BX1, YF, DB)]
    b.append(mass(end, r=False)); b.append(mass(top, r=False)); b.append(mass(front, r=False))
    # pillow (white, catches the sky): puffy, dented in the middle
    pc = [P(BX0 + 8, BYT - 6, DB - 6), P(BX0 + 30, BYT - 14, DB - 10), P(BX0 + 50, BYT - 8, DB - 8),
          P(BX0 + 54, BYT - 6, (DB + BD0) / 2), P(BX0 + 52, BYT - 2, BD0 + 12), P(BX0 + 30, BYT - 12, BD0 + 8),
          P(BX0 + 6, BYT - 2, BD0 + 12), P(BX0 + 4, BYT - 6, (DB + BD0) / 2)]
    b.append(lit(pc, r=False, filt="ink"))
    b.append(rimpath([P(BX0 + 30, BYT - 12, BD0 + 12), P(BX0 + 32, BYT - 10, (DB + BD0) / 2)], 1.8, INK))
    # the sheet turned down over the coverlet: a white band across the bed, its hem drops over the front
    fold = [P(BX0 + 62, BYT, DB), P(BX0 + 82, BYT, DB), P(BX0 + 82, BYT, BD0), P(BX0 + 62, BYT, BD0)]
    b.append(lit(fold, r=False, filt="ink"))
    b.append(rimpath([P(BX0 + 70, BYT, DB), P(BX0 + 70, BYT, BD0)], 1.4, INK, .8))
    fd = [P(BX0 + 62, BYT, BD0), P(BX0 + 82, BYT, BD0), P(BX0 + 82, BYT + 18, BD0), P(BX0 + 62, BYT + 18, BD0)]
    b.append(lit(fd, r=False, filt="ink"))
    # coverlet hem along the front: a thin white line where it hangs over the frame
    b.append(rimpath([P(BX0, BYT + 26, BD0), P(BX1, BYT + 26, BD0)], 2.2, PAPER, .8))
    # crisp hospital corner + coverlet rims facing the window
    b.append(rimpath([P(BX0 + 80, BYT, BD0), P(BX1, BYT, BD0)], 2.8, PAPER))
    b.append(rimpath([P(BX1, BYT, DB), P(BX1, BYT, BD0)], 2.6, PAPER))
    b.append(rimpath([P(BX1, BYT + 2, BD0), P(BX1, YF - 16, BD0)], 2.2, PAPER, .8))
    b.append(flicks(s, front, 16, 0, 3, (14, 40), (1, 2), light=P(BX1, BYT, BD0), fall=90, op=(.5, .9)))
    # bed legs + black void under it
    b.append(mass([P(BX0, YF - 16, BD0), P(BX1, YF - 16, BD0), P(BX1, YF, BD0), P(BX0, YF, BD0)], r=False))
    props.append(hs("bed", *b))

    # ================= NIGHTSTAND (hs_nightstand): left face takes the light, hard shadow right-front
    NX0, NX1, NYT, ND0, ND1 = 146, 212, 58, 548, DB
    sh = box_shadow(NX0, NX1, NYT, ND0, ND1)
    mid.append(mass(sh, r=False))
    n = []
    ntop = [P(NX0, NYT, ND1), P(NX1, NYT, ND1), P(NX1, NYT, ND0), P(NX0, NYT, ND0)]
    nfront = [P(NX0, NYT, ND0), P(NX1, NYT, ND0), P(NX1, YF, ND0), P(NX0, YF, ND0)]
    nleft = [P(NX0, NYT, ND1), P(NX0, NYT, ND0), P(NX0, YF, ND0), P(NX0, YF, ND1)]
    n.append(lit(nleft, r=False, filt="ink"))
    n.append(mass(nfront, r=False))
    n.append(lit(ntop, r=False, filt="ink"))
    # the top is lit only where the beam reaches: black from the right
    n.append(mass([P(NX0 + 44, NYT, ND1), P(NX1, NYT, ND1), P(NX1, NYT, ND0), P(NX0 + 34, NYT, ND0)], r=False, filt="ink"))
    n.append(rimpath([P(NX0, NYT, ND0), P(NX0 + 34, NYT, ND0)], 2.6, PAPER))
    n.append(rimpath([P(NX0 + 1, NYT + 2, ND0), P(NX0 + 1, YF - 4, ND0)], 2.6, PAPER))
    # drawer: seam + white knob; legs
    dy0 = P(0, NYT + 34, ND0)[1]
    n.append(rimpath([P(NX0 + 6, NYT + 34, ND0), P(NX1 - 6, NYT + 34, ND0)], 1.6, PAPER, .7))
    n.append(rimpath([P(NX0 + 6, NYT + 6, ND0), P(NX0 + 6, NYT + 32, ND0)], 1.4, PAPER, .6))
    kx, ky = P((NX0 + NX1) / 2, NYT + 19, ND0)
    n.append(f'<rect x="{kx - 7:.1f}" y="{ky - 2:.1f}" width="14" height="4" fill="{PAPER}" filter="url(#ink)"/>')
    n.append(mass([P(NX0 + 2, YF - 12, ND0), P(NX1 - 2, YF - 12, ND0), P(NX1 - 2, YF, ND0), P(NX0 + 2, YF, ND0)], r=False))
    n.append(flicks(s, nfront, 10, 0, 3, (10, 26), (1, 2), light=P(NX0, NYT, ND0), fall=50, op=(.5, .9)))
    # small lamp (off) at the back-left corner of the top: black shade, rim on the window side
    lb = P(NX0 + 4, NYT, ND1 - 12)
    lamp = [mass([(lb[0] - 9, lb[1]), (lb[0] + 9, lb[1]), (lb[0] + 7, lb[1] - 5), (lb[0] - 7, lb[1] - 5)], r=False)]
    lamp.append(taper([(lb[0], lb[1] - 4), (lb[0], lb[1] - 42)], 3, 3, 3, INK))
    shade = [(lb[0] - 10, lb[1] - 66), (lb[0] + 10, lb[1] - 66), (lb[0] + 20, lb[1] - 38), (lb[0] - 20, lb[1] - 38)]
    lamp.append(lit(shade, r=False, filt="ink"))
    lamp.append(mass([(lb[0] + 1, lb[1] - 66), (lb[0] + 10, lb[1] - 66), (lb[0] + 20, lb[1] - 38), (lb[0] + 3, lb[1] - 38)], r=False, filt="ink"))
    lamp.append(rimpath([shade[0], shade[1]], 2, INK))
    lamp.append(taper([(lb[0] + 6, lb[1] - 38), (lb[0] + 6, lb[1] - 30)], 1, 1, 1, PAPER, .7))     # pull chain
    lamp_items = lamp
    n.append(hitbox(668, 444, 92, 106))
    props.append(hs("nightstand", *n))
    props.append("".join(lamp_items))

    # ================= WALKMAN (hs_walkman): lid lit, blue label, headphones, wire spilling over the edge
    wk = []
    WX_0, WX_1, WD = 154, 196, 562
    a = P(WX_0, NYT, WD); bb = P(WX_1, NYT, WD); hgt = 32
    body = [(a[0], a[1] - hgt), (bb[0], bb[1] - hgt), bb, a]
    sidel = [(a[0] - 4, a[1] - hgt - 3), (a[0], a[1] - hgt), a, (a[0] - 4, a[1] - 3)]
    wk.append(mass([(bb[0], bb[1] - 2), (bb[0] + 18, bb[1] + 8), (a[0] + 26, a[1] + 8), a], r=False))   # its shadow on the top
    wk.append(lit(sidel, r=False, filt="ink"))
    wk.append(mass(body, r=False, filt="ink"))
    wk.append(lit([(a[0] - 4, a[1] - hgt - 3), (bb[0] - 4, bb[1] - hgt - 3), (bb[0], bb[1] - hgt), (a[0], a[1] - hgt)], r=False, filt="ink"))
    # cassette window (paper) with two black hubs, blue label strip above it
    cw0, cw1, cy0 = a[0] + 7, bb[0] - 7, a[1] - hgt + 12
    wk.append(lit([(cw0, cy0), (cw1, cy0), (cw1, cy0 + 12), (cw0, cy0 + 12)], r=False, filt="ink"))
    for hx in (cw0 + 9, cw1 - 9): wk.append(f'<circle cx="{hx:.1f}" cy="{cy0 + 6:.1f}" r="3" fill="{INK}"/>')
    wk.append(f'<rect x="{cw0:.1f}" y="{cy0 - 8:.1f}" width="{cw1 - cw0:.1f}" height="5" fill="{ACC}" filter="url(#ink)"/>')
    for bx in range(4): wk.append(f'<rect x="{a[0] + 6 + bx * 9:.1f}" y="{a[1] - hgt - 6:.1f}" width="6" height="3" fill="{INK}"/>')
    # headphones lying beside it: band arc + two pads, wire curling to the jack and off the edge
    hx, hy = a[0] - 2, a[1] - 2
    wk.append(s.path(f"M{bb[0] + 5},{bb[1] - 4} q11,-22 24,-4", sw=4, stroke=INK))
    wk.append(s.path(f"M{bb[0] + 5},{bb[1] - 6} q11,-20 24,-4", sw=1.4, stroke=PAPER))
    for px_ in (bb[0] + 5, bb[0] + 29):
        wk.append(f'<ellipse cx="{px_:.1f}" cy="{bb[1] - 2:.1f}" rx="6" ry="4.5" fill="{INK}" filter="url(#ink)"/>')
        wk.append(rimpath([(px_ - 5, bb[1] - 5), (px_ + 5, bb[1] - 6)], 1.4, PAPER, .9))
    wire = f"M{bb[0] - 4},{a[1] - hgt - 2} c6,-8 16,-6 14,4 c-2,8 4,10 8,14 c4,4 2,8 4,10"
    wk.append(s.path(wire, sw=2.2, stroke=INK))
    wk.append(s.path(wire, sw=.9, stroke=PAPER))
    wk.append(hitbox(690, 402, 70, 42))
    props.append(hs("walkman", *wk))

    # ================= SHELF of sketchbooks on the left wall (hs_shelf_sketchbooks)
    so = []
    SD0, SD1 = 244, 462            # depth span on the left wall
    SI = 26                        # shelf depth (spines face the room at X = XL + SI)
    rows = [(-72, -38), (-33, -2)]
    # shelf carcass: black, boards with rims facing the window
    car = [LW(SD0, -78, SI), LW(SD1, -78, SI), LW(SD1, 2, SI), LW(SD0, 2, SI)]
    so.append(mass(car, r=False))
    rng = random.Random(7)
    for (y0, y1) in rows:
        d = SD0 + 6
        while d < SD1 - 6:
            wdt = rng.uniform(5, 12); h = (y1 - y0) * rng.uniform(.72, .95)
            if d + wdt > SD1 - 6: break
            if rng.random() < .82:
                q = [LW(d, y1 - h, SI), LW(d + wdt, y1 - h, SI), LW(d + wdt, y1 - 1, SI), LW(d, y1 - 1, SI)]
                if rng.random() < .62:
                    so.append(lit(q, r=False, filt="ink"))
                    yy = y1 - h * rng.uniform(.62, .75)
                    so.append(mass([LW(d - 1, yy, SI), LW(d + wdt + 1, yy, SI), LW(d + wdt + 1, yy + 3, SI), LW(d - 1, yy + 3, SI)], r=False))
                    if rng.random() < .5:
                        yy = y1 - h * .9
                        so.append(mass([LW(d - 1, yy, SI), LW(d + wdt + 1, yy, SI), LW(d + wdt + 1, yy + 2, SI), LW(d - 1, yy + 2, SI)], r=False))
                else:
                    so.append(taper([lerp(q[0], q[3], .03), lerp(q[0], q[3], .97)], 1, 2.4, 1, PAPER))
                    so.append(taper([lerp(q[1], q[2], .05), lerp(q[1], q[2], .95)], .8, 1.8, .6, PAPER, .8))
            d += wdt + rng.uniform(.4, 2.2)
        # a leaning one at the row end, then the board
        so.append(mass([LW(SD0 - 4, y1 + 1, SI + 4), LW(SD1 + 4, y1 + 1, SI + 4), LW(SD1 + 4, y1 + 6, SI + 4), LW(SD0 - 4, y1 + 6, SI + 4)], r=False))
        so.append(rimpath([LW(SD0 - 4, y1 + 1, SI + 4), LW(SD1 + 4, y1 + 1, SI + 4)], 2.4, PAPER))
    # carcass front edge (window side) rim
    so.append(rimpath([LW(SD1 + 2, -78, SI + 2), LW(SD1 + 2, 2, SI + 2)], 2.6, PAPER))
    so.append(rimpath([LW(SD0, -78, SI + 2), LW(SD1, -78, SI + 2)], 2.0, PAPER, .8))
    so.append(hitbox(36, 183, 234, 194))
    props.append(hs("shelf_sketchbooks", *so))

    # ================= DOOR on the right wall (hs_door) + the sign (hs_door_sign)
    DD0, DD1, DYT = 478, 300, -122
    dr = []
    jamb = [RW(DD0 + 14, DYT - 12), RW(DD1 - 12, DYT - 12), RW(DD1 - 12, YF), RW(DD0 + 14, YF)]
    leaf = [RW(DD0, DYT), RW(DD1, DYT), RW(DD1, YF), RW(DD0, YF)]
    dr.append(mass(jamb, r=False)); dr.append(mass(leaf, r=False))
    dr.append(rimpath([RW(DD0 + 14, DYT - 12), RW(DD0 + 14, YF - 2)], 2.6, PAPER, .9))
    dr.append(rimpath([RW(DD0 + 14, DYT - 12), RW(DD1 - 12, DYT - 12)], 1.8, PAPER, .7))
    dr.append(rimpath([RW(DD0, DYT), RW(DD0, YF - 2)], 1.6, PAPER, .6))
    # two recessed panels: their window-facing edges catch light
    for (p0, p1) in ((DYT + 16, -14), (2, YF - 18)):
        dr.append(rimpath([RW(DD0 - 16, p0), RW(DD0 - 16, p1)], 2.2, PAPER, .9))
        dr.append(rimpath([RW(DD0 - 16, p0), RW(DD1 + 22, p0)], 1.8, PAPER, .8))
        dr.append(rimpath([RW(DD0 - 16, p1), RW(DD1 + 22, p1)], 1.2, PAPER, .6))
        dr.append(rimpath([RW(DD1 + 22, p0), RW(DD1 + 22, p1)], 1.2, PAPER, .5))
    # the beam on the door (it is cut to the door so the jamb stays clean)
    for rw in rwpolys:
        dr.append(clipg(s, leaf, lit(rw, filt="dryA")))
        dr.append(clipg(s, leaf, mass([RW(DD0 - 14, 8), RW(DD1 + 16, 8), RW(DD1 + 16, 14), RW(DD0 - 14, 14)], r=False)))
    # knob
    kx, ky = RW(DD1 + 11, -6)
    dr.append(f'<ellipse cx="{kx:.1f}" cy="{ky:.1f}" rx="6" ry="8" fill="{PAPER}" filter="url(#ink)"/>')
    dr.append(f'<ellipse cx="{kx + 2:.1f}" cy="{ky + 1:.1f}" rx="2.4" ry="4" fill="{INK}"/>')
    props.append(hs("door", *dr))

    sg = []
    SA, SB, SY0, SY1 = 462, 394, -92, -48
    sp = [RW(SA, SY0), RW(SB, SY0 + 2), RW(SB, SY1), RW(SA, SY1 - 1)]
    sg.append(mass([(x + 4, y + 5) for x, y in sp], r=False, filt="ink"))
    sg.append(lit(sp, r=False, filt="ink"))
    slope = (RW(SB, -70)[1] - RW(SA, -70)[1]) / (RW(SB, -70)[0] - RW(SA, -70)[0])
    cx = (sp[0][0] + sp[1][0]) / 2
    ty = (RW(SA, -74)[1] + RW(SB, -74)[1]) / 2; ty2 = (RW(SA, -57)[1] + RW(SB, -57)[1]) / 2
    sg.append(wall_text(cx, ty, "LILY:", 14, slope))
    sg.append(wall_text(cx, ty2 + 2, "KNOCK", 14, slope))
    sg.append(rimpath([RW(SA - 6, -53), RW(SB + 6, -52)], 1.2, INK, .9))
    # blue tape at the top corners
    for (dA, yA) in ((SA + 2, SY0 - 4), (SB + 10, SY0 - 2)):
        t0 = RW(dA, yA); t1 = RW(dA - 14, yA + 3)
        sg.append(poly_svg([t0, t1, (t1[0], t1[1] + 9), (t0[0], t0[1] + 9)], ACC, 1, "ink"))
    sg.append(hitbox(831, 242, 74, 80))
    props.append(hs("door_sign", *sg))

    # ================= fg: frame edges, dust motes in the beam only
    fg.append(mass([(0, 0), (26, 0), (14, 792), (0, 792)]))
    fg.append(mass([(W, 0), (W - 22, 0), (W - 12, 792), (W, 792)]))
    fg.append(mass([(0, 0), (W, 0), (W, 16), (0, 22)]))
    for fl in flpolys: fg.append(clipg(s, fl, speck((0, 380, W, H), 30, (.8, 1.8), INK, (.5, .9))))
    fg.append(speck((470, 250, 900, 560), 26, (.6, 1.5), PAPER, (.4, .8)))
    finish(s, outdir, .2)

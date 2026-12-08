"""S08 Study, noir pass (ch3, Saturday morning). build(s).
ONE light: the east window on the back wall, venetian blinds half open. It is the brightest thing in the game.
Its slat light is ray-cast (lightcast) across the desk, the typewriter cloth, the floor and the left wall of books,
so every stripe and cast shadow agrees. Books on the left wall are cut like a linocut: black mass, white spines.
Right wall: the filing cabinet MEDICAL / TAXES / HOUSE in shadow, one red folder tab (the accent) at the MEDICAL drawer.
Hotspots: typewriter, cabinet_medical, drawer_locked, calendar_study, chair_richard, bookshelf, window_study_e."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from inkx import Cam, cr
from lightcast import Room, Box, Directional, Caster, cast, render, haze, pick

VP = (520, 262)
OFF = 62                              # eye raised: everything sits OFF lower in camera space -> more desk top and floor

class CamUp(Cam):
    def __call__(self, X, Y, Z): return (self.vp[0] + X / Z, self.vp[1] + (Y + OFF) / Z)
C = CamUp(VP)

class UpCaster(Caster):
    def scr(self, q): return self.cam(q[0], q[1], max(q[2], .02))
HX, HY, TY = 250, 160, -200          # half width, floor, ceiling
def LW(Z, Y): return C(-HX, Y, Z)
def RW(Z, Y): return C(HX, Y, Z)
def BK(X, Y): return C(X, Y, 1)

# window on the back wall
WX0, WX1, WY0, WY1 = 10, 215, -168, 34
NSLAT = 13
# desk
DX0, DX1, DY, DZ0, DZ1 = -150, 95, 52, .57, .75
# typewriter (under the cloth) on the desk
TX0, TX1, TZ0, TZ1 = -96, 18, .62, .70
# chair behind the desk
CX0, CX1, CZ0, CZ1 = 40, 118, .82, .88
# filing cabinet against the right wall
FX0, FZ0, FZ1, FY0 = 182, .56, .70, -40

def slat_gaps():
    """the open gaps between blind slats = the aperture the light comes through"""
    q = []; h = (WY1 - WY0) / NSLAT
    for i in range(NSLAT):
        y0 = WY0 + i * h + h * .48; y1 = WY0 + (i + 1) * h - 1
        q.append([(WX0 + 4, y0, .999), (WX1 - 4, y0, .999), (WX1 - 4, y1, .999), (WX0 + 4, y1, .999)])
    return q

def caster():
    boxes = [Box("desk", DX0, DX1, DY, HY, DZ0, DZ1),
             Box("cloth", TX0, TX1, DY - 34, DY, TZ0, TZ1),
             Box("chair", CX0, CX1, -38, HY, CZ0, CZ1),
             Box("cab", FX0, HX, FY0, HY, FZ0, FZ1),
             Box("lamp", -132, -100, DY - 60, DY, .66, .69),
             Box("shelf", -HX, -HX + 28, TY, HY, .42, 1.0)]
    return UpCaster(C, Room(-HX, HX, TY, HY, .1, 1, []), boxes, Directional((-170, 300, -1.0)), zscale=420, tmax=3)

def spines(s, z0, z1, ylo, yhi, out, seed, lit_mask=None, density=.62):
    """one shelf row of books on the left wall: linocut white spine cuts on black"""
    rng = random.Random(seed); z = z0
    while z < z1:
        w = rng.uniform(.006, .016); hgt = (yhi - ylo) * rng.uniform(.62, .96)
        lean = rng.random() < .08
        if rng.random() < density:
            top = yhi - hgt
            a, b = LW(z, top), LW(z + w, top + (6 if lean else 0))
            c, d = LW(z + w, yhi - 1), LW(z, yhi - 1)
            # spine as two ragged cuts with a black core, like a gouge
            if rng.random() < .5:
                out.append(lit([a, b, c, d], r=True))
                if rng.random() < .55:   # bands on the spine
                    for k in range(rng.randint(1, 2)):
                        yy = top + hgt * rng.uniform(.12, .3) + k * 7
                        out.append(mass([LW(z - .001, yy), LW(z + w + .001, yy), LW(z + w + .001, yy + 3.4), LW(z - .001, yy + 3.4)], r=False))
            else:
                out.append(taper([lerp(a, d, .02), lerp(a, d, .98)], 1.2, 2.6, 1.0, PAPER, 1))
                out.append(taper([lerp(b, c, .04), lerp(b, c, .97)], 1.0, 2.2, .8, PAPER, .9))
        z += w + rng.uniform(.0005, .004)

def build(s):
    nk_defs(s, 31)
    ACC = s.ACC; random.seed(44)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    c = caster(); res = cast(c, slat_gaps(), n=10, depth=3)
    NEAR, FAR = 330, 760

    back = [BK(-HX, TY), BK(HX, TY), BK(HX, HY), BK(-HX, HY)]
    # back wall: black wainscot line, a dry bounce around the window
    bg.append(flicks(s, back, 70, 90, 6, (14, 44), (.8, 1.8), light=BK((WX0 + WX1) / 2, (WY0 + WY1) / 2), fall=70, op=(.35, .8)))
    bg.append(rim(BK(-HX, 70), BK(HX, 70), 1.4, PAPER, .55))
    # left wall light, back wall light, floor light
    # the slat light thrown long across the floor toward the camera (drawn, not cast: art over physics here)
    def floor_pool(z_far, z_near, xa, xb, shift, n, start):
        A = C(xa, HY, z_far); B = C(xb, HY, z_far); Cn = C(xb + shift, HY, z_near); Dn = C(xa + shift, HY, z_near)
        # bands() splits along A->B; we want stripes parallel to the window: split along the depth edge instead
        qs = bands(A, Dn, Cn, B, n, .5, .14, start)
        o = []
        for i, q in enumerate(qs):
            fl = "brush" if i < n * .45 else ("dryA" if i < n * .7 else "dryB")
            o.append(lit(q, filt=fl))
        return "".join(o)
    bg.append(floor_pool(.62, .33, -30, 205, -190, 14, .2))
    bg.append(render(res.get("back", []), NEAR, FAR))
    flr = res.get("floor", [])
    if flr:
        cid = f"fl{len(s.defs)}"
        s.defs.append(f'<clipPath id="{cid}"><path d="{"".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in q) + "Z" for q, t in flr)}"/></clipPath>')
        seams = "".join(taper([C(x, HY, .12), C(x * 1.0, HY, 1)], .8, 1.4, .5, INK, .9) for x in range(-240, 260, 30))
        bg.append(f'<g clip-path="url(#{cid})">{seams}</g>')
    # skirting rims
    bg.append(rim(LW(.42, HY - 2), LW(1, HY - 2), 1.2, PAPER, .5))
    bg.append(rim(RW(.3, HY - 2), RW(1, HY - 2), 1.6, PAPER, .7))
    # ceiling: one hairline crack
    bg.append(taper(seg(C(-80, TY, .5), C(40, TY, .8), 9, 6), .4, 1.6, .2, "#3a3631", 1))

    # ---------------- window (hs_window_study_e): blazing paper, black slats, cross mullion
    wi = []
    winq = [BK(WX0, WY0), BK(WX1, WY0), BK(WX1, WY1), BK(WX0, WY1)]
    wi.append(mass([BK(WX0 - 14, WY0 - 16), BK(WX1 + 14, WY0 - 16), BK(WX1 + 14, WY1 + 18), BK(WX0 - 14, WY1 + 18)], r=False))
    wi.append(lit(winq, r=False))
    h = (WY1 - WY0) / NSLAT
    for i in range(NSLAT):
        y0 = WY0 + i * h; y1 = y0 + h * .46
        tilt = 2.5
        wi.append(mass([BK(WX0, y0), BK(WX1, y0 + tilt), BK(WX1, y1 + tilt), BK(WX0, y1)], r=True))
    # one slat bent: a crooked white tooth
    wi.append(lit([BK(120, WY0 + h * 5.2), BK(150, WY0 + h * 5.0), BK(152, WY0 + h * 5.5), BK(122, WY0 + h * 5.5)], r=False))
    # bare branch outside cut against the light (black, through the gaps)
    wi.append(taper([BK(205, -40), BK(160, -62), BK(130, -58), BK(100, -84)], 5, 3, 1, INK, 1))
    wi.append(taper([BK(160, -62), BK(150, -96), BK(158, -122)], 3, 2, .6, INK, 1))
    # blind cords
    wi.append(taper([BK(WX1 - 14, WY0), BK(WX1 - 14, WY1 + 70)], 1.4, 1.4, 1.4, INK, 1))
    wi.append(f'<circle cx="{f(BK(WX1 - 14, WY1 + 72)[0])}" cy="{f(BK(WX1 - 14, WY1 + 72)[1])}" r="3.4" fill="{PAPER}" filter="url(#ink)"/>')
    # sill: a lit ledge
    wi.append(lit([BK(WX0 - 22, WY1 + 18), BK(WX1 + 22, WY1 + 18), BK(WX1 + 26, WY1 + 26), BK(WX0 - 26, WY1 + 26)], r=False))
    wi.append(speck((BK(WX0, 0)[0], BK(0, WY0)[1], BK(WX1, 0)[0], BK(0, WY1)[1]), 30, (.6, 1.4), INK, (.4, .9)))
    bg.append(hs("window_study_e", "".join(wi)))

    # ---------------- calendar (hs_calendar_study), back wall left
    cal = []
    cx0, cy0, cw, ch_ = -150, -138, 64, 92
    q = [BK(cx0, cy0), BK(cx0 + cw, cy0), BK(cx0 + cw, cy0 + ch_), BK(cx0, cy0 + ch_)]
    cal.append(lit(q, r=False))
    cal.append(mass([BK(cx0, cy0), BK(cx0 + cw, cy0), BK(cx0 + cw, cy0 + 20), BK(cx0, cy0 + 20)], r=False))
    p = BK(cx0 + cw / 2, cy0 + 13); cal.append(text(p[0], p[1], "OCTOBER 1991", 7.5, PAPER, filt="ink"))
    for r_ in range(5):
        for k in range(7):
            x, y = BK(cx0 + 4 + k * 8.4, cy0 + 26 + r_ * 12.5)
            cal.append(f'<rect x="{f(x)}" y="{f(y)}" width="5" height="6" fill="none" stroke="{INK}" stroke-width=".9"/>')
    # drop shadow + nail
    cal.append(mass([BK(cx0 + cw, cy0 + 4), BK(cx0 + cw + 5, cy0 + 8), BK(cx0 + cw + 5, cy0 + ch_ + 5), BK(cx0 + cw, cy0 + ch_)], r=False))
    n_ = BK(cx0 + cw / 2, cy0 - 6); cal.append(f'<circle cx="{f(n_[0])}" cy="{f(n_[1])}" r="2.2" fill="{PAPER}"/>')
    props.append(hs("calendar_study", "".join(cal)))

    # ---------------- bookshelf, left wall (hs_bookshelf): floor to ceiling, linocut
    bs = []
    bs.append(mass([LW(.42, TY), LW(1, TY), LW(1, HY), LW(.42, HY)], r=False))
    rows = [(-195, -138), (-130, -72), (-64, -6), (2, 60), (68, 126), (132, HY - 4)]
    for i, (ylo, yhi) in enumerate(rows):
        spines(s, .43, .995, ylo, yhi, bs, 100 + i, density=.55 + .05 * (i % 2))
        bs.append(rim(LW(.42, yhi + 2), LW(1, yhi + 2), 2.4, PAPER, .85))
    # upright: front edge of the case
    bs.append(mass([LW(.415, TY), LW(.435, TY), LW(.435, HY), LW(.415, HY)], r=False))
    bs.append(rim(LW(.433, TY + 10), LW(.433, HY - 6), 2.2, PAPER, .9))
    # the window light slices across the books: render the lit stripes on top, then cut the black gaps back in
    bs.append(render(pick(res, "shelf") + res.get("lwall", []), NEAR, FAR))
    # a few books stacked flat (from the reference: a crooked stack on a shelf)
    for k in range(5):
        yy = 60 - 4 - k * 9
        bs.append(lit([LW(.88, yy - 7), LW(.95, yy - 7 + k * .4), LW(.95, yy), LW(.88, yy)], r=True))
        bs.append(taper([LW(.882, yy - 3.5), LW(.948, yy - 3.5)], .6, 1.2, .6, INK, 1))
    props.append(hs("bookshelf", "".join(bs)))

    # ---------------- chair (hs_chair_richard): tall wingback, black, rim on the window side
    chq = []
    top = -40
    back_q = [C(CX0, top + 12, CZ1), C(CX0 + 10, top, CZ1), C(CX1 - 10, top, CZ1), C(CX1, top + 12, CZ1), C(CX1 + 6, DY, CZ1), C(CX0 - 6, DY, CZ1)]
    chq.append(mass(back_q))
    # wings
    chq.append(mass([C(CX0 - 4, top + 20, CZ1), C(CX0 - 22, top + 30, CZ0 + .02), C(CX0 - 20, DY, CZ0 + .02), C(CX0 - 6, DY, CZ1)]))
    chq.append(mass([C(CX1 + 4, top + 20, CZ1), C(CX1 + 22, top + 30, CZ0 + .02), C(CX1 + 20, DY, CZ0 + .02), C(CX1 + 6, DY, CZ1)]))
    chq.append(rimpath([C(CX1 - 10, top, CZ1), C(CX1, top + 12, CZ1), C(CX1 + 22, top + 30, CZ0 + .02), C(CX1 + 20, DY - 10, CZ0 + .02)], 3.2, PAPER, 1))
    # button tufting: tiny paper dots on the lit half
    for yy in range(top + 18, DY - 8, 16):
        for xx in range(-20, 24, 14):
            if random.random() < .7:
                p = C(xx + (8 if (yy // 16) % 2 else 0), yy, CZ1)
                chq.append(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="1.3" fill="{PAPER}" fill-opacity=".85"/>')
    mid.append(hs("chair_richard", "".join(chq)))

    # ---------------- filing cabinet (hs_cabinet_medical) on the right wall
    cab = []
    fr = [C(FX0, FY0, FZ0), C(FX0, FY0, FZ1), C(FX0, HY, FZ1), C(FX0, HY, FZ0)]      # face toward the room (x = FX0)
    tp = [C(FX0, FY0, FZ0), C(HX, FY0, FZ0), C(HX, FY0, FZ1), C(FX0, FY0, FZ1)]        # top
    fn = [C(FX0, FY0, FZ0), C(HX, FY0, FZ0), C(HX, HY, FZ0), C(FX0, HY, FZ0)]          # front (toward camera)
    cab.append(mass(fn, r=False)); cab.append(mass(fr, r=False))
    cab.append(lit(tp, op=1, r=True))
    hat = "".join(taper(seg(C(FX0, FY0 + 6 + i * 7, FZ0 + .004), C(FX0, FY0 + 2 + i * 7 + 16, FZ1 - .004), 4, 1.2), .5, 1.6, .4, PAPER, .9)
                  for i in range(int((HY - FY0) / 7)))
    cab.append(clipg(s, fr, hat))
    # drawers on the camera-facing front: three, labelled
    labels = ["MEDICAL", "TAXES", "HOUSE"]
    dh = (HY - FY0 - 8) / 3
    for i, lb in enumerate(labels):
        y0 = FY0 + 6 + i * dh; y1 = y0 + dh - 6
        dq = [C(FX0 + 4, y0, FZ0), C(HX - 4, y0, FZ0), C(HX - 4, y1, FZ0), C(FX0 + 4, y1, FZ0)]
        cab.append(f'<polygon points="{pts(dq)}" fill="none" stroke="{PAPER}" stroke-width="1.6" filter="url(#ink)" opacity=".8"/>')
        # label holder (paper) + text
        lx0, lx1 = FX0 + 20, FX0 + 48
        lq = [C(lx0, y0 + 10, FZ0), C(lx1, y0 + 10, FZ0), C(lx1, y0 + 22, FZ0), C(lx0, y0 + 22, FZ0)]
        cab.append(lit(lq, r=False))
        lp = C((lx0 + lx1) / 2, y0 + 19.5, FZ0)
        cab.append(text(lp[0], lp[1], lb, 7.6 if lb != "MEDICAL" else 7.0, INK))
        # handle
        hq = [C(FX0 + 24, y0 + 30, FZ0), C(FX0 + 44, y0 + 30, FZ0), C(FX0 + 44, y0 + 34, FZ0), C(FX0 + 24, y0 + 34, FZ0)]
        cab.append(lit(hq, r=False))
        # small lock cylinder
        lc = C(FX0 + 34, y0 + 5, FZ0); cab.append(f'<circle cx="{f(lc[0])}" cy="{f(lc[1])}" r="2" fill="{PAPER}"/>')
    # MEDICAL drawer sits proud a finger's width: a red folder tab sticks up out of the crack (the accent)
    y0 = FY0 + 6
    tab = [C(FX0 + 52, y0 - 1, FZ0 + .004), C(FX0 + 54, y0 - 9, FZ0 + .004), C(FX0 + 63, y0 - 9, FZ0 + .004), C(FX0 + 65, y0 - 1, FZ0 + .004)]
    cab.append(poly_svg(rag(tab, 6, .6), ACC, 1, "ink"))
    # light from the window grazes the cabinet face (cast)
    cab.append(render(pick(res, "cab"), NEAR, FAR))
    cab.append(rim(C(FX0, FY0 + 2, FZ0), C(FX0, HY - 4, FZ0), 2.4, PAPER, .9))
    # things on top: a stack of ledgers, a cup of pencils
    for k in range(3):
        yy = FY0 - k * 6
        cab.append(lit([C(FX0 + 8, yy - 5, FZ0 + .03), C(HX - 12, yy - 5, FZ0 + .03), C(HX - 12, yy, FZ0 + .03), C(FX0 + 8, yy, FZ0 + .03)], r=True))
        cab.append(taper([C(FX0 + 8, yy - 1, FZ0 + .03), C(HX - 12, yy - 1, FZ0 + .03)], .8, 1.4, .8, INK, 1))
    props.append(hs("cabinet_medical", "".join(cab)))

    # ---------------- desk: heavy oak, black mass, lit top under the slat light
    dk = []
    dtop = [C(DX0, DY, DZ0), C(DX1, DY, DZ0), C(DX1, DY, DZ1), C(DX0, DY, DZ1)]
    dfront = [C(DX0, DY, DZ0), C(DX1, DY, DZ0), C(DX1, HY, DZ0), C(DX0, HY, DZ0)]
    dk.append(mass(dfront, r=False)); dk.append(mass(dtop, r=False))
    A = C(-150, DY, DZ1); B = C(-150, DY, DZ0); Cc = C(DX1, DY, DZ0); D = C(DX1, DY, DZ1)
    ds = "".join(lit(q, r=False) for q in bands(A, B, Cc, D, 6, .5, .1, .25))
    dk.append(clipg(s, [C(-40, DY, DZ1), C(-150, DY, DZ0 + .02), C(-150, DY, DZ0), C(DX1, DY, DZ0), C(DX1, DY, DZ1)], ds))
    # knee hole: deeper black, the carpet stripes stop at it
    kh = [C(-48, DY + 22, DZ0), C(12, DY + 22, DZ0), C(12, HY, DZ0), C(-48, HY, DZ0)]
    dk.append(mass(kh, r=False))
    dk.append(rim(C(DX0, DY, DZ0), C(DX1, DY, DZ0), 3.4, PAPER, 1))            # front edge catches the light
    dk.append(rim(C(DX0 + 4, DY + 8, DZ0), C(DX1 - 4, DY + 8, DZ0), 1.2, PAPER, .6))
    # left pedestal drawers (plain)
    for k in range(3):
        yy = DY + 22 + k * 30
        dk.append(rim(C(DX0 + 10, yy, DZ0), C(-58, yy, DZ0), 1.3, PAPER, .55))
        p = C((DX0 - 58) / 2, yy + 14, DZ0); dk.append(f'<rect x="{f(p[0] - 7)}" y="{f(p[1])}" width="14" height="3" fill="{PAPER}" filter="url(#ink)"/>')
    mid.append("".join(dk))

    # locked drawer (hs_drawer_locked): right pedestal top drawer, a small brass lock
    ld = []
    dq = [C(22, DY + 14, DZ0), C(DX1 - 8, DY + 14, DZ0), C(DX1 - 8, DY + 44, DZ0), C(22, DY + 44, DZ0)]
    ld.append(f'<polygon points="{pts(dq)}" fill="none" stroke="{PAPER}" stroke-width="1.8" filter="url(#ink)"/>')
    lp = C((22 + DX1 - 8) / 2, DY + 29, DZ0)
    ld.append(f'<rect x="{f(lp[0] - 6)}" y="{f(lp[1] - 7)}" width="12" height="14" rx="2" fill="{PAPER}" filter="url(#ink)"/>')
    ld.append(f'<path d="M{f(lp[0])},{f(lp[1] - 3)}v6" stroke="{INK}" stroke-width="2.2"/>')
    for k in range(1, 3):
        yy = DY + 44 + k * 26
        ld.append(rim(C(22, yy, DZ0), C(DX1 - 8, yy, DZ0), 1.3, PAPER, .5))
    props.append(hs("drawer_locked", "".join(ld)))

    # ---------------- banker's lamp on the desk (black; day: off), left end
    LZ = .675
    lb = C(-116, DY, LZ); lt = C(-116, DY - 46, LZ)
    mid.append(taper([lb, lt], 3, 3, 3, INK, 1))
    mid.append(mass([C(-140, DY - 60, LZ), C(-92, DY - 60, LZ), C(-84, DY - 44, LZ), C(-148, DY - 44, LZ)]))
    mid.append(rimpath([C(-140, DY - 60, LZ), C(-92, DY - 60, LZ), C(-84, DY - 44, LZ)], 2.6, PAPER, 1))
    mid.append(mass([C(-132, DY - 3, LZ), C(-100, DY - 3, LZ), C(-98, DY, LZ), C(-134, DY, LZ)], r=False))
    # papers, a blotter and a pen on the desk top, in the light
    mid.append(lit([C(30, DY, .63), C(78, DY, .625), C(82, DY, .66), C(34, DY, .665)], r=True))
    mid.append(taper([C(40, DY, .64), C(70, DY, .645)], .6, 1, .6, INK, .9))
    mid.append(taper([C(42, DY, .65), C(66, DY, .655)], .6, 1, .6, INK, .9))

    # ---------------- typewriter under the cloth (hs_typewriter): a draped white shape; folds = black drags
    tw = []
    zc = (TZ0 + TZ1) / 2
    drape = [C(TX0 - 6, DY, TZ0), C(TX0 + 2, DY - 22, TZ0), C(TX0 + 18, DY - 34, zc), C(TX1 - 20, DY - 36, zc), C(TX1 - 2, DY - 24, TZ0),
             C(TX1 + 8, DY, TZ0), C(TX1 + 2, DY + 4, TZ0), C((TX0 + TX1) / 2, DY + 2, TZ0), C(TX0, DY + 5, TZ0)]
    tw.append(f'<path d="{cr(drape, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="3" filter="url(#brush)"/>')
    # carriage knob and return lever poking under the cloth on the right
    k = C(TX1 + 10, DY - 18, zc); tw.append(f'<ellipse cx="{f(k[0])}" cy="{f(k[1])}" rx="5" ry="7" fill="{INK}" filter="url(#brush)"/>')
    tw.append(rimpath([C(TX1 + 9, DY - 24, zc), C(TX1 + 13, DY - 18, zc)], 1.6, PAPER, 1))
    # the paper bail: a sheet stands up out of the cloth, at the back (blank)
    sh = [C(-52, DY - 36, TZ1), C(-30, DY - 36, TZ1), C(-29, DY - 58, TZ1 + .01), C(-51, DY - 59, TZ1 + .01)]
    tw.append(lit(sh, r=True))
    tw.append(taper([C(-52, DY - 37, TZ1), C(-30, DY - 37, TZ1)], 1, 2.4, 1, INK, 1))
    # fold shadows from the slat light: black drags across the cloth
    clipq = [C(TX0 - 6, DY + 5, TZ0), C(TX0 + 18, DY - 34, zc), C(TX1 - 20, DY - 36, zc), C(TX1 + 8, DY + 4, TZ0)]
    folds = "".join(taper(seg(C(TX0 + 8 + i * 14, DY - 30, zc), C(TX0 + 2 + i * 16, DY + 4, TZ0), 4, 2), .6, 3.4, .4, INK, 1) for i in range(6))
    tw.append(clipg(s, clipq, folds))
    # slat stripes over the cloth: thin black bands following the light direction
    stripes = "".join(mass(q, r=False) for q in bands(C(TX0 - 10, DY - 40, zc), C(TX1 + 12, DY - 40, zc), C(TX1 + 2, DY + 6, TZ0), C(TX0 - 20, DY + 6, TZ0), 7, .32, .2, .4))
    tw.append(clipg(s, [(x, y) for x, y in drape], stripes))
    tw.append(f'<path d="{cr(drape, True)}" fill="none" stroke="{INK}" stroke-width="2.6" filter="url(#brush)"/>')
    # hem: frayed tassels where the cloth touches the desk
    for i in range(10):
        a = C(TX0 + i * 9, DY + 3, TZ0)
        tw.append(taper([a, (a[0] + random.uniform(-2, 2), a[1] + 7)], 1.2, 1, .3, PAPER, .9))
    props.append(hs("typewriter", "".join(tw)))

    # dust in the shaft
    mid.append(haze(c, slat_gaps(), 160, r=(.5, 1.5), op=(.3, .8)))

    # ---------------- foreground: door frame jambs + a floor-lamp shade in silhouette, top left
    fg.append(mass([(0, 0), (60, 0), (46, 380), (30, H), (0, H)]))
    fg.append(mass([(W, 0), (W - 54, 0), (W - 38, 420), (W - 20, H), (W, H)]))
    fg.append(rim((W - 54, 8), (W - 24, 780), 1.6, PAPER, .9))
    shade = [(70, -10), (250, -10), (300, 92), (28, 92)]
    fg.append(lit(shade))
    fg.append(clipg(s, shade, "".join(mass(q, r=False) for q in bands((300, 92), (28, 92), (70, -10), (250, -10), 9, .18, .3, .5))))
    fg.append(clipg(s, shade, mass([(150, -10), (250, -10), (300, 92), (190, 92)])))
    fg.append(taper([(28, 92), (300, 92)], 3, 4, 3, INK, 1))
    fg.append(taper([(160, 92), (162, 130)], 5, 5, 5, INK, 1))
    # room edges: dry rims where back wall meets floor and walls
    bg.append(rim(BK(-HX, HY), BK(HX, HY), 1.6, PAPER, .6))
    bg.append(rim(BK(HX, TY), BK(HX, HY), 1.4, PAPER, .5))

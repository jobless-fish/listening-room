"""S03 Living room, noir pass (v3 lighting). build(s, night=False).
ONE source per state, ray-cast (lightcast) so every lit plane and shadow agrees:
  day   : a tall window on the LEFT wall (low morning sun) throws its mullioned shape across the floor,
          the sofa and the upper back wall, where it catches the edge of a picture frame.
  night : window dead; the floor lamp's shade mouth throws an elliptical pool on the floor,
          broken by the chair / table / box shadows; the rest of the room falls to black."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from inkx import Cam
from lightcast import Room, Box, Directional, Point, Caster, cast, render, haze, pick

VP = (540, 330)
C = Cam(VP)
HX, HY, TY = 270, 150, -175     # half width, floor Y, ceiling Y
def LW(Z, Y): return C(-HX, Y, Z)
def RW(Z, Y): return C(HX, Y, Z)
def fq(x0, x1, z0, z1, y=HY): return [C(x0, y, z1), C(x1, y, z1), C(x1, y, z0), C(x0, y, z0)]

# furniture (shared by drawing and light)
SOFA = (-212, 72, 10, HY + 1, .9, 1.0)
TT = (-105, 115, 95, 104, .56, .74)            # table top
BOX = (-72, -8, 47, 95, .60, .70)
DECK = (10, 74, 75, 95, .60, .69)
CHL = (-262, -132, -12, HY + 1, .40, .52)
CHR = (150, 268, -12, HY + 1, .58, .72)
FRAME = (-52, 40, -98, -34, .975, 1.01)
LX, LZ, LY0, LY1 = -132, .66, -128, -78        # lamp: pole x, depth, shade top / mouth
WZ0, WZ1, WY0, WY1 = .545, .78, -168, 146      # left-wall window
LAMPC = C(LX, LY1, LZ)

def _boxes():
    b = [Box("sofa", *SOFA), Box("ttop", *TT), Box("box", *BOX), Box("deck", *DECK), Box("chl", *CHL), Box("chr", *CHR),
         Box("shelf", 240, 271, -160, HY + 1, .68, .98), Box("frame", *FRAME), Box("rug", -200, 230, HY - 1, HY + 1, .50, .95)]
    for (lx, lz) in ((-101, .56), (103, .56), (-99, .72), (101, .72)): b.append(Box("tleg", lx, lx + 8, 104, HY - 1, lz, lz + .01))
    return b
HOLES = [("hall", lambda p: p[0] < -HX and .80 <= p[2] <= .985)]

def win_panes():
    ps = []; nz, ny, gz, gy = 2, 4, .008, 6
    for i in range(nz):
        za = WZ0 + (WZ1 - WZ0) * i / nz + gz / 2; zb = WZ0 + (WZ1 - WZ0) * (i + 1) / nz - gz / 2
        for j in range(ny):
            ya = WY0 + (WY1 - WY0) * j / ny + gy / 2; yb = WY0 + (WY1 - WY0) * (j + 1) / ny - gy / 2
            ps.append([(-HX, ya, za), (-HX, ya, zb), (-HX, yb, zb), (-HX, yb, za)])
    return ps

def shade_mouth(r=44, n=10):
    q = []
    for i in range(n):
        a0 = i / n * 6.283; a1 = (i + 1) / n * 6.283
        q.append([(LX, LY1, LZ), (LX, LY1, LZ), (LX + r * math.cos(a0), LY1, LZ + r * math.sin(a0) / 600), (LX + r * math.cos(a1), LY1, LZ + r * math.sin(a1) / 600)])
    return q

def caster(night):
    room = Room(-HX, HX, TY, HY, -1, 1, HOLES)
    if night:
        return Caster(C, room, _boxes(), Point((LX, LY1 - 60, LZ)), zscale=600, tmax=14)
    bs = _boxes() + [Box("lamp", LX - 3, LX + 3, LY1, HY, LZ - .006, LZ + .006), Box("lamp", LX - 40, LX + 40, LY0, LY1, LZ - .05, LZ + .05)]
    return Caster(C, room, bs, Directional((450, 130, .5)), zscale=600, tmax=4)

def vpick(res, prefix, b):
    """only the faces of box b the camera can actually see (the cast also lights hidden backs)"""
    x0, x1, y0, y1, z0, z1 = b
    ok = {"z-"}
    if y0 > 0: ok.add("y-")
    if x1 < 0: ok.add("x+")
    if x0 > 0: ok.add("x-")
    o = []
    for k, v in res.items():
        if k.startswith(prefix) and k.split(":")[1] in ok: o += v
    return o

def boxpoly(b, face):
    x0, x1, y0, y1, z0, z1 = b
    return {"top": [C(x0, y0, z1), C(x1, y0, z1), C(x1, y0, z0), C(x0, y0, z0)],
            "front": [C(x0, y0, z0), C(x1, y0, z0), C(x1, y1, z0), C(x0, y1, z0)],
            "right": [C(x1, y0, z0), C(x1, y0, z1), C(x1, y1, z1), C(x1, y1, z0)],
            "left": [C(x0, y0, z0), C(x0, y0, z1), C(x0, y1, z1), C(x0, y1, z0)]}[face]

def build(s, night=False):
    nk_defs(s, 23)
    ACC = s.ACC; random.seed(31)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    c = caster(night)
    res = cast(c, shade_mouth() if night else win_panes(), n=10 if night else 9, depth=2)
    NEAR, FAR = (300, 420) if night else (260, 640)
    R = lambda key, near=NEAR, far=FAR: render(res.get(key, []), near, far)

    # ---------------- walls / floor receive the one light
    for key in ("back", "lwall", "rwall", "floor", "ceil"): bg.append(R(key))
    # plaster texture only inside the light (black hairline cracks)
    if not night:
        lw = [LW(WZ0, WY0), LW(WZ1, WY0), LW(WZ1, WY1), LW(WZ0, WY1)]
        # the window itself: the source, bright glass, black mullions + sash
        bg.append(lit(lw, r=False))
        zm = (WZ0 + WZ1) / 2
        bg.append(mass([LW(zm - .005, WY0), LW(zm + .005, WY0), LW(zm + .005, WY1), LW(zm - .005, WY1)], r=False))
        for j in range(1, 4):
            y = WY0 + (WY1 - WY0) * j / 4
            bg.append(mass([LW(WZ0, y - 3), LW(WZ1, y - 3), LW(WZ1, y + 3), LW(WZ0, y + 3)], r=False))
        bg.append(mass([LW(WZ0 - .03, WY0 - 10), LW(WZ0, WY0 - 10), LW(WZ0, WY1 + 4), LW(WZ0 - .03, WY1 + 4)], r=False))
        bg.append(mass([LW(WZ1, WY0 - 10), LW(WZ1 + .02, WY0 - 10), LW(WZ1 + .02, WY1 + 4), LW(WZ1, WY1 + 4)], r=False))
        # bare branches outside, black in the glass
        tb = [LW(.70, WY1), LW(.68, 40), LW(.71, -40), LW(.66, -130)]
        bg.append(clipg(s, lw, rimpath(tb, 9, INK) + rimpath([LW(.69, -10), LW(.60, -70)], 5, INK) + rimpath([LW(.68, 60), LW(.58, 20)], 4, INK)))
    else:
        lw = [LW(WZ0, WY0), LW(WZ1, WY0), LW(WZ1, WY1), LW(WZ0, WY1)]
        bg.append(poly_svg(lw, "#1d1b18", 1, "brush"))
        zm = (WZ0 + WZ1) / 2
        bg.append(mass([LW(zm - .005, WY0), LW(zm + .005, WY0), LW(zm + .005, WY1), LW(zm - .005, WY1)], r=False))

    # ---------------- picture frame on the upper back wall (catches the edge of the sun patch)
    fx0, fx1, fy0, fy1, fz0, fz1 = FRAME
    fr = [C(fx0, fy0, 1), C(fx1, fy0, 1), C(fx1, fy1, 1), C(fx0, fy1, 1)]
    bg.append(mass(fr, r=False))
    bg.append(R("frame:z-")); bg.append(R("frame:x-"))
    inner = [C(fx0 + 8, fy0 + 8, 1), C(fx1 - 8, fy0 + 8, 1), C(fx1 - 8, fy1 - 8, 1), C(fx0 + 8, fy1 - 8, 1)]
    bg.append(poly_svg(inner, INK, .82, "ink"))
    # the picture: a dark harbour, one light-house stroke (only readable where the sun crosses it)
    hz = C(fx0 + 8, fy1 - 24, 1); hz2 = C(fx1 - 8, fy1 - 22, 1)
    bg.append(clipg(s, inner, taper([hz, hz2], 1.2, 1.6, 1.0, "#5a554c", 1)))
    lh = C(fx0 + 30, fy1 - 24, 1)
    bg.append(clipg(s, inner, f'<rect x="{f(lh[0] - 2)}" y="{f(lh[1] - 22)}" width="4" height="22" fill="#5a554c"/>'))

    # ---------------- bookshelf on the right wall: in shadow, shelf lips as dim rims
    bs = [RW(.68, -160), RW(.98, -160), RW(.98, HY), RW(.68, HY)]
    bg.append(mass(bs, r=False))
    for sy in (-150, -85, -20, 45, 110):
        bg.append(rim(RW(.69, sy), RW(.97, sy), 1.8, PAPER, .3))
    bg.append(R("shelf:x-"))

    # ---------------- door to the hall (hs_door_hall): shut, dark; only the jamb edge and knob show
    dz0, dz1 = .80, .985
    dr = []
    dr.append(mass([LW(dz0 - .02, -150), LW(dz1 + .01, -150), LW(dz1 + .01, HY), LW(dz0 - .02, HY)], r=False))
    dr.append(poly_svg([LW(dz0, -138), LW(dz1 - .01, -138), LW(dz1 - .01, HY - 2), LW(dz0, HY - 2)], "#1f1d1a", 1, "brush"))
    for (ya, yb) in ((-122, -40), (-24, 60), (76, 136)):
        dr.append(rim(LW(dz0 + .02, yb), LW(dz1 - .03, yb), 1.6, PAPER, .3 if not night else .2))
    dr.append(rim(LW(dz1 - .01, -138), LW(dz1 - .01, HY - 4), 2.2, PAPER, .55 if not night else .3))
    kn = LW(dz0 + .03, 10); dr.append(f'<circle cx="{f(kn[0])}" cy="{f(kn[1])}" r="4" fill="{PAPER}" fill-opacity="{.8 if not night else .5}" filter="url(#ink)"/>')
    props.append(G("hs_door_hall", "".join(dr)))

    # ---------------- rug: black; the same light prints on it as a drier, darker texture
    rug = fq(-200, 230, .50, .95)
    mid.append(mass(rug))
    mid.append(render(res.get("rug:y-", []), 0, FAR).replace("url(#brush)", "url(#dryA)"))
    mid.append(rimpath([C(-200, HY, .5), C(230, HY, .5)], 2.0, PAPER, .35))

    # ---------------- sofa against the back wall
    sf = []
    sx0, sx1 = -200, 60
    sofa = [C(sx0, 30, .96), C(sx0 + 10, 10, .97), C(sx1 - 10, 10, .97), C(sx1, 30, .96), C(sx1 + 12, 40, .9), C(sx1 + 12, HY, .9),
            C(sx0 - 12, HY, .9), C(sx0 - 12, 40, .9)]
    sf.append(mass(sofa))
    lit_sofa = res.get("sofa:z-", []) + res.get("sofa:y-", [])
    sf.append(clipg(s, sofa, render(lit_sofa, NEAR, FAR).replace("url(#brush)", "url(#dryA)")))
    # cushion seams and the arm, black over the light
    for xx in (-110, -25):
        sf.append(taper([C(xx, 34, .9), C(xx + 2, 96, .9)], 2.6, 3, 2, INK))
    sf.append(taper([C(sx0 - 12, 96, .9), C(sx1 + 12, 96, .9)], 3, 3.4, 3, INK))
    mid.append(G("sofa", "".join(sf)))

    # ---------------- sheeted chairs: grey dust sheets; only faces the light reaches go white
    def chair(gid, b, key):
        x0, x1, y0_, y1_, z0, z1 = b
        o = []; xm = (x0 + x1) / 2; top = y0_ + 52
        sil = [C(x0, HY, z0), C(x0 - 6, 80, z0), C(x0 + 4, top + 10, z0), C(x0 + 14, top - 40, z1), C(xm, top - 52, z1), C(x1 - 14, top - 42, z1),
               C(x1 - 4, top + 8, z0), C(x1 + 6, 82, z0), C(x1, HY, z0), C(xm + 30, HY + 4, z0), C(xm - 20, HY + 2, z0)]
        o.append(mass(sil))
        o.append(clipg(s, sil, render(vpick(res, key + ":", b), NEAR, FAR)))
        # folds: black drags falling from the top, grey scratches
        rnd = random.Random(int(z0 * 100))
        for k in range(7):
            xa = x0 + 10 + (x1 - x0 - 20) * k / 6
            p0 = C(xa, top - 30, (z0 + z1) / 2); p1 = C(xa + rnd.uniform(-10, 10), HY - 6, z0)
            o.append(clipg(s, sil, taper([p0, ((p0[0] + p1[0]) / 2 + 4, (p0[1] + p1[1]) / 2), p1], .4, 5, 2, INK, .9)))
        # v4: solid black sheet, drawn only by thin paper rims on the edges that face the lamp + a few fold lines
        lampside = (x1 < LX + 200) if x1 < 0 else False
        if x0 > 0 or not lampside:
            edge = [C(x0 + 14, top - 40, z1), C(x0 + 4, top + 10, z0), C(x0 - 6, 80, z0), C(x0, HY, z0)] if x0 > 0 else \
                   [C(x1 - 14, top - 42, z1), C(x1 - 4, top + 8, z0), C(x1 + 6, 82, z0), C(x1, HY, z0)]
        else:
            edge = [C(x1 - 14, top - 42, z1), C(x1 - 4, top + 8, z0), C(x1 + 6, 82, z0), C(x1, HY, z0)]
        o.append(rimpath(edge, 2.6, PAPER))
        o.append(rimpath([C(x0 + 14, top - 40, z1), C(xm, top - 52, z1), C(x1 - 14, top - 42, z1)], 2.2, PAPER))
        for k in range(3):
            xa = x0 + 20 + (x1 - x0 - 40) * (k + .5) / 3
            o.append(clipg(s, sil, taper([C(xa, top - 20, (z0 + z1) / 2), C(xa + rnd.uniform(-8, 8), HY - 30, z0)], .3, 1.4, .3, PAPER)))
        mid.append(G(gid, "".join(o)))
    _ci = len(mid)
    chair("chair_sheet_l", CHL, "chl")
    chair("chair_sheet_r", CHR, "chr")

    # ---------------- coffee table + box + deck (hs_coffee_table_desk)
    tb = []
    tx0, tx1, ty, _, tz0, tz1 = TT
    top = [C(tx0, ty, tz1), C(tx1, ty, tz1), C(tx1, ty, tz0), C(tx0, ty, tz0)]
    apron = [C(tx0, ty, tz0), C(tx1, ty, tz0), C(tx1, ty + 9, tz0), C(tx0, ty + 9, tz0)]
    tb.append(mass(top, r=False)); tb.append(mass(apron, r=False))
    for (lx, lz) in ((tx0 + 4, tz0), (tx1 - 12, tz0), (tx0 + 6, tz1 - .02), (tx1 - 14, tz1 - .02)):
        tb.append(mass([C(lx, ty, lz), C(lx + 8, ty, lz), C(lx + 8, HY, lz), C(lx, HY, lz)], r=False))
    tb.append(render(vpick(res, "ttop:", TT) + pick(res, "tleg:z-"), NEAR, FAR))
    # the near edge always holds a thin rim: it faces the source in both states (day: low sun; night: lamp in front)
    tb.append(rim(C(tx0, ty, tz0), C(tx1 if night else 30, ty, tz0), 2.2, PAPER, .8 if night else .55))

    # banker's box
    bx0, bx1, by0, by1, bz0, bz1 = BOX
    bb = []
    for face in ("top", "front", "right"): bb.append(mass(boxpoly(BOX, face), r=False))
    bb.append(render(vpick(res, "box:", BOX), NEAR, FAR))
    fA, fB, fC, fD = boxpoly(BOX, "front")
    def fp(u, v): return (fA[0] + (fB[0] - fA[0]) * u + (fD[0] - fA[0]) * v, fA[1] + (fB[1] - fA[1]) * u + (fD[1] - fA[1]) * v)
    frontlit = bool(res.get("box:z-"))
    dark = INK if frontlit else "#5a554c"
    bb.append(taper([fp(0, .22), fp(1, .22)], 2.0, 2.0, 2.0, dark))
    for u in (.08, .92):
        h_ = fp(u, .12); bb.append(f'<ellipse cx="{f(h_[0])}" cy="{f(h_[1])}" rx="4" ry="2.2" fill="{dark if frontlit else INK}"/>')
    lab = [fp(.3, .45), fp(.7, .45), fp(.7, .8), fp(.3, .8)]
    bb.append(poly_svg(lab, PAPER if frontlit else "#6a645a", 1, "ink"))
    bb.append(taper([fp(.36, .6), fp(.64, .6)], 1.4, 1.4, 1.4, INK)); bb.append(taper([fp(.36, .68), fp(.54, .68)], 1.4, 1.4, 1.4, INK))
    # silhouette edge against the lit sofa (day) / lamp-lit outline (night)
    bb.append(rimpath([fD, fA, C(bx0, by0, bz1), C(bx1, by0, bz1)], 2.2, PAPER, .9))
    nt = [C(-60, by0, .615), C(-34, by0, .612), C(-32, by0, .66), C(-58, by0, .665)]
    bb.append(poly_svg(nt, PAPER if night else "#8a8376", 1, "ink"))
    for k in range(4): bb.append(taper([C(-56, by0, .622 + .01 * k), C(-37, by0, .62 + .01 * k)], 1, 1, 1, INK, .85))
    tb.append(G("obj_banker_box", "".join(bb)))

    # cassette deck
    dx0, dx1, dt, _, dz0_, dz1_ = DECK
    dk = []
    for face in ("top", "front", "right"): dk.append(mass(boxpoly(DECK, face), r=False))
    dk.append(render(vpick(res, "deck:", DECK), NEAR, FAR))
    a_, b_, c_, d_ = boxpoly(DECK, "front")
    def dp(u, v): return (a_[0] + (b_[0] - a_[0]) * u + (d_[0] - a_[0]) * v, a_[1] + (b_[1] - a_[1]) * u + (d_[1] - a_[1]) * v)
    dfl = bool(res.get("deck:z-"))
    for i in range(5): dk.append(taper([dp(.06, .16 + i * .12), dp(.36, .16 + i * .12)], 1.6, 1.6, 1.6, INK if dfl else "#4a463f"))
    for i in range(5):
        dk.append(poly_svg([dp(.42 + i * .1, .58), dp(.49 + i * .1, .58), dp(.49 + i * .1, .86), dp(.42 + i * .1, .86)], ACC if (i == 1 and not night) else ("#4a463f" if not dfl else INK), 1, "ink"))
    tp = [C(dx0 + 6, dt, dz0_ + .012), C(dx1 - 6, dt, dz0_ + .012), C(dx1 - 6, dt, dz1_ - .014), C(dx0 + 6, dt, dz1_ - .014)]
    dk.append(mass(tp, r=False, filt="ink"))
    lb = [C(dx0 + 16, dt, dz0_ + .025), C(dx1 - 16, dt, dz0_ + .025), C(dx1 - 16, dt, dz0_ + .05), C(dx0 + 16, dt, dz0_ + .05)]
    dk.append(poly_svg(lb, ACC, 1, "ink"))
    for xr in (dx0 + 20, dx1 - 20):
        c0 = C(xr, dt, dz0_ + .065); dk.append(f'<ellipse cx="{f(c0[0])}" cy="{f(c0[1])}" rx="5" ry="2" fill="none" stroke="#8a8376" stroke-width="1.4"/>')
    h0 = C(dx0 + 4, dt, dz1_ - .01); h1 = C(dx1 - 4, dt, dz1_ - .01)
    dk.append(f'<path d="M{f(h0[0])},{f(h0[1])} Q{f((h0[0] + h1[0]) / 2)},{f(h0[1] - 30)} {f(h1[0])},{f(h1[1])}" fill="none" stroke="{INK}" stroke-width="5" filter="url(#ink)"/>')
    dk.append(f'<path d="M{f(h0[0])},{f(h0[1])} Q{f((h0[0] + h1[0]) / 2)},{f(h0[1] - 30)} {f(h1[0])},{f(h1[1])}" fill="none" stroke="{PAPER}" stroke-opacity=".8" stroke-width="1.6" filter="url(#ink)"/>')
    dk.append(rimpath([d_, a_, C(dx0, dt, dz1_)], 2.0, PAPER, .85))
    cp = C(dx1, dt + 10, dz0_ + .02)
    dk.append(f'<path d="M{f(cp[0])},{f(cp[1])} c20,-2 28,10 18,16 c-10,6 -26,-2 -18,-12 c8,-8 30,0 22,12" stroke="{PAPER}" stroke-opacity=".75" stroke-width="2" fill="none" filter="url(#ink)"/>')
    tb.append(G("obj_cassette_deck", "".join(dk)))
    props.append(G("hs_coffee_table_desk", "".join(tb)))

    # ---------------- floor lamp (near camera, left)
    lp = []
    base = C(LX, HY, LZ); pole_top = C(LX, LY1, LZ)
    sh_t = [C(LX - 26, LY0, LZ), C(LX + 26, LY0, LZ), C(LX + 44, LY1, LZ), C(LX - 44, LY1, LZ)]
    if night:
        # the shade is dark parchment: the accent is only the glow through its lower lip
        lp.append(mass(sh_t, r=False))
        lip = [sh_t[3], sh_t[2], C(LX + 41, LY1 - 6, LZ), C(LX - 41, LY1 - 6, LZ)]
        lp.append(poly_svg(lip, ACC, 1, "brush"))
        lp.append(flicks(s, lip, 8, 80, 6, (6, 14), (1, 2), col=INK, op=(.5, .9)))
        lp.append(lit([sh_t[3], sh_t[2], (sh_t[2][0] - 6, sh_t[2][1] + 7), (sh_t[3][0] + 6, sh_t[3][1] + 7)], r=False))
        lp.append(f'<ellipse cx="{f(LAMPC[0])}" cy="{f(LAMPC[1] + 6)}" rx="20" ry="8" fill="{PAPER}" filter="url(#brush)"/>')
    else:
        lp.append(mass(sh_t, r=False))
        lp.append(rimpath([sh_t[0], sh_t[3]], 3, PAPER, .9))       # the edge facing the window
    lp.append(taper([pole_top, base], 6, 6, 6, INK))
    lp.append(rimpath([pole_top, base], 1.6, PAPER, .55 if not night else .25))
    lp.append(f'<ellipse cx="{f(base[0])}" cy="{f(base[1])}" rx="50" ry="10" fill="{INK}" filter="url(#brush)"/>')
    if night:   # the base sits in its own pool: lit top rim
        lp.append(rimpath([(base[0] - 46, base[1] - 2), (base[0], base[1] - 10), (base[0] + 46, base[1] - 2)], 2.4, PAPER, .9))
    mid.insert(_ci, "".join(lp))   # the lamp stands behind the near chair

    # dust in the day shaft only
    if not night:
        mid.append(haze(c, win_panes(), 120, r=(.5, 1.4), op=(.2, .55)))

    # ---------------- foreground: curtain on the right, in shadow
    cur = [(W - 120, 0), (W, 0), (W, H), (W - 70, H), (W - 96, 520), (W - 112, 260)]
    fg.append(mass(cur))
    fg.append(flicks(s, cur, 24, 92, 4, (40, 120), (1.4, 3), col="#3f3b35", op=(.5, 1)))
    fg.append(rimpath([(W - 118, 4), (W - 112, 260), (W - 96, 520), (W - 70, H)], 2.4, PAPER, .3))
    fg.append(s.grain(.2))

"""S11 Kitchen, noir (ch3). build(s).
ONE light: the window over the sink, a gray Saturday. The back wall is a dense tile grid (pen grid, art brief #4):
black grout on paper only where the window light lands, paper grout on black everywhere else.
Accent = amber, used once: the bourbon left in Richard's bottle.
Hotspots: kitchen_drawer (the junk drawer, pulled half open: receipt), bourbon, pill_bottle, moka_pot, fridge, window_kitchen."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from inkx import Cam, cr

VP = (528, 190)
OFF = 70
KS = 1.62
class CamUp(Cam):
    def __call__(self, X, Y, Z): return (self.vp[0] + KS * X / Z, self.vp[1] + KS * (Y + OFF) / Z)
C = CamUp(VP)
HX, HY, TY = 330, 160, -190
def BK(X, Y): return C(X, Y, 1)
def LW(Z, Y): return C(-HX, Y, Z)
def RW(Z, Y): return C(HX, Y, Z)
CT = 50           # counter top height (Y)
CZ = .80          # counter front (z); counter runs along the back wall z .80..1
WX0, WX1, WY0, WY1 = -120, 60, -150, -10

def tile_grid(s, poly_fn, u0, u1, v0, v1, du, dv, col, w, op=1):
    """grid of grout lines in wall coords (u along wall, v = Y), projected by poly_fn(u, v)"""
    o = []
    u = u0
    while u <= u1 + 1e-6:
        o.append(taper(seg(poly_fn(u, v0), poly_fn(u, v1), 8, .5), w, w, w, col, op))
        u += du
    v = v0
    while v <= v1 + 1e-6:
        o.append(taper(seg(poly_fn(u0, v), poly_fn(u1, v), 10, .5), w, w, w, col, op))
        v += dv
    return "".join(o)

def build(s):
    nk_defs(s, 51)
    ACC = s.ACC; random.seed(52)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')

    # ---------------- back wall tiles above the counter: paper grout on black
    tiles = [BK(-HX, -110), BK(HX, -110), BK(HX, CT), BK(-HX, CT)]
    bg.append(tile_grid(s, BK, -HX, HX, -110, CT, 16, 16, PAPER, 1.1, .75))
    # the window light spills on the tiles around/below the window: paper tiles with black grout
    spill = [BK(WX0 - 60, -10), BK(WX1 + 70, -10), BK(WX1 + 120, CT), BK(WX0 - 90, CT)]
    bg.append(clipg(s, spill, lit(tiles, r=False) + tile_grid(s, BK, -HX, HX, -110, CT, 16, 16, INK, 1.4)))
    bg.append(rim(BK(-HX, -112), BK(HX, -112), 2.2, PAPER, .8))
    # upper wall + cabinets: black, a few rims
    for x0, x1 in ((-HX, WX0 - 40), (WX1 + 40, HX)):
        q = [BK(x0, TY), BK(x1, TY), BK(x1, -122), BK(x0, -122)]
        bg.append(mass(q, r=False))
        mx = (x0 + x1) / 2
        bg.append(rim(BK(x0 + 6, -124), BK(x1 - 6, -124), 2, PAPER, .8))
        bg.append(rim(BK(mx, TY + 10), BK(mx, -130), 1.4, PAPER, .6))
        k = BK(mx - 8, -140); bg.append(f'<circle cx="{f(k[0])}" cy="{f(k[1])}" r="2.6" fill="{PAPER}"/>')
        k = BK(mx + 8, -140); bg.append(f'<circle cx="{f(k[0])}" cy="{f(k[1])}" r="2.6" fill="{PAPER}"/>')

    # ---------------- window over the sink (hs_window_kitchen): gray day, cross mullion, a bare tree
    wi = []
    wq = [BK(WX0, WY0), BK(WX1, WY0), BK(WX1, WY1), BK(WX0, WY1)]
    wi.append(mass([BK(WX0 - 12, WY0 - 12), BK(WX1 + 12, WY0 - 12), BK(WX1 + 12, WY1 + 14), BK(WX0 - 12, WY1 + 14)], r=False))
    wi.append(lit(wq, r=False))
    # gray day: dry horizontal scrape across the glass, the lake line, a tree
    wi.append(clipg(s, wq, streaks((BK(WX0, 0)[0], BK(0, WY0)[1], BK(WX1, 0)[0], BK(0, WY1)[1]), 40, 180, (20, 70), (.6, 1.4), INK, (.4, .8))))
    wi.append(clipg(s, wq, mass([BK(WX0, -46), BK(WX1, -50), BK(WX1, WY1), BK(WX0, WY1)], r=True)))   # far shore
    wi.append(clipg(s, wq, lit([BK(WX0, -40), BK(WX1, -44), BK(WX1, -36), BK(WX0, -32)], r=True)))     # lake line
    wi.append(clipg(s, wq, taper([BK(30, -46), BK(24, -90), BK(10, -126), BK(-6, -150)], 5, 3, 1, INK)))
    wi.append(clipg(s, wq, taper([BK(24, -90), BK(46, -118)], 3, 2, .6, INK)))
    wi.append(mass([BK((WX0 + WX1) / 2 - 3, WY0), BK((WX0 + WX1) / 2 + 3, WY0), BK((WX0 + WX1) / 2 + 3, WY1), BK((WX0 + WX1) / 2 - 3, WY1)], r=False))
    wi.append(mass([BK(WX0, -72), BK(WX1, -72), BK(WX1, -67), BK(WX0, -67)], r=False))
    # curtain: a short cafe curtain on a rod, black with a lit hem
    wi.append(taper([BK(WX0 - 18, -62), BK(WX1 + 18, -62)], 2.4, 2.4, 2.4, PAPER, .9))
    for side in (-1, 1):
        xa, xb = (WX0 - 14, WX0 + 22) if side < 0 else (WX1 - 22, WX1 + 14)
        cq = [BK(xa, -62), BK(xb, -62), BK(xb + (6 if side < 0 else -6), WY1 + 6), BK(xa, WY1 + 6)]
        wi.append(mass(cq))
        wi.append(rimpath([BK(xb, -60), BK(xb + (6 if side < 0 else -6), WY1 + 4)], 2.6, PAPER, 1))
    bg.append(hs("window_kitchen", "".join(wi)))

    # ---------------- counter along the back wall
    top = [BK(-HX, CT), BK(HX, CT), C(HX, CT, CZ), C(-HX, CT, CZ)]
    mid.append(mass(top, r=False))
    # window light on the counter: the pane cross laid down, skewed toward the camera
    def pane(x0, x1, z0, z1): return [C(x0, CT, z0), C(x1, CT, z0), C(x1 - 26, CT, z1), C(x0 - 26, CT, z1)]
    lx = [(WX0 - 4, (WX0 + WX1) / 2 - 6), ((WX0 + WX1) / 2 + 6, WX1 + 4)]
    for a, b in lx:
        mid.append(lit(pane(a, b, .985, .905), filt="brush"))
        mid.append(lit(pane(a - 8, b - 8, .89, .82), filt="dryA"))
    mid.append(rim(C(-HX, CT, CZ), C(HX, CT, CZ), 3.2, PAPER, 1))       # counter front edge
    # base cabinets / drawers below the counter (black, rims)
    front = [C(-HX, CT, CZ), C(HX, CT, CZ), C(HX, HY, CZ), C(-HX, HY, CZ)]
    mid.append(mass(front, r=False))
    for x in (-180, -100, 60, 140, 220):
        mid.append(rim(C(x, CT + 8, CZ), C(x, HY - 14, CZ), 1.3, PAPER, .55))
    for x0, x1 in ((-180, -100), (60, 140), (140, 220)):
        mid.append(rim(C(x0 + 4, CT + 28, CZ), C(x1 - 4, CT + 28, CZ), 1.3, PAPER, .55))
        p = C((x0 + x1) / 2, CT + 16, CZ); mid.append(f'<rect x="{f(p[0] - 8)}" y="{f(p[1])}" width="16" height="3.4" fill="{PAPER}" filter="url(#ink)"/>')
    mid.append(rim(C(-HX, HY - 12, CZ), C(HX, HY - 12, CZ), 1.4, PAPER, .5))   # toe kick
    # sink: a dark rectangle in the counter under the window, tap as a silhouette with a rim
    sk = [BK(WX0 + 6, CT), BK(WX1 - 6, CT), C(WX1 - 6, CT, CZ + .06), C(WX0 + 6, CT, CZ + .06)]
    mid.append(mass(sk, r=False))
    mid.append(rimpath([C(WX0 + 6, CT, CZ + .06), C(WX1 - 6, CT, CZ + .06)], 2.4, PAPER, 1))
    tp = [C(-30, CT, .97), C(-30, CT - 34, .97), C(-30, CT - 40, .95), C(-30, CT - 36, .92)]
    mid.append(taper(tp, 5, 4.5, 3.5, INK, 1)); mid.append(rimpath(tp, 1.6, PAPER, .9))
    # a drip hanging from the tap
    d = C(-30, CT - 30, .92); mid.append(f'<ellipse cx="{f(d[0])}" cy="{f(d[1] + 6)}" rx="1.6" ry="2.4" fill="{PAPER}"/>')

    # ---------------- the junk drawer (hs_kitchen_drawer): pulled out toward the camera, the one paper-bright box
    dr = []
    dx0, dx1 = -98, 58; dzf = .66                     # front of the pulled drawer
    yt = CT + 6; yb = CT + 34
    inner = [C(dx0 + 4, yt, CZ), C(dx1 - 4, yt, CZ), C(dx1 - 4, yt, dzf), C(dx0 + 4, yt, dzf)]
    sideL = [C(dx0, yt, CZ), C(dx0, yt, dzf), C(dx0, yb, dzf), C(dx0, yb, CZ)]
    face = [C(dx0, yt, dzf), C(dx1, yt, dzf), C(dx1, yb, dzf), C(dx0, yb, dzf)]
    dr.append(mass([C(dx0, yt, CZ), C(dx1, yt, CZ), C(dx1, yb, CZ), C(dx0, yb, CZ)], r=False))   # the hole it came out of
    dr.append(lit(inner, r=False, filt="dryA"))
    # contents: rubber bands, a ball of string, matches, receipts. Black shapes on the pale drawer bed.
    rng = random.Random(9)
    for k in range(9):
        x = rng.uniform(dx0 + 12, dx1 - 18); z = rng.uniform(dzf + .02, CZ - .02)
        a = C(x, yt, z); b = C(x + rng.uniform(10, 26), yt, z + rng.uniform(-.02, .02))
        dr.append(taper([a, b], 1.6, 3.4, 1.4, INK, 1))
    sc = C(dx0 + 30, yt, .74); dr.append(f'<ellipse cx="{f(sc[0])}" cy="{f(sc[1])}" rx="11" ry="6" fill="{INK}" filter="url(#brush)"/>')   # string ball
    dr.append(rimpath([(sc[0] - 8, sc[1] - 3), (sc[0], sc[1] - 6), (sc[0] + 8, sc[1] - 3)], 1.4, PAPER, .9))
    # the receipt: a curled thermal strip, sticking up a little (paper on black: inked outline)
    rc = [C(14, yt - 1, .70), C(36, yt - 1, .705), C(38, yt - 3, .74), C(16, yt - 4, .745)]
    dr.append(f'<path d="{cr(rc, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="1.8" filter="url(#ink)"/>')
    for k in range(3):
        a = lerp(rc[0], rc[3], .3 + k * .2); b = lerp(rc[1], rc[2], .3 + k * .2)
        dr.append(taper([lerp(a, b, .15), lerp(a, b, .7)], .5, 1, .5, INK, .9))
    dr.append(mass(sideL, r=False))
    dr.append(mass(face, r=False))
    dr.append(rim(C(dx0, yt, dzf), C(dx1, yt, dzf), 3, PAPER, 1))
    hp = C((dx0 + dx1) / 2, yt + 13, dzf)
    dr.append(f'<rect x="{f(hp[0] - 14)}" y="{f(hp[1])}" width="28" height="4.5" rx="2" fill="{PAPER}" filter="url(#ink)"/>')
    dr.append(rim(C(dx1, yt, dzf), C(dx1, yb, dzf), 1.8, PAPER, .8))
    props.append(hs("kitchen_drawer", "".join(dr)))

    # ---------------- bourbon (hs_bourbon): Richard's bottle, a third left: the accent. An upturned glass.
    bo = []
    bx, bz = 120, .9
    body = [C(bx - 13, CT, bz), C(bx - 14, CT - 56, bz), C(bx - 9, CT - 66, bz), C(bx - 4, CT - 70, bz), C(bx - 4, CT - 92, bz),
            C(bx + 4, CT - 92, bz), C(bx + 4, CT - 70, bz), C(bx + 9, CT - 66, bz), C(bx + 14, CT - 56, bz), C(bx + 13, CT, bz)]
    bo.append(f'<path d="{cr(body, True)}" fill="{INK}" stroke="{INK}" stroke-width="3" filter="url(#brush)"/>')
    liq = [C(bx - 12, CT - 2, bz), C(bx - 12.5, CT - 20, bz), C(bx + 12.5, CT - 21, bz), C(bx + 12, CT - 2, bz)]
    bo.append(poly_svg(liq, ACC, 1, "ink"))
    bo.append(lit([C(bx - 9, CT - 48, bz), C(bx + 9, CT - 48, bz), C(bx + 9, CT - 30, bz), C(bx - 9, CT - 30, bz)], r=False))   # label
    bo.append(taper([C(bx - 6, CT - 42, bz), C(bx + 6, CT - 42, bz)], .6, 1.2, .6, INK)); bo.append(taper([C(bx - 5, CT - 36, bz), C(bx + 4, CT - 36, bz)], .6, 1, .6, INK))
    bo.append(rimpath([C(bx - 10, CT - 62, bz), C(bx - 13, CT - 50, bz), C(bx - 12, CT - 24, bz)], 2.2, PAPER, 1))   # window side highlight
    gx = bx + 30
    gl = [C(gx - 9, CT, bz - .02), C(gx - 8, CT - 22, bz - .02), C(gx + 8, CT - 22, bz - .02), C(gx + 9, CT, bz - .02)]
    bo.append(f'<polygon points="{pts(gl)}" fill="none" stroke="{PAPER}" stroke-width="1.8" filter="url(#ink)"/>')
    bo.append(rimpath([C(gx - 6, CT - 3, bz - .02), C(gx - 6, CT - 19, bz - .02)], 1.8, PAPER, .9))
    props.append(hs("bourbon", "".join(bo)))

    # ---------------- pill bottle (hs_pill_bottle): Helen's, on its side, three tablets out (from the pencil refs)
    pb = []
    px, pz = -170, .9
    bot = [C(px - 18, CT - 4, pz), C(px + 10, CT - 4, pz), C(px + 10, CT - 22, pz), C(px - 18, CT - 22, pz)]
    pb.append(lit(bot, r=False, filt="ink"))
    pb.append(f'<polygon points="{pts(bot)}" fill="none" stroke="{INK}" stroke-width="2" filter="url(#ink)"/>')
    pb.append(mass([C(px - 26, CT - 2, pz), C(px - 18, CT - 2, pz), C(px - 18, CT - 24, pz), C(px - 26, CT - 24, pz)], r=False))   # cap end
    lb = [C(px - 12, CT - 8, pz), C(px + 4, CT - 8, pz), C(px + 4, CT - 18, pz), C(px - 12, CT - 18, pz)]
    pb.append(f'<polygon points="{pts(lb)}" fill="none" stroke="{INK}" stroke-width="1" filter="url(#ink)"/>')
    pb.append(taper([C(px - 10, CT - 13, pz), C(px + 2, CT - 13, pz)], .5, 1, .5, INK))
    for k, (dx, dz) in enumerate(((22, -.01), (32, -.025), (27, -.04))):
        c = C(px + dx, CT, pz + dz)
        pb.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1] - 2)}" rx="4.4" ry="2.6" fill="{PAPER}" stroke="{INK}" stroke-width="1.2" filter="url(#ink)"/>')
    props.append(hs("pill_bottle", "".join(pb)))

    # ---------------- stove on the right with the moka pot (hs_moka_pot): woodcut shapes
    mp = []
    mx, mz = 200, .88
    pot = [C(mx - 12, CT, mz), C(mx - 9, CT - 20, mz), C(mx - 13, CT - 24, mz), C(mx - 9, CT - 44, mz), C(mx + 9, CT - 44, mz), C(mx + 13, CT - 24, mz), C(mx + 9, CT - 20, mz), C(mx + 12, CT, mz)]
    mp.append(f'<polygon points="{pts(pot)}" fill="{INK}" stroke="{INK}" stroke-width="2" filter="url(#brush)"/>')
    mp.append(lit([C(mx - 9, CT - 2, mz), C(mx - 5, CT - 2, mz), C(mx - 4, CT - 19, mz), C(mx - 7, CT - 19, mz)], r=False))
    mp.append(lit([C(mx - 8, CT - 26, mz), C(mx - 4, CT - 26, mz), C(mx - 4, CT - 42, mz), C(mx - 6, CT - 42, mz)], r=False))
    mp.append(taper([C(mx + 12, CT - 36, mz), C(mx + 22, CT - 30, mz), C(mx + 20, CT - 14, mz)], 3, 3.4, 2.6, INK))
    mp.append(f'<polygon points="{pts([C(mx - 4, CT - 44, mz), C(mx + 4, CT - 44, mz), C(mx, CT - 50, mz)])}" fill="{INK}"/>')
    # burner grate: a black ring with a rim
    g = C(mx, CT, mz); mp.append(f'<ellipse cx="{f(g[0])}" cy="{f(g[1])}" rx="26" ry="5" fill="none" stroke="{PAPER}" stroke-width="1.4" opacity=".8"/>')
    props.append(hs("moka_pot", "".join(mp)))

    # ---------------- fridge on the left wall (hs_fridge): a tall rounded mass, rim on the window side, a calendar magnet note
    fr = []
    FX0, FX1, FZ = -330, -232, .86
    face = [C(FX0, -128, FZ), C(FX1, -128, FZ), C(FX1, HY, FZ), C(FX0, HY, FZ)]
    side = [C(FX1, -128, FZ), C(FX1, -128, 1), C(FX1, HY, 1), C(FX1, HY, FZ)]
    fr.append(mass(side, r=False)); fr.append(mass(face, r=False))
    fr.append(rim(C(FX1, -120, FZ), C(FX1, HY - 8, FZ), 2.8, PAPER, 1))      # window-side edge
    fr.append(rim(C(FX0 + 6, -128, FZ), C(FX1 - 6, -128, FZ), 2, PAPER, .8))
    fr.append(rim(C(FX0 + 4, -40, FZ), C(FX1 - 4, -40, FZ), 1.6, PAPER, .7))  # freezer split
    fr.append(taper([C(FX1 - 14, -30, FZ), C(FX1 - 14, 20, FZ)], 4, 4, 4, PAPER, .9))   # handle
    nt = [C(FX0 + 26, -100, FZ), C(FX0 + 58, -102, FZ), C(FX0 + 59, -66, FZ), C(FX0 + 27, -64, FZ)]
    fr.append(lit(nt, r=False)); fr.append(taper([C(FX0 + 31, -90, FZ), C(FX0 + 52, -91, FZ)], .6, 1.2, .6, INK)); fr.append(taper([C(FX0 + 31, -82, FZ), C(FX0 + 48, -83, FZ)], .6, 1.2, .6, INK))
    mg = C(FX0 + 42, -104, FZ); fr.append(f'<circle cx="{f(mg[0])}" cy="{f(mg[1])}" r="4" fill="{INK}" stroke="{PAPER}" stroke-width="1.2"/>')
    props.append(hs("fridge", "".join(fr)))

    # ---------------- floor: checkerboard linoleum, only the window's reach is visible
    flr = [C(-HX, HY, .3), C(HX, HY, .3), C(HX, HY, CZ), C(-HX, HY, CZ)]
    chk = []
    z = CZ
    i = 0
    while z > .32:
        z2 = z - .035
        for j, x in enumerate(range(-HX, HX, 40)):
            if (i + j) % 2 == 0: chk.append(f'<polygon points="{pts([C(x, HY, z), C(x + 40, HY, z), C(x + 40, HY, z2), C(x, HY, z2)])}"/>')
        z = z2; i += 1
    reach = [C(-150, HY, CZ), C(120, HY, CZ), C(60, HY, .5), C(-260, HY, .5)]
    bg.append(clipg(s, reach, f'<g fill="{PAPER}" filter="url(#dryB)">{"".join(chk)}</g>'))

    # ---------------- foreground: kitchen doorway jambs, a hanging lamp shade top right (off)
    fg.append(mass([(0, 0), (52, 0), (40, 420), (26, H), (0, H)]))
    fg.append(mass([(W, 0), (W - 48, 0), (W - 36, 400), (W - 18, H), (W, H)]))
    fg.append(rim((48, 10), (28, 780), 1.6, PAPER, .9))
    lamp = [(720, -6), (860, -6), (900, 70), (690, 70)]
    fg.append(mass(lamp)); fg.append(rimpath([(860, -6), (900, 70), (880, 74)], 3.4, PAPER, 1))
    fg.append(drag((692, 70), (898, 70), 90, 10, (3, 8), (1, 2.4), INK))
    fg.append(speck((200, 120, 700, 500), 30, (.5, 1.3), PAPER, (.3, .7)))

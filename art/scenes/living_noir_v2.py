"""S03 Living room, noir pass (v2). build(s, night=False).
A wider, shallower room than v1 (back wall is big, so it reads as a room, not a corridor).
Day: shuttered window on the back wall throws slat stripes across rug, table and floor.
Night: window dead; one floor lamp (accent) lights the left half and throws hard furniture shadows on the back wall."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from inkx import Cam

VP = (540, 330)
C = Cam(VP)
HX, HY, TY = 270, 150, -175     # half width, floor Y, ceiling Y
def LW(Z, Y): return C(-HX, Y, Z)
def RW(Z, Y): return C(HX, Y, Z)
def fq(x0, x1, z0, z1, y=HY): return [C(x0, y, z1), C(x1, y, z1), C(x1, y, z0), C(x0, y, z0)]

LAMPC = C(-215, -112, .48)
def build(s, night=False):
    nk_defs(s, 23)
    ACC = s.ACC; random.seed(31)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    back = [C(-HX, TY, 1), C(HX, TY, 1), C(HX, HY, 1), C(-HX, HY, 1)]

    # ---------------- light planes first (everything else is black on top)
    wx0, wx1, wy0, wy1 = 40, 190, -140, 20
    winq = [C(wx0, wy0, 1), C(wx1, wy0, 1), C(wx1, wy1, 1), C(wx0, wy1, 1)]
    LX, LZ = -215, .48
    if not night:
        # window: white with black shutter slats (light source)
        bg.append(lit(winq))
        for q in bands(winq[0], winq[3], winq[2], winq[1], 11, .38, .15, .3): bg.append(mass(q, r=False))
        bg.append(mass([C(113, wy0, 1), C(117, wy0, 1), C(117, wy1, 1), C(113, wy1, 1)], r=False))
        # slat light on the floor: horizontal bands, spreading toward camera
        A, B, Cc, D = C(-10, HY, .93), C(-190, HY, .36), C(380, HY, .36), C(200, HY, .93)
        pool_bands = bands(A, B, Cc, D, 10, .52, .12, .15)
        for q in pool_bands: bg.append(lit(q))
        # paler slab on back wall under the window (light bounce) cut by the sofa later
        bg.append(flicks(s, [C(-HX, TY, 1), C(HX, TY, 1), C(HX, HY, 1), C(-HX, HY, 1)], 40, 90, 4, (16, 50), (.8, 1.6), light=C(110, -60, 1), fall=140, op=(.3, .7)))
    else:
        # dead window: black, moonlight only on the slat edges
        bg.append(mass(winq, r=False))
        for q in bands(winq[0], winq[3], winq[2], winq[1], 11, .1, .2, .3): bg.append(lit(q, op=.35, r=False))
        # lamp light: a hard circle of reach around the shade, on back wall, left wall and floor
        lc = LAMPC
        circ = [(lc[0] + math.cos(a) * 520, lc[1] + math.sin(a) * 520) for a in [i / 60 * 6.283 for i in range(60)]]
        lwall = [LW(.42, TY), LW(1, TY), LW(1, HY), LW(.42, HY)]
        bg.append(clipg(s, back, clipg(s, circ, lit(back, r=False))))
        bg.append(clipg(s, lwall, clipg(s, circ, lit(lwall, r=False))))
        pool = [(lc[0] + math.cos(a) * 470, 640 + math.sin(a) * 150) for a in [i / 40 * 6.283 for i in range(40)]]
        flr = [C(-HX, HY, 1), C(HX, HY, 1), (W, H), (0, H)]
        bg.append(clipg(s, flr, lit(pool)))
        # hard-edged ring where the light dies (dry brush)
        bg.append(clipg(s, back, f'<path d="M{f(lc[0] + 520)},{f(lc[1])} A520,520 0 0 1 {f(lc[0])},{f(lc[1] + 520)}" stroke="{PAPER}" stroke-width="10" fill="none" filter="url(#dry)"/>'))
        pool_bands = []

    # ---------------- bookshelf on the right wall (mass, a few lit spines)
    bs = [RW(.68, -160), RW(.98, -160), RW(.98, HY), RW(.68, HY)]
    bg.append(mass(bs, r=False))
    for zz in (.70, .78, .86, .94):
        pass
    for sy in (-150, -85, -20, 45, 110):
        bg.append(rim(RW(.69, sy), RW(.97, sy), 2.2, PAPER, .7 if not night else .35))
        if not night:
            z = .70
            while z < .96:
                w = random.uniform(.006, .012); hgt = random.uniform(40, 58)
                if random.random() < .45:
                    bg.append(lit([RW(z, sy - hgt), RW(z + w, sy - hgt), RW(z + w, sy - 2), RW(z, sy - 2)], r=False, filt="ink"))
                z += w + random.uniform(.002, .012)

    # ---------------- door to the hall (hs_door_hall) on the left wall near the corner
    dz0, dz1 = .80, .985
    dr = []
    dr.append(mass([LW(dz0 - .02, -150), LW(dz1 + .01, -150), LW(dz1 + .01, HY), LW(dz0 - .02, HY)], r=False))
    # ajar: a sliver of hall light down the hinge side, and a wedge on the floor
    gap = [LW(dz1 - .02, -138), LW(dz1, -138), LW(dz1, HY), LW(dz1 - .02, HY)]
    # v4: the hall beyond is dark (one source only: the back window) -> no light in the door gap
    dr.append(rim(LW(dz0, -140), LW(dz0, HY - 4), 2.6, PAPER, .8 if not night else 1))
    kn = LW(dz0 + .03, 10); dr.append(f'<circle cx="{f(kn[0])}" cy="{f(kn[1])}" r="4.5" fill="{PAPER}" filter="url(#ink)"/>')
    props.append(G("hs_door_hall", "".join(dr)))

    # ---------------- rug: black, the stripes print onto it as halftone
    rug = fq(-200, 230, .50, .95)
    mid.append(mass(rug))
    if pool_bands:
        mid.append(clipg(s, rug, "".join(clipg(s, q, s.dots(q, 6, 2.1, PAPER, 25, 1)) for q in pool_bands)))
    else:
        mid.append(clipg(s, rug, clipg(s, pool, s.dots(pool, 6, 2.1, PAPER, 25, 1))))
    mid.append(rimpath([C(-200, HY, .5), C(230, HY, .5)], 2.4, PAPER, .7))
    # hard cast shadows of the table and the right chair on the floor
    if not night:   # window behind: shadows fall toward the camera
        mid.append(mass([C(-105, HY, .57), C(115, HY, .57), C(150, HY, .43), C(-90, HY, .43)]))
        mid.append(mass([C(150, HY, .60), C(270, HY, .60), C(330, HY, .44), C(190, HY, .44)]))
    else:           # lamp at left: shadows fall to the right
        mid.append(mass([C(-105, HY, .74), C(-105, HY, .56), C(115, HY, .56), C(330, HY, .66), C(330, HY, .86), C(60, HY, .86)]))
    for i in range(-10, 12):
        a = C(i * 20, HY, .5); mid.append(taper([a, (a[0] + random.uniform(-2, 2), a[1] + 12)], 1.6, 1.2, .3, PAPER, .5))

    # ---------------- sofa against the back wall: silhouette, rim on the top edge
    sf = []
    sx0, sx1 = -200, 60
    sofa = [C(sx0, 30, .96), C(sx0 + 10, 10, .97), C(sx1 - 10, 10, .97), C(sx1, 30, .96), C(sx1 + 12, 40, .9), C(sx1 + 12, HY, .9),
            C(sx0 - 12, HY, .9), C(sx0 - 12, 40, .9)]
    if night:   # hard cast shadow of the sofa on the lit back wall (lamp is low-left, shadow thrown up-right)
        bg.append(mass([(LAMPC[0] + (x - LAMPC[0]) * 1.12, LAMPC[1] + (y - LAMPC[1]) * 1.12) for x, y in sofa]))
    sf.append(mass(sofa))
    sf.append(rimpath([C(sx0, 30, .96), C(sx0 + 10, 10, .97), C(sx1 - 10, 10, .97), C(sx1, 30, .96)], 3, PAPER, .9))
    sf.append(flicks(s, sofa, 26, 90, 12, (8, 22), (1, 2.2), light=C(sx1, 20, .95), fall=90, op=(.4, .9)))
    mid.append(G("sofa", "".join(sf)))

    # ---------------- sheeted chairs: big black masses, folds as scratches, lit flank
    def chair(gid, x0, x1, z0, z1, lit_left, top=40):
        o = []; xm = (x0 + x1) / 2
        sil = [C(x0, HY, z0), C(x0 - 6, 80, z0), C(x0 + 4, top + 10, z0), C(x0 + 14, top - 40, z1), C(xm, top - 52, z1), C(x1 - 14, top - 42, z1),
               C(x1 - 4, top + 8, z0), C(x1 + 6, 82, z0), C(x1, HY, z0), C(xm + 30, HY + 4, z0), C(xm - 20, HY + 2, z0)]
        if night:
            # hard cast shadow of the chair on the floor, away from the lamp
            o.append(mass([C(x0, HY, z0), C(x1, HY, z0), C(x1 + 160, HY, z1 + .1), C(x0 + 120, HY, z1 + .14)]))
        o.append(mass(sil))
        # the dust sheet's top catches the light: a white cap with a ragged lower edge, folds cut in black
        if not night or lit_left:
            nk = 13
            capy = [top + (64 if k % 2 else 14) + random.uniform(-8, 8) for k in range(nk)]
            cap = [C(x0 + 14, top - 40, z1), C(xm, top - 52, z1), C(x1 - 14, top - 42, z1), C(x1 - 4, top + 8, z0)] + \
                  [C(x1 - 4 - (x1 - x0 - 8) * k / (nk - 1), capy[k], z0) for k in range(nk)] + [C(x0 + 4, top + 10, z0)]
            o.append(clipg(s, sil, lit(cap)))
            # fold shadows: long black tapered drags rising from each dip of the hem
            for k in range(1, nk, 2):
                xa = x1 - 4 - (x1 - x0 - 8) * k / (nk - 1)
                p0 = C(xa, capy[k] + 4, z0); p1 = C(xa + random.uniform(-6, 6), top - 30, (z0 + z1) / 2)
                o.append(clipg(s, sil, taper([p0, ((p0[0] + p1[0]) / 2 + 3, (p0[1] + p1[1]) / 2), p1], 7, 4, .3, INK)))
        # folds: long white scratches dropping from the top, denser toward the light
        lx = x0 if lit_left else x1
        o.append(flicks(s, sil, 34, 92, 6, (20, 60), (1.4, 3), light=C(lx, 40, z0), fall=110, op=(.5, 1)))
        side = [C(x0 + 14, top - 40, z1), C(x0 + 4, top + 10, z0), C(x0 - 6, 80, z0), C(x0, HY, z0)] if lit_left else \
               [C(x1 - 14, top - 42, z1), C(x1 - 4, top + 8, z0), C(x1 + 6, 82, z0), C(x1, HY, z0)]
        o.append(rimpath(side, 4, PAPER, 1))
        o.append(rimpath([C(x0 + 14, top - 40, z1), C(xm, top - 52, z1), C(x1 - 14, top - 42, z1)], 3, PAPER, .9))
        mid.append(G(gid, "".join(o)))
    if night:
        chair("chair_sheet_r", 150, 270, .58, .72, True)
        chair("chair_sheet_l", -300, -150, .40, .52, False)
    else:
        chair("chair_sheet_l", -300, -150, .40, .52, False)
        chair("chair_sheet_r", 150, 270, .58, .72, True)

    # ---------------- coffee table + box + deck (hs_coffee_table_desk)
    tb = []
    tx0, tx1, tz0, tz1, ty = -105, 115, .56, .74, 95
    top = [C(tx0, ty, tz1), C(tx1, ty, tz1), C(tx1, ty, tz0), C(tx0, ty, tz0)]
    apron = [C(tx0, ty, tz0), C(tx1, ty, tz0), C(tx1, ty + 9, tz0), C(tx0, ty + 9, tz0)]
    tb.append(mass(top + [], r=False)); tb.append(mass(apron, r=False))
    for (lx, lz) in ((tx0 + 4, tz0), (tx1 - 12, tz0), (tx0 + 6, tz1 - .02), (tx1 - 14, tz1 - .02)):
        tb.append(mass([C(lx, ty, lz), C(lx + 8, ty, lz), C(lx + 8, HY, lz), C(lx, HY, lz)], r=False))
    # light on the table top
    if not night:
        tbands = bands(C(-10, ty, .80), C(-190, ty, .36), C(380, ty, .36), C(200, ty, .80), 9, .52, .12, .15)
        tb.append("".join(lit(clip_convex(q, top), r=False) for q in tbands if len(clip_convex(q, top)) >= 3))
    else:
        tb.append(clipg(s, top, lit([C(tx0, ty, tz1), C(20, ty, tz1), C(-20, ty, tz0), C(tx0, ty, tz0)])))
    tb.append(rim(C(tx0, ty, tz0), C(tx1, ty, tz0), 3, PAPER, .9))
    # banker's box: lit face, black shadow side
    bx0, bx1, bz0, bz1, bt = -72, -8, .60, .70, ty - 48
    bb = []
    if night:
        bsil = [C(bx0, bt, bz1), C(bx1, bt, bz1), C(bx1, ty, bz1), C(bx0, ty, bz1)]
        pass
    fA, fB, fC, fD = C(bx0, bt, bz0), C(bx1, bt, bz0), C(bx1, ty, bz0), C(bx0, ty, bz0)
    bb.append(lit([C(bx0, bt, bz1), C(bx1, bt, bz1), C(bx1, bt, bz0), C(bx0, bt, bz0)], r=False))
    bb.append(mass([fA, fB, fC, fD], r=False))
    bb.append(rimpath([fA, fB], 2.4, PAPER))
    bb.append(mass([C(bx1, bt, bz0), C(bx1, bt, bz1), C(bx1, ty, bz1), C(bx1, ty, bz0)], r=False))
    def fp(u, v): return (fA[0] + (fB[0] - fA[0]) * u + (fD[0] - fA[0]) * v, fA[1] + (fB[1] - fA[1]) * u + (fD[1] - fA[1]) * v)
    bb.append(taper([fp(0, .22), fp(1, .22)], 1.2, 1.2, 1.2, PAPER))
    for u in (.08, .92):
        h_ = fp(u, .12); bb.append(f'<ellipse cx="{f(h_[0])}" cy="{f(h_[1])}" rx="4" ry="2.2" fill="none" stroke="{PAPER}" stroke-width="1.2"/>')
    lab = [fp(.3, .45), fp(.7, .45), fp(.7, .8), fp(.3, .8)]
    bb.append(f'<polygon points="{pts(lab)}" fill="none" stroke="{PAPER}" stroke-width="1.4" filter="url(#ink)"/>')
    bb.append(taper([fp(.36, .6), fp(.64, .6)], 1.2, 1.2, 1.2, PAPER)); bb.append(taper([fp(.36, .68), fp(.54, .68)], 1.2, 1.2, 1.2, PAPER))
    # Dana's note on the lid
    nt = [C(-60, bt, .615), C(-34, bt, .612), C(-32, bt, .66), C(-58, bt, .665)]
    bb.append(mass([(x + 1.5, y + 1.5) for x, y in nt], r=False, filt="ink"))
    for k in range(4): bb.append(taper([C(-56, bt, .622 + .01 * k), C(-37, bt, .62 + .01 * k)], 1, 1, 1, INK, .85))
    tb.append(G("obj_banker_box", "".join(bb)))
    # cassette deck
    dk = []
    dx0, dx1, dz0, dz1, dt = 10, 74, .60, .69, ty - 20
    a_, b_, c_, d_ = C(dx0, dt, dz0), C(dx1, dt, dz0), C(dx1, ty, dz0), C(dx0, ty, dz0)
    dk.append(lit([C(dx0, dt, dz1), C(dx1, dt, dz1), C(dx1, dt, dz0), C(dx0, dt, dz0)], r=False))
    dk.append(mass([a_, b_, c_, d_], r=False))
    dk.append(rimpath([a_, b_], 2.2, PAPER))
    dk.append(mass([C(dx1, dt, dz0), C(dx1, dt, dz1), C(dx1, ty, dz1), C(dx1, ty, dz0)], r=False))
    def dp(u, v): return (a_[0] + (b_[0] - a_[0]) * u + (d_[0] - a_[0]) * v, a_[1] + (b_[1] - a_[1]) * u + (d_[1] - a_[1]) * v)
    for i in range(5): dk.append(taper([dp(.06, .16 + i * .12), dp(.36, .16 + i * .12)], 1.0, 1.0, 1.0, PAPER))
    dk.append(mass([dp(.46, .14), dp(.62, .14), dp(.62, .38), dp(.46, .38)], r=False, filt="ink"))
    for i in range(5):
        dk.append(poly_svg([dp(.42 + i * .1, .58), dp(.49 + i * .1, .58), dp(.49 + i * .1, .86), dp(.42 + i * .1, .86)], ACC if (i == 1 and not night) else INK, 1, "ink"))
    # cassette door on top: black window, label in accent (day) / paper (night)
    tp = [C(dx0 + 6, dt, dz0 + .012), C(dx1 - 6, dt, dz0 + .012), C(dx1 - 6, dt, dz1 - .014), C(dx0 + 6, dt, dz1 - .014)]
    dk.append(mass(tp, r=False, filt="ink"))
    lb = [C(dx0 + 16, dt, dz0 + .025), C(dx1 - 16, dt, dz0 + .025), C(dx1 - 16, dt, dz0 + .05), C(dx0 + 16, dt, dz0 + .05)]
    dk.append(poly_svg(lb, ACC, 1, "ink"))
    for xr in (dx0 + 20, dx1 - 20):
        c0 = C(xr, dt, dz0 + .065); dk.append(f'<ellipse cx="{f(c0[0])}" cy="{f(c0[1])}" rx="5" ry="2" fill="none" stroke="{PAPER}" stroke-width="1.4"/>')
    h0 = C(dx0 + 4, dt, dz1 - .01); h1 = C(dx1 - 4, dt, dz1 - .01)
    dk.append(f'<path d="M{f(h0[0])},{f(h0[1])} Q{f((h0[0] + h1[0]) / 2)},{f(h0[1] - 30)} {f(h1[0])},{f(h1[1])}" fill="none" stroke="{INK}" stroke-width="5" filter="url(#ink)"/>')
    dk.append(f'<path d="M{f(h0[0])},{f(h0[1])} Q{f((h0[0] + h1[0]) / 2)},{f(h0[1] - 30)} {f(h1[0])},{f(h1[1])}" fill="none" stroke="{PAPER}" stroke-width="1.8" filter="url(#ink)"/>')
    cp = C(dx1, dt + 10, dz0 + .02)
    dk.append(f'<path d="M{f(cp[0])},{f(cp[1])} c20,-2 28,10 18,16 c-10,6 -26,-2 -18,-12 c8,-8 30,0 22,12" stroke="{PAPER}" stroke-width="2.2" fill="none" filter="url(#ink)"/>')
    tb.append(G("obj_cassette_deck", "".join(dk)))
    props.append(G("hs_coffee_table_desk", "".join(tb)))

    # ---------------- floor lamp (left, near camera)
    lp = []
    base = C(LX, HY, LZ); pole_top = C(LX, -112, LZ)
    sh_t = [C(LX - 30, -175, LZ), C(LX + 30, -175, LZ), C(LX + 48, -112, LZ), C(LX - 48, -112, LZ)]
    if night:
        lp.append(poly_svg(sh_t, ACC, 1, "brush"))
        lp.append(flicks(s, sh_t, 18, 80, 6, (14, 30), (1.2, 2.4), col=INK, op=(.4, .8)))
        lp.append(lit([sh_t[3], sh_t[2], (sh_t[2][0] - 6, sh_t[2][1] + 7), (sh_t[3][0] + 6, sh_t[3][1] + 7)], r=False))
        # under the shade: the bulb, white hot
        lp.append(f'<ellipse cx="{f(LAMPC[0])}" cy="{f(LAMPC[1] + 6)}" rx="16" ry="9" fill="{PAPER}" filter="url(#brush)"/>')
    else:
        lp.append(mass(sh_t, r=False))
        lp.append(rimpath([sh_t[1], sh_t[2]], 3, PAPER, .9))
    lp.append(taper([pole_top, base], 5, 5, 5, INK)); lp.append(rimpath([pole_top, base], 1.6, PAPER, .6 if not night else 1))
    lp.append(f'<ellipse cx="{f(base[0])}" cy="{f(base[1])}" rx="42" ry="9" fill="{INK}" filter="url(#brush)"/>')
    lp.append(rimpath([(base[0] - 40, base[1] - 2), (base[0], base[1] - 9), (base[0] + 40, base[1] - 2)], 2.2, PAPER, .8))
    fg.append("".join(lp))

    # ---------------- foreground: curtain on the right, ceiling edge
    cur = [(W - 120, 0), (W, 0), (W, H), (W - 70, H), (W - 96, 520), (W - 112, 260)]
    fg.append(mass(cur))
    fg.append(flicks(s, cur, 30, 92, 4, (40, 120), (1.6, 3.4), light=(W - 110, 300), fall=120, op=(.5, 1)))
    fg.append(rimpath([(W - 118, 4), (W - 112, 260), (W - 96, 520), (W - 70, H)], 3.4, PAPER, .9))
    fg.append(speck((260, 150, 820, 700), 36, (.6, 1.6), PAPER, (.2, .6)))
    fg.append(s.grain(.2))

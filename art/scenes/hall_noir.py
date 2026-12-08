"""S02 Hall, noir pass (v3 lighting). build(s, machine_on=False).
ONE light: the glazed front door behind the camera (low sun). lightcast ray-marches it through the six panes, so the
pane pattern on the floor, the lit console / answering machine / phone and every cast shadow agree. The living-room
doorway, the curtained landing window and the study door stay unlit; only dry bounce rims define them."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from inkx import Cam
from lightcast import Room, Box, Directional, Caster, cast, render, haze, pick

C = Cam()
def LW(Z, Y): return C(-110, Y, Z)
def RW(Z, Y): return C(110, Y, Z)
K = 1 / 400.0
ZN = .185

def hall_caster():
    steps = 8; z0 = .66; dz = (1 - z0) / steps; rise = 15.5
    boxes = [Box("console", -110, -72, 35, 61, .20, .43), Box("leg", -77, -72, 61, 120, .204, .22), Box("leg", -77, -72, 61, 120, .41, .426),
             Box("shelf", -106, -75, 96, 101, .21, .42), Box("machine", -102, -70, 20, 35, .232, .305), Box("phone", -100, -76, 24, 35, .335, .415)]
    for i in range(steps): boxes.append(Box(f"step{i}", -110, 70, 120 - rise * (i + 1), 121, z0 + dz * i, 1.01))
    for i in range(steps * 2 + 1):
        zz = z0 + dz * i / 2; yy = 120 - rise * i / 2; boxes.append(Box("bal", 67, 73, yy - 82, yy, zz - .004, zz + .004))
    boxes.append(Box("raincoat", 86, 110, -48, 84, .225, .325)); boxes.append(Box("overcoat", 86, 110, -48, 100, .33, .44))
    boxes.append(Box("rug", -42, 42, 119, 121, .3, .62))
    holes = [("living", lambda p: p[0] < -110 and .47 <= p[2] <= .65 and p[1] > -82), ("kitchen", lambda p: p[2] > 1 and 76 <= p[0] <= 106)]
    return Caster(C, Room(-110, 110, -120, 120, -1, 1, holes), boxes, Directional((-70, 250, 1.0)), zscale=600, tmax=3)

def door_panes(x0=-104, x1=96, z=.02):
    """the glazed front door behind the camera: 2 x 3 panes = the ONE light source of the hall"""
    ps = []; cw = (x1 - x0 - 15) / 2; rows = [(-150, -112), (-105, -66), (-61, -22), (-17, 22), (27, 62)]   # v4: + fanlight row
    for c in range(2):
        xa = x0 + 5 + c * (cw + 5); xb = xa + cw
        for (ya, yb) in rows: ps.append([(xa, ya, z), (xb, ya, z), (xb, yb, z), (xa, yb, z)])
    return ps

def coat(map_, hw, h, rng, body_col, rim_col, flick_col, s, lit_side=-1, accent_edge=None, stripes=(), scol=PAPER):
    r = lambda a: rng.uniform(-a, a)
    R = [(5, 1), (12, 5 + r(1)), (hw * .86, 12 + r(1)), (hw, 22), (hw * 1.07, 56 + r(3)), (hw * 1.03, 96 + r(3)),
         (hw, 104 + r(2)), (hw * .74, 105 + r(2)), (hw * .72, 72), (hw * .64, 66), (hw * .72, h * .78), (hw * .88 + r(2), h - 2), (hw * .5, h + 2 + r(2)), (0, h - 1)]
    Lh = [(-x * (1 + rng.uniform(-.04, .04)), y + rng.uniform(-3, 3)) for x, y in R[::-1]][1:]
    outline = [map_(x, y) for x, y in R + Lh]
    o = [f'<polygon points="{pts(outline)}" fill="{INK}" stroke="{INK}" stroke-width="9" stroke-linejoin="round" filter="url(#brush)"/>', poly_svg(outline, body_col, 1, "brush")]
    # lit side: a ragged band of colour/paper along one flank (light from the hall centre)
    side = [map_(lit_side * hw * k, y) for k, y in ((1.0, 22), (1.07, 56), (1.03, 96), (.72, 72), (.72, h * .78), (.88, h - 2))]
    inner = [map_(lit_side * hw * k, y) for k, y in ((.62, 26), (.7, 56), (.78, 92), (.5, 74), (.5, h * .78), (.62, h - 4))]
    # the blind stripes from the doorway fall across the coat too, bent by the folds
    half = [map_(lit_side * hw * 1.3, -10), map_(lit_side * 2, -10), map_(lit_side * 6, h * .5), map_(lit_side * -2, h + 10), map_(lit_side * hw * 1.3, h + 10)]
    sb = []
    for q in stripes:
        bent = [(x + 7 + math.sin(y / 31.0 + x) * 2.5, y) for x, y in rag(q, 18, 2)]
        sb.append(poly_svg(bent, scol, 1, "dry" if scol == PAPER else "brush"))
    if sb: o.append(clipg(s, outline, clipg(s, half, "".join(sb))))
    if accent_edge:
        band = [map_(lit_side * hw * .9, 18), map_(lit_side * hw * 1.07, 56), map_(lit_side * hw * 1.0, 100),
                map_(lit_side * hw * .72, 104), map_(lit_side * hw * .78, h * .8), map_(lit_side * hw * .88, h - 2),
                map_(lit_side * hw * .7, h), map_(lit_side * hw * .62, h * .7), map_(lit_side * hw * .8, 60), map_(lit_side * hw * .78, 24)]
        o.append(clipg(s, outline, poly_svg(band, accent_edge, 1, "brush")))
        o.append(clipg(s, outline, drag(map_(lit_side * hw * .5, 30), map_(lit_side * hw * .45, h), 180 if lit_side < 0 else 0, 14, (6, 16), (2, 4))))
    # rim along the lit flank
    o.append(rimpath([map_(lit_side * hw * .86, 12), map_(lit_side * hw, 22), map_(lit_side * hw * 1.07, 56), map_(lit_side * hw * 1.03, 96)], 3.2, rim_col))
    o.append(rimpath([map_(lit_side * hw * .72, 76), map_(lit_side * hw * .76, h * .6), map_(lit_side * hw * .88, h - 2)], 2.6, rim_col, .9))
    # fold scratches
    o.append(flicks(s, outline, 22, 90, 8, (12, 34), (1, 2.2), light=map_(lit_side * hw * .8, 50), fall=34, col=flick_col, op=(.5, .9)))
    # collar
    o.append(rimpath([map_(-9, 3), map_(-3, 26), map_(0, 34)], 2.4, rim_col, .8))
    return "".join(o)

def build(s, machine_on=False):
    nk_defs(s, 11)
    ACC = s.ACC
    random.seed(21)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    s.defs.append(f'<radialGradient id="ledglow"><stop offset="0" stop-color="{ACC}" stop-opacity=".9"/><stop offset=".3" stop-color="{ACC}" stop-opacity=".35"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>')
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')

    # ---------------- ONE light: the glazed front door behind the camera (low morning sun, down and a little left)
    c = hall_caster(); res = cast(c, door_panes(), n=12, depth=4)
    NEAR, FAR = 230, 520
    # back wall: landing window with the curtain drawn -> a black shape, only the curtain edge catches nothing
    win = [C(-42, -112, 1), C(42, -112, 1), C(42, -50, 1), C(-42, -50, 1)]
    bg.append(mass(win, r=False))
    for k in range(5):
        x = -36 + k * 17
        bg.append(taper([C(x, -112, 1), C(x + 2, -50, 1)], 1.2, 1.4, 1.2, INK, 1))
    bg.append(rim(C(-46, -114, 1), C(46, -114, 1), 2, "#3a3631", 1))
    # floor: the door's six panes laid on the boards; crisp near the door, dry as it travels
    bg.append(render(res.get("floor", []), NEAR, FAR))
    bg.append(render(res.get("lwall", []), 0, 420))   # grazing on the wall: dry, never a hard slab
    # board seams inside the light only (black hairlines)
    flr_lit = res.get("floor", [])
    seams = "".join(taper([C(x, 120, .22), C(x + .5, 120, .66)], 1.0, 1.3, .6, INK, .8) for x in range(-100, 110, 22))
    if flr_lit:
        cid = f"fl{len(s.defs)}"
        s.defs.append(f'<clipPath id="{cid}"><path d="{"".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in q) + "Z" for q, t in flr_lit)}"/></clipPath>')
        bg.append(f'<g clip-path="url(#{cid})">{seams}</g>')
    # chair rails: thin paper rims along both walls (the door light grazes them)
    bg.append(rim(LW(.2, 40), LW(.47, 40), 2.2, PAPER, 1)); bg.append(rim(LW(.65, 40), LW(.95, 40), 1.4, PAPER, 1))
    bg.append(rim(RW(.2, 40), RW(.68, 40), 2.2, PAPER, 1))
    bg.append(rim(RW(.2, 118), RW(.95, 118), 1.8, PAPER, 1))   # skirting edge
    # ceiling: one hairline crack, barely there
    bg.append(taper(seg(C(-60, -120, .3), C(30, -120, .55), 9, 6), .4, 1.6, .2, "#3a3631", 1))
    # bounce from the floor patch: the lowest riser fronts catch a dry glint, nothing else on the stairs
    dz0, dz1 = .47, .65

    # ---------------- stairs (hs_stairs): treads catch the window light, risers black, baluster shadows
    st = []
    steps = 8; z0 = .66; dz = (1 - z0) / steps; rise = 15.5; xl, xr = -110, 70
    st.append(mass([C(xl, 120, z0), C(xr, 120, z0), C(xr, 120 - rise * steps, 1), C(xl, 120 - rise * steps, 1)], r=False))
    for i in range(steps - 1, -1, -1):
        zf = z0 + dz * i; zb = zf + dz; yt = 120 - rise * (i + 1)
        # the sun never reaches the stairs: treads are near-black, nosings catch a dry bounce from the floor patch
        if yt > 0:
            tread = [C(xl, yt, zf), C(xr, yt, zf), C(xr, yt, zb), C(xl, yt, zb)]
            st.append(mass(tread, r=False))
        st.append(rim(C(xl + 20, yt, zf), C(xr - 4, yt, zf), max(1.2, 2.8 - i * .22), PAPER, 1))
    # v4: the door light now climbs the far stairs (treads + riser faces from the cast)
    st.append(render(pick(res, "step"), NEAR, FAR + 120))
    # creak on third step: a black split in the tread
    zf3 = z0 + dz * 2; yt3 = 120 - rise * 3
    st.append(taper(seg(C(-40, yt3, zf3 + dz * .2), C(20, yt3, zf3 + dz * .8), 6, 1.5), .5, 2.6, .3, INK))
    # banister: silhouette rail + balusters against the lit back, rim on top
    rh = 82
    rail = [C(xr, 120 - rise * i - rh, z0 + dz * i) for i in range(steps + 1)]
    for i in range(steps * 2 + 1):
        zz = z0 + dz * i / 2; yy = 120 - rise * i / 2
        st.append(taper([C(xr, yy, zz), C(xr, yy - rh, zz)], 3.4, 3.4, 3.4, INK, 1))
    st.append(taper(rail, 8, 8, 6, INK, 1))
    st.append(rimpath(rail[:4], 2.2, PAPER, .7))
    st.append(mass([C(xr - 6, 120 - rh - 14, z0), C(xr + 6, 120 - rh - 14, z0), C(xr + 6, 124, z0), C(xr - 6, 124, z0)], r=False))
    p = C(xr, 120 - rh - 18, z0)
    st.append(f'<ellipse cx="{f(p[0])}" cy="{f(p[1])}" rx="8" ry="7" fill="{INK}" filter="url(#brush)"/>')
    st.append(rim((p[0] - 6, p[1] - 4), (p[0] + 6, p[1] - 5), 2.4))
    st.append(rim(C(xr - 6, 120 - rh - 10, z0), C(xr - 6, 120, z0), 2.6, PAPER, .9))
    props.append(G("hs_stairs", "".join(st)))

    # ---------------- living-room doorway (hs_door_living): an unlit opening; the sheeted chair is a grey ghost of a shape
    ob = []
    dop = [LW(dz0, -82), LW(dz1, -82), LW(dz1, 120), LW(dz0, 120)]
    ob.append(mass(dop, r=False))
    sheet = [LW(dz0 + .02, 120), LW(dz0 + .03, 66), LW(dz0 + .06, 46), LW(dz0 + .1, 44), LW(dz0 + .13, 62), LW(dz0 + .14, 120)]
    ob.append(rimpath([LW(dz0 + .03, 66), LW(dz0 + .06, 46), LW(dz0 + .1, 44), LW(dz0 + .13, 62), LW(dz0 + .14, 118)], 1.8, PAPER))
    ob.append(mass([LW(dz0 - .02, -94), LW(dz0, -94), LW(dz0, 120), LW(dz0 - .02, 120)], r=False))
    ob.append(mass([LW(dz0 - .02, -94), LW(dz1 + .02, -94), LW(dz1 + .02, -82), LW(dz0 - .02, -82)], r=False))
    # the far jamb faces the front door: a dry bounce edge outlines the opening
    ob.append(rim(LW(dz1, -80), LW(dz1, 118), 2.6, PAPER, 1))
    ob.append(rim(LW(dz0 + .005, 118), LW(dz1, 118), 1.6, PAPER, 1))
    props.append(G("hs_door_living", "".join(ob)))

    # ---------------- study door (hs_door_study): black door, white light under it, stripes touch its foot
    sz0, sz1 = .70, .87; pw = sz1 - sz0
    dr = [mass([RW(sz0 - .02, -92), RW(sz1 + .02, -92), RW(sz1 + .02, 120), RW(sz0 - .02, 120)], r=False)]
    dr.append(rim(RW(sz0, -84), RW(sz0, 118), 2.2, PAPER, 1))   # jamb edge facing the front door (bounce)
    dr.append(rim(RW(sz0 - .02, -92), RW(sz1 + .02, -92), 2.2, PAPER, .6))
    for (a, b, ya, yb) in ((.14, .86, -74, -22), (.14, .86, -10, 38), (.14, .86, 56, 108)):
        dr.append(rim(RW(sz0 + pw * a, yb), RW(sz0 + pw * b, yb), 1.8, PAPER, .55))
    kp = RW(sz0 + pw * .12, 28)
    dr.append(f'<circle cx="{f(kp[0])}" cy="{f(kp[1])}" r="4" fill="{PAPER}" filter="url(#ink)"/>')
    props.append(G("hs_door_study", "".join(dr)))

    # ---------------- photo (hs_photo_family): black frame inside the light slab
    ph = []
    fz0p, fz1p, fy0, fy1 = .235, .315, -66, -10
    ph.append(mass([LW(fz0p, fy0), LW(fz1p, fy0), LW(fz1p, fy1), LW(fz0p, fy1)], r=False))
    inner = [LW(fz0p + .01, fy0 + 7), LW(fz1p - .01, fy0 + 7), LW(fz1p - .01, fy1 - 7), LW(fz0p + .01, fy1 - 7)]
    ph.append(lit(inner, r=False))   # v4: the fanlight reaches the photo
    ph.append(rim(LW(fz1p, fy0), LW(fz1p, fy1), 2.0, PAPER, 1))
    # inside the photo: dock line, two small girls (black), a boy apart (black, turned)
    hy = fy1 - 18
    ph.append(mass([LW(fz0p + .01, hy), LW(fz1p - .01, hy), LW(fz1p - .01, fy1 - 7), LW(fz0p + .01, fy1 - 7)], r=False))
    pz = fz0p + .01; pwid = fz1p - fz0p - .02
    for u, hh in ((.2, 22), (.36, 18), (.8, 20)):
        z = pz + pwid * u
        ph.append(mass([LW(z - 3 * K, hy), LW(z - 2 * K, hy - hh), LW(z + 2 * K, hy - hh), LW(z + 3 * K, hy)], r=False))
        hd = LW(z, hy - hh - 3); ph.append(f'<ellipse cx="{f(hd[0])}" cy="{f(hd[1])}" rx="2.6" ry="3.2" fill="{INK}"/>')
    for u in (.18, .38):
        z = pz + pwid * u; ph.append(taper([LW(z, hy - 14), LW(z + .02, fy0 + 9)], 1.6, 1.2, .5, INK))
    ph.append(taper([LW((fz0p + fz1p) / 2, fy0 - 14), LW(fz0p + .01, fy0)], 1.4, 1.4, 1, INK))
    ph.append(taper([LW((fz0p + fz1p) / 2, fy0 - 14), LW(fz1p - .01, fy0)], 1.4, 1.4, 1, INK))
    props.append(G("hs_photo_family", "".join(ph)))

    # ---------------- console table: one black mass, rim on top edge where the slab light grazes it
    cz0, cz1 = .20, .43; cx0, cx1 = -110, -72; cy_top = 35
    con = [C(cx0, cy_top, cz0), C(cx1, cy_top, cz0), C(cx1, cy_top, cz1), C(cx1, 120, cz1 - .02), C(cx1 - 5, 120, cz1 - .02),
           C(cx1 - 5, cy_top + 26, cz1 - .02), C(cx1 - 5, cy_top + 26, cz0 + .02), C(cx1 - 5, 120, cz0 + .02), C(cx1, 120, cz0 + .004),
           C(cx1, 138, cz0), C(cx0, 138, cz0)]
    mid.append(mass(con))
    # console faces the door light actually reaches (top, apron, shelf), from the cast
    mid.append(render([q for q in pick(res, "console") + pick(res, "shelf") if True], NEAR, FAR).replace("url(#brush)", "url(#dryA)") if False else "")
    mid.append(lit([C(cx0, cy_top, cz0), C(cx1, cy_top, cz0), C(cx1, cy_top, .40), C(cx0, cy_top, .40)], r=False))
    # v4: console faces as clean planes (the cast's cell edges made a sawtooth on this near corner)
    mid.append(lit([C(cx0, cy_top, cz0), C(cx1, cy_top, cz0), C(cx1, cy_top, cz1), C(cx0, cy_top, cz1)], r=False))
    mid.append(poly_svg([C(cx1, cy_top, cz0), C(cx1, cy_top, cz1), C(cx1, cy_top + 26, cz1), C(cx1, cy_top + 26, cz0)], PAPER, 1, "dryA"))
    mid.append(rim(C(cx1, cy_top + 26, cz0), C(cx1, cy_top + 26, cz1), 3, INK))
    mid.append(poly_svg([C(cx0, cy_top, cz0), C(cx1, cy_top, cz0), C(cx1, cy_top + 26, cz0), C(cx0, cy_top + 26, cz0)], PAPER, 1, "dryA"))
    # cast shadow of the console on the lit slab is the black lower edge of the slab (slab ends at Y=36)
    dwr = []
    dq = [C(cx1, cy_top + 9, cz0 + .03), C(cx1, cy_top + 9, cz1 - .03), C(cx1, cy_top + 23, cz1 - .03), C(cx1, cy_top + 23, cz0 + .03)]
    dwr.append(mass(dq, r=False))
    dwr.append(rim(dq[0], dq[1], 2, PAPER, .8))
    kn = C(cx1, cy_top + 16, (cz0 + cz1) / 2 + .01)
    dwr.append(f'<circle cx="{f(kn[0])}" cy="{f(kn[1])}" r="5" fill="{PAPER}" filter="url(#ink)"/>')
    dwr.append(f'<circle cx="{f(kn[0] + 1.5)}" cy="{f(kn[1] + 1.5)}" r="2.4" fill="{INK}"/>')
    props.append(G("hs_console_drawer", "".join(dwr)))

    # ---------------- phone (hs_phone_hall): silhouette with rim, deeper in the shadow
    pz0, pz1 = .335, .415; ph_ = []
    base = [C(-100, cy_top - 11, pz0), C(-76, cy_top - 11, pz0), C(-76, cy_top, pz0), C(-76, cy_top, pz1), C(-100, cy_top, pz1)]
    ph_.append(mass([C(-100, cy_top - 11, pz0), C(-76, cy_top - 11, pz0), C(-76, cy_top - 11, pz1), C(-76, cy_top, pz1), C(-76, cy_top, pz0), C(-100, cy_top, pz0)], r=False))
    # the phone sits in the same door light as the machine: lit top and front of the base, black handset across it
    # black bakelite phone on the sunlit console top: a hard silhouette, rims where the edges face the door
    side = [C(-76, cy_top - 11, pz0), C(-76, cy_top - 11, pz1), C(-76, cy_top, pz1), C(-76, cy_top, pz0)]
    topf = [C(-100, cy_top - 11, pz0), C(-76, cy_top - 11, pz0), C(-76, cy_top - 11, pz1), C(-100, cy_top - 11, pz1)]
    ph_.append(lit(topf, r=False)); ph_.append(poly_svg(side, PAPER, 1, "dryA"))
    out = [C(-100, cy_top - 11, pz0), C(-100, cy_top - 11, pz1), C(-76, cy_top - 11, pz1), C(-76, cy_top, pz1), C(-76, cy_top, pz0), C(-100, cy_top, pz0)]
    ph_.append(f'<polygon points="{pts(out)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round" filter="url(#brush)"/>')
    dc = C(-88, cy_top - 11, (pz0 + pz1) / 2)
    ph_.append(f'<ellipse cx="{f(dc[0])}" cy="{f(dc[1])}" rx="11" ry="5" fill="{INK}" filter="url(#brush)"/>')
    hsx = C(-88, cy_top - 14, pz0 + .005); he = C(-88, cy_top - 14, pz1 - .005)
    hand = [(hsx[0] - 14, hsx[1] + 3), (hsx[0] - 8, hsx[1] - 8), (he[0] + 8, he[1] - 8), (he[0] + 14, he[1] + 2)]
    ph_.append(taper(hand, 8, 10, 8, INK, 1))
    ph_.append(rimpath([(hsx[0] - 13, hsx[1] - 1), (hsx[0] - 8, hsx[1] - 10), (he[0] + 8, he[1] - 10)], 4.2, PAPER, 1))
    cn = C(-88, cy_top - 11, (pz0 + pz1) / 2)
    for i in range(6):
        a = 3.3 + i * .45; ph_.append(f'<circle cx="{f(cn[0] + math.cos(a) * 10.5)}" cy="{f(cn[1] + math.sin(a) * 4.6)}" r="1.4" fill="{PAPER}" fill-opacity=".8"/>')
    ph_.append(f'<path d="M{f(hsx[0] - 20)},{f(hsx[1] + 6)} q-10,26 4,36 q14,8 6,22" stroke="{PAPER}" stroke-opacity=".7" stroke-width="1.6" fill="none" stroke-dasharray="3 3" filter="url(#ink)"/>')
    props.append(G("hs_phone_hall", "".join(ph_)))

    # ---------------- answering machine (hs_answering_machine): white box in the slab light, detail inside the light
    mz0, mz1 = .232, .305; mx0, mx1 = -102, -70; my0, my1 = cy_top - 15, cy_top
    am = []
    fA = C(mx0, my0, mz0); fB = C(mx1, my0, mz0); fC = C(mx1, my1, mz0); fD = C(mx0, my1, mz0)
    top = [C(mx0, my0, mz0), C(mx1, my0, mz0), C(mx1, my0, mz1), C(mx0, my0, mz1)]
    side = [C(mx1, my0, mz0), C(mx1, my0, mz1), C(mx1, my1, mz1), C(mx1, my1, mz0)]
    am.append(lit(top, r=False)); am.append(mass(side, r=False)); am.append(lit([fA, fB, fC, fD], r=False))
    def fp(u, v): return (fA[0] + (fB[0] - fA[0]) * u + (fD[0] - fA[0]) * v, fA[1] + (fB[1] - fA[1]) * u + (fD[1] - fA[1]) * v)
    # cassette window: black, two white reels
    am.append(mass([fp(.45, .14), fp(.88, .14), fp(.88, .52), fp(.45, .52)], r=False))
    for u in (.56, .77):
        c0 = fp(u, .33); am.append(f'<circle cx="{f(c0[0])}" cy="{f(c0[1])}" r="4.6" fill="none" stroke="{PAPER}" stroke-width="1.6"/>')
    # speaker grille: black dashes
    for i in range(6): am.append(taper([fp(.07, .16 + i * .09), fp(.37, .16 + i * .09)], 1.6, 1.6, 1.6, INK))
    for i in range(5): am.append(mass([fp(.1 + i * .075, .70), fp(.15 + i * .075, .70), fp(.15 + i * .075, .86), fp(.1 + i * .075, .86)], r=False))
    am.append(mass([fp(.55, .66), fp(.74, .66), fp(.74, .88), fp(.55, .88)], r=False))
    ctr = fp(.645, .78); led = fp(.88, .78)
    if machine_on:
        am.append(f'<circle cx="{f(led[0])}" cy="{f(led[1])}" r="46" fill="url(#ledglow)"/>')
        am.append(f'<text x="{f(ctr[0])}" y="{f(ctr[1] + 2.8)}" font-family="monospace" font-size="8" fill="{ACC}" text-anchor="middle" font-weight="bold">1</text>')
        am.append(f'<circle cx="{f(led[0])}" cy="{f(led[1])}" r="4.6" fill="{ACC}" filter="url(#ink)"/>')
        am.append(f'<circle cx="{f(led[0] - 1.2)}" cy="{f(led[1] - 1.2)}" r="1.4" fill="{PAPER}"/>')
    else:
        am.append(f'<circle cx="{f(led[0])}" cy="{f(led[1])}" r="3.6" fill="{INK}"/>')
    # label DO NOT ERASE. B.
    lb = [(fD[0] + 5, fD[1] - 13), (fD[0] + 42, fD[1] - 15), (fD[0] + 42, fD[1] - 3), (fD[0] + 5, fD[1] - 1)]
    am.append(poly_svg(lb, INK, 1, "ink"))
    am.append(lit([(lb[0][0] + 1.5, lb[0][1] + 1.5), (lb[1][0] - 1.5, lb[1][1] + 1.5), (lb[2][0] - 1.5, lb[2][1] - 1.5), (lb[3][0] + 1.5, lb[3][1] - 1.5)], r=False, filt="ink"))
    am.append(f'<text x="{f(fD[0] + 8)}" y="{f(fD[1] - 6)}" font-family="monospace" font-size="4.3" font-weight="bold" fill="{INK}" transform="rotate(-2 {f(fD[0])} {f(fD[1])})">DO NOT ERASE. B.</text>')
    am.append(drag(fA, fB, 90, 6, (3, 8), (1.2, 2.4)))
    cp = fp(1.0, .6)
    if machine_on:
        am.append(taper([cp, (cp[0] + 12, cp[1] + 6), (cp[0] + 18, cp[1] + 24), (cp[0] + 14, cp[1] + 50), (cp[0] + 18, cp[1] + 90), (cp[0] + 10, cp[1] + 140)], 2.4, 2.6, 2.4, PAPER, .9))
        o = LW(.205, 92)
        mid.append(lit([(o[0] - 8, o[1] - 6), (o[0] + 8, o[1] - 5), (o[0] + 9, o[1] + 22), (o[0] - 7, o[1] + 22)], r=False, filt="ink"))
        mid.append(mass([(o[0] - 3, o[1]), (o[0] - 1, o[1]), (o[0] - 1, o[1] + 7), (o[0] - 3, o[1] + 7)], r=False, filt="ink"))
        mid.append(mass([(o[0] + 2, o[1]), (o[0] + 4, o[1]), (o[0] + 4, o[1] + 7), (o[0] + 2, o[1] + 7)], r=False, filt="ink"))
    else:
        loop = f'M{f(cp[0])},{f(cp[1])} c18,2 26,12 18,20 c-10,8 -26,2 -22,-8 c4,-10 28,-4 28,8 c0,12 -24,16 -26,6'
        am.append(f'<path d="{loop}" stroke="{PAPER}" stroke-opacity=".85" stroke-width="2.2" fill="none" filter="url(#ink)"/>')
    props.append(G("hs_answering_machine", "".join(am)))

    # ---------------- coat hooks (hs_coat_hooks): coats as black masses with one lit flank
    ch = []; ry = -52; hooks = (.275, .385, .535)
    ch.append(mass([RW(.22, ry - 4), RW(.62, ry - 4), RW(.62, ry + 3), RW(.22, ry + 3)], r=False))
    ch.append(rim(RW(.22, ry - 4), RW(.62, ry - 4), 1.6, PAPER, 1))
    # clean circle where a coat used to hang: a pale ring of light-coloured paint, the only pale thing on that wall
    cz = hooks[2]
    ring = [RW(cz + math.cos(a) * 20 * K, 6 + math.sin(a) * 36) for a in [i / 26 * 6.283 for i in range(26)]]
    ring_in = [RW(cz + math.cos(a) * 15 * K, 6 + math.sin(a) * 30) for a in [i / 26 * 6.283 for i in range(26)]][::-1]
    ch.append(poly_svg(ring + [ring[0]] + [ring_in[-1]] + ring_in, PAPER, 1, "dryB", ' fill-rule="evenodd"'))
    ch.append(s.dots(ring, 5, 1.0, PAPER, 25, .35))
    for hz in hooks:
        a = RW(hz, ry); b = (a[0] - 10 / hz * .3, a[1] - 6)
        ch.append(taper([a, ((a[0] + b[0]) / 2, a[1] - 3), b], 5, 4, 3, INK, 1))
        ch.append(f'<circle cx="{f(b[0])}" cy="{f(b[1])}" r="4.2" fill="{PAPER}" filter="url(#ink)"/>')
    def mk_map(hz, top):
        def m(lx, ly): return C(100, top + ly, hz + lx * K)
        return m
    rng = random.Random(5)
    for hz, hw_, hh in ((hooks[0], 22, 132), (hooks[1], 23, 148)):
        sh = [RW(hz - hw_ * K * .7 - .02, ry + 14), RW(hz - hw_ * K * .7 + .01, ry + 14), RW(hz - hw_ * K * .9 - .01, ry + 10 + hh), RW(hz - hw_ * K * .9 - .045, ry + 6 + hh)]
        ch.append(mass(sh))
    if machine_on:
        ch.append(coat(mk_map(hooks[0], ry + 4), 20, 128, rng, INK, PAPER, INK, s, 1))
    else:
        ch.append(coat(mk_map(hooks[0], ry + 4), 20, 128, rng, INK, ACC, INK, s, -1, accent_edge=ACC))   # yellow oilskin in shadow: dull ochre
    ch.append(coat(mk_map(hooks[1], ry + 4), 21, 144, random.Random(9), INK, PAPER, INK, s, 1))
    # hard cast shadow of the coats on the wall behind (offset toward the camera)
    props.append(G("hs_coat_hooks", "".join(ch)))

    # ---------------- rug: black, white fringe only where it pokes into the light
    rug = [C(-42, 120, .3), C(42, 120, .3), C(42, 120, .62), C(-42, 120, .62)]
    mid.append(mass(rug))
    rq = pick(res, "rug")
    mid.append(render(rq, NEAR, FAR).replace("url(#brush)", "url(#dryA)"))
    if rq: mid.append(clipg(s, rug, "".join(rimpath([C(-42, 120, z), C(42, 120, z)], 1.4, INK, .9) for z in (.34, .38, .58))))
    mid.append(haze(c, door_panes(), 110, r=(.5, 1.4), op=(.2, .6)))
    mid.append(rimpath([C(-42, 120, .62), C(42, 120, .62)], 2.4, PAPER, .8))
    for i in range(-4, 5):
        a = C(i * 8, 120, .3); mid.append(taper([a, (a[0] + random.uniform(-3, 3), a[1] + 16)], 1.6, 1.4, .4, PAPER, .55))

    # ---------------- hanging bulb: black silhouette, unlit (day)
    b0 = C(0, -120, .36); b1 = C(0, -66, .36)
    mid.append(taper([b0, b1], 1.6, 1.6, 1.6, INK))
    mid.append(f'<ellipse cx="{f(b1[0])}" cy="{f(b1[1] + 10)}" rx="9" ry="12" fill="{INK}" filter="url(#brush)"/>')
    mid.append(rimpath([(b1[0] + 6, b1[1] + 2), (b1[0] + 9, b1[1] + 10), (b1[0] + 6, b1[1] + 19)], 2, PAPER, .8))

    # ---------------- foreground: black jambs, ragged
    fg.append(mass([(0, 0), (78, 0), (52, 300), (36, 792), (0, 792)]))
    fg.append(mass([(W, 0), (W - 62, 0), (W - 40, 400), (W - 18, 792), (W, 792)]))
    fg.append(rim((W - 62, 6), (W - 22, 780), 1.6, PAPER, 1))
    fg.append(speck((300, 240, 760, 700), 40, (.6, 1.6), PAPER, (.25, .7)))
    fg.append(s.grain(.2))

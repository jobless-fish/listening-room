"""S05 Rose's room, noir pass (v2). build(state, outdir), state in closed/open/hatch.
Light A: grey daylight through the open room door behind the camera floods the back wall from the left;
the half-open door (fg right) cuts it with a hard diagonal shadow, so the closet side is black.
Light B: the window over the desk throws its mullion cross down the floor toward the camera.
Objects in light A get hard drop shadows (down-right). Accent red: calendar marks, hatch string."""
import sys; sys.path.insert(0, "art/scenes"); sys.path.insert(0, "art/lib")
from noirkit import *
ACC = "#d2392a"
FLOOR = 604

def shade_poly():
    # the door's shadow: everything right of this line is dark
    return [(930, -20), (W + 40, -20), (W + 40, FLOOR), (690, FLOOR)]

def drop(poly, dx=12, dy=9):
    return mass([(x + dx, y + dy) for x, y in poly], r=False)

def build(state, outdir):
    s = Scene("rose", accent=ACC, vp=(528, 300), seed=52)
    nk_defs(s, 52); random.seed(52)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    # ---------------- back wall: lit region from the door (top edge sloped = door head shadow)
    litwall = [(26, 118), (924, 74), (694, FLOOR), (26, FLOOR)]   # v4: the half-open door leaf cuts it diagonally
    bg.append(lit(litwall))
    # wallpaper: a few vertical dry strokes inside the light only (texture, not outline)
    bg.append(clipg(s, litwall, flicks(s, litwall, 70, 90, 1, (30, 90), (1, 2), col=INK, op=(.25, .6))))
    bg.append(drag((924, 74), (694, FLOOR), 180, 8, (10, 30), (1.5, 3.5)))
    # baseboard: black band
    bg.append(mass([(0, 584), (W, 584), (W, FLOOR + 2), (0, FLOOR + 2)], r=False))
    # tape ghosts where posters hung (black tape corners left behind)
    for (x, y) in ((300, 130), (296, 330), (610, 70)):
        bg.append(mass([(x, y), (x + 14, y + 2), (x + 13, y + 7), (x - 1, y + 5)], r=False, filt="ink"))

    # ---------------- floor: black, window spill with mullion bars
    # front floor: only a modest patch of the door light near the camera (the window is no source)
    bg.append(lit([(40, 680), (470, 680), (420, H), (0, H), (0, 720)]))
    for k in range(7):   # floorboard seams, black, converging
        xa = 40 + k * 70; xb = xa + (xa - 528) * .45
        bg.append(taper([(xa, 680), (xb, H)], 1.2, 2.4, 3.2, INK))

    # ---------------- WINDOW (hs_window)
    wx0, wx1, wy0, wy1 = 330, 620, 105, 400
    win = [mass([(wx0 - 16, wy0 - 16), (wx1 + 16, wy0 - 16), (wx1 + 16, wy1 + 16), (wx0 - 16, wy1 + 16)], r=False)]
    win.append(mass([(wx0, wy0), (wx1, wy0), (wx1, wy1), (wx0, wy1)], r=False))
    win.append(rimpath(seg((wx0, 282), (wx1, 270), 10, 3), 2.4, PAPER))          # far shoreline
    win.append(rimpath([(wx0 + 10, 236), (wx0 + 120, 228), (wx0 + 200, 232)], 1.6, PAPER))   # cloud edge
    for k in range(26):
        y = random.uniform(306, 394); x = random.uniform(wx0 + 6, wx1 - 60)
        if k % 3 == 0: win.append(taper([(x, y), (x + random.uniform(14, 46), y)], .3, 1.6, .3, PAPER))
    # dock going out, boathouse at the end: black with white top edges
    win.append(rimpath([(wx0, 392), (420, 390), (520, 312)], 2.4, PAPER))
    win.append(mass([(352, 400), (436, 400), (538, 318), (522, 314)]))
    for (px, py, h) in ((430, 380, 26), (470, 350, 20), (505, 328, 14)):
        win.append(taper([(px, py), (px, py - h)], 4, 4, 3, INK)); win.append(rim((px - 1, py - h), (px - 1, py - h + 8), 2, PAPER))
    win.append(mass([(516, 320), (516, 284), (548, 266), (580, 284), (580, 322)]))
    win.append(rimpath([(518, 285), (548, 268), (578, 285)], 2.6, PAPER))
    # mullions + sash, heavy black
    mx = (wx0 + wx1) / 2
    win.append(mass([(mx - 6, wy0), (mx + 6, wy0), (mx + 6, wy1), (mx - 6, wy1)], r=False))
    win.append(mass([(wx0, 248), (wx1, 248), (wx1, 260), (wx0, 260)], r=False))
    win.append(rim((wx0 - 16, wy1 + 16), (wx1 + 16, wy1 + 16), 3, PAPER, .9))
    props.append(hs("window", *win))

    # ---------------- BED (stripped): ticking mattress in the light, black frame, hard drop shadow
    bed = []
    bed.append(drop([(24, 440), (318, 486), (318, 620), (24, 620)], 18, 6))
    bed.append(mass([(24, 440), (52, 440), (52, 620), (24, 620)], r=False))
    bed.append(mass([(300, 506), (320, 506), (320, 620), (300, 620)], r=False))
    bed.append(mass([(52, 518), (312, 518), (312, 592), (52, 592)], r=False))
    mat = [(52, 478), (310, 484), (314, 520), (52, 520)]
    bed.append(lit(mat, r=False))
    for k in range(11):
        x = 62 + k * 23; bed.append(taper([(x, 481), (x + 1, 518)], 2 + (k % 3), 2 + (k % 3), 1.6, INK, .9))
    bed.append(mass([(140, 496), (186, 494), (200, 506), (170, 514), (138, 508)], filt="ink"))   # stain
    bed.append(flicks(s, [(52, 522), (312, 522), (312, 590), (52, 590)], 18, 0, 4, (14, 40), (1.2, 2.4), light=(80, 550), fall=120))
    bed.append(rim((52, 520), (312, 520), 2.4, PAPER, .9))
    mid.extend(bed)

    # ---------------- DESK: black silhouette against the lit wall / window, its drop shadow on the wall
    d = []
    deskpoly = [(286, 426), (676, 426), (676, 448), (650, 448), (650, 596), (632, 596), (632, 470), (328, 470), (328, 596), (310, 596), (310, 448), (286, 448)]
    d.append(drop(deskpoly, 16, 10))
    d.append(mass([(310, 448), (650, 448), (650, 598), (310, 598)], r=False))
    d.append(mass(deskpoly, r=False))
    d.append(mass([(540, 470), (632, 470), (632, 542), (540, 542)], r=False))
    for k in range(3):
        y0 = 470 + k * 24
        d.append(taper([(544, y0 + 22), (628, y0 + 22)], 1.4, 1.4, 1.4, PAPER, .5))
        d.append(taper([(574 + k * 4, y0 + 11), (598 + k * 4, y0 + 11 + (k - 1) * 1.6)], 2.6, 2.6, 2.6, PAPER, .9))
    d.append(rim((286, 426), (676, 426), 3.4, PAPER, 1))
    # desk clutter: lamp, pencil cup, cassette (silhouettes against the window, rim from the window)
    d.append(mass([(556, 428), (604, 428), (600, 418), (560, 418)], r=False))
    d.append(taper([(580, 420), (560, 372)], 4, 4, 4, INK)); d.append(taper([(560, 372), (534, 380)], 4, 4, 4, INK))
    d.append(mass([(522, 378), (548, 378), (542, 396), (528, 396)], r=False))
    d.append(rimpath([(522, 378), (548, 378)], 2, PAPER))
    d.append(mass([(344, 410), (374, 410), (374, 428), (344, 428)], r=False))
    for k in range(5): d.append(taper([(350 + k * 5, 410), (350 + k * 5 + random.uniform(-3, 3), 392 + random.uniform(0, 6))], 2.4, 2.4, 2, INK))
    d.append(mass([(396, 418), (444, 418), (444, 428), (396, 428)], r=False))
    d.append(rimpath([(396, 418), (444, 418)], 2, PAPER, .9))
    # chair pushed in
    d.append(mass([(380, 470), (560, 470), (556, 522), (384, 522)], r=False))
    d.append(rimpath([(384, 522), (382, 496), (380, 470)], 2.4, PAPER, .8)); d.append(rimpath([(388, 590), (386, 524)], 2.4, PAPER, .5))
    d.append(flicks(s, [(384, 474), (556, 474), (552, 518), (388, 518)], 12, 90, 4, (10, 30), (1.2, 2.4), op=(.5, .9)))
    mid.extend(d)

    # ---------------- DESK DRAWER (hs_desk_drawer): front catches the door light, TAPES tag
    dr = []
    dr.append(lit([(372, 452), (528, 452), (528, 498), (372, 498)], r=False))
    dr.append(mass([(372, 452), (528, 452), (528, 458), (372, 458)], r=False))
    dr.append(flicks(s, [(374, 460), (526, 460), (526, 496), (374, 496)], 22, 0, 3, (14, 40), (1.2, 2.2), col=INK, op=(.6, 1)))
    dr.append(mass([(430, 471), (470, 473), (470, 479), (430, 477)], r=False, filt="ink"))
    dr.append(mass([(388, 503), (462, 503), (462, 519), (388, 519)], r=False, filt="ink"))
    dr.append(lit([(384, 500), (458, 500), (458, 516), (384, 516)], r=False, filt="ink"))
    dr.append(text(410, 513, "TAPES", 10, INK))
    dr.append(taper([(434, 508), (452, 508)], 1.6, 1.6, 1.6, INK)); dr.append(s.path("M446,504 L452,508 L446,512", sw=1.6))
    props.append(hs("desk_drawer", *dr))

    # ---------------- CALENDAR (hs_calendar): paper in the light, hard drop shadow
    cx0, cy0, cw, ch = 80, 140, 196, 226
    c = []
    page = [(cx0 - 2, cy0 - 2), (cx0 + cw + 2, cy0 - 2), (cx0 + cw - 2, cy0 + ch), (cx0, cy0 + ch + 2)]
    c.append(drop(page, 12, 10))
    c.append(lit(page, r=False, filt="ink"))
    c.append(mass([(cx0, cy0), (cx0 + cw, cy0), (cx0 + cw, cy0 + 34), (cx0, cy0 + 34)], r=False, filt="ink"))
    c.append(taper([(cx0 + cw / 2, cy0 - 14), (cx0 + cw / 2, cy0 + 2)], 3, 3, 3, INK))
    c.append(text(cx0 + cw / 2, cy0 + 23, "OCTOBER 1991", 14, PAPER))
    cell = cw / 7
    for i, dn in enumerate("SMTWTFS"): c.append(text(cx0 + cell * (i + .5), cy0 + 48, dn, 8, INK, w="normal"))
    for r_ in range(6): c.append(taper([(cx0, cy0 + 52 + r_ * 34), (cx0 + cw, cy0 + 52 + r_ * 34)], .8, .8, .8, INK, .7))
    def cellc(n):
        idx = n + 1; return cx0 + cell * (idx % 7 + .5), cy0 + 76 + (idx // 7) * 34
    for n in range(1, 32):
        px, py = cellc(n); c.append(text(px - 5, py + 4, str(n), 10, INK, w="normal"))
    x18, y18 = cellc(18); x23, y23 = cellc(23); x25, y25 = cellc(25)
    c.append(s.ell(x18 - 1, y18 - 3, 17, 16, "none", 3.2, ACC))
    c.append(s.path(f"M{x18 - 14},{y18 + 4} Q{x18 - 2},{y18 + 17} {x18 + 13},{y18 - 4}", sw=1.6, stroke=ACC))
    st = []
    for k in range(10):
        r = 7 if k % 2 == 0 else 3; a = -1.5708 + k * 0.6283; st.append((x23 - 3 + math.cos(a) * r, y23 + 7 + math.sin(a) * r))
    c.append(poly_svg(st, ACC, 1, "ink"))
    c.append(text(x25, y25 + 16, "hide it", 7, "#5a564c", rot=-6, w="normal"))
    props.append(hs("calendar", *c))

    # ---------------- CORK BOARD (hs_corkboard): black cork, papers in the light, the door shadow bites its right edge
    kx0, ky0, kx1, ky1 = 655, 110, 865, 330
    k = []
    board = [(kx0 - 9, ky0 - 9), (kx1 + 9, ky0 - 9), (kx1 + 9, ky1 + 9), (kx0 - 9, ky1 + 9)]
    k.append(drop(board, 14, 10)); k.append(mass(board, r=False))
    k.append(flicks(s, board, 40, 45, 60, (3, 7), (1.2, 2.2), op=(.5, .9)))
    def paper(poly):
        return drop(poly, 4, 4) + lit(poly, r=False, filt="ink")
    k.append(paper([(kx0 + 88, ky0 + 18), (kx1 - 14, ky0 + 14), (kx1 - 10, ky0 + 130), (kx0 + 84, ky0 + 134)]))
    k.append(text(kx0 + 147, ky0 + 38, "J-214", 11, INK)); k.append(text(kx0 + 147, ky0 + 52, "AUDIO REPORTING", 7.5, INK))
    for q in range(7): k.append(taper([(kx0 + 100, ky0 + 66 + q * 9), (kx0 + 100 + random.uniform(60, 90), ky0 + 66 + q * 9)], 1.2, 1.2, 1.2, INK, .85))
    k.append(f'<circle cx="{kx0 + 148}" cy="{ky0 + 19}" r="4" fill="{INK}"/>')
    for (px, py) in ((kx0 + 12, ky0 + 16), (kx0 + 14, ky0 + 86)):
        k.append(paper([(px, py), (px + 62, py + 2), (px + 60, py + 62), (px - 2, py + 60)]))
        k.append(mass([(px + 6, py + 8), (px + 24, py + 8), (px + 24, py + 30), (px + 6, py + 30)], r=False, filt="ink"))
        k.append(f'<ellipse cx="{px + 15}" cy="{py + 15}" rx="4" ry="5" fill="{PAPER}"/>')
        k.append(taper([(px + 30, py + 12), (px + 54, py + 12)], 2, 2, 2, INK)); k.append(text(px + 30, py + 52, "PRESS", 9, INK))
    k.append(paper([(kx0 + 10, ky0 + 158), (kx0 + 88, ky0 + 156), (kx0 + 90, ky0 + 206), (kx0 + 8, ky0 + 208)]))
    for q in range(5): k.append(taper([(kx0 + 14, ky0 + 168 + q * 8), (kx0 + 84, ky0 + 167 + q * 8)], 1, 1, 1, INK, .8))
    px, py = kx0 + 104, ky0 + 144
    k.append(paper([(px, py), (px + 72, py - 2), (px + 74, py + 70), (px + 2, py + 72)]))
    k.append(mass([(px + 7, py + 7), (px + 66, py + 5), (px + 67, py + 50), (px + 8, py + 52)], r=False, filt="ink"))
    for q in range(6):
        xx = px + 13 + q * 9; k.append(taper([(xx, py + 16), (xx, py + 44)], 1.2, 1.2, 1.2, PAPER, .8))
        k.append(f'<rect x="{xx - 2}" y="{py + 30 + q % 3 * 3}" width="4" height="5" fill="{PAPER}"/>')
    k.append(paper([(kx0 + 190, ky0 + 150), (kx1 - 6, ky0 + 148), (kx1 - 4, ky0 + 205), (kx0 + 188, ky0 + 207)]))
    k.append(text(kx0 + 198, ky0 + 166, "Bring tapes.", 9, INK, rot=-3, w="normal", anchor="start"))
    k.append(text(kx0 + 198, ky0 + 180, "Monday.", 9, INK, rot=-3, w="normal", anchor="start"))
    # door shadow crosses the right edge of the board
    k.append(clipg(s, shade_poly(), mass([(kx0 - 20, ky0 - 20), (kx1 + 20, ky0 - 20), (kx1 + 20, ky1 + 20), (kx0 - 20, ky1 + 20)], r=False)))
    props.append(hs("corkboard", *k))

    # ---------------- SHELF with the dust-free rectangle (in the light: dust = grey dots, clean = bare white)
    sh = []
    sh.append(drop([(640, 388), (880, 388), (884, 404), (636, 404)], 10, 12))
    sh.append(mass([(640, 388), (880, 388), (884, 404), (636, 404)], r=False))
    sh.append(rim((640, 388), (880, 388), 2.6, PAPER, .9))
    sh.append(taper([(662, 404), (662, 440)], 4, 4, 4, INK)); sh.append(taper([(858, 404), (858, 440)], 4, 4, 4, INK))
    sh.append(s.dots([(646, 372), (874, 372), (878, 388), (642, 388)], 4, 1.3, INK, op=.8))
    sh.append(lit([(722, 368), (790, 368), (790, 388), (722, 388)], r=False, filt="ink"))
    sh.append(mass([(820, 350), (836, 350), (836, 388), (820, 388)], r=False)); sh.append(mass([(838, 356), (852, 356), (852, 388), (838, 388)], r=False))
    sh.append(clipg(s, shade_poly(), mass([(630, 340), (900, 340), (900, 450), (630, 450)], r=False)))
    props.append(hs("shelf_rectangle", *sh))

    # ---------------- CLOSET (in the door's shadow)
    cl = []
    X0, X1, Y0, Y1 = 876, 1008, 176, 604
    cl.append(mass([(X0 - 12, Y0 - 12), (X1 + 10, Y0 - 12), (X1 + 10, Y1), (X0 - 12, Y1)], r=False))
    if state == "closed":
        cl.append(rim((X0 - 12, Y0 - 12), (X0 - 12, Y1), 3, PAPER, .8))
        cl.append(rim((X0, Y0 + 2), (X0, Y1 - 2), 2, PAPER, .5))
        for (a, b) in ((16, 176), (196, Y1 - Y0 - 20)):
            cl.append(rim((X0 + 14, Y0 + b), (X1 - 14, Y0 + b), 1.8, PAPER, .45))
        cl.append(f'<ellipse cx="{X0 + 22}" cy="{Y0 + 212}" rx="8" ry="12" fill="{PAPER}" filter="url(#ink)"/>')
        cl.append(mass([(X0 + 20, Y0 + 205), (X0 + 24, Y0 + 205), (X0 + 24, Y0 + 220), (X0 + 20, Y0 + 220)], r=False, filt="ink"))
        cl.append(flicks(s, [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], 26, 90, 3, (30, 80), (1, 2), light=(X0, 400), fall=90, op=(.3, .7)))
    else:
        # door swung open toward the viewer: black slab with a rim
        cl.append(mass([(X0, Y0 - 8), (X0 - 34, Y0 - 24), (X0 - 34, Y1 + 32), (X0, Y1)], r=False))
        cl.append(rim((X0 - 34, Y0 - 24), (X0 - 34, Y1 + 32), 3, PAPER, .9))
        cl.append(f'<circle cx="{X0 - 18}" cy="{Y0 + 268}" r="3.4" fill="{PAPER}"/>')
        hq = [(912, Y0 + 12), (996, Y0 + 12), (980, Y0 + 70), (928, Y0 + 70)]
        if state == "open":
            # hatch closed in the closet ceiling: its seams leak attic light
            cl.append(rimpath([hq[0], hq[1]], 2.4, PAPER, .9)); cl.append(rimpath([hq[3], hq[2]], 2.4, PAPER, .9))
            cl.append(rimpath([hq[0], hq[3]], 2, PAPER, .8)); cl.append(rimpath([hq[1], hq[2]], 2, PAPER, .8))
            cl.append(taper([(954, Y0 + 58), (954, Y0 + 136)], 1.6, 1.6, 1.6, PAPER, .9))
            cl.append(s.ell(954, Y0 + 150, 8, 13, "none", 2.8, ACC))
            # empty rail, hangers: rims only
            # a thin blade of attic light falls from the hatch seam down the back of the closet
            blade = [(930, Y0 + 70), (978, Y0 + 70), (1000, Y1), (906, Y1)]
            cl.append(poly_svg(blade, PAPER, 1, "dry"))
            cl.append(rim((X0 + 6, 310), (X1 - 6, 310), 4, PAPER, 1))
            for hx in (940, 964, 996): cl.append(s.path(f"M{hx},310 l0,-8 m0,8 l-14,16 l28,0 z", sw=3, stroke=INK))
            cl.append(mass([(938, 352), (990, 352), (990, 380), (938, 380)], r=False)); cl.append(rim((938, 352), (990, 352), 2.4, PAPER, 1))
            cl.append(rim((X0, Y0), (X0, Y1), 3, PAPER, .9)); cl.append(rim((X0, Y0), (X1, Y0), 3, PAPER, .9))
        else:
            # hatch down: attic light pours through, ladder black against it
            cl.append(lit(hq))
            cone = [(912, Y0 + 70), (996, Y0 + 70), (X1 + 4, Y1), (X0 + 2, Y1)]
            cl.append(lit(cone))
            cl.append(clipg(s, cone, flicks(s, cone, 18, 90, 4, (30, 90), (1.4, 3), col=INK, op=(.5, .9))))
            cl.append(mass([(930, Y0 + 70), (978, Y0 + 70), (984, Y0 + 176), (926, Y0 + 176)], r=False))
            cl.append(rimpath([(978, Y0 + 70), (984, Y0 + 176)], 2, PAPER, .8))
            for sx in (-1, 1): cl.append(taper([(954 + sx * 20, Y0 + 176), (954 + sx * 40, Y1 - 4)], 6, 6, 7, INK))
            for yy in range(6):
                yv = Y0 + 200 + yy * 40; hw = 22 + yy * 3.4; cl.append(taper([(954 - hw, yv), (954 + hw, yv)], 5, 5, 5, INK))
            # ladder's hard shadow on the closet floor
            cl.append(mass([(912, Y1 - 6), (1000, Y1 - 6), (1008, Y1 + 4), (906, Y1 + 4)], r=False))
            cl.append(taper([(1000, Y0 + 130), (1000, Y0 + 70)], 1.6, 1.6, 1.6, INK)); cl.append(s.ell(1000, Y0 + 140, 6, 10, "none", 2.4, ACC))
    props.append(hs("closet", *cl))
    if state == "hatch":
        pole = [(818, 606), (826, 606), (806, 196), (798, 196)]
        props.append(hs("pole", mass(pole, r=False), rimpath([(799, 198), (810, 400), (819, 604)], 2.4, PAPER, .95),
                        s.path("M802,198 q-3,-22 -22,-20 q-12,3 -8,16", sw=4, stroke=INK), s.path("M802,196 q-3,-20 -20,-18", sw=1.6, stroke=PAPER)))

    # ---------------- fg: frame edges + the room door ajar (it makes the diagonal shadow)
    fg.append(mass([(0, 0), (40, 0), (20, 792), (0, 792)]))
    fg.append(mass([(W, 0), (W - 40, 0), (W - 16, 792), (W, 792)]))
    fg.append(mass([(W - 16, 610), (W - 130, 792), (W - 16, 792)]))
    fg.append(rim((W - 18, 612), (W - 128, 790), 2.6, PAPER, .8))
    fg.append(speck((200, 120, 860, 780), 40, (.6, 1.6), PAPER, (.2, .6)))
    finish(s, outdir, .2)

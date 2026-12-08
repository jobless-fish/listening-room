"""S01 Exterior, noir pass (v2). build(s, mode) with mode in day | dusk | epi.
day : white overcast sky, the house is one black mass; white only on edges that face the sky.
dusk: black sky over a white afterglow band; two hard headlight beams from behind the camera cut the
      facade white, porch posts throw long black shadows up the wall, rain shows as streaks in the beams.
      Accent = the lit study window only.
epi : flat bright day, inverse: white facade, black roof, black porch shadow, Beth in it (back turned)."""
import sys; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from ext_build import tree
HZ = 446
HX0, HX1 = 232, 828
RIDGE, EAVE = 62, 176
DX0, DX1, DY0 = 478, 582, 380
POSTS = (HX0 - 26, 392, 668, HX1 + 26)

def cone(L, aim, half, R=1400):
    a = math.atan2(aim[1] - L[1], aim[0] - L[0])
    return [L, (L[0] + math.cos(a - half) * R, L[1] + math.sin(a - half) * R), (L[0] + math.cos(a + half) * R, L[1] + math.sin(a + half) * R)]

def build(s, mode="day"):
    nk_defs(s, 5)
    ACC = s.ACC; rng = random.Random(7); random.seed(14)
    day, dusk, epi = mode == "day", mode == "dusk", mode == "epi"
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    BODY = PAPER if epi else INK     # facade
    EDGE = INK if epi else PAPER     # detail colour on the facade
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    sky = [(0, 0), (W, 0), (W, HZ), (0, HZ)]
    beams = []
    if dusk:
        L1, L2 = (300, 1010), (760, 1010)
        beams = [cone(L1, (400, 400), math.radians(8.5)), cone(L2, (650, 400), math.radians(8))]

    # ---------------------------------------------------------------- SKY
    if day or epi:
        bg.append(lit(sky, r=False))
        n = 16 if day else 6
        for _ in range(n):
            y = random.uniform(0, 1) ** 1.6 * (220 if day else 150); x = random.uniform(-200, 950); l = random.uniform(200, 520)
            w = (random.uniform(14, 40) if day else random.uniform(3, 8)) * (1 - y / 260)
            bg.append(taper(seg((x, y), (x + l, y + random.uniform(-10, 10)), 10, 4), .5, w, .4, INK, 1, "brush"))
            bg.append(taper(seg((x + 30, y + w * .4), (x + l * .8, y + w * .4 + 3), 8, 2), .4, w * .25, .3, INK, 1, "dry"))
    else:
        band = [(0, 340), (W, 330), (W, HZ), (0, HZ)]
        bg.append(lit(band))
        for _ in range(22):
            y = random.uniform(300, 420); x = random.uniform(-200, 1000); l = random.uniform(160, 480)
            bg.append(taper(seg((x, y), (x + l, y + random.uniform(-4, 4)), 8, 2), .6, random.uniform(5, 16), .5, INK, 1, "brush"))
        bg.append(streaks((0, 0, W, 330), 140, 100, (20, 70), (.6, 1.2), PAPER, (.12, .35)))
    # far shore + lake
    shore = [(0, HZ - 22)]; x = 0
    while x < W:
        shore.append((x, HZ - 22 - random.uniform(4, 20) - 10 * math.sin(x / 90))); x += random.uniform(8, 22)
    shore += [(W, HZ - 22), (W, HZ - 18), (0, HZ - 18)]
    lk = [(0, HZ - 22), (W, HZ - 22), (W, HZ + 22), (0, HZ + 22)]
    if dusk:
        bg.append(mass(lk, r=False))
        for _ in range(30):
            x = random.uniform(0, W); y = HZ + random.uniform(-16, 18); bg.append(taper([(x, y), (x + random.uniform(20, 80), y)], .3, 1.8, .3, PAPER, .8))
    else:
        bg.append(lit(lk, r=False))
        for _ in range(30):
            x = random.uniform(-40, W); y = HZ + random.uniform(-16, 19)
            bg.append(taper([(x, y), (x + random.uniform(30, 110), y)], .3, random.choice([1.6, 2.4, 3.2]), .3, INK, .9))
        if day: bg.append(taper([(0, HZ + 20), (W, HZ + 20)], 2, 2, 2, ACC, .9))
    bg.append(poly_svg(shore, INK, 1, "brush"))
    for xx in range(-20, W + 40, 38):
        out = []; tree(s, xx + rng.uniform(-8, 8), HZ - 20, rng.uniform(34, 62), rng.uniform(-.15, .15), 4, 2.2, INK, out, rng, 1); bg.append("".join(out))

    # ---------------------------------------------------------------- GROUND
    gr = [(0, HZ + 22), (W, HZ + 22), (W, H), (0, H)]
    if epi:
        bg.append(lit(gr, r=False))
        bg.append(flicks(s, gr, 260, 90, 14, (5, 16), (1, 2), col=INK, op=(.6, 1)))
    else:
        bg.append(flicks(s, [(0, HZ + 22), (W, HZ + 22), (W, 600), (0, 600)], 160, 90, 16, (4, 12), (.8, 1.6), light=(530, HZ), fall=120, op=(.4, .9)))
    # drive: gravel catches the sky -> speckle field, denser near the house
    drive = [(420, 592), (640, 592), (700, 640), (860, 720), (1010, 792), (40, 792), (200, 720), (360, 640)]
    gv = []
    for _ in range(1500):
        y = random.uniform(592, 792); t = (y - 592) / 200; xl = 420 - 380 * t; xr = 640 + 370 * t
        x = random.uniform(xl, xr); r = .6 + 1.8 * t * random.random() + .3
        gv.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r:.1f}"/>')
    if epi:
        bg.append(clipg(s, drive, f'<g fill="{INK}" fill-opacity=".8">{"".join(gv)}</g>'))
    else:
        bg.append(clipg(s, drive, f'<g fill="{PAPER}" fill-opacity="{.75 if day else .35}">{"".join(gv)}</g>'))
        for sx in (-1, 1):
            bg.append(clipg(s, drive, taper([(530 + sx * 46, 594), (530 + sx * 170, 700), (530 + sx * 300, 792)], 3, 20, 28, INK)))
    # big trees at the house corners (black against the sky; the house hides their trunks' feet)
    side = []
    for (x, y, ln, w, seed) in ((92, 560, 190, 15, 3), (950, 560, 200, 16, 4), (180, 520, 130, 8, 5), (880, 520, 130, 8, 6)):
        r2 = random.Random(seed); out = []
        tree(s, x, y, ln, r2.uniform(-.08, .08), 6, w, INK, out, r2, 1)
        side.append("".join(out))
        if not epi:   # trunk rim: sky light down the left of each trunk
            side.append(rim((x - w * .45, y - ln * .9), (x - w * .45, y - 8), 2.2, PAPER, .7))
    if epi:   # long black tree shadows over the white lawn
        for x0 in (92, 950, 180, 880):
            bg.append(mass([(x0 - 8, 560), (x0 + 8, 560), (x0 + 260, 640), (x0 + 236, 646)]))
    bg.append(f'<g id="trees_side">{"".join(side)}</g>')

    # ---------------------------------------------------------------- HOUSE (mid)
    m = []
    m.append(mass([(690, 40), (748, 40), (748, 150), (690, 150)], r=False))
    m.append(mass([(682, 30), (756, 30), (756, 42), (682, 42)], r=False))
    if not epi: m.append(rim((690, 42), (690, 150), 2.6, PAPER, .8))
    roof = [(HX0 - 36, EAVE + 8), (530, RIDGE), (HX1 + 36, EAVE + 8), (HX1 + 36, EAVE + 22), (HX0 - 36, EAVE + 22)]
    m.append(mass(roof, r=False))
    walls = [(HX0, EAVE), (HX1, EAVE), (HX1, 560), (HX0, 560)]
    m.append(poly_svg(walls, BODY, 1, "brush"))
    if epi:
        # shingle courses as white scrapes on the black roof
        m.append(flicks(s, [(HX0 - 30, EAVE + 6), (530, RIDGE + 6), (HX1 + 30, EAVE + 6)], 70, 0, 2, (16, 40), (1, 2)))
        # siding: black clapboard lines (detail in the light), eaves shadow band, porch roof shadow
        for yy in range(EAVE + 30, 560, 10):
            m.append(taper(seg((HX0, yy), (HX1, yy + 1), 10, .8), .6, 1.4, .6, INK, .55))
        m.append(mass([(HX0, EAVE + 18), (HX1, EAVE + 18), (HX1, EAVE + 46), (HX0, EAVE + 46)]))
        m.append(mass([(HX0, 344), (HX1, 344), (HX1, 560), (HX0, 560)]))
        m.append(lit([(HX0, 470), (300, 470), (420, 560), (HX0, 560)]))   # low sun under the porch roof, left
    else:
        # sky light along the gable edges, eaves, siding scratches thinning toward the ground
        m.append(rimpath(seg((HX0 - 36, EAVE + 8), (530, RIDGE), 8, 1), 4.6, PAPER, 1))
        m.append(rimpath(seg((530, RIDGE), (HX1 + 36, EAVE + 8), 8, 1), 2.6, PAPER, .8))
        m.append(rim((HX0 - 36, EAVE + 22), (HX1 + 36, EAVE + 22), 2.2, PAPER, .7))
        m.append(flicks(s, [(HX0 - 30, EAVE + 6), (530, RIDGE + 8), (HX1 + 30, EAVE + 6)], 50, 0, 2, (14, 40), (1, 2), light=(380, 110), fall=120, op=(.5, 1)))
        m.append(flicks(s, walls, 120 if day else 40, 0, 1.5, (14, 60), (1, 2.2), light=(HX0, EAVE), fall=180, op=(.4, .9)))
    # windows: black panes, sky glint as two hard diagonal slashes
    def window(x0, y0, w, h, lit_=False):
        o = [mass([(x0 - 7, y0 - 7), (x0 + w + 7, y0 - 7), (x0 + w + 7, y0 + h + 7), (x0 - 7, y0 + h + 7)], r=False)]
        fr = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        if lit_:
            o.append(poly_svg(fr, ACC, 1, "brush"))
            o.append(mass([(x0 + w / 2 - 3, y0), (x0 + w / 2 + 3, y0), (x0 + w / 2 + 3, y0 + h), (x0 + w / 2 - 3, y0 + h)], r=False))
            o.append(mass([(x0, y0 + h / 2 - 3), (x0 + w, y0 + h / 2 - 3), (x0 + w, y0 + h / 2 + 3), (x0, y0 + h / 2 + 3)], r=False))
        else:
            o.append(clipg(s, fr, lit([(x0 + 4, y0 + 30), (x0 + 30, y0), (x0 + 40, y0), (x0 + 4, y0 + 42)], r=False, filt="ink") +
                     lit([(x0 + 4, y0 + 52), (x0 + 50, y0 + 4), (x0 + 54, y0 + 4), (x0 + 4, y0 + 58)], r=False, filt="ink")))
            o.append(clipg(s, fr, mass([(x0 + w / 2 - 2, y0), (x0 + w / 2 + 2, y0), (x0 + w / 2 + 2, y0 + h), (x0 + w / 2 - 2, y0 + h)], r=False)))
        o.append(rim((x0 - 9, y0 + h + 7), (x0 + w + 9, y0 + h + 7), 3.4, PAPER if not epi else INK, .9))
        return "".join(o)
    def shutter(x0, y0, w, h):
        o = [mass([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], r=False)]
        for yy in range(int(y0 + 6), int(y0 + h - 3), 8):
            o.append(taper([(x0 + 3, yy), (x0 + w - 3, yy + 3)], .4, 1.4, .3, PAPER, .55 if not epi else .35))
        return "".join(o)
    for wx in (300, 430, 596, 726):
        m.append(window(wx, 210, 54, 84)); m.append(shutter(wx - 36, 205, 24, 94)); m.append(shutter(wx + 66, 205, 24, 94))
    m.append(window(290, 370, 84, 100))
    if epi:
        m.append(shutter(250, 365, 28, 110)); m.append(shutter(384, 365, 12, 110))
    else:
        m.append(shutter(252, 365, 26, 110)); m.append(shutter(386, 365, 26, 110))
    m.append(f'<circle cx="530" cy="128" r="17" fill="{INK}" filter="url(#brush)"/>')
    m.append(rimpath([(514, 124), (522, 114), (536, 112)], 2.4, PAPER, .9))
    # porch roof + posts + rails + deck
    pr = [(HX0 - 24, 318), (HX1 + 24, 318), (HX1 + 36, 344), (HX0 - 36, 344), ]
    m.append(mass(pr, r=False)); m.append(mass([(HX0 - 36, 344), (HX1 + 36, 344), (HX1 + 36, 356), (HX0 - 36, 356)], r=False))
    m.append(rim((HX0 - 24, 318), (HX1 + 24, 318), 3.2, PAPER, 1))
    if epi: m.append(rim((HX0 - 36, 345), (HX1 + 36, 345), 3, PAPER, .9))
    for px in POSTS:
        post = [(px - 8, 344), (px + 8, 344), (px + 8, 584), (px - 8, 584)]
        if epi:
            m.append(lit(post, r=False)); m.append(mass([(px + 3, 344), (px + 8, 344), (px + 8, 584), (px + 3, 584)], r=False))
        else:
            m.append(mass(post, r=False)); m.append(rim((px - 7, 350), (px - 7, 580), 2.6, PAPER, .85))
    for (a, b) in ((HX0 - 18, 384), (676, HX1 + 18)):
        m.append(taper([(a, 500), (b, 500)], 5, 5, 5, INK)); m.append(taper([(a, 568), (b, 568)], 4, 4, 4, INK))
        m.append(rim((a, 497), (b, 497), 2, PAPER, .8))
        x = a + 12
        while x < b - 6:
            m.append(taper([(x, 504), (x, 568)], 3, 3, 3, INK)); x += 17
    deck = [(HX0 - 36, 560), (HX1 + 36, 560), (HX1 + 54, 592), (HX0 - 54, 592)]
    m.append(mass(deck, r=False)); m.append(rim((HX0 - 54, 592), (HX1 + 54, 592), 3, PAPER, .9))
    m.append(mass([(HX0, 540), (HX1, 540), (HX1, 560), (HX0, 560)], r=False))
    # dusk: the beams light the facade; post shadows rake up the wall
    if dusk:
        for bm in beams:
            fac = clipg(s, walls, lit(walls, r=False))
            m.append(clipg(s, bm, fac))
            det = []
            for yy in range(EAVE + 30, 560, 10): det.append(taper(seg((HX0, yy), (HX1, yy + 1), 10, .8), .6, 1.4, .6, INK, .7))
            for px in POSTS:   # shadow of each post thrown up and away from the light
                Lx = bm[0][0]; dx = (px - Lx) * .55
                det.append(mass([(px - 9, 584), (px + 9, 584), (px + 9 + dx, EAVE), (px - 9 + dx * .9, EAVE)], r=False))
            det.append(mass([(HX0, 344), (HX1, 344), (HX1, 380), (HX0, 380)]))
            m.append(clipg(s, walls, clipg(s, bm, "".join(det))))
            for wx in (300, 430, 596, 726): m.append(clipg(s, bm, window(wx, 210, 54, 84)))
            m.append(clipg(s, bm, window(290, 370, 84, 100)))
            for px in POSTS: m.append(clipg(s, bm, rim((px - 7, 350), (px - 7, 580), 4, PAPER, 1)))
    mid.append("".join(m))

    # ---------------------------------------------------------------- study window (hs_window_study)
    sw = [window(690, 370, 84, 100, lit_=dusk), shutter(652, 365, 26, 110), shutter(786, 365, 26, 110)]
    if dusk:
        sw.append(f'<ellipse cx="732" cy="420" rx="110" ry="90" fill="{ACC}" fill-opacity=".22" filter="url(#glow)"/>')
        sw.append(poly_svg([(696, 470), (768, 470), (850, 560), (612, 560)], ACC, .9, "dry"))
    props.append(G("hs_window_study", "".join(sw)))

    # ---------------------------------------------------------------- front door (hs_door_front)
    d = []
    d.append(mass([(DX0 - 12, DY0 - 24), (DX1 + 12, DY0 - 24), (DX1 + 12, 562), (DX0 - 12, 562)], r=False))
    tr = [(DX0, DY0 - 14), (DX1, DY0 - 14), (DX1, DY0 + 4), (DX0, DY0 + 4)]
    d.append(lit(tr, r=False, filt="ink"))
    for i in range(1, 6): d.append(taper([(DX0 + i * (DX1 - DX0) / 6, DY0 - 14), (DX0 + i * (DX1 - DX0) / 6, DY0 + 4)], 2.4, 2.4, 2.4, INK))
    d.append(rim((DX0 - 12, DY0 - 24), (DX0 - 12, 562), 3, PAPER, .9))
    for (ya, yb) in ((18, 74), (86, 108), (120, 172)):
        d.append(rim((DX0 + 10, DY0 + yb), (DX0 + 94, DY0 + yb), 2, PAPER, .55))
        d.append(rim((DX0 + 10, DY0 + ya), (DX0 + 10, DY0 + yb), 1.6, PAPER, .45))
    d.append(f'<circle cx="{DX1 - 14}" cy="{DY0 + 104}" r="5.5" fill="{ACC if day or epi else PAPER}" filter="url(#ink)"/>')
    d.append(f'<circle cx="{DX1 - 14}" cy="{DY0 + 130}" r="3" fill="{PAPER}"/>')
    d.append(taper([(530, 362), (530, 378)], 2, 2, 2, INK))
    d.append(mass([(522, 378), (538, 378), (540, 398), (520, 398)], r=False))
    d.append(rimpath([(521, 380), (519, 397)], 1.6, PAPER, .9))
    for i in range(3):
        y0 = 592 + i * 16; hw = 90 + i * 14
        d.append(lit([(530 - hw, y0), (530 + hw, y0), (530 + hw + 4, y0 + 7), (530 - hw - 4, y0 + 7)], r=False))
        d.append(mass([(530 - hw - 4, y0 + 7), (530 + hw + 4, y0 + 7), (530 + hw + 8, y0 + 16), (530 - hw - 8, y0 + 16)], r=False))
    mat = [(468, 574), (592, 574), (600, 590), (460, 590)]
    d.append(lit(mat, r=False, filt="ink"))
    for i in range(7): d.append(taper([(488 + i * 14, 580), (490 + i * 14, 586)], 2.4, 2.4, 2, INK))
    props.append(G("hs_door_front", "".join(d)))

    # ---------------------------------------------------------------- mailbox
    mb = [mass([(938, 590), (950, 590), (952, 700), (936, 700)], r=False)]
    mb.append(f'<path d="M894,594 L894,568 Q894,546 918,546 L964,546 Q988,546 988,568 L988,594 Z" fill="{INK}" filter="url(#brush)"/>')
    mb.append(f'<ellipse cx="991" cy="572" rx="7" ry="22" fill="{INK}" filter="url(#brush)"/>')
    if not epi:
        mb.append(f'<path d="M897,568 Q897,550 918,550 L962,550 Q984,550 985,566 L960,562 L918,562 Q906,562 897,568 Z" fill="{PAPER}" filter="url(#brush)"/>')
        mb.append(rim((938, 594), (937, 698), 2, PAPER, .8))
    else:
        mb.append(f'<path d="M896,566 Q896,549 918,549 L962,549" fill="none" stroke="{PAPER}" stroke-width="2" stroke-opacity=".8" filter="url(#ink)"/>')
        bg.append(mass([(950, 700), (1056, 730), (1056, 744), (944, 704)]))
    mb.append(poly_svg([(964, 540), (974, 540), (974, 570), (964, 570)], ACC if day or epi else PAPER, 1, "ink"))
    mb.append(taper([(934, 595), (954, 595)], 4, 4, 4, INK))
    props.append(G("hs_mailbox", "".join(mb)))

    # ---------------------------------------------------------------- path to the outbuildings
    p = []
    cl = [(330, 706), (262, 646), (196, 596), (142, 552), (108, 514), (96, 488)]
    hw_ = lambda y: 5 + (y - HZ) * .17
    for (x, y) in cl[:-1]:
        r = hw_(y) * .55
        stone = [(x + math.cos(a) * r * 1.5, y + math.sin(a) * r * .55) for a in [i / 12 * 6.283 for i in range(12)]]
        if epi:
            p.append(mass(stone, filt="ink"))
        else:
            p.append(lit(stone, filt="ink")); p.append(mass([(x - r * 1.5, y + 1), (x + r * 1.5, y + 1), (x + r * 1.2, y + r * .55), (x - r * 1.2, y + r * .55)], filt="ink"))
    p.append(mass([(66, 470), (76, 470), (78, 540), (64, 540)], r=False))
    p.append(mass([(36, 462), (112, 458), (114, 486), (38, 490)], r=False))
    p.append(taper([(48, 474), (100, 472)], 2.4, 2.4, 2.4, PAPER, .9)); p.append(taper([(52, 481), (90, 480)], 1.8, 1.8, 1.8, PAPER, .7))
    gar = [(10, 430), (64, 408), (118, 430), (118, 462), (10, 462)]
    p.append(mass(gar, r=False)); p.append(rimpath([(10, 430), (64, 408)], 2.6, PAPER if not epi else INK, .9))
    p.append(rimpath([(30, 436), (64, 434)], 1.6, PAPER, .6))
    props.append(G("hs_path_outbuildings", "".join(p)))

    # ---------------------------------------------------------------- dusk: headlights + rain (fg, droppable)
    if dusk:
        hl = []
        for bm in beams:
            # rain lit inside the beams: dense white streaks; the beam body is a dry, hard-edged pale cone
            air = [(0, 560), (W, 560), (W, H), (0, H)]
            hl.append(clipg(s, bm, streaks((0, 120, W, H), 300, 98, (14, 50), (.8, 2), PAPER, (.35, .9))))
            # dust hanging in the beam: solid paper motes, denser near the lamps (no grey haze fill)
            near = [bm[0], lerp(bm[0], bm[1], .45), lerp(bm[0], bm[2], .45)]
            hl.append(speck((0, 120, W, H), 90, (.6, 1.6), PAPER, (1, 1), poly=bm))
            hl.append(speck((0, 120, W, H), 90, (.7, 1.9), PAPER, (1, 1), poly=near))
            # drive lit in the beam near the car
            gl = []
            for _ in range(900):
                y = random.uniform(600, H); t_ = (y - 600) / 192
                gl.append(f'<ellipse cx="{f(random.uniform(0, W))}" cy="{f(y)}" rx="{.8 + 3.2 * t_ * random.random():.1f}" ry="{.6 + 1.2 * t_ * random.random():.1f}"/>')
            hl.append(clipg(s, bm, f'<g fill="{PAPER}">{"".join(gl)}</g>'))
            hl.append(clipg(s, air, clipg(s, bm, rimpath(seg(bm[0], bm[1], 6, 1), 3, PAPER, .9) + rimpath(seg(bm[0], bm[2], 6, 1), 3, PAPER, .9))))
        # rain over the dark parts
        hl.append(streaks((0, 0, W, H), 220, 98, (16, 60), (.6, 1.3), PAPER, (.15, .45)))
        # the lamps themselves: white-hot discs low in the frame, hard flare spikes
        # the car is behind the camera: only the glare it throws on the wet gravel at the bottom edge
        for (cx, cy) in ((310, 800), (750, 800)):
            hl.append(lit([(cx - 190, H), (cx - 60, 772), (cx + 60, 772), (cx + 190, H)]))
            for k in range(5): hl.append(taper(seg((cx - 30 + k * 14, 772), (cx - 60 + k * 30, 700 - k * 6), 4, 2), 3, 1.4, .2, PAPER, .8))
        fg.append("".join(hl))

    # ---------------------------------------------------------------- epilogue: Beth, back turned, in the porch shadow
    if epi:
        bx, by = 436, 560
        b = []
        b.append(f'<path d="M{bx - 13},{by - 58} L{bx - 15},{by} L{bx - 3},{by} L{bx},{by - 40} L{bx + 3},{by} L{bx + 15},{by} L{bx + 13},{by - 58} Z" fill="{INK}" filter="url(#ink)"/>')
        torso = f'M{bx - 18},{by - 60} Q{bx - 22},{by - 98} {bx - 12},{by - 106} L{bx + 12},{by - 106} Q{bx + 22},{by - 98} {bx + 20},{by - 60} Q{bx},{by - 52} {bx - 18},{by - 60} Z'
        b.append(f'<path d="{torso}" fill="{ACC}" filter="url(#brush)"/>')
        b.append(f'<path d="M{bx + 14},{by - 100} Q{bx + 34},{by - 112} {bx + 44},{by - 134} L{bx + 52},{by - 132} Q{bx + 42},{by - 104} {bx + 22},{by - 84} Z" fill="{ACC}" filter="url(#ink)"/>')
        b.append(f'<path d="M{bx - 16},{by - 98} Q{bx - 26},{by - 84} {bx - 24},{by - 62} L{bx - 17},{by - 62} Q{bx - 16},{by - 82} {bx - 8},{by - 94} Z" fill="{INK}" filter="url(#ink)"/>')
        b.append(f'<path d="M{bx - 4},{by - 106} Q{bx - 14},{by - 80} {bx - 10},{by - 58} L{bx - 18},{by - 60} Q{bx - 22},{by - 98} {bx - 12},{by - 106} Z" fill="{INK}" filter="url(#ink)"/>')
        b.append(f'<ellipse cx="{bx}" cy="{by - 120}" rx="11" ry="13" fill="{INK}" filter="url(#ink)"/>')
        b.append(f'<circle cx="{bx + 2}" cy="{by - 135}" r="6" fill="{INK}" filter="url(#ink)"/>')
        b.append(f'<ellipse cx="{bx + 48}" cy="{by - 136}" rx="4" ry="5" fill="{INK}"/>')
        props.append(f'<g id="beth_back" transform="translate({2 * bx},0) scale(-1,1)">' + "".join(b) + "</g>")

    # ---------------------------------------------------------------- fg: hanging branches, gravel lip
    for (x, y, ang, ln, w, seed) in ((-30, -20, 2.35, 380, 14, 11), (60, -20, 2.7, 260, 9, 12), (1090, -20, -2.4, 400, 15, 13), (990, -20, -2.75, 260, 9, 14), (330, -20, 2.9, 140, 5, 15), (760, -10, -2.9, 150, 5, 16)):
        r3 = random.Random(seed); out = []
        def hang(x, y, ln, a, depth, w):
            if depth == 0 or ln < 8: return
            ex = x + math.sin(a) * ln; ey = y + math.cos(a) * ln * .8
            mx_, my_ = (x + ex) / 2 + r3.uniform(-8, 8), (y + ey) / 2
            out.append(taper([(x, y), (mx_, my_), (ex, ey)], w, w * .8, w * .5, INK, 1))
            for k in range(2): hang(ex, ey, ln * r3.uniform(.55, .75), a + r3.uniform(.3, .8) * (1 if k else -1), depth - 1, max(w * .6, 1))
        hang(x, y, ln * .5, (.55 if x < 500 else -.55), 5, w)
        fg.append("".join(out))
    fg.append(mass([(0, 770), (W, 776), (W, H), (0, H)]))
    fg.append(speck((0, 768, W, H), 60, (1, 3), PAPER if not epi else INK, (.4, .9)))
    fg.append(s.grain(.2))

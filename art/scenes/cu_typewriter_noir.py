"""C12 close-up, noir (v3): the Royal portable on Richard's desk, seen whole, linocut.
After the user's refs (Corona linocut, Remington pen drawing, inked 3/4 portables): one black mass with rounded
shoulders flaring to the base; paper only where it is gouged out (key rings, letters, lever stems, the typebar fan,
the ribbon, metal edges). The desk is lit by the east blinds (paper with dark slat shadows), so the machine reads as
a silhouette against it. Accent (one): the red half of the ribbon at the type guide.
The blank sheet's rect is written to cu_c12_typewriter/sheet.json (the game types onto it)."""
import sys, json, os; sys.path.insert(0, "art/lib"); sys.path.insert(0, "art/scenes")
from noirkit import *
from inkx import cr

SHEET = (382, 26, 292, 258)          # the game depends on this rect
CX = 528

def ell(cx, cy, rx, ry, fill, stroke=None, sw=0, filt="ink"):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{st} filter="url(#{filt})"/>'

def path(d, fill="none", stroke=PAPER, sw=2.4, filt="ink"):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" filter="url(#{filt})"/>'

def gouge(p0, p1, w=3):
    return taper([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), p1], .4, w, .3, PAPER, 1)

def key(out, kx, ky, r, ch, stem=26):
    out.append(taper([(kx, ky + r * .7), (kx + .5, ky + r * .7 + stem)], 2.6, 2.4, 2.2, PAPER, 1))
    out.append(ell(kx, ky, r, r * .9, INK, PAPER, 3.2))
    out.append(path(f"M{f(kx - r * .62)},{f(ky + r * .45)} A{f(r * .75)},{f(r * .7)} 0 0 0 {f(kx + r * .62)},{f(ky + r * .45)}", sw=1.4))
    out.append(f'<text x="{f(kx)}" y="{f(ky + r * .34)}" font-family="DejaVu Sans Mono, monospace" font-weight="bold" '
               f'font-size="{f(r * (1.0 if len(ch) == 1 else .5))}" fill="{PAPER}" text-anchor="middle" filter="url(#ink)">{ch}</text>')

def build(s):
    nk_defs(s, 63)
    ACC = s.ACC; random.seed(64)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    # desk under the window: lit paper cut by the slat shadows
    desk = [(0, 372), (W, 340), (W, H), (0, H)]
    bg.append(lit(desk, r=False, filt="dryA"))
    shadows = bands((W + 380, 300), (W + 520, H), (-260, H + 220), (-120, 250), 11, .34, .14, .5)
    bg.append(clipg(s, desk, "".join(mass(q, filt="brush") for q in shadows)))
    for k in range(18):
        y0 = 380 + k * 24 + random.uniform(-5, 5)
        bg.append(clipg(s, desk, taper(seg((0, y0), (W, y0 - 30 + random.uniform(-8, 8)), 14, 2), .2, 1.3, .2, INK, .7)))
    bg.append(mass([(0, 770), (W, 760), (W, H), (0, H)]))
    bg.append(lit([(930, 0), (1010, 0), (W, 120), (W, 230)], filt="dryB"))

    # sheet + paper rest
    x, y, w, h = SHEET
    mid.append(mass([(x - 70, 190), (x + w + 70, 190), (x + w + 60, 250), (x - 60, 250)], filt="brush"))
    mid.append(rimpath([(x - 70, 190), (x + w + 70, 190)], 2.4, PAPER, 1))
    sheet = [(x, y), (x + w, y + 2), (x + w + 4, y + h), (x - 4, y + h)]
    mid.append(lit(sheet, r=True))
    mid.append(f'<polygon points="{pts(sheet)}" fill="none" stroke="{INK}" stroke-width="2.2" filter="url(#ink)"/>')
    mid.append(taper([(x + w - 6, y + 10), (x + w - 2, y + h - 6)], .4, 2.2, .4, INK, .9))

    # carriage
    mid.append(f'<rect x="232" y="250" width="592" height="52" rx="24" fill="{INK}" filter="url(#brush)"/>')
    mid.append(rimpath([(256, 256), (540, 252), (800, 256)], 3.4, PAPER, 1))
    for xx in range(262, 800, 26):
        mid.append(taper([(xx, 264), (xx + 2, 294)], .6, 1.4, .6, PAPER, .55))
    mid.append(taper([(x - 40, 280), (x + w + 40, 281)], 3.2, 3.2, 3.2, PAPER, 1))
    for bx in (x + 60, x + w - 60):
        mid.append(f'<rect x="{bx - 10}" y="274" width="20" height="13" rx="4" fill="{INK}" stroke="{PAPER}" stroke-width="2"/>')
    for kx, sd in ((206, -1), (850, 1)):
        mid.append(f'<rect x="{kx - 22}" y="246" width="44" height="60" rx="10" fill="{INK}" stroke="{PAPER}" stroke-width="2.2" filter="url(#ink)"/>')
        for j in range(7):
            mid.append(taper([(kx - 15 + j * 5, 250), (kx - 15 + j * 5, 302)], 1, 1.4, 1, PAPER, .8))
        mid.append(ell(kx + sd * 30, 276, 9, 12, INK, PAPER, 2))
    mid.append(taper([(176, 262), (150, 238), (112, 232), (96, 244)], 6, 5, 5, INK))
    mid.append(rimpath([(176, 258), (150, 234), (114, 228)], 2.6, PAPER, 1))
    mid.append(ell(94, 246, 12, 9, PAPER, INK, 2.4))

    # body
    body = cr([(250, 302), (806, 302), (872, 330), (900, 420), (922, 540), (956, 660), (952, 744), (528, 756),
               (104, 744), (100, 660), (134, 540), (156, 420), (184, 330)], True)
    mid.append(f'<path d="{body}" fill="{INK}" filter="url(#brush)"/>')
    for k in range(16):
        t = k / 15; px = 820 + 120 * t ** .8; py = 312 + 400 * t
        mid.append(gouge((px - 18, py), (px - 2, py + 12), 3.2))
    mid.append(rimpath([(260, 304), (528, 300), (800, 304), (870, 332), (898, 420), (920, 540), (954, 660), (950, 740)], 3.6, PAPER, 1))
    for k in range(9):
        py = 360 + k * 40; px = 178 - k * 7
        mid.append(gouge((px + 4, py), (px + 16, py + 10), 2.2))
    mid.append(rimpath([(118, 700), (528, 712), (940, 700)], 2.4, PAPER, .9))

    # top deck: spools, ribbon, fan, guide
    for sx in (CX - 236, CX + 236):
        mid.append(ell(sx, 336, 62, 24, INK, PAPER, 2.6))
        mid.append(ell(sx, 334, 40, 14, INK, PAPER, 1.6))
        mid.append(ell(sx, 333, 7, 3.5, PAPER))
        mid.append(path(f"M{sx - 48},332 A50,18 0 0 1 {sx + 10},318", sw=3))
    rib = f"M{CX - 180},336 C{CX - 120},356 {CX - 70},322 {CX - 20},336 S{CX + 110},356 {CX + 180},336"
    mid.append(path(rib, sw=7)); mid.append(path(rib, stroke=INK, sw=2.2))
    fcx, fcy = CX, 470
    mid.append(path(f"M{fcx - 200},{fcy} A200,118 0 0 1 {fcx + 200},{fcy}", sw=3))
    mid.append(path(f"M{fcx - 120},{fcy} A120,70 0 0 1 {fcx + 120},{fcy}", sw=2))
    for k in range(37):
        a = math.radians(180 + 5 * k)
        if abs(math.cos(a)) > .98: continue
        p0 = (fcx + math.cos(a) * 192, fcy + math.sin(a) * 112); p1 = (fcx + math.cos(a) * 128, fcy + math.sin(a) * 76)
        mid.append(gouge(p0, p1, 3))
    mid.append(f'<rect x="{CX - 40}" y="352" width="80" height="9" fill="{INK}" stroke="{PAPER}" stroke-width="1.4"/>')
    mid.append(f'<rect x="{CX - 40}" y="361" width="80" height="8" fill="{ACC}" filter="url(#ink)"/>')
    for px in (CX - 12, CX + 6):
        mid.append(f'<rect x="{px}" y="338" width="7" height="62" fill="{PAPER}" filter="url(#ink)"/>')
    mid.append(f'<rect x="{CX - 14}" y="396" width="28" height="10" fill="{PAPER}" filter="url(#ink)"/>')
    mid.append(text(CX, 508, "R O Y A L", 34, PAPER, fam="DejaVu Serif, serif"))

    # keyboard
    rows = ["234567890-", "QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    for r_, keys in enumerate(rows):
        r = 21 + r_ * .8; sp = 62 + r_ * 1.5
        n = len(keys); x0 = CX - (n - 1) * sp / 2 + (r_ - 1.5) * 8
        for i, ch in enumerate(keys):
            kx = x0 + i * sp; t = (i - (n - 1) / 2) / ((n - 1) / 2)
            key(mid, kx, 548 + r_ * 44 + 6 * t * t, r, ch, 20)
    key(mid, 146, 640, 22, "LOCK", 16); key(mid, 154, 684, 23, "SHIFT", 14)
    key(mid, 912, 640, 22, "←", 16); key(mid, 904, 684, 23, "SHIFT", 14)
    mid.append(f'<rect x="300" y="722" width="456" height="16" rx="8" fill="{INK}" stroke="{PAPER}" stroke-width="3" filter="url(#ink)"/>')
    mid.append(text(CX, 752, "ROYAL TYPEWRITER COMPANY INC.", 11, PAPER, fam="DejaVu Sans Mono, monospace"))

    # dust cloth heap, lower left
    cl = [(-40, 470), (40, 440), (110, 470), (126, 560), (108, 650), (140, 760), (-40, 800)]
    fg.append(f'<path d="{cr(cl, True)}" fill="{INK}" filter="url(#brush)"/>')
    for k in range(8):
        sx = -30 + k * 18
        fg.append(clipg(s, cl, taper([(sx + 20, 452 + k * 4), (sx + 48 + random.uniform(-8, 8), 560), (sx + 30 + random.uniform(-8, 8), 660), (sx + 60, 800)],
                                     .3, random.uniform(2.6, 5.4), .3, PAPER, 1)))
    fg.append(rimpath([(-30, 466), (40, 444), (108, 472), (124, 556)], 3.2, PAPER, 1))
    fg.append(speck((560, 0, W, 360), 60, (.5, 1.6), PAPER, (.45, .9)))

if __name__ == "__main__":
    s = Scene("cu_c12_typewriter", accent="#c8141e", seed=12)
    build(s)
    out = "art/scenes/cu_c12_typewriter"
    s.save(out)
    from pure import purify; purify(out + "/scene.svg", s.ACC)
    json.dump({"sheet": SHEET, "size": [W, H]}, open(out + "/sheet.json", "w"))

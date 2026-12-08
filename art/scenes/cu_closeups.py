# Close-ups C01..C14 (ink style). Run: python3 -I art/scenes/cu_closeups.py
# NOTE: C04 is now drawn by coat_hooks_ink.py and C09 by lily_sketch_pencil.py (preview.png); c04()/c09() here are the old versions.
import sys, os, math, random
sys.path.insert(0, "art/lib")
from ink import *

FONT = "Courier New, Liberation Mono, monospace"
GREY = "#6f6a60"; PEN = "#4a463f"
OUT = "art/scenes"

def T(x, y, t, size=18, fill=INK, anchor="middle", rot=0, weight="bold", style="normal", op=1, ls=0):
    t = t.replace("&", "&amp;")
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" font-style="{style}" '
            f'fill="{fill}" fill-opacity="{op}" text-anchor="{anchor}" letter-spacing="{ls}"{tr}>{t}</text>')

def R(x, y, w, h, fill=INK, sw=3, stroke=PAPER, rot=0, rx=0, op=1, filt="ink", extra=""):
    tr = f' transform="rotate({rot} {x+w/2} {y+h/2})"' if rot else ''
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" fill-opacity="{op}"{s}{tr} '
            f'filter="url(#{filt})" {extra}/>')

def G(inner, rot=0, c=(0, 0), idv=None):
    i = f' id="{idv}"' if idv else ''
    tr = f' transform="rotate({rot} {c[0]} {c[1]})"' if rot else ''
    return f'<g{i}{tr}>{inner}</g>'

def base(name, accent, seed=1, ground="black", streaks=True):
    s = Scene(name, accent=accent, vp=(528, 396), seed=seed)
    _P, _e, _p = s.P, s.ell, s.path
    s.P = lambda poly, fill, sw=0, stroke=PAPER, op=1, filt="ink": _P(poly, fill, sw, stroke, op, filt)
    s.ell = lambda cx, cy, rx, ry, fill, sw=0, stroke=PAPER, op=1, filt="ink": _e(cx, cy, rx, ry, fill, sw, stroke, op, filt)
    s.path = lambda d, fill="none", sw=2, stroke=PAPER, op=1, filt="ink": _p(d, fill, sw, stroke, op, filt)
    s.bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    if streaks:
        edge = [(0, 0), (W, 0), (W, H), (0, H)]
        s.bg.append(s.rad_lines(edge, 120, PAPER, 1.3, .55, r0=(470, 760), ln=(50, 190)))
    return s

def finish(s, folder, dust=40):
    s.fg.append(s.dust(dust, (0, 0, W, H))); s.fg.append(s.grain())
    s.save(os.path.join(OUT, folder))

def rot_pt(p, c, a):
    a = math.radians(a); x, y = p[0]-c[0], p[1]-c[1]
    return (c[0]+x*math.cos(a)-y*math.sin(a), c[1]+x*math.sin(a)+y*math.cos(a))

# ---------------------------------------------------------------- C01
def c01():
    s = base("c01", "#e0bf2a", 11); A = s.ACC
    door = [(150, 40), (906, 40), (906, 520), (150, 520)]
    s.mid.append(s.P(door, INK, 3.5))
    s.mid.append(s.ang_lines(door, 90, 17, PAPER, 1.2, .45, .3))
    s.mid.append(s.P([(190, 70), (470, 70), (470, 140), (190, 140)], INK, 2.2))
    s.mid.append(s.P([(190, 330), (460, 330), (460, 480), (190, 480)], INK, 2.2))
    s.mid.append(s.dots([(190, 330), (460, 330), (460, 480), (190, 480)], 8, 1.6, PAPER, op=.55))
    # lock plate
    s.props.append(s.ell(700, 250, 98, 98, INK, 3.5, PAPER))
    s.props.append(s.ell(700, 250, 74, 74, PAPER, 3, PAPER))
    s.props.append(s.ell(700, 250, 52, 52, INK, 3, PAPER))
    for k in range(4):
        a = k*math.pi/2+.6; s.props.append(s.ell(700+math.cos(a)*86, 250+math.sin(a)*86, 4, 4, PAPER))
    # key (side view, shaft goes into cylinder at 700,250)
    key = []
    key.append(s.ell(300, 250, 78, 78, A, 4, PAPER))
    key.append(s.ell(300, 250, 34, 34, INK, 4, PAPER))
    key.append(s.P([(372, 232), (690, 232), (690, 268), (372, 268)], A, 4, PAPER))
    key.append(s.P([(560, 268), (690, 268), (690, 304), (664, 304), (664, 286), (640, 286), (640, 304), (600, 304), (600, 286), (560, 286)], A, 4, PAPER))
    key.append(s.ang_lines([(372, 232), (690, 232), (690, 304), (372, 304)], 60, 9, INK, 1.1, .6, .3))
    for a in range(0, 360, 40):
        key.append(s.L((300+math.cos(math.radians(a))*50, 250+math.sin(math.radians(a))*50), (300+math.cos(math.radians(a))*68, 250+math.sin(math.radians(a))*68), 2, INK, .8))
    s.props.append(f'<g id="hs_front_key">{"".join(key)}</g>')
    # shadow cut under key
    s.props.append(s.L((370, 330), (680, 330), 2, PAPER, .5))
    # mat
    mat = [(110, 600), (946, 600), (1010, 760), (46, 760)]
    s.props.append(f'<g id="hs_mat">{s.P(mat, INK, 4)}{s.ang_lines(mat, 0, 11, PAPER, 1.3, .7, .2)}'
                   f'{s.P([(260, 636), (796, 636), (830, 724), (226, 724)], INK, 3)}'
                   f'{T(528, 700, "WELCOME", 56, PAPER, ls=14)}'
                   # worn gaps
                   f'{R(402, 676, 26, 6, INK, 0)}{R(600, 690, 30, 5, INK, 0)}</g>')
    s.fg.append(s.L((150, 540), (906, 540), 2, PAPER, .6))
    finish(s, "cu_c01_key_mat")

# ---------------------------------------------------------------- C02
def c02(on, folder):
    s = base("c02", "#d9342b", 21); A = s.ACC
    body = [(190, 260), (840, 260), (900, 330), (900, 600), (130, 600), (130, 330)]
    s.props.append(s.P(body, INK, 4))
    s.props.append(s.P([(190, 260), (840, 260), (900, 330), (130, 330)], INK, 3.5))
    s.props.append(s.dots([(190, 260), (840, 260), (900, 330), (130, 330)], 8, 1.7, PAPER, op=.7))
    # cassette window
    s.props.append(R(220, 372, 330, 128, INK, 3.5))
    for cx in (320, 450):
        s.props.append(s.ell(cx, 436, 34, 34, PAPER, 3)); s.props.append(s.ell(cx, 436, 11, 11, INK))
    s.props.append(s.L((220, 372), (550, 500), 1.6, PAPER, .45))
    # buttons
    for i in range(4):
        s.props.append(R(600+i*70, 380, 54, 34, PAPER, 3)); s.props.append(R(600+i*70, 440, 54, 34, INK, 3))
    # light
    cx, cy = 820, 395
    if on:
        s.props.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="{A}" fill-opacity=".55" filter="url(#soft)"/>')
        s.props.append(s.ell(cx, cy, 24, 24, A, 3.5, PAPER))
        for a in range(0, 360, 30):
            r = math.radians(a)
            s.props.append(s.L((cx+math.cos(r)*40, cy+math.sin(r)*40), (cx+math.cos(r)*74, cy+math.sin(r)*74), 2.2, A))
        s.props.append(s.ell(cx-7, cy-7, 6, 6, PAPER))
    else:
        s.props.append(s.ell(cx, cy, 24, 24, INK, 3.5, PAPER)); s.props.append(s.ell(cx-7, cy-7, 5, 5, PAPER, op=.5))
    # label on base
    s.props.append(R(230, 520, 380, 54, PAPER, 3, INK, rot=-1.2))
    s.props.append(T(420, 556, "DO NOT ERASE. B.", 26, INK, rot=-1.2, style="italic"))
    # speaker grille
    for i in range(7): s.props.append(s.L((640, 520+i*8), (860, 520+i*8), 2, PAPER, .7))
    # coiled cord
    cord = ""
    for i in range(9):
        cord += s.ell(250+i*28, 690, 42, 26, "none", 4, PAPER, op=1)
    s.props.append(cord)
    s.props.append(s.path("M130,600 C100,660 150,690 208,690", "none", 4, PAPER))
    s.props.append(s.path("M520,690 C640,740 800,700 960,730 L1010,736", "none", 4, PAPER))
    s.props.append(R(1002, 724, 36, 26, PAPER, 3, rot=8))
    finish(s, folder)

# ---------------------------------------------------------------- C03
def c03():
    s = base("c03", "#6fa8b8", 31); A = s.ACC
    fr = (230, 90, 600, 600)
    s.props.append(R(fr[0], fr[1], fr[2], fr[3], INK, 5))
    s.props.append(s.ang_lines([(230, 90), (830, 90), (830, 690), (230, 690)], 45, 9, PAPER, 1.1, .5, .3))
    s.props.append(R(262, 122, 536, 536, INK, 4))
    s.props.append(R(280, 140, 500, 500, A, 3, op=.55))
    s.props.append(R(290, 150, 480, 480, INK, 4))
    # photo placeholder
    s.props.append(f'<g id="hs_photo_area">{R(310, 170, 440, 440, "#d6d0bd", 3, PAPER, filt="ink")}'
                   f'{T(530, 395, "PHOTO", 24, GREY, weight="normal", ls=6)}</g>')
    # corner highlights (glass glare)
    s.props.append(s.P([(330, 180), (470, 180), (330, 320)], PAPER, 0, op=.18))
    for cx, cy in [(246, 106), (814, 106), (246, 674), (814, 674)]:
        s.props.append(s.ell(cx, cy, 7, 7, A, 2.5, PAPER))
    # hanging wire + nail
    s.props.append(s.path("M300,90 L528,24 L760,90", "none", 2.5, PAPER))
    s.props.append(s.ell(528, 24, 9, 9, A, 3, PAPER))
    finish(s, "cu_c03_family_photo_frame")

# ---------------------------------------------------------------- C04
def c04():
    s = base("c04", "#e0bf2a", 41); A = s.ACC
    rail = [(60, 130), (996, 130), (996, 190), (60, 190)]
    s.props.append(s.P(rail, INK, 4)); s.props.append(s.ang_lines(rail, 0, 10, PAPER, 1.2, .6, .2))
    for x in (230, 528, 826):
        s.props.append(s.path(f"M{x},160 L{x},200 Q{x},235 {x+34},228", "none", 7, PAPER))
        ss = s.ell(x, 160, 10, 10, PAPER, 2)
        s.props.append(ss)
    # yellow raincoat (left): hooded, hanging
    ray = [(150, 235), (230, 215), (310, 235), (360, 330), (380, 720), (86, 720), (100, 330)]
    s.props.append(f'<g id="hs_raincoat">{s.P(ray, A, 4)}{s.ang_lines(ray, 80, 12, INK, 1.3, .75, .25)}'
                   f'{s.P([(170, 240), (230, 300), (290, 240), (230, 215)], INK, 3)}'
                   f'{s.path("M230,300 L230,720", "none", 3, INK)}'
                   f'{s.ell(246, 420, 6, 6, INK)}{s.ell(246, 500, 6, 6, INK)}{s.ell(246, 580, 6, 6, INK)}'
                   f'{s.path("M100,330 C70,450 70,600 86,720", "none", 3, INK)}</g>')
    # gray overcoat (middle)
    oc = [(440, 238), (528, 220), (616, 238), (680, 340), (700, 740), (356, 740), (376, 340)]
    s.props.append(f'<g id="hs_overcoat">{s.P(oc, INK, 4)}{s.dots(oc, 8, 2.0, PAPER, op=.5)}'
                   f'{s.ang_lines(oc, 80, 16, PAPER, 1.0, .55, .4)}'
                   f'{s.P([(480, 236), (528, 300), (576, 236)], INK, 3)}'
                   f'{s.path("M528,300 L528,740", "none", 3, PAPER)}'
                   f'{s.path("M376,340 C350,500 350,640 356,740", "none", 3, PAPER)}'
                   f'{s.ell(552, 430, 7, 7, INK, 2.5, PAPER)}{s.ell(552, 520, 7, 7, INK, 2.5, PAPER)}</g>')
    # empty hook + clean circle
    circ = s.ell(826, 470, 92, 118, "none", 3, PAPER)
    s.props.append(f'<g id="hs_empty_hook">{s.ell(826, 470, 92, 118, INK, 3, PAPER)}{s.dots([(734, 352), (918, 352), (918, 588), (734, 588)], 8, 1.7, PAPER, op=.0)}</g>')
    # halftone clean circle as lighter patch inside dirty wall
    wall = [(740, 200), (990, 200), (990, 760), (740, 760)]
    s.mid.append(s.ang_lines(wall, 90, 14, PAPER, 1.0, .45, .35))
    s.props.append(s.ell(826, 470, 84, 110, PAPER, 0, op=.9))
    s.props.append(s.ell(826, 470, 84, 110, INK, 0, op=.0))
    s.props.append(s.dots([(740, 360), (912, 360), (912, 580), (740, 580)], 7, 1.4, INK, op=.0))
    s.props.append(s.ell(826, 470, 84, 110, "none", 3, INK))
    # match the hall: seen from the hall the order is mirror, overcoat, raincoat (left to right)
    flip = '<g transform="translate(1056 0) scale(-1 1)">'
    s.mid = [flip] + s.mid + ['</g>']; s.props = [flip] + s.props + ['</g>']
    finish(s, "cu_c04_coat_hooks")

# ---------------------------------------------------------------- C05
def c05():
    s = base("c05", "#d9342b", 51); A = s.ACC
    x0, y0, w = 230, 70, 596
    s.props.append(R(x0-8, y0-8, w+16, 664, INK, 4))
    s.props.append(R(x0, y0, w, 650, PAPER, 3, INK))
    s.props.append(R(x0, y0, w, 100, INK, 3, INK))
    s.props.append(T(528, y0+66, "OCTOBER 1991", 40, PAPER, ls=4))
    s.props.append(s.ell(528, y0-10, 11, 11, PAPER, 2.5, INK))
    cw = w/7; hy = y0+100; ch = 106
    for i, d in enumerate("SMTWTFS"):
        s.props.append(T(x0+cw*(i+.5), hy+26, d, 20, INK))
    gy = hy+38
    for r in range(6): s.props.append(s.L((x0, gy+r*ch), (x0+w, gy+r*ch), 2, INK, .9))
    for c in range(8): s.props.append(s.L((x0+c*cw, gy), (x0+c*cw, gy+5*ch), 2, INK, .9))
    s.props.append(s.L((x0, gy+5*ch), (x0+w, gy+5*ch), 2, INK))
    pos = {}
    for d in range(1, 32):
        idx = 2+d-1; r, c = divmod(idx, 7)
        cx0 = x0+c*cw; cy0 = gy+r*ch; pos[d] = (cx0, cy0)
        s.props.append(T(cx0+8, cy0+24, str(d), 20, INK, anchor="start", weight="bold" if c in (0, 6) else "normal"))
    # 18 red circle
    cx0, cy0 = pos[18]
    s.props.append(s.path(f"M{cx0+30},{cy0+14} C{cx0+84},{cy0+4} {cx0+92},{cy0+78} {cx0+44},{cy0+80} C{cx0-6},{cy0+84} {cx0-12},{cy0+16} {cx0+36},{cy0+6} C{cx0+50},{cy0+4} {cx0+60},{cy0+8} {cx0+64},{cy0+12}", "none", 5, A))
    # 23 star
    cx0, cy0 = pos[23]; scx, scy = cx0+cw/2, cy0+66
    star = []
    for k in range(10):
        rr = 20 if k % 2 == 0 else 8; a = -math.pi/2+k*math.pi/5
        star.append((scx+rr*math.cos(a), scy+rr*math.sin(a)))
    s.props.append(s.P(star, A, 2.5, INK))
    # 25 pencil note
    cx0, cy0 = pos[25]
    s.props.append(T(cx0+cw/2, cy0+70, "hide it", 17, PEN, rot=-7, style="italic", weight="normal", op=.5))
    finish(s, "cu_c05_calendar_oct1991", 30)

# ---------------------------------------------------------------- C06
def c06():
    s = base("c06", "#e0bf2a", 61); A = s.ACC
    jk = [(120, 40), (936, 40), (960, 760), (96, 760)]
    s.mid.append(s.P(jk, INK, 4)); s.mid.append(s.dots(jk, 9, 1.8, PAPER, op=.35))
    s.mid.append(s.ang_lines(jk, 100, 20, PAPER, 1.0, .35, .4))
    # stitching seam
    s.mid.append(s.L((528, 40), (528, 760), 3, PAPER, .8))
    for y in range(60, 760, 22): s.mid.append(s.L((518, y), (538, y), 2, PAPER, .6))
    # pockets
    for (px, py, pw, ph) in [(160, 330, 300, 330), (598, 330, 300, 330)]:
        s.props.append(s.P([(px, py), (px+pw, py), (px+pw, py+ph), (px, py+ph)], INK, 4))
        s.props.append(s.P([(px-12, py-6), (px+pw+12, py-6), (px+pw+12, py+52), (px-12, py+52)], INK, 4))
        for sx in range(int(px), int(px+pw), 28): s.props.append(s.L((sx, py+60), (sx+14, py+60), 1.8, PAPER, .6))
    # left: key ring + brass key + car keys + bottle opener
    ring = s.ell(300, 360, 66, 66, "none", 7, PAPER)
    kk = (f'{s.ell(285, 520, 40, 40, A, 4, PAPER)}{s.ell(285, 520, 16, 16, INK, 3, PAPER)}'
          f'{s.P([(325, 506), (465, 506), (465, 534), (440, 534), (440, 552), (415, 552), (415, 534), (325, 534)], A, 4, PAPER)}')
    s.props.append(f'<g id="hs_key_ring">{ring}{kk}</g>')
    # car keys
    ck = (f'{s.P([(400, 400), (450, 380), (470, 450), (420, 470)], INK, 4)}{s.ell(436, 424, 8, 8, PAPER)}'
          f'{s.P([(350, 436), (385, 430), (400, 560), (360, 566)], PAPER, 3.5, INK)}'
          f'{s.P([(378, 430), (410, 426), (420, 560), (394, 566)], PAPER, 3.5, INK)}')
    s.props.append(ck)
    s.props.append(s.path("M236,376 L222,420", "none", 5, PAPER))
    # opener
    s.props.append(s.P([(190, 410), (226, 400), (238, 470), (202, 480)], PAPER, 3, INK))
    s.props.append(s.ell(212, 430, 8, 8, INK, 0))
    s.props.append(s.P([(150, 556), (468, 556), (468, 664), (150, 664)], INK, 4))
    s.props.append(s.dots([(150, 556), (468, 556), (468, 664), (150, 664)], 9, 1.8, PAPER, op=.35))
    s.props.append(T(309, 612, "brass key", 18, PAPER, weight="normal"))
    # right: folded bus ticket stub
    st = (f'{s.P([(640, 330), (860, 308), (872, 480), (652, 502)], PAPER, 4, INK)}'
          f'{s.L((750, 320), (762, 492), 2.5, INK, .7)}'
          f'{T(700, 382, "BUS", 28, INK, rot=-5)}{T(700, 410, "ONE WAY", 18, INK, rot=-5)}'
          f'{T(808, 372, "No. 0412", 16, INK, rot=-5)}'
          f'{s.ell(808, 440, 14, 14, A, 3, INK)}')
    s.props.append(f'<g id="hs_bus_stub">{st}</g>')
    s.props.append(s.P([(610, 560), (886, 560), (886, 664), (610, 664)], INK, 4))
    s.props.append(s.dots([(610, 560), (886, 560), (886, 664), (610, 664)], 9, 1.8, PAPER, op=.35))
    finish(s, "cu_c06_jacket_pockets")

# ---------------------------------------------------------------- C07
def c07():
    s = base("c07", "#e0775b", 71); A = s.ACC
    box = (90, 70, 876, 650)
    s.props.append(R(*box, INK, 5)); s.props.append(R(110, 90, 836, 610, INK, 3))
    cells = [(130, 110, 300, 190), (450, 110, 220, 190), (690, 110, 236, 190),
             (130, 320, 300, 160), (690, 320, 236, 160), (130, 500, 300, 180), (450, 500, 220, 180), (690, 500, 236, 180)]
    for c in cells:
        s.props.append(R(*c, INK, 3.5))
        s.props.append(s.ang_lines([(c[0], c[1]), (c[0]+c[2], c[1]), (c[0]+c[2], c[1]+c[3]), (c[0], c[1]+c[3])], 70, 14, PAPER, 1, .25, .4))
    # big centre compartment
    cc = (450, 320, 220, 160)
    s.props.append(R(*cc, INK, 5))
    # hooks in small cells
    for (hx, hy) in [(190, 190), (260, 230), (340, 170), (500, 200), (580, 240), (760, 180), (840, 240)]:
        s.props.append(s.path(f"M{hx},{hy} L{hx},{hy+36} Q{hx},{hy+56} {hx+16},{hy+50} Q{hx+28},{hy+44} {hx+20},{hy+30}", "none", 3, PAPER))
        s.props.append(s.ell(hx, hy-6, 5, 5, PAPER, 2))
    # a bobber & spinner
    s.props.append(s.ell(220, 400, 34, 34, PAPER, 3)); s.props.append(s.P([(190, 400), (250, 400), (240, 420), (200, 420)], A, 3))
    s.props.append(s.P([(760, 380), (860, 400), (760, 430)], PAPER, 3))
    for (sx, sy) in [(170, 560), (230, 620), (330, 580), (780, 560), (860, 620)]:
        s.props.append(s.ell(sx, sy, 20, 8, PAPER, 2.5))
    # cassette in centre (micro-cassette)
    s.props.append(f'<g id="hs_cassette_oct18">{R(468, 356, 190, 118, PAPER, 4, INK, rot=-6)}'
                   f'{R(486, 366, 154, 52, INK, 3, INK, rot=-6, op=.0)}'
                   f'{T(563, 405, "Oct 18", 26, INK, rot=-6)}'
                   f'{s.ell(504, 452, 14, 14, INK, 3, INK, op=1)}{s.ell(618, 440, 14, 14, INK, 3, INK)}</g>')
    # rubber worm over it (accent)
    worm = "M440,300 C500,330 540,360 580,350 C630,340 650,380 700,420 C740,450 760,420 740,400"
    s.props.append(f'<g id="hs_rubber_worm">{s.path("M430,330 C500,370 520,330 580,340 C660,356 640,420 700,396", "none", 30, INK)}'
                   f'{s.path("M430,330 C500,370 520,330 580,340 C660,356 640,420 700,396", "none", 24, A)}'
                   f'{"".join(s.L((470+i*22, 340+(8 if i%2 else -4)), (476+i*22, 358+(8 if i%2 else -4)), 2, INK, .7) for i in range(9))}</g>')
    # the strip of tape on the lid's edge, as seen in the boathouse
    s.props.append(R(392, 44, 272, 44, "#3fa89a", 3, INK, rot=-1.5))
    s.props.append(T(528, 74, "ROSE: DON'T TOUCH", 20, INK, rot=-1.5))
    finish(s, "cu_c07_tackle_box")

# ---------------------------------------------------------------- C08
def c08():
    s = base("c08", "#6bc18d", 81); A = s.ACC
    # a round biscuit tin seen from above: green rim, dark inside, the lid leaning at the edge
    s.mid.append(s.ell(528, 400, 488, 382, A, 5, INK))
    for k in range(48):
        a = k / 48 * math.tau
        s.mid.append(s.L((528 + math.cos(a) * 470, 400 + math.sin(a) * 366), (528 + math.cos(a) * 486, 400 + math.sin(a) * 380), 2, INK, .7))
    s.mid.append(s.ell(528, 400, 450, 348, INK, 4, PAPER))
    s.props.append('<g transform="translate(528 400) scale(.8) translate(-528 -400)">')
    # thread spool & buttons & needles
    s.props.append(R(150, 600, 80, 80, PAPER, 3.5, rx=8)); s.props.append(R(140, 590, 100, 14, INK, 3)); s.props.append(R(140, 676, 100, 14, INK, 3))
    s.props.append(s.ang_lines([(150, 604), (230, 604), (230, 676), (150, 676)], 0, 7, INK, 2, .9, .1))
    for i, (bx, by) in enumerate([(280, 640), (330, 660), (380, 630)]):
        s.props.append(s.ell(bx, by, 18, 18, PAPER, 3)); s.props.append(s.ell(bx-5, by-4, 3, 3, INK)); s.props.append(s.ell(bx+5, by+4, 3, 3, INK))
    for i in range(3): s.props.append(s.L((560, 660+i*14), (780, 650+i*14), 2.5, PAPER))
    # recorder (silver micro-cassette recorder)
    rc = (150, 130, 280, 150)
    rec = (f'{R(rc[0], rc[1], rc[2], rc[3], PAPER, 4, INK, rx=10)}'
           f'{R(rc[0]+14, rc[1]+14, 150, 70, INK, 3, INK, rx=4)}{s.ell(rc[0]+60, rc[1]+49, 18, 18, PAPER, 2)}{s.ell(rc[0]+120, rc[1]+49, 18, 18, PAPER, 2)}'
           f'{s.ell(rc[0]+60, rc[1]+49, 5, 5, INK)}{s.ell(rc[0]+120, rc[1]+49, 5, 5, INK)}'
           f'{R(rc[0]+14, rc[1]+96, 40, 38, INK, 3, INK, rx=3)}{R(rc[0]+62, rc[1]+96, 40, 38, A, 3, INK, rx=3)}{R(rc[0]+110, rc[1]+96, 40, 38, INK, 3, INK, rx=3)}'
           f'{s.ell(rc[0]+240, rc[1]+30, 14, 14, A, 3, INK)}')
    for i in range(8): rec += s.L((rc[0]+190, rc[1]+60+i*10), (rc[0]+260, rc[1]+60+i*10), 2, INK)
    s.props.append(f'<g id="hs_recorder">{G(rec, 0).replace("<g>", "<g transform=\"translate(-60 -10) scale(1.4)\">")}</g>')
    # rubber band: a loose double loop
    s.props.append(s.ell(260, 560, 130, 50, "none", 9, A, filt="ink"))
    s.props.append(s.ell(290, 560, 108, 36, "none", 8, A, filt="ink"))
    s.props.append(f'<g id="hs_rubber_band"></g>')
    # index card
    cd = (540, 120, 380, 360)
    lines = ["If you're reading this", "I'm either in trouble or", "I was right.", "The tapes tell it.", "Start with the one", "in the machine.", "Whatever they say I did,", "I didn't.", "R."]
    card = R(*cd, PAPER, 4, INK, rot=4)
    for i in range(9): card += s.L((cd[0]+10, cd[1]+78+i*30-4), (cd[0]+cd[2]-10, cd[1]+78+i*30-4), 1, "#9bb", .0)
    card += s.L((cd[0], cd[1]+46), (cd[0]+cd[2], cd[1]+46), 2.5, A)
    for i, ln in enumerate(lines):
        card += T(cd[0]+22, cd[1]+78+i*30, ln, 19, INK, anchor="start", style="italic", weight="normal")
    s.props.append(f'<g id="hs_index_card">{G(card, 4, (cd[0]+cd[2]/2, cd[1]+cd[3]/2))}</g>')
    s.props.append('</g>')
    finish(s, "cu_c08_sewing_tin")

# ---------------------------------------------------------------- C09
def c09():
    s = base("c09", "#b3382e", 91, streaks=False); A = s.ACC
    sh = [(110, 50), (950, 50), (950, 745), (110, 745)]
    s.mid.append(s.P(sh, PAPER, 4, INK))
    for y in (140, 700):
        pass
    for y in range(90, 720, 130):
        s.mid.append(s.ell(86, y, 14, 14, INK, 0)); s.mid.append(s.ell(86, y, 7, 7, PAPER, 0, filt="ink"))
    pencil = lambda: None
    # drawing frame region
    # lake lines
    for i in range(14):
        y = 330+i*9; s.props.append(s.L((150+random.uniform(0, 60), y), (910-random.uniform(0, 60), y), 1.1, PEN, .55))
    # distant shore
    s.props.append(s.path("M150,320 L300,300 L430,312 L520,296 L660,310 L910,296", "none", 1.8, PEN))
    # boathouse (right)
    bh = [(560, 250), (870, 250), (870, 510), (560, 510)]
    s.props.append(s.P([(540, 250), (715, 150), (890, 250)], "none", 2.4, PEN, filt="ink"))
    s.props.append(s.P(bh, "none", 2.4, PEN))
    for x in range(580, 870, 24): s.props.append(s.L((x, 250), (x, 510), 1.2, PEN, .7))
    s.props.append(s.P([(660, 360), (770, 360), (770, 510), (660, 510)], INK, 2.4, PEN, op=.9))
    s.props.append(s.ang_lines(bh, 20, 8, PEN, 1.0, .45, .4))
    s.props.append(s.path("M560,510 L890,510 M600,510 L600,560 M700,510 L700,560 M800,510 L800,560", "none", 2, PEN))
    # car front view (left). Mirrored about its centre so the broken lamp is the car's RIGHT one
    # (the viewer's left), as the body-shop receipt and the chapter 4 card have it.
    cx = 340
    s.props.append(f'<g transform="translate({2*cx} 0) scale(-1 1)">')
    body = [(cx-190, 560), (cx-170, 420), (cx-90, 350), (cx+90, 350), (cx+170, 420), (cx+190, 560)]
    s.props.append(s.P(body, PAPER, 3, PEN))
    s.props.append(s.P([(cx-70, 360), (cx+70, 360), (cx+110, 420), (cx-110, 420)], "none", 2.4, PEN))
    s.props.append(s.ang_lines([(cx-70, 360), (cx+70, 360), (cx+110, 420), (cx-110, 420)], 60, 7, PEN, 1.0, .65, .2))
    s.props.append(s.P([(cx-180, 440), (cx+180, 440), (cx+190, 560), (cx-190, 560)], "none", 2.4, PEN))
    # headlights: left lit, right dark
    s.props.append(s.ell(cx-120, 475, 36, 28, PAPER, 3, PEN)); s.props.append(s.ell(cx-120, 475, 14, 12, "none", 1.5, PEN))
    s.props.append(s.ell(cx+120, 475, 36, 28, INK, 3, PEN)); s.props.append(s.ang_lines([(cx+84, 447), (cx+156, 447), (cx+156, 503), (cx+84, 503)], 45, 5, PAPER, .8, .0, .1))
    # grille
    s.props.append(s.P([(cx-60, 470), (cx+60, 470), (cx+60, 520), (cx-60, 520)], "none", 2.2, PEN))
    for i in range(5): s.props.append(s.L((cx-56, 480+i*9), (cx+56, 480+i*9), 1.2, PEN))
    # crumpled bumper / hood
    s.props.append(s.path(f"M{cx-190},560 L{cx-150},540 L{cx-110},575 L{cx-70},545 L{cx-20},582 L{cx+30},548 L{cx+80},580 L{cx+130},542 L{cx+190},565", "none", 3, PEN))
    s.props.append(s.path(f"M{cx+30},420 L{cx+60},446 L{cx+40},470 L{cx+90},500", "none", 2.4, PEN))
    s.props.append(s.path(f"M{cx+60},446 L{cx+110},436 M{cx+40},470 L{cx+3},480", "none", 1.8, PEN))
    s.props.append(s.ang_lines([(cx+20, 430), (cx+190, 430), (cx+190, 560), (cx+20, 560)], 35, 7, PEN, 1.0, .55, .3))
    s.props.append(s.ell(cx-130, 590, 34, 22, INK, 2.4, PEN)); s.props.append(s.ell(cx+130, 590, 34, 22, INK, 2.4, PEN))
    # accent: slim red smudge circle around dark headlight (Lily's mark)
    s.props.append(s.ell(cx+120, 475, 50, 40, "none", 3, A))
    s.props.append('</g>')
    s.props.append(T(900, 98, "Oct 19", 26, PEN, anchor="end", style="italic", weight="normal"))
    s.props.append(T(150, 670, "Jace's car? Ask him.", 26, PEN, anchor="start", style="italic", weight="normal"))
    finish(s, "cu_c09_lily_sketch", 20)

# ---------------------------------------------------------------- C10
def c10():
    s = base("c10", "#3f6fd8", 101); A = s.ACC
    s.props.append(R(210, 90, 636, 620, INK, 5, rx=34))
    s.props.append(s.ang_lines([(214, 94), (842, 94), (842, 706), (214, 706)], 90, 13, PAPER, 1.1, .4, .4))
    s.props.append(R(250, 130, 556, 330, INK, 4, rx=14))
    # cassette inside window
    cs = f'{R(284, 156, 488, 280, PAPER, 4, INK, rx=12)}'
    cs += R(310, 176, 436, 120, INK, 3.5, INK, rx=6, op=1)
    cs += T(528, 224, "LILY: SUMMER MIX", 30, A, ls=1)
    cs += T(528, 262, "S U M M E R   '9 1", 16, A, weight="normal")
    cs += s.L((330, 276), (726, 276), 1.5, A, .8)
    cs += R(410, 330, 236, 80, INK, 3, INK, rx=10)
    for cx in (462, 594): cs += s.ell(cx, 370, 26, 26, PAPER, 3, INK) + s.ell(cx, 370, 9, 9, INK)
    cs += s.L((488, 370), (568, 370), 2, PAPER, .0)
    s.props.append(f'<g id="hs_cassette">{cs}</g>')
    s.props.append(s.L((250, 130), (806, 460), 1.8, PAPER, .3))
    # buttons
    for i in range(5):
        s.props.append(R(250+i*112, 500, 100, 54, INK, 3.5, rx=6))
        s.props.append(T(300+i*112, 536, ["▶", "■", "◀◀", "▶▶", "▲"][i], 22, PAPER, weight="normal"))
    s.props.append(R(250, 590, 556, 60, INK, 3, rx=6)); s.props.append(T(528, 630, "WALKMAN", 28, PAPER, ls=12))
    for i in range(6): s.props.append(s.L((620+i*18, 520), (620+i*18, 540), 0, PAPER))
    # headphone cable
    s.props.append(s.path("M846,300 C960,300 990,420 960,520 C930,620 870,720 700,745", "none", 4, PAPER))
    s.props.append(s.path("M210,300 C120,300 90,420 130,520", "none", 4, PAPER))
    finish(s, "cu_c10_walkman")

# ---------------------------------------------------------------- C11
def c11():
    s = base("c11", "#d8b274", 111); A = s.ACC
    # banker's box
    s.props.append(R(80, 120, 560, 520, INK, 5))
    s.props.append(R(66, 100, 588, 100, INK, 5))
    s.props.append(s.ang_lines([(66, 100), (654, 100), (654, 200), (66, 200)], 0, 9, PAPER, 1.1, .6, .2))
    s.props.append(R(290, 140, 140, 28, INK, 3.5, rx=14))
    s.props.append(s.dots([(80, 200), (640, 200), (640, 640), (80, 640)], 10, 1.6, PAPER, op=.28))
    # masking tape label
    s.props.append(R(110, 540, 300, 74, A, 3.5, INK, rot=-1.5))
    s.props.append(T(260, 574, "DANA O. - 1996", 22, INK, rot=-1.5)); s.props.append(T(260, 602, "DO NOT THROW OUT", 18, INK, rot=-1.5, weight="normal"))
    # note taped to lid/front
    nt = (150, 230, 360, 270)
    note = R(*nt, PAPER, 3.5, INK)
    L_ = ["To whoever picks this up,", "I have left everything I", "have. It isn't much, and it", "isn't finished. Listen to", "tape one before you open", "the box. The order matters.", "Don't call Whitcomb &", "Pryor. I did.   - D.O."]
    for i, ln in enumerate(L_): note += T(nt[0]+16, nt[1]+34+i*30, ln, 17, INK, anchor="start", weight="normal", style="italic")
    note += R(nt[0]+130, nt[1]-14, 100, 30, A, 2.5, INK, op=.9)
    s.props.append(f'<g id="hs_dana_note">{G(note, -2, (330, 365))}</g>')
    # cassette deck (right)
    s.props.append(R(690, 380, 310, 270, INK, 5, rx=10))
    s.props.append(s.ang_lines([(694, 384), (996, 384), (996, 646), (694, 646)], 90, 14, PAPER, 1, .35, .4))
    s.props.append(R(712, 402, 266, 120, INK, 3.5, rx=6))
    s.props.append(R(740, 418, 210, 90, PAPER, 3, INK, rx=4, op=.9))
    for cx in (790, 900): s.props.append(s.ell(cx, 462, 22, 22, INK, 3, INK)); s.props.append(s.ell(cx, 462, 8, 8, PAPER))
    for i in range(5): s.props.append(R(712+i*54, 546, 46, 34, INK, 3, rx=3))
    s.props.append(s.ell(740, 610, 16, 16, A, 3, PAPER)); s.props.append(T(900, 622, "PORTABLE", 18, PAPER, weight="normal", ls=3))
    s.props.append(s.path("M700,640 C680,700 600,740 520,730", "none", 3, PAPER))
    finish(s, "cu_c11_deck_box_note")

# ---------------------------------------------------------------- C12
def c12():
    s = base("c12", "#7fb069", 121); A = s.ACC
    # lifted cloth, left
    cl = [(40, 300), (200, 330), (330, 420), (300, 760), (40, 760)]
    s.mid.append(s.P(cl, INK, 3.5)); s.mid.append(s.ang_lines(cl, 70, 11, PAPER, 1.1, .5, .3)); s.mid.append(s.dots(cl, 9, 1.5, PAPER, op=.3))
    s.mid.append(s.path("M80,330 C110,500 120,620 100,760 M170,350 C200,500 220,620 190,760", "none", 2, PAPER, .7))
    # body
    body = [(260, 440), (800, 440), (880, 720), (190, 720)]
    s.props.append(s.P(body, INK, 4.5)); s.props.append(s.ang_lines(body, 80, 20, PAPER, 1, .3, .4))
    s.props.append(R(300, 360, 456, 90, INK, 4.5, rx=10))
    s.props.append(T(528, 418, "ROYAL", 34, PAPER, ls=18))
    # platen and sheet
    sh = [(400, 40), (660, 40), (672, 380), (388, 380)]
    s.props.append(f'<g id="hs_sheet">{s.P(sh, PAPER, 4)}')
    tx = ["The quick brown fox", "jumps over the lazy", "dog.", "", "Pack my box with", "five dozen liquor", "jugs."]   # P7 test sentences (script/03 3.3)
    for i, ln in enumerate(tx): s.props.append(T(412, 90+i*30, ln, 20, INK, anchor="start", weight="normal"))
    s.props.append("</g>")
    s.props.append(R(320, 330, 416, 54, INK, 4.5, rx=27))
    s.props.append(s.L((340, 345), (716, 345), 2, PAPER, .5))
    s.props.append(s.ell(300, 357, 22, 22, A, 3.5, PAPER)); s.props.append(s.ell(756, 357, 22, 22, A, 3.5, PAPER))
    # keys
    for r, (n, y, x0, dx) in enumerate([(11, 505, 330, 40), (10, 565, 350, 40), (9, 625, 372, 40)]):
        for i in range(n):
            xx = x0+i*dx + r*3
            s.props.append(s.ell(xx+2, y, 17, 17, INK, 3, PAPER)); s.props.append(s.ell(xx+2, y, 8, 8, "none", 1.5, PAPER, op=.7))
    s.props.append(R(400, 662, 280, 30, INK, 3.5, rx=6))
    finish(s, "cu_c12_typewriter")

# ---------------------------------------------------------------- C13
def c13():
    s = base("c13", "#e08a2b", 131); A = s.ACC
    labels = ["TAPE 1 (OCT '96)", "TAPE 2: OKAFOR (APR '97)", "R3", "R2", "Walkman"]
    pos = [(40, 70), (370, 70), (700, 70), (205, 400), (535, 400)]
    rots = [-2, 1.5, -1, 2, -2.5]
    for (x, y), lab, rt, i in zip(pos, labels, rots, range(5)):
        w, h = 312, 300
        g = R(x, y, w, h, INK, 4.5, rx=14)
        g += s.ang_lines([(x+4, y+4), (x+w-4, y+4), (x+w-4, y+h-4), (x+4, y+h-4)], 90, 14, PAPER, 1, .28, .4)
        g += R(x+24, y+24, w-48, 130, PAPER, 3.5, INK, rx=6)
        g += s.L((x+30, y+110), (x+w-30, y+110), 1.5, INK, .5)
        size = 20 if len(lab) < 12 else 17
        if i == 0 or i == 1:
            g += R(x+24, y+24, w-48, 10, A, 0, INK)
        fs = 26 if len(lab) < 12 else (18 if len(lab) < 20 else 16)
        g += T(x+w/2, y+84, lab, fs, INK)
        g += R(x+70, y+176, w-140, 86, INK, 3.5, rx=8)
        for cx in (x+w/2-52, x+w/2+52): g += s.ell(cx, y+219, 24, 24, PAPER, 3, INK) + s.ell(cx, y+219, 8, 8, INK)
        g += s.ell(x+34, y+272, 7, 7, PAPER, 2) + s.ell(x+w-34, y+272, 7, 7, PAPER, 2)
        s.props.append(f'<g id="hs_tape_{i}">{G(g, rt, (x+w/2, y+h/2))}</g>')
    finish(s, "cu_c13_five_cassettes")

# ---------------------------------------------------------------- C14
def c14():
    s = base("c14", "#d6bd58", 141); A = s.ACC
    s.props.append(s.P([(60, 60), (996, 60), (940, 560), (116, 560)], INK, 5))
    s.props.append(s.ang_lines([(60, 60), (996, 60), (940, 560), (116, 560)], 90, 15, PAPER, 1, .3, .4))
    s.props.append(s.P([(116, 560), (940, 560), (960, 740), (96, 740)], INK, 5))
    s.props.append(s.dots([(116, 560), (940, 560), (960, 740), (96, 740)], 9, 1.7, PAPER, op=.4))
    s.props.append(s.ell(528, 640, 30, 36, INK, 4, PAPER)); s.props.append(R(520, 640, 16, 34, PAPER, 0))
    s.props.append(s.ell(528, 632, 8, 8, PAPER))
    s.props.append(R(448, 580, 160, 22, INK, 0))
    # ribbon envelope (bottom, under all)
    env = R(560, 280, 340, 220, PAPER, 4, INK, rot=-4)
    env += s.P([(560, 280), (730, 390), (900, 280)], "none", 3, INK)
    env += T(730, 450, "TYPEWRITER RIBBON", 20, INK)
    env += T(730, 478, "SPARE - BLACK", 16, INK, weight="normal")
    s.props.append(f'<g id="hs_ribbon_envelope">{G(env, -4, (730, 390))}</g>')
    # receipts stack with band
    rc = ""
    for i in range(5): rc += R(120+i*5, 150+i*7, 270, 160, PAPER, 3, INK, rot=-3+i*2)
    rc += T(215, 222, "RECEIPT", 20, INK, anchor="start", rot=-1) + T(215, 252, "Dale's Auto Body", 16, INK, anchor="start", weight="normal", rot=-1)
    for k in range(3): rc += s.L((210, 272+k*0), (360, 272), 1.5, INK, .0)
    rc += R(100, 220, 330, 28, A, 0, INK, rot=0, op=.0)
    rc += s.path("M120,150 C250,140 330,150 400,220 M120,300 C250,320 330,300 400,230", "none", 5, A)
    s.props.append(f'<g id="hs_receipts">{rc}</g>')
    # clipping
    cp = R(430, 120, 250, 190, "#e1cf92", 3.5, INK, rot=5)
    cp += T(555, 160, "COUNTY COURIER", 17, INK, rot=5)
    cp += T(555, 186, "Oct. 22, 1991", 16, INK, rot=5, weight="normal")
    for i in range(4): cp += s.L((452+i*0, 208+i*18), (660, 214+i*18), 2.4, INK, .75)
    s.props.append(f'<g id="hs_clipping">{G(cp, 0)}</g>')
    # letter opener
    lo = s.P([(150, 450), (480, 424), (524, 440), (480, 462), (150, 470)], PAPER, 4, INK)
    lo += s.P([(100, 440), (160, 436), (160, 480), (100, 484)], A, 3.5, PAPER)
    lo += s.L((170, 456), (480, 438), 2, INK, .7)
    s.props.append(f'<g id="hs_letter_opener">{G(lo, 0)}</g>')
    finish(s, "cu_c14_study_drawer")

if __name__ == "__main__":
    c01(); c02(False, "cu_c02_answering_machine_off"); c02(True, "cu_c02_answering_machine_on")
    c03(); c12(); c13()   # the others are drawn by closeups_v2.py / coat_hooks_ink.py / lily_sketch_pencil.py
    print("ok")

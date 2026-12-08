"""S10 Boathouse, noir pass. build(state, outdir), state in jacket/gone.
October 1999, late afternoon going to dusk; the boathouse has been shut since 1991.
ONE light: the low sun outside, beyond the back-left. It never enters as a pool: it comes in only as blades
through the open dock door (left wall) and through the gaps between the wall planks, so the room is black and
the light is a set of crisp paper slats raking across the floor to the right, breaking into glints on the black
water of the two slips, and landing as a tall panel on the right wall behind the phone.
Lit things get hard drop shadows down-right (away from the light); things against the plank gaps are silhouettes.
Accent (lake green-teal): the life ring and the tackle-box tape ROSE: DON'T TOUCH. Nothing else.
Hotspots: door_dock, jacket (state jacket) / hook (state gone), tacklebox, almanac, phone."""
import sys; sys.path.insert(0, "art/scenes"); sys.path.insert(0, "art/lib")
from noirkit import *
ACC = "#3f9c8a"
VP = (530, 330)
BX0, BX1, YT, YB = 270, 800, 190, 552          # back wall
DIR = (1.0, .34)                               # light travel on the floor (screen space): right and toward camera

def wy(x1, y1, x2): return VP[1] + (y1 - VP[1]) * (VP[0] - x2) / (VP[0] - x1)
def circ(cx, cy, r, n=28): return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
def drop(poly, dx=12, dy=8): return mass([(x + dx, y + dy) for x, y in poly], r=False)
def LWq(x0, x1, y0, y1):
    """quad on the left wall between screen x0..x1, given heights at the back corner (x=BX0)"""
    return [(x0, wy(BX0, y0, x0)), (x1, wy(BX0, y0, x1)), (x1, wy(BX0, y1, x1)), (x0, wy(BX0, y1, x0))]
def RWq(x0, x1, y0, y1):
    return [(x0, wy(BX1, y0, x0)), (x1, wy(BX1, y0, x1)), (x1, wy(BX1, y1, x1)), (x0, wy(BX1, y1, x0))]
def toVP(x, y, yb):
    """point on the floor line through (x,y) toward the VP, at height yb"""
    return (VP[0] + (x - VP[0]) * (yb - VP[1]) / (y - VP[1]), yb)
def ray(a, b, L, spread):
    """slat of light leaving the gap a-b (on the floor), travelling DIR for L, widening by spread"""
    return [a, b, (b[0] + DIR[0] * L + spread, b[1] + DIR[1] * L), (a[0] + DIR[0] * L, a[1] + DIR[1] * L)]

FLOOR = [(0, 819), (BX0, YB), (BX1, YB), (W, 798), (W, H), (0, H)]
LSLIP = [(322, YB + 4), (470, YB + 4), toVP(470, YB, H), toVP(322, YB, H)]
RSLIP = [(590, YB + 4), (742, YB + 4), toVP(742, YB, H), toVP(590, YB, H)]

def build(state, outdir):
    s = Scene("boathouse", accent=ACC, vp=VP, seed=10)
    nk_defs(s, 10); random.seed(1999)
    bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')

    # ================= CEILING: black; rafters only as thin rims, a few roof-board leaks
    for xb in (330, 440, 640, 750):
        xt = VP[0] + (xb - VP[0]) * (0 - VP[1]) / (YT - VP[1])
        bg.append(rimpath(seg((xt - 6, 0), (xb - 2, YT + 2), 8, 1.5), 1.6, PAPER, .8))
    for (xb, w) in ((385, 1.4), (695, 1.8)):
        xt = VP[0] + (xb - VP[0]) * (0 - VP[1]) / (YT - VP[1])
        bg.append(taper([(xt, 0), (xb, YT - 8)], w * 2.4, w, .4, PAPER, filt="dryA"))
    bg.append(rim((BX0, YT), (BX1, YT), 2, PAPER, .7))

    # ================= LEFT WALL: black planks, the gaps blaze (sun behind it); a girt crosses at mid height
    lgaps = [(4, 3.4), (168, 2.6), (182, 4.2), (199, 2.2), (226, 3.6), (243, 2.8), (258, 4.6)]
    for (xg, w) in lgaps:
        q = LWq(xg, xg + w, YT + 4, YB - 2)
        bg.append(lit(q, r=False, filt="ink"))
        if random.random() < .6:   # knot holes / bites where the board ends split
            p = lerp(q[0], q[3], random.uniform(.15, .85)); bg.append(s.ell(p[0] + w / 2, p[1], w * 1.4, w * 2.4, PAPER, 0))
    bg.append(mass(LWq(0, BX0, 372, 386), r=False))                 # girt
    bg.append(rimpath(seg((0, wy(BX0, 372, 0)), (BX0, 372), 8, 1), 2, PAPER, .8))
    bg.append(mass(LWq(0, BX0, YT - 4, YT + 18), r=False))          # top plate

    # ================= BACK WALL: black boards, plank gaps and two missing boards (behind the nets)
    bgaps = [(287, 3), (344, 16), (378, 3.4), (402, 11), (446, 2.6), (497, 3.4), (548, 2.4), (604, 3.6), (662, 2.4), (708, 3.2), (731, 2.2), (781, 3)]
    for (xg, w) in bgaps:
        top = YT + 44 if w < 8 else YT + 70
        bot = YB - 52 if (322 < xg < 470 or 590 < xg < 742) else YB - 4
        q = [(xg, top), (xg + w, top + random.uniform(-6, 6)), (xg + w, bot), (xg, bot)]
        bg.append(lit(q, r=(w > 8), filt="ink" if w < 8 else "brush"))
        if w > 8:   # broken board ends: ragged black teeth biting into the hole
            bg.append(drag(q[0], q[1], 90, 5, (6, 18), (2, 4)))
            bg.append(drag((xg, bot), (xg + w, bot), 270, 4, (6, 16), (2, 4)))
    bg.append(mass([(BX0, 380), (BX1, 380), (BX1, 392), (BX0, 392)], r=False))   # nailer
    bg.append(rim((BX0, 380), (BX1, 380), 1.6, PAPER, .6))
    # water gates under the back wall: the lake outside, glaring
    for (a, b) in ((322, 470), (590, 742)):
        gate = [(a, YB - 46), (b, YB - 46), (b, YB + 6), (a, YB + 6)]
        bg.append(lit(gate, r=False))
        bg.append(mass([(a, YB - 46), (b, YB - 46), (b, YB - 30), (a, YB - 30)], r=False))       # lintel
        bg.append(mass(rag([(a, YB - 14), (a + (b - a) * .3, YB - 17), (a + (b - a) * .7, YB - 15), (b, YB - 18), (b, YB - 12), (a, YB - 10)], 8, 1.4), r=False, filt="brush"))  # far shore
        for k in range(9):
            y = YB - 6 + k * 1.4; x = random.uniform(a, b - 30)
            bg.append(taper([(x, y), (x + random.uniform(14, 40), y)], .4, 1.6, .4, INK))
        for xx in (a + (b - a) * .33, a + (b - a) * .66):          # gate posts
            bg.append(mass([(xx - 3, YB - 30), (xx + 3, YB - 30), (xx + 3, YB + 6), (xx - 3, YB + 6)], r=False))

    # ================= FLOOR: black boards; light slats rake across it from the wall gaps and the door
    slats = []
    for (xg, w) in lgaps[1:]:
        a = (xg, wy(BX0, YB, xg)); b = (xg + w, wy(BX0, YB, xg + w))
        slats.append(ray(a, b, random.uniform(620, 900), w * 7))
    for (xg, w) in ((287, 3), (378, 3.4), (497, 3.4), (548, 2.4)):    # back-wall gaps: shorter blades
        a = (xg, YB); b = (xg + w, YB); slats.append(ray(a, b, random.uniform(260, 420), w * 9))
    door_spill = [(22, 761), (160, 644), (160 + 470, 644 + 470 * DIR[1]), (22 + 470, 761 + 470 * DIR[1])]
    flr_dark = s.clip(FLOOR)
    lights = [lit(door_spill, filt="brush")] + [lit(q, filt=("brush" if i % 3 else "dryA")) for i, q in enumerate(slats)]
    bg.append(f'<g clip-path="url(#{flr_dark})">{"".join(lights)}</g>')
    # floorboard seams, black, cut only where the light is
    seams = "".join(taper([toVP(x, H, YB + 2), (x, H)], .6, 2, 3, INK) for x in range(-500, 1600, 46))
    bg.append(clipg(s, FLOOR, clipg(s, door_spill, seams)))
    for q in slats: bg.append(clipg(s, FLOOR, clipg(s, q, seams)))
    # door-post and rope shadows inside the door spill
    bg.append(taper([(130, 672), (260, 708), (420, 778)], 3, 5, 2, INK))

    # ================= SLIPS: black water, the gate glare reflected as paper glints, slats broken on the water
    for p in (LSLIP, RSLIP):
        bg.append(s.P(p, INK, 0))
    def glints(p, cx, spread, n):
        o = []
        for i in range(n):
            t = (i / n) ** 1.3; y = YB + 8 + t * (H - YB); hw = (spread + t * spread * 2.2) * random.uniform(.4, 1)
            x = cx + (cx - VP[0]) * t * .9 + random.uniform(-hw, hw) * .4
            o.append(taper([(x - hw, y), (x + hw, y)], .6, 1.2 + t * 4.4, .6, PAPER))
        return clipg(s, p, "".join(o))
    bg.append(glints(LSLIP, 396, 34, 26))
    bg.append(glints(RSLIP, 666, 34, 20))
    def broken(q):   # a light slat crossing water becomes a ladder of dashes
        xs = [pp[0] for pp in q]; ys = [pp[1] for pp in q]; o = []
        y = min(ys)
        while y < max(ys):
            x0 = random.uniform(min(xs), max(xs) - 20); o.append(taper([(x0, y), (x0 + random.uniform(20, 70), y)], .6, 2 + (y - YB) / 50, .6, PAPER)); y += random.uniform(5, 11)
        return "".join(o)
    for q in [door_spill] + slats:
        for p in (LSLIP, RSLIP): bg.append(clipg(s, p, clipg(s, q, broken(q))))
    # slip edge timbers: black stringers with a top rim where the light crosses them
    for p in (LSLIP, RSLIP):
        for (u, v) in ((p[0], p[3]), (p[1], p[2])):
            bg.append(taper([u, v], 4, 9, 14, INK))
            bg.append(clipg(s, door_spill + [], rimpath(seg(u, v, 8, 1), 3, PAPER)))
            for q in slats: bg.append(clipg(s, q, rimpath(seg(u, v, 8, 1), 3.4, PAPER)))
        bg.append(rim((p[0][0] - 4, YB + 3), (p[1][0] + 4, YB + 3), 2.2, PAPER, .8))
        bg.append(rimpath(seg(p[0], p[3], 10, .8), 1.8, PAPER, .9)); bg.append(rimpath(seg(p[1], p[2], 10, .8), 1.8, PAPER, .9))
    # pilings at the slip heads
    for x in (322, 470, 590, 742):
        bg.append(mass([(x - 6, YB - 4), (x + 6, YB - 4), (x + 7, YB + 30), (x - 7, YB + 30)], r=False))
        bg.append(rim((x - 6, YB - 2), (x - 7, YB + 28), 1.8, PAPER, .8))

    # ================= RIGHT WALL: the door's blade lands here as one tall paper panel, plank seams cut it
    bg.append(mass(RWq(BX1, W, YT - 4, YT + 18), r=False))
    panel = [(846, wy(BX1, 312, 846)), (978, wy(BX1, 262, 978)), (984, wy(BX1, 500, 984)), (930, wy(BX1, 520, 930) + 4), (846, wy(BX1, 492, 846))]
    bg.append(lit(panel))
    for x in (868, 896, 945, 972):
        bg.append(clipg(s, panel, taper([(x, 0), (x + 2, H)], 1.6, 2.4, 1.6, INK)))
    bg.append(drag(panel[0], panel[1], 90, 9, (8, 26), (2, 4)))
    bg.append(clipg(s, panel, flicks(s, panel, 40, 90, 4, (16, 50), (.8, 1.8), col=INK, op=(.5, 1))))
    for (x, w) in ((812, 6), (824, 3)):   # two thin slit-blades next to it
        bg.append(lit(RWq(x, x + w, 330, YB - 10), r=False, filt="dryA"))
    bg.append(rim((BX1, YB), (W, 798), 2, PAPER, .6))

    # ================= MID
    # beam across the back wall (the almanac is pinned to it)
    beam = [(244, 204), (826, 204), (826, 228), (244, 228)]
    mid.append(mass(beam, r=False)); mid.append(rim((244, 204), (826, 204), 2.6, PAPER, .95))
    for x in (300, 520, 760): mid.append(f'<circle cx="{x}" cy="216" r="2.2" fill="{PAPER}"/>')
    # hanging bulb, dead
    mid.append(taper([(560, 0), (560, 128)], 1.6, 1.6, 1.6, INK)); mid.append(rimpath([(558, 0), (558, 126)], 1.4, PAPER, .6))
    mid.append(mass([(552, 126), (568, 126), (568, 136), (552, 136)], r=False))
    mid.append(f'<ellipse cx="560" cy="148" rx="11" ry="13" fill="{INK}" filter="url(#ink)"/>')
    mid.append(rimpath([(550, 140), (551, 154), (558, 161)], 2, PAPER, .9))

    # nets hanging from the beam in front of the missing boards: black mesh against paper, cork floats
    net = [(292, 228), (440, 228), (432, 300), (418, 392), (404, 452), (386, 470), (350, 462), (318, 430), (304, 360)]
    netbody = s.ang_lines(net, 52, 9, PAPER, 1, .9, .55) + s.ang_lines(net, -52, 9, PAPER, 1, .9, .55)
    mid.append(netbody)
    netbody = "".join(clipg(s, [(xg - 1, YT + 60), (xg + w + 1, YT + 60), (xg + w + 1, YB), (xg - 1, YB)], s.ang_lines(net, 52, 8, INK, 1.6, 1, .02) + s.ang_lines(net, -52, 8, INK, 1.6, 1, .02)) for (xg, w) in bgaps if xg < 450)
    mid.append(netbody)
    for p in (net[:5], net[4:]):
        mid.append(taper(p, 2, 4, 2, INK))
    mid.append(rimpath([(304, 360), (318, 430), (350, 462)], 2.2, PAPER, .9))
    for (fx, fy) in ((296, 232), (330, 232), (364, 232), (398, 232), (432, 232), (360, 466), (388, 470), (322, 434)):
        mid.append(f'<ellipse cx="{fx}" cy="{fy + 6}" rx="7" ry="5" fill="{INK}" filter="url(#ink)"/>')
        mid.append(rimpath([(fx - 6, fy + 5), (fx - 1, fy + 1), (fx + 5, fy + 2)], 1.6, PAPER, .9))
    # a second net bundled high in the left corner, slumped over a peg
    nb = [(244, 228), (292, 228), (300, 262), (284, 318), (262, 300), (248, 262)]
    mid.append(mass(nb)); mid.append(rimpath([(292, 228), (300, 262), (284, 318)], 2.4, PAPER, .9))
    mid.append(clipg(s, nb, s.ang_lines(nb, 70, 7, PAPER, 1, .5, .4)))

    # life ring on the back wall (ACCENT): hard drop shadow down-right, rope wraps black
    cx, cy, R0, R1 = 752, 338, 30, 15
    ring = circ(cx, cy, R0, 36); hole = circ(cx, cy, R1, 24)
    mid.append(f'<path d="M{pts(circ(cx + 9, cy + 7, R0, 36)).replace(" ", " L")}Z M{pts(circ(cx + 9, cy + 7, R1, 24)[::-1]).replace(" ", " L")}Z" fill="{INK}" fill-rule="evenodd" filter="url(#brush)"/>')
    mid.append(f'<path d="M{pts(ring).replace(" ", " L")}Z M{pts(hole[::-1]).replace(" ", " L")}Z" fill="{ACC}" fill-rule="evenodd" stroke="{INK}" stroke-width="3" filter="url(#ink)"/>')
    for k in range(4):
        a = k * math.pi / 2 + .5; ca, sa = math.cos(a), math.sin(a)
        p0 = (cx + ca * (R1 - 2), cy + sa * (R1 - 2)); p1 = (cx + ca * (R0 + 2), cy + sa * (R0 + 2))
        mid.append(taper([p0, p1], 7, 7, 7, INK))
    mid.append(rimpath([(cx - R0 + 3, cy + 10), (cx - R0, cy - 2), (cx - R0 + 6, cy - 18), (cx - 12, cy - R0 + 2)], 2.6, PAPER))
    mid.append(taper([(cx, cy - R0), (cx - 4, 230)], 2, 2, 2, INK)); mid.append(rimpath([(cx - 2, cy - R0), (cx - 6, 230)], 1.2, PAPER, .8))

    # two oars leaning in the back-right corner, shafts rimmed on the lit (left) side
    for (x0, x1, lean) in ((772, 786, 0), (792, 804, 6)):
        shaft = [(x0 + lean, 236), (x0 + lean + 6, 236), (x1 + 5, YB - 66), (x1 - 1, YB - 66)]
        blade = [(x1 - 6, YB - 70), (x1 + 10, YB - 70), (x1 + 13, YB + 4), (x1 - 9, YB + 4)]
        mid.append(mass(shaft, r=False)); mid.append(mass(blade))
        mid.append(rimpath(seg((x0 + lean, 238), (x1 - 1, YB - 68), 8, .8), 2.4, PAPER))
        mid.append(rimpath(seg((x1 - 7, YB - 66), (x1 - 9, YB + 2), 5, .8), 2.6, PAPER))

    # bench against the back wall, between the slips: black, rim on top, hard shadow down-right on the floor
    SY = 485
    seat = [(418, SY), (646, SY), (652, SY + 14), (412, SY + 14)]
    mid.append(mass([(440, YB + 12), (690, YB + 12), (720, YB + 34), (470, YB + 34)], r=False))     # its shadow
    for lx in (432, 628):
        mid.append(mass([(lx - 5, SY + 12), (lx + 5, SY + 12), (lx + 6, YB + 18), (lx - 6, YB + 18)], r=False))
        mid.append(rim((lx - 5, SY + 16), (lx - 6, YB + 16), 1.8, PAPER, .8))
    mid.append(mass([(432, SY + 54), (628, SY + 54), (628, SY + 60), (432, SY + 60)], r=False))
    mid.append(rim((432, SY + 54), (628, SY + 54), 1.4, PAPER, .6))
    mid.append(mass(seat, r=False)); mid.append(rimpath(seg((414, SY), (648, SY), 10, .6), 3, PAPER))
    mid.append(rimpath([(412, SY + 14), (414, SY + 2)], 2, PAPER, .9))
    # a coil of rope and a bait bucket under the bench, black on black with rims
    for k in range(4):
        mid.append(s.ell(478, SY + 76 - k * 3, 26 - k * 3, 7 - k * .6, "none", 3, INK))
        mid.append(rimpath([(452 + k * 3, SY + 76 - k * 3), (462 + k * 2, SY + 70 - k * 3), (478, SY + 69 - k * 3)], 1.4, PAPER, .8))
    mid.append(mass([(580, SY + 50), (612, SY + 50), (608, SY + 82), (584, SY + 82)], r=False))
    mid.append(rimpath([(580, SY + 50), (584, SY + 82)], 2, PAPER)); mid.append(s.path(f"M582,{SY + 50} q14,-18 28,0", sw=1.8, stroke=PAPER))

    # upturned rowboat resting across the right slip: black hull, the slats rake across its lit flank
    hull = [(686, 566), (730, 574), (784, 602), (834, 646), (856, 694), (850, 712), (800, 724), (730, 728), (660, 722), (614, 708),
            (606, 690), (622, 640), (650, 596)]
    keel = [(688, 564), (704, 600), (722, 650), (736, 700), (738, 726)]
    mid.append(mass([(x + 22, y + 14) for x, y in hull[6:]] + [(614, 722)], r=False))           # shadow on the water
    mid.append(mass(hull))
    flank = [(686, 566), (650, 596), (622, 640), (606, 690), (614, 708), (660, 722), (736, 726), (736, 700), (722, 650), (704, 600)]
    hl = []
    for k in range(6):   # light blades across the lit flank, bent by the lapstrakes
        y0 = 580 + k * 26; q = [(560, y0 + 4), (760, y0 + 70), (760, y0 + 82), (560, y0 + 16)]
        hl.append(lit(q, filt="brush" if k % 2 else "dryA"))
    mid.append(clipg(s, flank, "".join(hl)))
    for k in range(5):   # lapstrake lines, ink on the light, paper on the dark side
        t = (k + 1) / 6.0
        a = lerp((686, 566), (606, 690), t); b = lerp((704, 600), (660, 722), t)
        mid.append(clipg(s, flank, taper([(a[0] + 4, a[1]), ((a[0] + b[0]) / 2 + 6, (a[1] + b[1]) / 2 + 10), b], 1, 2.4, 1, INK)))
        a2 = lerp((730, 574), (834, 646), t); b2 = lerp((736, 700), (800, 724), t)
        mid.append(rimpath([(a2[0] - 6, a2[1] + 6), (b2[0] - 4, b2[1] - 6)], 1.4, PAPER, .6))
    mid.append(rimpath(seg(keel[0], keel[-1], 9, 1), 3.6, PAPER))
    mid.append(rimpath([(606, 690), (614, 708), (660, 722), (736, 728), (800, 724)], 2.4, PAPER, .8))   # gunwale catching the water glare
    mid.append(rimpath([(686, 566), (650, 596), (622, 640), (606, 690)], 2.6, PAPER))
    mid.append(rimpath([(690, 566), (730, 574), (784, 602), (834, 646), (856, 694), (850, 712)], 2, PAPER, .85))   # far flank against the gate glare

    # ================= PROPS
    # ---- TACKLE BOX on the bench: a slat crosses its front; teal tape ROSE: DON'T TOUCH
    tb = []
    tb.append(hitbox(475, 429, 115, 56))
    body = [(480, 449), (584, 449), (589, 485), (476, 485)]
    lid = [(484, 437), (580, 437), (584, 449), (480, 449)]
    tb.append(drop([(480, 449), (584, 449), (589, 485), (476, 485)], 5, 0))
    tb.append(mass(body, r=False)); tb.append(mass(lid, r=False))
    tb.append(lit([(484, 437), (540, 437), (546, 443), (482, 443)], r=False, filt="dryA"))        # lid top catching the slat
    tb.append(clipg(s, body, lit([(478, 452), (520, 452), (546, 485), (500, 485)], r=False)))   # the slat across the front
    tb.append(rimpath(seg((480, 449), (584, 449), 8, .5), 2, PAPER))
    tb.append(rimpath([(476, 485), (480, 451)], 2.2, PAPER))
    tb.append(s.path("M512,437 L512,431 L552,431 L552,437", sw=3.4, stroke=INK))
    tb.append(rimpath([(511, 437), (512, 431), (551, 431)], 1.6, PAPER))
    for xx in (494, 570):
        tb.append(f'<rect x="{xx - 4}" y="446" width="8" height="8" fill="{PAPER}" filter="url(#ink)"/>')
        tb.append(f'<rect x="{xx - 2}" y="449" width="4" height="3" fill="{INK}"/>')
    tape = [(500, 459), (580, 457), (581, 471), (501, 473)]
    tb.append(poly_svg(tape, ACC, 1, "ink"))
    tb.append(text(540, 468, "ROSE: DON'T TOUCH", 6.4, INK, rot=-1.4, filt="none"))
    tb.append(taper([(502, 474), (578, 472)], 1, 1, 1, INK))
    props.append(hs("tacklebox", *tb))

    # ---- ALMANAC page pinned to the beam: paper, backlit by the gap behind it, hard shadow
    al = [hitbox(645, 227, 58, 91)]
    page = [(647, 229), (700, 230), (702, 312), (686, 316), (646, 314)]
    al.append(drop(page, 7, 5))
    al.append(lit(page, r=False, filt="ink"))
    al.append(mass([(650, 236), (697, 237), (697, 248), (650, 247)], r=False, filt="ink"))
    al.append(text(673, 245, "ALMANAC", 7, PAPER, filt="none"))
    al.append(text(673, 258, "OCT  1991", 6.5, INK, filt="none"))
    for k in range(8):
        y = 266 + k * 5.6; al.append(taper([(652, y), (652 + random.uniform(26, 44), y)], .8, 1.2, .8, INK))
    al.append(s.ell(668, 287, 8, 5, "none", 1.6, INK))       # a ringed date
    al.append(poly_svg([(686, 316), (702, 312), (690, 304)], INK, 1, "ink"))   # curled corner
    al.append(rimpath([(688, 314), (692, 306), (700, 312)], 1.4, PAPER))
    al.append(f'<circle cx="673" cy="232" r="3" fill="{INK}"/>')
    props.append(hs("almanac", *al))

    # ---- PHONE: black bakelite on the lit panel, its hard shadow beside it; long coiled cord
    ph = [hitbox(865, 301, 73, 297)]
    bodyp = [(878, 330), (926, 326), (928, 418), (880, 424)]
    bells = [(896, 314), (912, 313)]
    handset = [(866, 334), (878, 333), (880, 418), (868, 420)]
    cordpts = []
    x, y = 874, 424
    d = f"M{x},{y}"
    for k in range(23):
        d += f" c-9,2 -9,8 0,{6.2} c9,1 9,8 0,0" if False else f" q-10,3 0,{3.2} q10,2 0,{3.2}"
    d += " q-6,10 6,14 q16,4 30,-6"
    ph.append(f'<g transform="translate(9 5)">{s.path(d, sw=3, stroke=INK, filt="ink")}'
              f'{mass(bodyp, r=False)}{mass(handset, r=False)}</g>')                            # hard shadow
    ph.append(s.path(d, sw=3.4, stroke=INK, filt="ink"))
    for bx, by in bells:
        ph.append(f'<ellipse cx="{bx}" cy="{by + 4}" rx="10" ry="8" fill="{INK}" filter="url(#ink)"/>')
    ph.append(mass(bodyp, r=False))
    ph.append(rimpath([(880, 422), (878, 376), (879, 332)], 2.2, PAPER))
    for bx, by in bells: ph.append(rimpath([(bx - 9, by + 6), (bx - 6, by - 1), (bx + 1, by - 3)], 1.6, PAPER))
    ph.append(s.ell(904, 360, 15, 15, "none", 2.2, PAPER))
    for k in range(10):
        a = -2.3 + k * .52; ph.append(f'<circle cx="{904 + math.cos(a) * 10:.1f}" cy="{360 + math.sin(a) * 10:.1f}" r="2" fill="{PAPER}"/>')
    ph.append(f'<circle cx="904" cy="360" r="3.6" fill="{PAPER}"/>')
    ph.append(mass([(890, 394), (918, 393), (918, 406), (890, 407)], r=False, filt="ink"))
    ph.append(rim((890, 394), (918, 393), 1.4, PAPER, .8))
    ph.append(mass(handset, r=False))
    ph.append(mass([(862, 328), (882, 326), (884, 340), (864, 342)], r=False)); ph.append(mass([(864, 410), (884, 408), (886, 424), (866, 426)], r=False))
    ph.append(rimpath([(864, 332), (867, 380), (866, 424)], 2.2, PAPER, .9))
    ph.append(taper([(880, 338), (886, 338)], 3, 3, 3, INK))
    props.append(hs("phone", *ph))

    # ---- DOOR to the dock: the blazing opening. Through it: sky, far shore, the lake, the dock going out
    dq = [(22, 224), (160, wy(22, 224, 160)), (160, wy(22, 761, 160)), (22, 761)]
    do = [hitbox(22, 224, 138, 537)]
    do.append(lit(dq, r=False))
    sh_l = wy(22, 470, 160)
    shore = [(22, 470), (40, 462), (58, 466), (74, 456), (96, 462), (118, 452), (140, 458), (160, sh_l - 4), (160, sh_l + 6), (22, 482)]
    do.append(clipg(s, dq, mass(shore)))
    for k in range(14):   # lake: black ripple drags on the paper water, thicker near
        t = k / 14.0; y = 490 + t * t * 220; x0 = random.uniform(22, 120); L = random.uniform(16, 60) * (1 + t)
        do.append(clipg(s, dq, taper([(x0, y), (min(x0 + L, 156), y + 2)], .6, 1.6 + t * 5, .6, INK)))
    dock = [(160, wy(22, 640, 160)), (160, wy(22, 700, 160)), (22, 761), (22, 700), (70, 610), (110, 560), (126, 536)]
    do.append(clipg(s, dq, mass(dock)))
    do.append(clipg(s, dq, rimpath([(126, 538), (70, 612), (22, 700)], 2.4, PAPER)))
    for (px, py, ph_) in ((112, 552, 34), (64, 612, 54)):
        do.append(clipg(s, dq, mass([(px - 4, py - ph_), (px + 4, py - ph_), (px + 5, py + 6), (px - 5, py + 6)], r=False)))
    do.append(clipg(s, dq, mass([(112, 520), (160, 528), (160, 532), (112, 524)], r=False)))   # mooring line
    # heavy frame + the open leaf folded back against the outside
    do.append(mass([(22, 224), (34, 225), (34, 758), (22, 761)], r=False))
    do.append(mass([(148, wy(22, 224, 148)), (160, wy(22, 224, 160)), (160, wy(22, 761, 160)), (148, wy(22, 761, 148))], r=False))
    do.append(mass([(22, 224), (160, wy(22, 224, 160)), (160, wy(22, 236, 160)), (22, 236)], r=False))
    do.append(rimpath([(158, wy(22, 238, 158)), (158, wy(22, 756, 158))], 2, PAPER, .8))
    do.append(drag((30, 300), (30, 740), 0, 10, (8, 24), (2, 4)))
    props.append(hs("door_dock", *do))

    # ---- JACKET on its wooden hook (left wall, between door and corner), silhouetted against the plank gaps
    hx, hy = 214, wy(BX0, 330, 214) + 2
    hook = [mass([(hx - 16, hy - 8), (hx + 20, hy - 10), (hx + 20, hy + 8), (hx - 16, hy + 10)], r=False),
            rimpath([(hx - 16, hy - 8), (hx + 20, hy - 10)], 2.2, PAPER), rimpath([(hx - 16, hy + 10), (hx - 16, hy - 7)], 1.8, PAPER),
            f'<circle cx="{hx - 10}" cy="{hy + 1}" r="1.8" fill="{PAPER}"/>', f'<circle cx="{hx + 14}" cy="{hy}" r="1.8" fill="{PAPER}"/>']
    peg = [taper([(hx + 2, hy), (hx + 3, hy + 18), (hx + 14, hy + 26)], 7, 7, 6, INK),
           rimpath([(hx - 1, hy + 2), (hx, hy + 18), (hx + 10, hy + 26)], 2.4, PAPER)]
    if state == "jacket":
        j = [hitbox(126, 322, 178, 310)]
        out = [(hx - 4, hy + 6), (hx + 10, hy + 4), (hx + 30, hy + 20), (hx + 52, hy + 32), (hx + 62, hy + 60),   # collar, right shoulder
               (hx + 70, hy + 150), (hx + 72, hy + 230), (hx + 62, hy + 236), (hx + 54, hy + 160),                # right sleeve
               (hx + 52, hy + 248), (hx + 40, hy + 262), (hx - 6, hy + 268), (hx - 48, hy + 260),               # hem
               (hx - 56, hy + 240), (hx - 58, hy + 160), (hx - 66, hy + 238), (hx - 78, hy + 232),              # left sleeve
               (hx - 74, hy + 140), (hx - 64, hy + 58), (hx - 52, hy + 30), (hx - 30, hy + 18)]
        j.append(mass(out))
        # backlight: rims on both flanks where the gaps show around it
        j.append(rimpath([(hx + 30, hy + 20), (hx + 52, hy + 32), (hx + 62, hy + 60), (hx + 70, hy + 150), (hx + 72, hy + 228)], 3, PAPER))
        j.append(rimpath([(hx - 30, hy + 18), (hx - 52, hy + 30), (hx - 64, hy + 58), (hx - 74, hy + 140), (hx - 78, hy + 228)], 3.2, PAPER))
        j.append(rimpath([(hx - 46, hy + 258), (hx - 6, hy + 266), (hx + 38, hy + 260)], 2, PAPER, .8))
        # the gaps behind shine through the worn canvas: thin vertical seams of light, broken
        for (xg, w) in lgaps[1:]:
            if hx - 60 < xg < hx + 60:
                for k in range(3):
                    y0 = hy + 40 + k * 70 + random.uniform(0, 20)
                    j.append(clipg(s, out, taper([(xg + w / 2, y0), (xg + w / 2 + random.uniform(-2, 2), y0 + random.uniform(20, 46))], .4, 2.2, .4, PAPER)))
        # collar, placket, pockets, cuffs: cut-line rims
        j.append(rimpath([(hx - 26, hy + 20), (hx - 8, hy + 38), (hx + 6, hy + 40), (hx + 26, hy + 22)], 2.2, PAPER))
        j.append(rimpath(seg((hx + 2, hy + 42), (hx - 2, hy + 262), 9, 1.2), 1.8, PAPER, .9))
        for k in range(5): j.append(f'<circle cx="{hx + 6:.1f}" cy="{hy + 62 + k * 42:.1f}" r="2.6" fill="{PAPER}" filter="url(#ink)"/>')
        for (px, py) in ((hx - 44, hy + 150), (hx + 12, hy + 148)):
            j.append(rimpath([(px, py), (px + 34, py - 1), (px + 35, py + 36), (px + 1, py + 38)], 1.8, PAPER, .9))
            j.append(rimpath([(px - 1, py + 2), (px + 34, py + 1)], 2.6, PAPER))
            j.append(f'<circle cx="{px + 17}" cy="{py + 7}" r="2" fill="{PAPER}"/>')
        j.append(rimpath([(hx - 76, hy + 222), (hx - 60, hy + 230)], 2, PAPER)); j.append(rimpath([(hx + 56, hy + 226), (hx + 70, hy + 222)], 2, PAPER))
        j.append(clipg(s, out, flicks(s, out, 30, 80, 12, (10, 30), (.8, 1.6), op=(.45, .8))))
        j.extend(hook); j.extend(peg)
        props.append(hs("jacket", *j))
    else:
        h = [hitbox(188, 328, 52, 106)] + hook + peg
        # the canvas kept the wall dark where it hung: the gaps there are choked with dust, a lighter hole now
        h.append(s.path(f"M{hx + 2},{hy + 18} q-3,18 1,40", sw=1.4, stroke=PAPER, op=.9))   # a loose thread on the peg
        props.append(hs("hook", *h))

    # ================= FG: frame post right, coiled mooring line on the floor bottom-left, specks
    fg.append(mass([(W - 34, 0), (W, 0), (W, H), (W - 26, H)]))
    fg.append(rimpath(seg((W - 34, 0), (W - 26, H), 10, 1.5), 3, PAPER, .9))
    fg.append(mass([(0, 0), (12, 0), (8, H), (0, H)], r=False))
    fg.append(speck((180, 230, 860, 700), 50, (.6, 1.5), PAPER, (.45, .8)))
    finish(s, outdir, .2)

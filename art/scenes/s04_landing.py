"""S04 Upstairs landing, noir pass (v2).
Light comes UP the stairwell (window on the half-landing below): the stair treads are white, and the
banister balusters throw a fan of black stripes up across the ceiling and the upper walls (both doors are
cut by it, Lily's sign sits in the light). The far end stays black except the cold strip under Rose's door."""
import sys; sys.path.insert(0, "art/scenes"); sys.path.insert(0, "art/lib")
from noirkit import *
ACC = "#58b8d8"
s = Scene("landing", accent=ACC, vp=(530, 380), seed=41)
nk_defs(s, 41); random.seed(41)
bg, mid, props, fg = s.bg, s.mid, s.props, s.fg
back = [(400, 287), (660, 287), (660, 481), (400, 481)]
bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')

L = (530, 1180)                     # light source below the frame
def lwf(x): return s.wy(400, 481, x)  # left wall floor line
def lwt(x): return s.wy(400, 287, x)
def rwf(x): return s.wy(660, 481, x)
def rwt(x): return s.wy(660, 287, x)
# region the stairwell light can reach: ceiling + upper part of both side walls
reach = [(0, 0), (W, 0), (W, 520), (660, 330), (660, 287), (400, 287), (400, 330), (0, 520)]

# v4: the v2 stripe graphic, but each black stripe is the shadow of a real baluster. Balusters stand at irregular
# intervals along the two stair rails (one missing, a fat newel at the near end); seen in perspective their spacing
# compresses toward the far end, so the stripes crowd toward the middle of the fan and widen toward the sides.
rb = random.Random(19)
SH = []                                   # dark angular intervals (radians)
for side in (-1, 1):
    zs = []; z = .26
    while z < 1.15:
        zs.append(z); z += rb.uniform(.03, .05) * (1 + 1.4 * z)
    miss = 3                              # the missing baluster
    for i, z in enumerate(zs):
        if i == miss: continue
        t = (1 / .26 - 1 / z) / (1 / .26 - 1 / 1.15)          # 0 near .. 1 far (perspective)
        ang = math.radians(-152 + 56 * t) if side < 0 else math.radians(-28 - 56 * t)
        w = math.radians((4.4 if i else 7.5) * (.26 / z) ** 1.1 * rb.uniform(.8, 1.25))
        SH.append((ang - w / 2, ang + w / 2))
SH.sort()
mg = []
for a_, b_ in SH:                          # merge overlaps so lit / dark strictly alternate
    if mg and a_ < mg[-1][1] + .006: mg[-1] = (mg[-1][0], max(mg[-1][1], b_))
    else: mg.append((a_, b_))
SH = mg
WEDGES = []; R = 2600
edges = [math.radians(-158)] + [x for iv in SH for x in iv] + [math.radians(-22)]
for i in range(0, len(edges) - 1, 2):
    aa, bb = edges[i], edges[i + 1]
    if bb - aa > .004:
        WEDGES.append([L, (L[0] + math.cos(aa) * R, L[1] + math.sin(aa) * R), (L[0] + math.cos(bb) * R, L[1] + math.sin(bb) * R)])
CIRC = [(L[0] + math.cos(a) * 1000, L[1] + math.sin(a) * 1000 * .93) for a in [i / 90 * 6.283 for i in range(90)]]
CIRC = rag(CIRC, 30, 6)
def fan_in(quad, line):
    # wedge stripes intersected with a convex door quad and the half-plane above `line` (computed, not clip-path,
    # so the hotspot group's bbox stays tight)
    (ax, ay), (bx, by) = line
    ly = lambda x: ay + (by - ay) * (x - ax) / (bx - ax)
    above = [(-200, -200), (1300, -200), (1300, ly(1300)), (-200, ly(-200))]
    out = []
    for w in WEDGES:
        q = clip_convex(clip_convex(w, quad), above)
        if len(q) >= 3: out.append(poly_svg(rag(q, 30, 1.5), PAPER, 1, "brush"))
    return "".join(out)
def fan(region, col=PAPER, filt="brush"):
    return clipg(s, region, "".join(poly_svg(rag(w, 40, 3), col, 1, filt) for w in WEDGES))

bg.append(fan(reach))
# light dies with depth: the far third of the landing stays black (edge follows the depth lines)
bg.append(mass([(262, 188), (796, 188), (796, 600), (262, 600)]))
# light falls off toward the far end: black wash over the deep part (hard edge, no gradient)
bg.append(mass([(400, 287), (660, 287), (660, 481), (400, 481)], r=False))
# a few scratches across the lit ceiling (plaster)
bg.append(flicks(s, [(0, 0), (W, 0), (660, 287), (400, 287)], 40, None, 0, (16, 50), (1, 2.2), col=INK, op=(.6, 1)))
# cracks: thin black in the light
bg.append(taper(seg((330, 130), (420, 230), 8, 6), .4, 2.4, .3, INK))
bg.append(taper(seg((870, 90), (760, 170), 7, 5), .4, 2, .3, INK))

# ---------------- floor: black; long cold wedge from under Rose's door
spill = [(488, 481), (572, 481), (700, 640), (360, 640)]
spill = [(486, 481), (574, 481), (640, 600), (420, 600)]
bg.append(lit(spill))
bg.append(clipg(s, spill, "".join(mass(q, r=False) for q in bands((486, 481), (420, 600), (640, 600), (574, 481), 6, .12, .2, .5))))

bg.append(flicks(s, [(400, 481), (660, 481), (900, 640), (160, 640)], 26, None, 0, (16, 50), (1.2, 2.4), light=(530, 560), fall=120, op=(.4, .8)))

# ---------------- Rose's door (end): black, rim on the frame, the strip under it
mid.append(mass([(470, 322), (590, 322), (590, 481), (470, 481)], r=False))
mid.append(rim((470, 322), (590, 322), 2.6, PAPER, .55))
mid.append(rim((478, 332), (478, 478), 1.8, PAPER, .4))
mid.append(f'<circle cx="565" cy="418" r="3" fill="{PAPER}" filter="url(#ink)"/>')
mid.append(lit([(478, 476), (582, 476), (582, 482), (478, 482)], r=False, filt="ink"))
mid.append(poly_svg([(480, 478), (580, 478), (580, 482), (480, 482)], ACC, 1, "ink"))
props.append(hs("door_rose", hitbox(478, 330, 104, 151)))

# ---------------- Lily's door (left wall)
x1, x2 = 70, 250
def Ld(x, fr): return lwt(x) + (lwf(x) - lwt(x)) * fr
frame = [(x1 - 10, Ld(x1 - 10, .17)), (x2 + 8, Ld(x2 + 8, .17)), (x2 + 8, lwf(x2 + 8)), (x1 - 10, lwf(x1 - 10))]
door = [(x1, Ld(x1, .19)), (x2, Ld(x2, .19)), (x2, lwf(x2)), (x1, lwf(x1))]
ld = [mass(frame, r=False), fan_in(door, ((0, 520), (400, 330)))]
# panels: rims only in the light
for (a, b) in ((.27, .55), (.62, .93)):
    pnl = [(x1 + 22, Ld(x1 + 22, a)), (x2 - 20, Ld(x2 - 20, a)), (x2 - 20, Ld(x2 - 20, b)), (x1 + 22, Ld(x1 + 22, b))]
    ld.append(f'<polygon points="{pts(pnl)}" fill="none" stroke="{INK}" stroke-width="4" filter="url(#ink)"/>')
ld.append(rim((x2, Ld(x2, .19)), (x2, lwf(x2)), 3, PAPER, .8))
ld.append(f'<circle cx="{x2 - 12}" cy="{Ld(x2 - 12, .58):.0f}" r="5" fill="{PAPER}" filter="url(#ink)"/>')
# curled paper sign (in the light)
sign = [(x1 + 50, Ld(x1 + 50, .40)), (x1 + 148, Ld(x1 + 148, .40)), (x1 + 150, Ld(x1 + 150, .53)), (x1 + 118, Ld(x1 + 118, .555)), (x1 + 104, Ld(x1 + 104, .535)), (x1 + 50, Ld(x1 + 50, .52))]
ld.append(mass([(x + 4, y + 5) for x, y in sign], r=False, filt="ink"))
ld.append(lit(sign, r=False, filt="ink"))
ld.append(mass([(x1 + 118, Ld(x1 + 118, .555)), (x1 + 140, Ld(x1 + 140, .52)), (x1 + 126, Ld(x1 + 126, .51))], r=False, filt="ink"))
ld.append(taper([(x1 + 60, Ld(x1 + 60, .41)), (x1 + 74, Ld(x1 + 74, .41))], 5, 5, 5, ACC, .95))
ld.append(taper([(x1 + 130, Ld(x1 + 130, .41)), (x1 + 144, Ld(x1 + 144, .41))], 5, 5, 5, ACC, .95))
ld.append(text(x1 + 100, Ld(x1 + 100, .445), "LILY:", 16, INK, rot=-4))
ld.append(text(x1 + 100, Ld(x1 + 100, .5), "KNOCK", 16, INK, rot=-4))
props.append(hs("door_lily", *ld))

# ---------------- hall closet (right wall): louvres catch the light as broken white lines
a1, a2 = 1000, 810
def Rd(x, fr): return rwt(x) + (rwf(x) - rwt(x)) * fr
cframe = [(a1 + 10, Rd(a1 + 10, .18)), (a2 - 8, Rd(a2 - 8, .18)), (a2 - 8, rwf(a2 - 8)), (a1 + 10, rwf(a1 + 10))]
cd = [(a1, Rd(a1, .2)), (a2, Rd(a2, .2)), (a2, rwf(a2)), (a1, rwf(a1))]
cl = [mass(cframe, r=False), fan_in(cd, ((W, 520), (660, 330)))]
lv = [(a1 - 8, Rd(a1 - 8, .3)), (a2 + 12, Rd(a2 + 12, .3)), (a2 + 12, Rd(a2 + 12, .9)), (a1 - 8, Rd(a1 - 8, .9))]
cl.append(clipg(s, lv, "".join(taper([(a1 - 8, Rd(a1 - 8, .3 + k * .05)), (a2 + 12, Rd(a2 + 12, .3 + k * .05))], 4, 4, 4, INK) for k in range(13))))
for k in range(13):
    cl.append(taper([(a1 - 8, Rd(a1 - 8, .32 + k * .05)), (a2 + 12, Rd(a2 + 12, .32 + k * .05))], .6, 1.6, .6, PAPER, .35))
cl.append(rim((a2, Rd(a2, .2)), (a2, rwf(a2)), 3, PAPER, .8))
cl.append(f'<circle cx="{a2 + 22}" cy="{Rd(a2 + 22, .55):.0f}" r="5" fill="{PAPER}" filter="url(#ink)"/>')
props.append(hs("closet_hall", *cl))

# ---------------- stairs down (pit): treads blaze white from the window below
st = [mass([(300, 640), (760, 640), (930, 792), (130, 792)], r=False)]
for k, y in enumerate((646, 668, 698, 738, 788)):
    e = (y - 640) * 1.12; h = 10 + k * 5
    st.append(lit([(300 - e, y), (760 + e, y), (760 + e + 2, y + h), (300 - e - 2, y + h)]))
st.append(rim((300, 640), (760, 640), 3, PAPER, 1))
props.append(hs("stairs_down", *st))

# ---------------- banister in the foreground: solid black against the white treads
for (x0, x1_, y0, y1) in ((300, 130, 640, 792), (760, 930, 640, 792)):
    for k in range(8):
        t = k / 7; px = x0 + (x1_ - x0) * t; py = y0 + (y1 - y0) * t
        fg.append(taper([(px, py - 120 + t * 10), (px, py + 6)], 4 + t * 3, 4 + t * 3, 4 + t * 3, INK))
    fg.append(taper([(x0, y0 - 120), (x1_, y1 - 110)], 11, 12, 13, INK))
    fg.append(rimpath(seg((x0, y0 - 124), (x1_, y1 - 115), 5, .8), 2.4, PAPER, .9))
for x0, y0 in ((300, 640), (760, 640)):
    fg.append(mass([(x0 - 10, y0 - 150), (x0 + 10, y0 - 150), (x0 + 10, y0 + 6), (x0 - 10, y0 + 6)], r=False))
    fg.append(f'<ellipse cx="{x0}" cy="{y0 - 154}" rx="12" ry="7" fill="{INK}" filter="url(#brush)"/>')
    fg.append(rim((x0 - 8, y0 - 158), (x0 + 8, y0 - 158), 2.4, PAPER, .9))
fg.append(mass([(0, 0), (60, 0), (28, 792), (0, 792)]))
fg.append(mass([(W, 0), (W - 52, 0), (W - 24, 792), (W, 792)]))
fg.append(speck((360, 300, 720, 640), 30, (.6, 1.5), PAPER, (.2, .6)))
finish(s, "art/scenes/s04_landing", .2)
from pure import purify; purify("art/scenes/s04_landing/scene.svg", ACC)

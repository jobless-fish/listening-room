"""Store cover, Sin City ink: black night, white only where light lands, one red.
A listener in profile, headphones on, stands in the lake up to the shoulders. Light through a blind falls in
hard bands across the wall and bends over the face (flat shapes, but the bend gives the head its volume);
the nose and jaw shadow the face, and the head throws a big shadow on the wall with the headphones in
silhouette, leaning in a touch further than he does. The headphones (a 90s closed-back studio pair, no brand)
take the same striped light on the sides that face the window, the blind shows small in the gloss of the cup,
and a coiled cord runs down into the lake. The rain shows only inside the beams. In the water the reflection is not the listener but the house,
with its one red window. The headphone cord runs into the lake and turns into tape; two pairs of eyes wait
under the surface (Rose: wide, at you; Lily: down and away). The title runs big across the bottom.
Code drawn (PIL + numpy), 2x supersampled. Run from the repository root:  python3 -I art/cover/make_cover.py
Writes art/cover/cover_1260x1000.png and art/cover/cover_630x500.png, and the same two into release/itch
(cover.png at 1260x1000, cover_630x500.png)."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "art", "cover")
W, H = 1260, 1000
S = 2
WS, HS = W * S, H * S
INK = (12, 11, 10); PAPER = (240, 235, 220); RED = (206, 18, 28)
FONT_T = os.path.join(ROOT, "godot", "fonts", "SpecialElite.ttf")
FONT_B = os.path.join(ROOT, "godot", "fonts", "CourierPrime-Bold.ttf")
random.seed(1991); np.random.seed(1991)
HORIZON = 652

def s(p): return (p[0] * S, p[1] * S)

def spline(pts, n=12):
    p = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                   + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1]); return out

def rag(pts, amp=1.4, step=4):
    out = []
    for i in range(len(pts)):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / step))
        nx, ny = (-(y1 - y0) / (L or 1), (x1 - x0) / (L or 1))
        for k in range(n):
            t = k / n; out.append([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, nx, ny])
    z = [random.gauss(0, 1) for _ in out]
    for _ in range(2):
        z = [(z[i - 1] + 2 * z[i] + z[(i + 1) % len(z)]) / 4 for i in range(len(z))]
    return [(x + nx * amp * q * 1.8, y + ny * amp * q * 1.8) for (x, y, nx, ny), q in zip(out, z)]

def smooth_noise(n, scale, amp):
    """1-D smoothed noise of length n (values in pixels)"""
    k = max(1, int(scale)); z = np.random.normal(0, 1, n + 4 * k)
    ker = np.ones(k) / k
    for _ in range(3):
        z = np.convolve(z, ker, mode="same")
    z = z[2 * k:2 * k + n]; return z / (z.std() or 1) * amp

# ------------------------------------------------------------------ the listener (faces left), scaled into place
FACE = [(770, 96), (690, 108), (622, 140), (586, 196), (566, 262), (556, 322), (548, 346), (560, 370), (566, 390),
        (548, 420), (520, 462), (512, 478), (530, 490), (552, 500), (550, 512), (538, 524), (552, 534), (552, 540),
        (540, 552), (548, 566), (562, 574), (556, 596), (552, 618), (572, 640), (612, 654), (652, 662), (664, 700),
        (650, 742), (560, 800), (440, 860), (380, 980)]
BACK = [(1360, 980), (1300, 820), (1200, 760), (1080, 712), (1018, 668), (1004, 600), (1022, 540), (1060, 470),
        (1076, 390), (1066, 300), (1030, 214), (962, 146), (870, 106)]
K = .80; CX0, CY0 = 793, 96
def place(p): return (800 + (p[0] - CX0) * K, 60 + (p[1] - CY0) * K)
outline = [place(p) for p in spline(FACE, 10) + spline(BACK, 10)]
mask_img = Image.new("L", (WS, HS), 0)
ImageDraw.Draw(mask_img).polygon([s(p) for p in rag(outline, 1.2, 4)], fill=255)
head = np.array(mask_img) > 127
head[HORIZON * S:, :] = False                      # below the waterline the body is gone; only the reflection
rows = np.arange(HS)
has = head.any(axis=1)
xf = np.where(has, head.argmax(axis=1), WS)                          # front (face) edge per row
xb = np.where(has, WS - 1 - head[:, ::-1].argmax(axis=1), -1)        # back edge per row

# ------------------------------------------------------------------ headphone geometry (a 90s closed-back studio pair, no brand)
# Built as masks so the blind's light can fall on them like on everything else, and so they cast a shadow.
def M(fn):
    im = Image.new("L", (WS, HS), 0); fn(ImageDraw.Draw(im)); return np.array(im) > 127
def ell(d, c, rx, ry, **kw): d.ellipse([s((c[0] - rx, c[1] - ry)), s((c[0] + rx, c[1] + ry))], **kw)
CUP = place((900, 430)); CR = 60; RY = 1.08
cxp, cyp = CUP
YR = CR + 15                                            # the fork that holds the cup
TOPY = cyp - YR * RY                                    # where the fork meets the slider
SPINE = spline([(cxp + 1, TOPY + 4), (cxp + 1, TOPY - 44), (cxp - 1, 150), (cxp - 5, 96), (cxp - 11, 62)], 10)
cush = M(lambda d: ell(d, (cxp + 10, cyp + 1), CR + 8, (CR + 8) * RY, fill=255))
shell = M(lambda d: ell(d, (cxp, cyp), CR, CR * RY, fill=255))
shell_r = M(lambda d: ell(d, (cxp + 14, cyp - 3), CR, CR * RY, fill=255))
plate = M(lambda d: ell(d, (cxp + 4, cyp), CR - 13, (CR - 13) * RY, fill=255))
yoke = M(lambda d: d.arc([s((cxp - YR, cyp - YR * RY)), s((cxp + YR, cyp + YR * RY))], 180, 360, fill=255, width=int(8 * S)))
PIV = [(cxp - YR + 4, cyp), (cxp + YR - 4, cyp)]
pivots = M(lambda d: [ell(d, q, 8, 8, fill=255) for q in PIV])
slider = M(lambda d: d.line([s((cxp + 1, TOPY + 6)), s((cxp + 1, TOPY - 44))], fill=255, width=int(9 * S)))
bandm = M(lambda d: (d.line([s(q) for q in SPINE[8:]], fill=255, width=int(21 * S), joint="curve"),
                     ell(d, SPINE[-1], 10.5, 10.5, fill=255)))
bandm_r = np.roll(bandm, 6 * S, axis=1)
hp_sil = cush | shell | yoke | pivots | slider | bandm

# ------------------------------------------------------------------ light through the blind
# The window is at the far left. Its bands cross the dark air (lit only where rain falls through them),
# land on the face and bend over it, and print on the wall behind, where the head throws its shadow.
yy, xx = np.mgrid[0:HS, 0:WS].astype(np.float32)
TH = math.radians(17)
P_ = 46 * S; WB = 22 * S
v = -xx * math.sin(TH) + yy * math.cos(TH)
bands = (v % P_) < WB
# the wall behind: starts a little behind the face, ragged at its edges
wall_left = (640 * S + smooth_noise(HS, 26, 8 * S))[:, None] + (yy - 300 * S) * .12
patch = (xx > wall_left) & (yy > 24 * S) & (yy < HORIZON * S)
# The listener's shadow on the wall: bigger than he is, thrown right and down, with the headphones in
# silhouette (the far cup shows past the back of the head, the band rises over the crown). It leans in a
# hair further than he does, as if the shadow is the one really listening.
far_cup = M(lambda d: (ell(d, (cxp + 104, cyp - 4), CR + 9, (CR + 9) * RY, fill=255),
                       d.line([s((cxp + 104, cyp - 78)), s((cxp + 50, TOPY - 30))], fill=255, width=int(13 * S))))
# in the shadow the band stands higher off the crown, so it reads at a glance
tall_band = M(lambda d: (d.line([s((cxp - 1, 170)), s((cxp - 6, 90)), s((cxp - 14, 36))], fill=255, width=int(25 * S), joint="curve"),
                         ell(d, (cxp - 14, 36), 12.5, 12.5, fill=255)))
sil = head | hp_sil | tall_band | (far_cup & (yy < HORIZON * S))
ys_, xs_ = np.nonzero(head)
pvx, pvy = xs_.mean(), ys_.max()                         # lean about the base of the neck
SC = 1.03; LEAN = math.radians(4); DX, DY = 198 * S, 104 * S
qx = (xx - DX - pvx) / SC; qy = (yy - DY - pvy) / SC
src_x = (pvx + qx * math.cos(LEAN) - qy * math.sin(LEAN)).astype(np.int32).clip(0, WS - 1)
src_y = (pvy + qx * math.sin(LEAN) + qy * math.cos(LEAN)).astype(np.int32).clip(0, HS - 1)
shadow = sil[src_y, src_x] & (yy < HORIZON * S)
wall = patch & ~shadow & bands & ~head & ~hp_sil
# on the face the bands bend with depth (distance in from the profile): a smooth parabola, so the stripes
# curve over the cheek like light on a skull, and thin out towards a clean terminator. Past it, a few hairline
# slivers carry on into the dark, the way a brush runs dry.
# the terminator and the bend follow the head's broad shape, not every bump of the nose and lips
xf_f = xf.astype(np.float32).copy()
ok = has.copy(); idx = np.nonzero(ok)[0]
xf_f[~ok] = np.interp(np.nonzero(~ok)[0], idx, xf_f[idx])
k = 70 * S; ker = np.ones(k) / k
xf_s = np.convolve(np.pad(xf_f, k, mode="edge"), ker, mode="same")[k:-k]
xf_s = np.minimum(xf_s, xf_f + 40 * S)
d0 = (xx - xf[:, None]).clip(0, None)
d = (xx - xf_s[:, None]).clip(0, None)
D = 170.0 * S
u = np.clip(d / D, 0, 1)
vf = v - 30 * S * (1 - (1 - u) ** 2)
T = (112 * S + smooth_noise(HS, 70, 7 * S))[:, None]
q = np.clip(d / T, 0, 1)
face = head & (d < T) & ((vf % P_) < WB * (1 - .38 * q ** 2))
dry = head & (d >= T) & (d < T + 34 * S) & ((vf % P_) < 2.2 * S) & ((vf // P_) % 2 == 0)
face |= dry
eyec = np.array(place((566, 372))) * S
socket = ((xx - eyec[0] - 18 * S) ** 2 / (26 * S) ** 2 + (yy - eyec[1]) ** 2 / (13 * S) ** 2) < 1
face &= ~socket
# the face throws shadows on itself: the nose onto the upper lip and cheek, the jaw onto the neck
nose_sh = M(lambda d: d.polygon([s(q) for q in [(584, 371), (622, 369), (650, 386), (648, 398), (606, 389)]], fill=255))
jaw_sh = M(lambda d: d.polygon([s(q) for q in [(684, 510), (740, 503), (812, 486), (826, 526), (770, 546), (700, 556)]], fill=255))
face &= ~(nose_sh | jaw_sh)
# a white contour along the whole profile (the light's first touch), so nose, lips and chin always read
rimf_w = (2.8 * S + smooth_noise(HS, 30, .5 * S)).clip(1.5 * S, None)[:, None]
face |= head & (d0 < rimf_w) & (yy > 70 * S) & (yy < (HORIZON - 2) * S)
glint = ((xx - (eyec[0] + 6 * S)) ** 2 + (yy - (eyec[1] - 1 * S)) ** 2) < (2.3 * S) ** 2
face |= glint

img = np.zeros((HS, WS, 3), np.float32); img[:] = INK
img[wall] = PAPER
img[face] = PAPER
streak = (np.random.rand(HS, WS) < .010) & wall
img[streak] = (np.array(PAPER) * .5 + np.array(INK) * .5)
# the window itself, at the far left: blind slats glowing, a dark frame
win = (xx < 74 * S) & (yy > 40 * S) & (yy < 600 * S)
slats = win & (((yy - 40 * S) % (18 * S)) < 10 * S) & (xx > 10 * S)
img[slats] = PAPER
img[win & (xx > 62 * S)] = INK
# the frame and the blind's pull cord, so the stripes read as a window and not a pattern
frame = win & ((xx < 3 * S) | ((xx > 59 * S) & (xx < 62 * S)) | (yy < 43 * S) | (yy > 597 * S)) & (xx > 0)
img[frame] = PAPER
cord_ = (np.abs(xx - 52 * S) < 1.0 * S) & (yy > 600 * S) & (yy < 668 * S)
img[cord_] = PAPER
img[((xx - 52 * S) ** 2 + (yy - 672 * S) ** 2) < (4 * S) ** 2] = PAPER

# ------------------------------------------------------------------ rim light on the back of the head and shoulders
rim_w = (3.4 * S + smooth_noise(HS, 10, 1.4 * S)).clip(1, None)[:, None]
rim = head & (xx > (xb[:, None] - rim_w)) & (yy < (HORIZON - 4) * S)
gaps = smooth_noise(HS, 14, 1.0) > .95
rim &= ~gaps[:, None]
img[rim] = PAPER

# ------------------------------------------------------------------ headphones: ink, and the same blind light on them
# They sit nearer the window than the wall, so the stripes land a little out of step with the ones behind.
lit = ((v + 13 * S) % P_) < WB * 1.05
hp_rgba = np.zeros((HS, WS, 4), np.uint8)
hp_rgba[hp_sil] = INK + (255,)
crescent = shell & ~shell_r                               # the shell's edge that faces the window
yoke_l = yoke & (xx < (cxp - 24) * S)
band_l = bandm & ~bandm_r
slider_l = slider & (xx < (cxp - 1) * S)
lit_parts = ((crescent | yoke_l | band_l | slider_l) & lit)
hp_rgba[lit_parts] = PAPER + (255,)
hp = Image.fromarray(hp_rgba, "RGBA"); hd = ImageDraw.Draw(hp)
# a hairline on the edges that face the window, whole, so the shapes read between the stripes
hd.arc([s((cxp - CR, cyp - CR * RY)), s((cxp + CR, cyp + CR * RY))], 96, 266, fill=PAPER + (245,), width=int(2.2 * S))
hd.arc([s((cxp - YR, cyp - YR * RY)), s((cxp + YR, cyp + YR * RY))], 184, 250, fill=PAPER + (220,), width=int(1.4 * S))
hd.line([s((x_ - 10.5, y_)) for x_, y_ in SPINE[8:]], fill=PAPER + (220,), width=int(1.4 * S), joint="curve")
# the far edges catch only a little rim light
hd.arc([s((cxp + 10 - CR - 8, cyp + 1 - (CR + 8) * RY)), s((cxp + 10 + CR + 8, cyp + 1 + (CR + 8) * RY))], 285, 75, fill=PAPER + (120,), width=int(1.2 * S))
hd.line([s((x_ + 10.5, y_)) for x_, y_ in SPINE[8:-2]], fill=PAPER + (90,), width=int(1 * S), joint="curve")
# the ear cushion's stitching, and the band's padding
for a_ in range(-72, 84, 7):
    r_ = CR + 4; q = (cxp + 10 + math.cos(math.radians(a_)) * r_, cyp + 1 + math.sin(math.radians(a_)) * r_ * RY)
    ell(hd, q, 1.1, 1.1, fill=PAPER + (150,))
for i in range(9, len(SPINE) - 2, 2):
    x_, y_ = SPINE[i]; ell(hd, (x_ + 3, y_), 1.0, 1.0, fill=PAPER + (110,))
# slider notches
for k in range(7):
    y_ = TOPY - 6 - k * 6; hd.line([s((cxp - 3.5, y_)), s((cxp + 1, y_))], fill=PAPER + (200,), width=max(1, int(1.1 * S)))
# the plate: one bold rim
ell(hd, (cxp + 4, cyp), CR - 13, (CR - 13) * RY, outline=PAPER + (210,), width=int(2.0 * S))
# the window, reflected small in the gloss of the plate: a few slanted slats, and a hard sliver along its edge
refl = Image.new("L", hp.size, 0); rf = ImageDraw.Draw(refl)
rcx, rcy = cxp - 12, cyp - 18
for k in range(6):
    o = (k - 2.5) * 7.5
    x0, y0 = rcx - 24, rcy + o - 24 * math.tan(TH); x1, y1 = rcx + 24, rcy + o + 24 * math.tan(TH)
    rf.line([s((x0, y0)), s((x1, y1))], fill=255, width=int(3.6 * S))
clipm = Image.new("L", hp.size, 0); ell(ImageDraw.Draw(clipm), (rcx - 2, rcy), 23, 21, fill=255)
refl = Image.fromarray((np.minimum(np.array(refl), np.array(clipm)) * (np.array(Image.fromarray(plate.astype(np.uint8) * 255)) > 0)).astype(np.uint8))
hp.paste(Image.new("RGBA", hp.size, PAPER + (255,)), (0, 0), refl.point(lambda q: int(q * .85)))
hd = ImageDraw.Draw(hp)
hd.arc([s((cxp + 4 - (CR - 18), cyp - (CR - 18) * RY)), s((cxp + 4 + (CR - 18), cyp + (CR - 18) * RY))], 196, 236, fill=PAPER + (255,), width=int(3.2 * S))
# pivot screws: a ring and a point of light each
for q in PIV:
    ell(hd, q, 5.2, 5.2, outline=PAPER + (200,), width=int(1.2 * S))
    ell(hd, (q[0] - 1.6, q[1] - 1.6), 1.3, 1.3, fill=PAPER + (255,))
# it is recording: the one red, with a little glow and a wet point of light
LED = (cxp + 30, cyp - 32)
ell(hd, LED, 11, 11, fill=RED + (50,))
ell(hd, LED, 5.2, 5.2, fill=RED + (255,))
ell(hd, (LED[0] - 1.6, LED[1] - 1.8), 1.4, 1.4, fill=PAPER + (230,))
# the strain relief at the bottom of the cup
cb = (cxp + 6, cyp + CR * RY - 2)
hd.polygon([s((cb[0] - 5, cb[1])), s((cb[0] + 5, cb[1])), s((cb[0] + 3.5, cb[1] + 24)), s((cb[0] - 3.5, cb[1] + 24))], fill=INK + (255,))
hd.line([s((cb[0] - 4.5, cb[1] + 2)), s((cb[0] - 3.2, cb[1] + 22))], fill=PAPER + (200,), width=int(1.2 * S))

pil = Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB")
dr = ImageDraw.Draw(pil, "RGBA")
# hair: white strokes following the skull just inside the back rim, and a few loose strands at the nape
BACKP = [place(p) for p in spline(BACK, 10)]
hair_pts = [p for p in BACKP if 70 < p[1] < 560]
for k in range(46):
    i0 = random.randint(0, len(hair_pts) - 12); L = random.randint(5, 11)
    off = random.uniform(5, 30)
    seg = []
    for (x, y) in hair_pts[i0:i0 + L]:
        cxh, cyh = place((800, 360))
        dxh, dyh = x - cxh, y - cyh; dd = math.hypot(dxh, dyh) or 1
        seg.append(s((x - dxh / dd * off, y - dyh / dd * off)))
    dr.line(seg, fill=PAPER + (int(random.uniform(90, 230)),), width=max(1, int(random.uniform(.8, 2.0) * S)), joint="curve")
for k in range(9):
    x0, y0 = place((1012 + random.uniform(-10, 10), 560 + k * 12))
    pts = [(x0, y0), (x0 + random.uniform(10, 26), y0 + random.uniform(8, 20)), (x0 + random.uniform(22, 44), y0 + random.uniform(20, 46))]
    dr.line([s(p) for p in spline(pts, 6)], fill=PAPER + (int(random.uniform(120, 230)),), width=max(1, int(1.3 * S)), joint="curve")
pil.paste(hp, (0, 0), hp)
dr = ImageDraw.Draw(pil, "RGBA")

# ------------------------------------------------------------------ water: the reflection is the house, not the listener
house = Image.open(os.path.join(ROOT, "godot", "assets", "title", "house.png")).convert("RGBA")
HW = 520; HH = int(house.height * HW / house.width)
hs = house.resize((HW * S, HH * S), Image.LANCZOS).transpose(Image.FLIP_TOP_BOTTOM)
hs = hs.resize((hs.width, int(hs.height * .62)), Image.LANCZOS)
a = np.array(hs).astype(np.float32); out = np.zeros_like(a)
# two tones only, like everything else: the house's lights become paper, its red stays red, the rest is ink
lum = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11) * (a[..., 3] / 255)
lum = np.array(Image.fromarray(lum.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6 * S))).astype(np.float32)
wob = smooth_noise(a.shape[0], 10 * S, 1.6)
redp = (a[..., 0] > 110) & (a[..., 0] > a[..., 1] * 1.7) & (a[..., 3] > 100)
for y in range(a.shape[0]):
    t = y / a.shape[0]
    sh = int((math.sin(y / (9 * S)) * 4 + math.sin(y / (3.1 * S)) * 1.2 + wob[y]) * S * (.25 + t))
    row_l = np.roll(lum[y], sh); row_r = np.roll(redp[y], sh)
    thr = 96 + 60 * t                                   # deeper down, only the brightest lights survive
    keep = 1.0 if (y % int(9 * S)) >= int(2 * S) else 0.0  # the surface breaks the image into strips
    if random.random() < .02 + .22 * t:
        keep = 0.0
    on = (row_l > thr) * keep
    out[y, :, :3] = np.array(PAPER, np.float32)
    out[y, row_r, :3] = np.array(RED, np.float32)
    out[y, :, 3] = np.maximum(on, row_r * keep) * 255 * (1 - t * .55)
ref = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
RX = 800 - HW // 2 + 10
pil.paste(ref, s((RX, HORIZON + 2)), ref)
dr = ImageDraw.Draw(pil, "RGBA")
# the window's red, broken by the water
wx = RX + HW * .623
for k in range(16):
    y = HORIZON + 96 + k * 6.5 + random.uniform(-2, 2); w = random.uniform(8, 26) * (1 - k / 20)
    o = random.uniform(-7, 7)
    dr.rectangle([s((wx - w / 2 + o, y)), s((wx + w / 2 + o, y + random.uniform(1.6, 3.6)))], fill=RED + (int(235 * (1 - k / 18)),))
# the waterline: light along it, broken where the shoulders go in, and rings around the body
for _ in range(90):
    x = random.uniform(0, W); L = random.uniform(20, 160)
    if 470 < x < 1180 and random.random() < .7:
        continue
    dr.line([s((x, HORIZON + random.uniform(-1, 2))), s((x + L, HORIZON + random.uniform(-1, 2)))], fill=PAPER + (int(random.uniform(120, 255)),), width=int(random.uniform(1, 3) * S))
for k in range(5):
    rx = 330 + k * 70; ry = 9 + k * 5
    dr.arc([s((830 - rx, HORIZON + 4 - ry)), s((830 + rx, HORIZON + 4 + ry))], 15, 165, fill=PAPER + (int(200 - k * 34),), width=int((2.2 - k * .3) * S))
# ripple cuts
for _ in range(520):
    y = random.uniform(HORIZON + 8, 1000); t = (y - HORIZON) / (1000 - HORIZON)
    x = random.uniform(-40, W); L = random.uniform(14, 90) * (.5 + t); th = random.uniform(.8, 2.8) * (.4 + t)
    al = int(random.uniform(50, 210) * (1 - t * .7))
    if RX < x < RX + HW and random.random() < .5:
        al //= 3
    dr.polygon([s((x, y)), s((x + L * .5, y - th * .6)), s((x + L, y)), s((x + L * .5, y + th * .4))], fill=PAPER + (al,))

# ------------------------------------------------------------------ eyes under the surface: only the eyes
def eye(d, cx, cy, w, h, look, lid=0.0, tilt=0.0):
    pts = []
    for k in range(48):
        a_ = k / 48 * 2 * math.pi
        x = math.cos(a_) * w / 2; y = math.sin(a_) * h / 2
        if y < 0:
            y = max(y * 1.15, -h / 2 * (1.15 - lid * 1.7))
        pts.append(s((cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt))))
    d.polygon(pts, fill=PAPER + (255,))
    px, py = cx + look[0] * w * .3, cy + look[1] * h * .32; r = h * .38
    d.ellipse([s((px - r, py - r)), s((px + r, py + r))], fill=INK + (255,))
    d.ellipse([s((px + r * .05, py - r * .55)), s((px + r * .42, py - r * .2))], fill=PAPER + (255,))
eyes = Image.new("RGBA", pil.size, (0, 0, 0, 0)); ed = ImageDraw.Draw(eyes)
eye(ed, 282, 722, 34, 18, (0.12, 0.0), 0.0, -0.09)      # Rose: wide, one higher, at you
eye(ed, 338, 715, 37, 22, (0.08, 0.0), 0.0, 0.07)
eye(ed, 1076, 728, 27, 13, (-0.6, 0.55), 0.38, 0.10)    # Lily: lids low, down and away
eye(ed, 1121, 732, 27, 13, (-0.6, 0.55), 0.38, -0.05)
halo = eyes.split()[3].filter(ImageFilter.GaussianBlur(14 * S)).point(lambda q: int(q * .28))
pil.paste(Image.new("RGB", pil.size, PAPER), (0, 0), halo)
ea = np.array(eyes)
for y in range(ea.shape[0]):
    if (y // int(3 * S)) % 4 == 0:
        ea[y, :, 3] = (ea[y, :, 3] * .2).astype(np.uint8)
    ea[y] = np.roll(ea[y], int(math.sin(y / (4 * S)) * 2 * S), axis=0)
eyes = Image.fromarray(ea, "RGBA"); pil.paste(eyes, (0, 0), eyes)
dr = ImageDraw.Draw(pil, "RGBA")

# ------------------------------------------------------------------ the cord runs down into the lake and becomes tape
# above the water: a coiled cord, lit on the side that faces the window
coil_sp = spline([(cb[0], cb[1] + 24), (cb[0] + 6, cb[1] + 80), (cb[0] - 2, cb[1] + 160), (cb[0] - 18, HORIZON - 4)], 40)
cum = [0.0]
for i in range(1, len(coil_sp)):
    cum.append(cum[-1] + math.hypot(coil_sp[i][0] - coil_sp[i - 1][0], coil_sp[i][1] - coil_sp[i - 1][1]))
LOOP = 7.5; RC = 6.0
pts = []
for i in range(len(coil_sp)):
    j = min(i + 1, len(coil_sp) - 1); i0 = max(j - 1, 0)
    tx, ty = coil_sp[j][0] - coil_sp[i0][0], coil_sp[j][1] - coil_sp[i0][1]; tl = math.hypot(tx, ty) or 1
    tx, ty = tx / tl, ty / tl; nx, ny = -ty, tx
    for sub in range(4):
        L = cum[i] + sub * ((cum[j] - cum[i]) / 4 if j != i else 0)
        ph = L / LOOP * 2 * math.pi
        bx = coil_sp[i][0] + (coil_sp[j][0] - coil_sp[i][0]) * sub / 4
        by = coil_sp[i][1] + (coil_sp[j][1] - coil_sp[i][1]) * sub / 4
        pts.append((bx + nx * RC * math.sin(ph) + tx * RC * .55 * math.cos(ph), by + ny * RC * math.sin(ph) + ty * RC * .55 * math.cos(ph), ph))
dr.line([s(q[:2]) for q in pts], fill=INK, width=int(4.2 * S), joint="curve")
for i in range(len(pts) - 1):
    ph = pts[i][2]
    if math.cos(ph) > .15 and math.sin(ph) < .55:                      # the front of each loop, window side
        dr.line([s(pts[i][:2]), s(pts[i + 1][:2])], fill=PAPER + (235,), width=max(1, int(1.6 * S)))
    elif math.cos(ph) > .15:
        dr.line([s(pts[i][:2]), s(pts[i + 1][:2])], fill=PAPER + (90,), width=max(1, int(1.0 * S)))
cord = spline([(cb[0] - 18, HORIZON - 4), (cb[0] - 40, HORIZON + 6),
               (CUP[0] - 150, HORIZON + 30), (CUP[0] - 260, HORIZON + 40), (CUP[0] - 330, HORIZON + 84), (CUP[0] - 300, HORIZON + 128),
               (CUP[0] - 380, HORIZON + 150), (CUP[0] - 470, HORIZON + 120), (CUP[0] - 560, HORIZON + 160), (CUP[0] - 600, HORIZON + 196),
               (CUP[0] - 700, HORIZON + 176)], 18)
n = len(cord)
for i in range(n - 1):
    (x0, y0), (x1, y1) = cord[i], cord[i + 1]
    under = y0 > HORIZON
    if not under:
        dr.line([s((x0, y0)), s((x1, y1))], fill=PAPER, width=int(2.4 * S))
        continue
    t = (y0 - HORIZON) / 220; k = i / n
    w = 3 + 8 * abs(math.sin(i * .22))                     # the tape twists: face-on, then edge-on
    al = int(255 * max(.15, 1 - k * .9))
    wob = math.sin(i * .9) * 1.5
    dr.line([s((x0, y0 + wob)), s((x1, y1 + wob))], fill=PAPER + (al,), width=max(1, int(w * S)))
    dr.line([s((x0, y0 + wob + w * .3)), s((x1, y1 + wob + w * .3))], fill=INK + (int(al * .7),), width=max(1, int(w * .35 * S)))

# ------------------------------------------------------------------ rain, white, over everything
# The rain only shows where it falls through the light: bright inside the bands from the window, faint
# outside them. The beams cross the empty air between window and face, which gives the flat ink its depth.
rain = Image.new("RGBA", pil.size, (0, 0, 0, 0)); rd = ImageDraw.Draw(rain)
for _ in range(3600):
    x = random.uniform(-60, W + 40); y = random.uniform(-60, HORIZON + 20); L = random.uniform(18, 70)
    rd.line([s((x, y)), s((x - L * .18, y + L))], fill=PAPER + (int(random.uniform(90, 230)),), width=max(1, int(random.uniform(.7, 1.6) * S)))
ra = np.array(rain)
beam = np.where(bands & ~head & ~hp_sil & ~(shadow & (xx > xb[:, None])), 1.0, .07)
ra[..., 3] = (ra[..., 3] * beam).astype(np.uint8)
rain = Image.fromarray(ra, "RGBA"); pil.paste(rain, (0, 0), rain)
dr = ImageDraw.Draw(pil, "RGBA")
for _ in range(120):
    x = random.uniform(0, W); y = random.uniform(HORIZON + 6, 1000)
    dr.arc([s((x - 9, y - 2.5)), s((x + 9, y + 2.5))], 0, 360, fill=PAPER + (int(random.uniform(30, 90)),), width=S)

# ------------------------------------------------------------------ the title, big, across the bottom
# "THE" sits small over "LISTENING ROOM", so the two words that matter can run as large as the width allows.
# All type stays inside a safe margin (MX at the sides, MB at the bottom), so no crop cuts a letter.
MX, MB = 74, 44
shade = Image.new("L", pil.size, 0)
ImageDraw.Draw(shade).rectangle([s((0, 800)), s((W, H))], fill=215)
shade = shade.filter(ImageFilter.GaussianBlur(44 * S))
pil.paste(Image.new("RGB", pil.size, INK), (0, 0), shade)
dr = ImageDraw.Draw(pil, "RGBA")
def spaced(font, text, sp): return sum(font.getlength(c) for c in text) + sp * (len(text) - 1)
def draw_spaced(x, y, font, text, sp, fill, shadow=None):
    for c in text:
        if shadow:
            dr.text((x + shadow[0], y + shadow[1]), c, font=font, fill=INK + (255,))
        dr.text((x, y), c, font=font, fill=fill)
        x += font.getlength(c) + sp
TITLE = "LISTENING ROOM"
size = 240
while True:
    f = ImageFont.truetype(FONT_T, size * S)
    sp = size * .035 * S
    tw = spaced(f, TITLE, sp)
    if tw <= (W - 2 * MX) * S:
        break
    size -= 1
# the tagline sits on the bottom margin; the red rule above it; the title above that
fs = ImageFont.truetype(FONT_B, 22 * S); tsp = 3 * S
tag = "SOME TAPES ARE STILL RECORDING."
tb = fs.getbbox(tag)
tag_y = (H - MB) * S - tb[3]
rule_y = tag_y + tb[1] - 16 * S
bb = f.getbbox(TITLE)                                    # glyph box relative to where the text is drawn
title_x = (WS - tw) / 2
title_y = rule_y - 18 * S - bb[3]
draw_spaced(title_x, title_y, f, TITLE, sp, PAPER, (4 * S, 5 * S))
# "THE": small, spaced wide, on the left edge of the title, with a red tick before it
fa = ImageFont.truetype(FONT_T, int(size * .36) * S); asp = size * .16 * S
ab = fa.getbbox("THE")
the_x = title_x + bb[0] - ab[0] + 2 * S
the_y = title_y + bb[1] - 14 * S - ab[3]
draw_spaced(the_x, the_y, fa, "THE", asp, PAPER, (2 * S, 3 * S))
the_w = spaced(fa, "THE", asp)
ty_mid = the_y + (ab[1] + ab[3]) / 2
dr.rectangle([the_x + the_w + 16 * S, ty_mid - 2 * S, the_x + the_w + 76 * S, ty_mid + 2 * S], fill=RED)
dr.rectangle([WS / 2 - 34 * S, rule_y, WS / 2 + 34 * S, rule_y + 4 * S], fill=RED)
tl = spaced(fs, tag, tsp)
draw_spaced((WS - tl) / 2, tag_y, fs, tag, tsp, PAPER + (215,))
print("title size", size, "| THE top", round((the_y + ab[1]) / S), "| title top", round((title_y + bb[1]) / S),
      "| title bottom", round((title_y + bb[3]) / S), "| tag bottom", round((tag_y + tb[3]) / S),
      "| sides", round((title_x + bb[0]) / S), round((WS - title_x - tw) / S))

# ------------------------------------------------------------------ finish: a touch of ink spread and grain
pil = pil.filter(ImageFilter.GaussianBlur(.55 * S))
g = np.array(pil).astype(np.float32) + np.random.normal(0, 6, (HS, WS, 1))
pil = Image.fromarray(g.clip(0, 255).astype(np.uint8), "RGB")
# the full 2x picture, for the page banner (art/cover/make_itch_images.py); build/ is not kept in git
os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
pil.save(os.path.join(ROOT, "build", "cover_2x.png"))
big = pil.resize((W, H), Image.LANCZOS)
os.makedirs(OUT, exist_ok=True)
big.save(os.path.join(OUT, "cover_1260x1000.png"), optimize=True)
big.resize((630, 500), Image.LANCZOS).save(os.path.join(OUT, "cover_630x500.png"), optimize=True)
# the itch.io page kit takes the same picture: the 2x one to upload, the 630x500 one to check at page size
ITCH = os.path.join(ROOT, "release", "itch")
big.save(os.path.join(ITCH, "cover.png"), optimize=True)
big.resize((630, 500), Image.LANCZOS).save(os.path.join(ITCH, "cover_630x500.png"), optimize=True)
print("->", os.path.join(OUT, "cover_1260x1000.png"))

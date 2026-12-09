"""Store cover, Sin City ink: black night, white only where light lands, one red.
A listener in profile, headphones on, stands in the lake up to the shoulders. Light through a blind falls in
hard bands across the wall and bends over the face (flat shapes, but the bend gives the head its volume);
the head throws its own shadow on the wall. In the water the reflection is not the listener but the house,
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
# the head's shadow on the wall: thrown down and right, a little larger than the head
shadow = np.zeros_like(head)
dx, dy = 118 * S, 34 * S
sc = 1.07
ys_, xs_ = np.nonzero(head)
cy_, cx_ = ys_.mean(), xs_.mean()
src_y = ((yy - dy - cy_) / sc + cy_).astype(np.int32).clip(0, HS - 1)
src_x = ((xx - dx - cx_) / sc + cx_).astype(np.int32).clip(0, WS - 1)
shadow = head[src_y, src_x] & (yy < HORIZON * S)
wall = patch & ~shadow & bands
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
# a white contour along the whole profile (the light's first touch), so nose, lips and chin always read
rimf_w = (2.8 * S + smooth_noise(HS, 30, .5 * S)).clip(1.5 * S, None)[:, None]
face |= head & (d0 < rimf_w) & (yy > 70 * S) & (yy < (HORIZON - 2) * S)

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
eye(ed, 250, 786, 34, 18, (0.12, 0.0), 0.0, -0.09)      # Rose: wide, one higher, at you
eye(ed, 306, 779, 37, 22, (0.08, 0.0), 0.0, 0.07)
eye(ed, 1092, 772, 27, 13, (-0.6, 0.55), 0.38, 0.10)    # Lily: lids low, down and away
eye(ed, 1137, 776, 27, 13, (-0.6, 0.55), 0.38, -0.05)
halo = eyes.split()[3].filter(ImageFilter.GaussianBlur(14 * S)).point(lambda q: int(q * .28))
pil.paste(Image.new("RGB", pil.size, PAPER), (0, 0), halo)
ea = np.array(eyes)
for y in range(ea.shape[0]):
    if (y // int(3 * S)) % 4 == 0:
        ea[y, :, 3] = (ea[y, :, 3] * .2).astype(np.uint8)
    ea[y] = np.roll(ea[y], int(math.sin(y / (4 * S)) * 2 * S), axis=0)
eyes = Image.fromarray(ea, "RGBA"); pil.paste(eyes, (0, 0), eyes)
dr = ImageDraw.Draw(pil, "RGBA")

# ------------------------------------------------------------------ headphones
def P(p): return s(place(p))
CUP = place((900, 430)); CR = 64
# band over the crown: black, its lit top edge in white, a sliver of black gap from the hair
band = [place((800 + math.cos(math.radians(a_)) * 300, 452 + math.sin(math.radians(a_)) * 382)) for a_ in np.linspace(196, 300, 40)]
band = [p for p in band if p[1] < CUP[1] - CR - 6] + [(CUP[0] + 2, CUP[1] - CR - 20)]
dr.line([s(p) for p in band], fill=INK, width=int(26 * S), joint="curve")
dr.line([s((x - 1, y - 10)) for x, y in band[:-6]], fill=PAPER, width=int(3 * S), joint="curve")
dr.line([s((CUP[0] + 2, CUP[1] - CR - 22)), s((CUP[0] + 2, CUP[1] - CR + 6))], fill=INK, width=int(18 * S))
dr.line([s((CUP[0] - 7, CUP[1] - CR - 22)), s((CUP[0] - 7, CUP[1] - CR + 2))], fill=PAPER, width=int(2 * S))
cup = rag([(CUP[0] + math.cos(k / 48 * 6.283) * CR, CUP[1] + math.sin(k / 48 * 6.283) * CR * 1.08) for k in range(48)], .7, 4)
dr.polygon([s(p) for p in cup], fill=INK)
dr.arc([s((CUP[0] - CR + 2, CUP[1] - CR * 1.08 + 2)), s((CUP[0] + CR - 2, CUP[1] + CR * 1.08 - 2))], 110, 255, fill=PAPER, width=int(6 * S))
dr.arc([s((CUP[0] - CR + 2, CUP[1] - CR * 1.08 + 2)), s((CUP[0] + CR - 2, CUP[1] + CR * 1.08 - 2))], 300, 40, fill=PAPER + (170,), width=int(2 * S))
for r_, al in ((CR - 18, 150), (CR - 30, 95), (CR - 41, 60)):
    dr.ellipse([s((CUP[0] - r_, CUP[1] - r_ * 1.08)), s((CUP[0] + r_, CUP[1] + r_ * 1.08))], outline=PAPER + (al,), width=int(1.3 * S))
dr.ellipse([s((CUP[0] + 26, CUP[1] - 40)), s((CUP[0] + 37, CUP[1] - 29))], fill=RED)      # it is recording

# ------------------------------------------------------------------ the cord runs down into the lake and becomes tape
cord = spline([(CUP[0] + 6, CUP[1] + CR * 1.06), (CUP[0] + 16, CUP[1] + 120), (CUP[0] - 6, HORIZON - 40), (CUP[0] - 40, HORIZON - 4),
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
beam = np.where(bands & ~head & ~(shadow & (xx > xb[:, None])), 1.0, .07)
ra[..., 3] = (ra[..., 3] * beam).astype(np.uint8)
rain = Image.fromarray(ra, "RGBA"); pil.paste(rain, (0, 0), rain)
dr = ImageDraw.Draw(pil, "RGBA")
for _ in range(120):
    x = random.uniform(0, W); y = random.uniform(HORIZON + 6, 1000)
    dr.arc([s((x - 9, y - 2.5)), s((x + 9, y + 2.5))], 0, 360, fill=PAPER + (int(random.uniform(30, 90)),), width=S)

# ------------------------------------------------------------------ the title, big, across the bottom
shade = Image.new("L", pil.size, 0)
ImageDraw.Draw(shade).rectangle([s((0, 860)), s((W, H))], fill=200)
shade = shade.filter(ImageFilter.GaussianBlur(40 * S))
pil.paste(Image.new("RGB", pil.size, INK), (0, 0), shade)
dr = ImageDraw.Draw(pil, "RGBA")
TITLE = "THE LISTENING ROOM"
size = 160
while True:
    f = ImageFont.truetype(FONT_T, size * S)
    sp = size * .06 * S
    tw = sum(f.getlength(c) for c in TITLE) + sp * (len(TITLE) - 1)
    if tw <= (W - 76) * S:
        break
    size -= 2
x = (WS - tw) / 2; y = 848 * S
for c in TITLE:
    dr.text((x + 3 * S, y + 4 * S), c, font=f, fill=INK + (255,))
    dr.text((x, y), c, font=f, fill=PAPER)
    x += f.getlength(c) + sp
fs = ImageFont.truetype(FONT_B, 22 * S)
tag = "SOME TAPES ARE STILL RECORDING."
tl = sum(fs.getlength(c) for c in tag) + 3 * S * (len(tag) - 1)
x = (WS - tl) / 2
dr.rectangle([s((W / 2 - 34, 947)), s((W / 2 + 34, 951))], fill=RED)
x = (WS - tl) / 2
for c in tag:
    dr.text((x, 960 * S), c, font=fs, fill=PAPER + (215,))
    x += fs.getlength(c) + 3 * S

# ------------------------------------------------------------------ finish: a touch of ink spread and grain
pil = pil.filter(ImageFilter.GaussianBlur(.55 * S))
g = np.array(pil).astype(np.float32) + np.random.normal(0, 6, (HS, WS, 1))
pil = Image.fromarray(g.clip(0, 255).astype(np.uint8), "RGB")
big = pil.resize((W, H), Image.LANCZOS)
os.makedirs(OUT, exist_ok=True)
big.save(os.path.join(OUT, "cover_1260x1000.png"), optimize=True)
big.resize((630, 500), Image.LANCZOS).save(os.path.join(OUT, "cover_630x500.png"), optimize=True)
# the itch.io page kit takes the same picture: the 2x one to upload, the 630x500 one to check at page size
ITCH = os.path.join(ROOT, "release", "itch")
big.save(os.path.join(ITCH, "cover.png"), optimize=True)
big.resize((630, 500), Image.LANCZOS).save(os.path.join(ITCH, "cover_630x500.png"), optimize=True)
print("title size", size, "->", os.path.join(OUT, "cover_1260x1000.png"))

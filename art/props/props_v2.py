# Prop geometry + render driver for the v2 stencil/pen family.  Usage:
#   python3 -I art/props/props_v2.py [name ...] [--size 1024] [--ss 2] [--contact]
import numpy as np, math, os, sys, time
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stencil import *

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "v2")
FONTS = "/usr/share/fonts/truetype"
def font(size, name="dejavu/DejaVuSans-Bold.ttf"): return ImageFont.truetype(os.path.join(FONTS, name), size)

def texture(w, h, draw_fn):
    im = Image.new("L", (w, h), 255); draw_fn(ImageDraw.Draw(im), w, h)
    return np.asarray(im, np.float32) / 255.0
def sample(tex, u, v):   # u,v in 0..1 (v down); outside -> 1 (blank)
    h, w = tex.shape; ok = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
    x = np.clip((u * w).astype(int), 0, w - 1); y = np.clip((v * h).astype(int), 0, h - 1)
    return np.where(ok, tex[y, x], 1.0)

PROPS = {}
def prop(name):
    def deco(fn): PROPS[name] = fn; return fn
    return deco

# =================================================================== pill bottle
@prop("pill_bottle")
def pill_bottle():
    def lab(d, w, h):
        d.text((18, 10), "MILL ST. PHARMACY", font=font(34), fill=0)
        d.rectangle((14, 54, w - 14, 58), fill=0)
        d.text((18, 66), "Rx 40417", font=font(46), fill=0)
        d.text((300, 76), "QTY 30", font=font(30), fill=0)
        f = font(26, "dejavu/DejaVuSansMono-Bold.ttf")
        for k, s in enumerate(["TAKE ONE TABLET BY", "MOUTH EVERY MORNING", "REFILLS: 0   10/23/91"]):
            d.text((18, 128 + k * 34), s, font=f, fill=0)
        d.rectangle((0, h - 40, w, h), fill=0)
        d.text((18, h - 36), "CAUTION: FEDERAL LAW PROHIBITS", font=font(22), fill=255)
    tex = texture(560, 300, lab)
    A0 = -0.25   # label centre angle (local), faces camera-ish
    def vial(q):
        return rcyl(q, 1.0, 1.32, 0.10)
    def label(q):
        a = np.arctan2(q[..., 0], q[..., 2]) - A0
        shell = np.abs(np.hypot(q[..., 0], q[..., 2]) - 1.015) - 0.012
        return np.maximum(np.maximum(shell, np.abs(q[..., 1] + 0.08) - 0.82), np.abs(a) - 1.45)
    def labmat(q, n):
        a = np.arctan2(q[..., 0], q[..., 2]) - A0
        u = (a + 1.45) / 2.9; v = (0.74 - q[..., 1]) / 1.64
        t = sample(tex, u, v)
        return {"alb": 1.35, "mark": np.where(t < 0.5, 0, -1), "gloss": 20, "shine": 0.3}
    def cap(q):
        p = q - V(0, 1.62, 0)
        ang = np.arctan2(q[..., 2], q[..., 0])
        ridge = 0.025 * np.clip(np.sin(ang * 48) * 3, -1, 1) * (np.abs(p[..., 1]) < 0.26)
        return rcyl(p, 1.10, 0.36, 0.07) - ridge
    def capmat(q, n):
        top = q[..., 1] > 1.9
        return {"alb": 0.95, "gloss": 30, "shine": 0.5}
    pills = []
    rng = np.random.default_rng(4)
    for k in range(16):
        a = rng.uniform(0, 2 * np.pi); r = rng.uniform(0, 0.7)
        pills.append((V(r * np.cos(a), -1.05 + 0.16 * (k // 4) + rng.uniform(0, 0.1), r * np.sin(a)), rng.uniform(0, 180, 3)))
    def pillsdf(q):
        d = 1e9
        for c, r in pills: d = np.minimum(d, ell(xf(q, c, r), (0.34, 0.13, 0.20)))
        return d
    pose = dict(pos=(0, 0, 0), rot=(0, 0, 0))
    objs = [Obj(label, labmat, R=1.7, **pose, streak=(0, 1, 0)),
            Obj(cap, capmat, R=2.4, pos=(0, 0, 0), streak=(1, 0, 0)),
            Obj(pillsdf, lambda q, n: {"alb": 0.9}, R=1.3, pos=(0, 0, 0))]
    glass = [Obj(vial, lambda q, n: {"acc": 1, "gloss": 80}, R=1.9, pos=(0, 0, 0), streak=(0, 1, 0))]
    return dict(objs=objs, glass=glass, cam=(22, -20, 6), accent="amber", seed=3)

# =================================================================== cartridges (.38 rimmed)
def cartridge(pos, rot, base_up=False):
    # local y: base at y=-1.6, tip at +2.1
    def sdf(q):
        case = rcyl(q - V(0, -0.15, 0), 0.50, 1.45, 0.04)
        rim = rcyl(q - V(0, -1.52, 0), 0.57, 0.08, 0.03)
        crimp = torus(q - V(0, 1.22, 0), 0.50, 0.025)
        bul = ell(q - V(0, 1.30, 0), (0.47, 0.95, 0.47)); bul = np.maximum(bul, -(q[..., 1] - 1.25))
        primer = cyl(q - V(0, -1.60, 0), 0.17, 0.03)
        body = np.maximum(U(case, rim), -crimp)
        body = np.maximum(body, -(primer))
        return U(body, bul, np.maximum(cyl(q - V(0, -1.6, 0), 0.155, 0.02), -cyl(q - V(0, -1.6, 0), 0.12, 0.05)))
    def mat(q, n):
        lead = q[..., 1] > 1.27
        return {"kind": np.where(lead, 0, 1), "alb": np.where(lead, 0.30, 1), "gloss": np.where(lead, 12, 60),
                "shine": np.where(lead, 0.45, 1.0)}
    return Obj(sdf, mat, pos=pos, rot=rot, R=2.4, streak=(0, 1, 0))

@prop("cartridges")
def cartridges():
    objs = [cartridge((-0.9, 1.6, -0.6), (0, 20, 0)),
            cartridge((0.35, 1.6, -1.2), (0, 70, 0)),
            cartridge((1.25, 0.57, 0.7), (0, -35, -96)),
            cartridge((-1.1, 0.57, 1.3), (0, 60, 84)),
            cartridge((-2.4, 1.6, 0.1), (0, 10, 0))]
    return dict(objs=objs, cam=(28, -18, 0), seed=5)


# =================================================================== shared helpers
def basis(ez, hint=(1, 0, 0)):
    ez = np.array(ez, np.float64); ez /= np.linalg.norm(ez)
    ex = np.array(hint, np.float64); ex -= (ex @ ez) * ez; ex /= np.linalg.norm(ex)
    return ex, np.cross(ez, ex), ez
def to_frame(q, C, ex, ey, ez):
    d = q - np.array(C); return np.stack([d @ ex, d @ ey, d @ ez], -1)
def helix_seg(q, a, b, R, r, pitch, hint=(1, 0, 0)):
    a = np.array(a, np.float64); b = np.array(b, np.float64); L = np.linalg.norm(b - a)
    ey = (b - a) / L; ex = np.array(hint, np.float64); ex -= (ex @ ey) * ey; ex /= np.linalg.norm(ex); ez = np.cross(ex, ey)
    p = to_frame(q, a, ex, ey, ez)
    return np.maximum(helix(p, R, r, pitch), np.abs(p[..., 1] - L / 2) - L / 2)
BAKELITE = {"alb": 0.22, "gloss": 28, "shine": 1.1}

# =================================================================== handset (shared)
def handset_sdf(q):
    bow = 0.55 * (q[..., 1] / 1.9) ** 2
    handle = rbox(np.stack([q[..., 0], q[..., 1], q[..., 2] - bow], -1), (0.40, 1.80, 0.28), 0.22) * 0.9
    def cup(c, r):
        p = sw(q - V(*c), "xzy"); return rcyl(p, r, 0.30, 0.17)
    ear = cup((0, 1.95, 0.66), 0.80); mouth = cup((0, -1.95, 0.66), 0.86)
    d = smin(handle, U(ear, mouth), 0.30)
    for c, R in (((0, 1.95, 0.96), 0.52), ((0, -1.95, 0.96), 0.56)):   # screw-cap seams on the cup faces
        d = np.maximum(d, -torus(sw(q - V(*c), "xzy"), R, 0.035))
    nub = capsule(q, (0, -2.6, 0.55), (0, -3.0, 0.45), 0.13)
    return smin(d, nub, 0.08)

@prop("handset")
def handset():
    def cord(q):
        straight = capsule(q, (0, -2.95, 0.45), (0.05, -4.6, 0.4), 0.075)
        coil = helix_seg(q, (0.05, -4.4, 0.4), (0.15, -7.4, 0.5), 0.40, 0.10, 0.40)
        return U(straight, coil)
    objs = [Obj(handset_sdf, lambda q, n: BAKELITE, R=3.4, rot=(-180, 78, 3), streak=(0, 1, 0)),
            Obj(cord, lambda q, n: {"alb": 0.05, "gloss": 18, "shine": 0.9}, R=9.5, rot=(-180, 78, 3), streak=(0, 1, 0))]
    return dict(objs=objs, cam=(10, -40, 0), seed=11, fill=0.86)

# =================================================================== rotary desk phone
@prop("rotary_phone")
def rotary_phone():
    n_face = np.array([0, 0.62, 0.78]); n_face /= np.linalg.norm(n_face)
    C = np.array([0, 1.05, 1.25])          # dial centre on the sloped face
    ex, ey, ez = basis(n_face)
    ang = np.radians(30 + 30 * np.arange(10))   # '1' at 2 o'clock, counter-clockwise to '0'
    def body(q):
        y = q[..., 1]; s = 1 - 0.20 * np.clip(y / 1.6, 0, 1)
        p = np.stack([q[..., 0] / s, y - 0.8, (q[..., 2] + 0.1) / s], -1)
        d = rbox(p, (2.15, 0.8, 2.05), 0.45) * 0.8
        d = smax(d, (q - C) @ n_face, 0.18)
        cradle = U(rbox(q - V(-1.45, 1.75, -0.35), (0.30, 0.32, 0.55), 0.14), rbox(q - V(1.45, 1.75, -0.35), (0.30, 0.32, 0.55), 0.14))
        d = smin(d, cradle, 0.25)
        well = cyl(sw(to_frame(q, C, ex, ey, ez), "xzy") , 1.08, 0.08)   # recess the dial sits in
        return np.maximum(d, -well)
    def dial_plate(q):
        p = to_frame(q, C, ex, ey, ez); return cyl(sw(p - V(0, 0, -0.04), "xzy"), 1.02, 0.05)
    num = texture(400, 400, lambda d, w, h: [d.text((200 + 150 * math.cos(a) - 14, 200 - 150 * math.sin(a) - 22), str((k + 1) % 10), font=font(40), fill=0) for k, a in enumerate(ang)])
    def platemat(q, n):
        p = to_frame(q, C, ex, ey, ez); t = sample(num, p[..., 0] / 2.0 * 0.0 + (p[..., 0] / 1.333 + 0.5), 0.5 - p[..., 1] / 1.333)
        return {"alb": 1.3, "mark": np.where(t < 0.5, 0, -1), "gloss": 10, "shine": 0.2}
    def wheel(q):
        p = to_frame(q, C, ex, ey, ez)
        d = cyl(sw(p - V(0, 0, 0.09), "xzy"), 0.98, 0.07) - 0.0
        a = np.arctan2(p[..., 1], p[..., 0]); k = np.clip(np.round((np.mod(a - ang[0], 2 * np.pi)) / np.radians(30)), 0, 9)
        hx = 0.70 * np.cos(ang[0] + k * np.radians(30)); hy = 0.70 * np.sin(ang[0] + k * np.radians(30))
        holes = np.hypot(p[..., 0] - hx, p[..., 1] - hy) - 0.155
        d = np.maximum(d, -holes)
        d = np.maximum(d, -(np.hypot(p[..., 0], p[..., 1]) - 0.40))
        return d
    def card(q):
        p = to_frame(q, C, ex, ey, ez); return cyl(sw(p - V(0, 0, 0.05), "xzy"), 0.38, 0.04)
    cardtex = texture(300, 300, lambda d, w, h: (d.ellipse((6, 6, w - 6, h - 6), outline=0, width=10), d.text((70, 110), "UN4-0417", font=font(30), fill=0), d.line((60, 170, 240, 170), fill=0, width=5)))
    def cardmat(q, n):
        p = to_frame(q, C, ex, ey, ez); t = sample(cardtex, p[..., 0] / 0.8 + 0.5, 0.5 - p[..., 1] / 0.8)
        return {"alb": 1.4, "mark": np.where(t < 0.5, 0, -1), "gloss": 10, "shine": 0.2}
    def stop(q):
        p = to_frame(q, C, ex, ey, ez); a0 = np.radians(-25)
        c = V(1.0 * math.cos(a0), 1.0 * math.sin(a0), 0.2)
        return capsule(p, c - V(-0.05, 0.12, 0) * 0, c + V(-0.28 * math.cos(a0), -0.28 * math.sin(a0), 0.0), 0.06)
    # handset on the cradle: long axis along x, cups facing down
    HR = (90, 0, 90)    # local z -> world -y? checked visually
    def hs(q): return handset_sdf(q)
    def cord(q):
        a = V(-2.85, 2.2, -0.1); b = V(-3.0, 0.24, 1.0); c = V(-2.1, 0.22, 2.4)
        return U(helix_seg(q, a, b, 0.22, 0.06, 0.20), helix_seg(q, b, c, 0.22, 0.06, 0.20, hint=(0, 1, 0)),
                 capsule(q, c, V(-1.75, 0.35, 1.9), 0.08))
    objs = [Obj(body, lambda q, n: BAKELITE, R=4.2, streak=(1, 0, 0)),
            Obj(dial_plate, platemat, R=4.2), Obj(wheel, lambda q, n: {"alb": 0.06, "gloss": 40, "shine": 1.0}, R=4.2, streak=(1, 0, 0)),
            Obj(card, cardmat, R=4.2), Obj(stop, lambda q, n: {"kind": 1}, R=4.2),
            Obj(hs, lambda q, n: BAKELITE, pos=(0, 2.75, -0.35), rot=(-180, 90, 90), R=3.4, streak=(0, 1, 0)),
            Obj(cord, lambda q, n: {"alb": 0.05, "gloss": 18, "shine": 0.9}, R=5.0)]
    return dict(objs=objs, cam=(30, -24, 0), seed=12, kw=dict(stipple=0.14))


# =================================================================== key ring
def _blade(top, bot, w, teeth, tip):   # polygon for a cut key blade hanging in -y; teeth list of depths on +x edge
    pts = [(-w, top), (-w, bot + tip)]
    pts += [(-w * 0.2, bot), (w * 0.15, bot + 0.05)]
    n = len(teeth); ys = np.linspace(bot + tip + 0.05, top - 0.25, n * 2 + 1)
    pts.append((w, ys[0]))
    for i, dpt in enumerate(teeth):
        pts += [(w - dpt, ys[2 * i + 1]), (w, ys[2 * i + 2])]
    pts.append((w, top))
    return pts
def yale_key(head_r=0.62, length=2.3, w=0.22, teeth=(0.08, 0.15, 0.05, 0.12, 0.10), shoulder=0.30, round_head=True):
    blade = _blade(-0.95, -0.95 - length, w, teeth, 0.25)
    def sdf(q):
        x, y, z = q[..., 0], q[..., 1], q[..., 2]
        if round_head: head = np.hypot(x, y + 0.42) - head_r
        else: head = poly2(x, y, [(-0.62, 0.15), (0.62, 0.15), (0.70, -0.60), (0.35, -0.98), (-0.35, -0.98), (-0.70, -0.60)])
        sh = poly2(x, y, [(-w - 0.02, -0.8), (w + shoulder, -0.8), (w + shoulder, -1.02), (w, -1.12), (-w - 0.02, -1.12)])
        d2 = np.minimum(np.minimum(head, sh), poly2(x, y, blade))
        d2 = np.maximum(d2, -(np.hypot(x, y) - 0.14))          # ring hole
        d = extrude(d2 + 0.015, z, 0.055) - 0.015
        groove = box(q - V(-0.06, -0.95 - length / 2 - 0.1, 0.07), (0.035, length / 2 - 0.15, 0.04))
        return np.maximum(d, -groove)
    return sdf
def bit_key():   # old barrel/bit key (back door, boathouse)
    def sdf(q):
        bow = np.hypot(np.hypot(q[..., 0], q[..., 1] + 0.42) - 0.38, q[..., 2]) - 0.10
        shaft = cyl(q - V(0, -2.0, 0), 0.11, 1.45)
        collar = U(cyl(q - V(0, -0.95, 0), 0.17, 0.07), cyl(q - V(0, -1.15, 0), 0.15, 0.05))
        bit = rbox(q - V(0.28, -3.15, 0), (0.24, 0.25, 0.05), 0.02)
        bit = np.maximum(bit, -box(q - V(0.36, -3.15, 0), (0.08, 0.06, 0.2)))
        bit = np.maximum(bit, -box(q - V(0.48, -3.02, 0), (0.06, 0.05, 0.2)))
        return U(smin(U(bow, shaft), collar, 0.05), bit)
    return sdf
def car_key():
    def sdf(q):
        x, y, z = q[..., 0], q[..., 1], q[..., 2]
        head = extrude(poly2(x, y, [(-0.55, 0.25), (0.55, 0.25), (0.72, -0.55), (0.55, -1.15), (-0.55, -1.15), (-0.72, -0.55)]) + 0.08, z, 0.13) - 0.08
        head = np.maximum(head, -(np.hypot(x, y) - 0.15))
        bl = []
        ys = np.linspace(-1.1, -2.9, 8)
        for i, yy in enumerate(ys): bl.append((0.24 - 0.07 * (i % 2), yy))
        pts = [(-0.24, -1.05)] + [(-a, b) for a, b in bl] + [(0, -3.2)] + [(a, b) for a, b in bl[::-1]] + [(0.24, -1.05)]
        blade = extrude(poly2(x, y, pts), z, 0.05)
        return np.minimum(smin(head, blade, 0.04), 1e9)
    def mat(q, n):
        rub = q[..., 1] > -1.12
        return {"kind": np.where(rub, 0, 1), "alb": np.where(rub, 0.08, 1), "gloss": np.where(rub, 14, 60), "shine": np.where(rub, 0.6, 1), "front": np.where(rub, 0, 0.5)}
    return sdf, mat

@prop("keys")
def keys():
    METAL = lambda q, n: {"kind": 1, "gloss": 60, "front": 0.5}
    ring = lambda q: torus(sw(q, "xzy"), 0.62, 0.055)
    objs = [Obj(ring, METAL, R=0.8, rot=(0, 35, 0), streak=(1, 0, 0))]
    hang = [(-140, 12, -8), (-112, -22, 6), (-80, 18, -5), (-50, -14, 8)]   # angle on ring, yaw, tilt
    kinds = ["bit", "yale", "car", "yale2"]
    for (a, yaw, tilt), kd in zip(hang, kinds):
        ar = math.radians(a); pos = (0.62 * math.cos(ar) * math.cos(math.radians(35)), 0.62 * math.sin(ar), -0.62 * math.cos(ar) * math.sin(math.radians(35)))
        rz = a + 90
        if kd == "bit": objs.append(Obj(bit_key(), METAL, pos=pos, rot=(tilt, yaw, rz), R=3.7, streak=(0, 1, 0)))
        elif kd == "yale": objs.append(Obj(yale_key(), METAL, pos=pos, rot=(tilt, yaw, rz), R=3.5, streak=(0, 1, 0)))
        elif kd == "yale2": objs.append(Obj(yale_key(head_r=0.55, length=1.8, teeth=(0.12, 0.05, 0.14, 0.07), round_head=False), METAL, pos=pos, rot=(tilt, yaw, rz), R=3.0, streak=(0, 1, 0)))
        else:
            s_, m_ = car_key(); objs.append(Obj(s_, m_, pos=pos, rot=(tilt, yaw, rz), R=3.6, streak=(0, 1, 0)))
    return dict(objs=objs, cam=(12, -10, 0), seed=21)

# =================================================================== lighter (windproof, flip-top; generic, no marks)
@prop("lighter")
def lighter():
    HX, HZ, BH, LH = 0.75, 0.45, 2.35, 0.95     # half width, half depth, body height, lid height
    hinge = V(HX, BH, 0)
    def body(q):
        b = rbox(q - V(0, BH / 2, 0), (HX, BH / 2, HZ), 0.16)
        b = np.maximum(b, -box(q - V(0, BH + 0.3, 0), (HX - 0.05, 0.31, HZ - 0.05)))   # open top (thin walls)
        return b
    def insert(q):
        ins = rbox(q - V(0, BH - 0.25, 0), (HX - 0.06, 0.25, HZ - 0.06), 0.06)
        # chimney: thin-walled tube on the left, holes in both broad faces
        c = q - V(-0.27, BH + 0.42, 0)
        outer = box(c, (0.36, 0.42, 0.33)); inner = box(c - V(0, 0.05, 0), (0.33, 0.45, 0.30))
        ch = np.maximum(outer, -inner)
        hx = np.clip(np.round((c[..., 0] + 0.225) / 0.15), 0, 3) * 0.15 - 0.225
        hy = np.clip(np.round((c[..., 1] + 0.05) / 0.22), 0, 1) * 0.22 - 0.05
        holes = np.maximum(np.hypot(c[..., 0] - hx, c[..., 1] - hy) - 0.05, -1)
        ch = np.maximum(ch, -holes)
        # ears holding the wheel (front & back plates), wheel between them, rivet bump
        w = q - V(0.32, BH + 0.50, 0)
        ear2 = np.maximum(np.hypot(w[..., 0], w[..., 1]) - 0.15, -w[..., 1] - 0.6)
        ear2 = U(ear2, box(w - V(0, -0.3, 0), (0.15, 0.3, 1)))
        ears = np.maximum(ear2, np.abs(np.abs(w[..., 2]) - 0.17) - 0.025)
        rivet = sph(np.stack([w[..., 0], w[..., 1], np.abs(w[..., 2]) - 0.2], -1), 0.06)
        return U(ins, ch, ears, rivet)
    def wheel(q):
        w = sw(q - V(0.32, BH + 0.56, 0), "xzy")
        a = np.arctan2(w[..., 2], w[..., 0])
        return cyl(w, 0.31 + 0.03 * np.clip(np.sin(a * 26) * 3, -1, 1), 0.12) * 0.75
    def wick(q): return capsule(q, V(-0.27, BH + 0.2, 0), V(-0.27, BH + 0.62, 0), 0.07)
    def lid(q):
        # lid in closed coords, then rotated about the hinge (z axis) to stand open to the right
        o = rbox(q - V(0, BH + LH / 2, 0), (HX, LH / 2, HZ), 0.16)
        i = box(q - V(0, BH + LH / 2 - 0.06, 0), (HX - 0.05, LH / 2, HZ - 0.05))
        return np.maximum(o, -i)
    def lid_open(q):
        ang = math.radians(-118)
        d = q - hinge; c, s = math.cos(ang), math.sin(ang)
        r = np.stack([c * d[..., 0] + s * d[..., 1], -s * d[..., 0] + c * d[..., 1], d[..., 2]], -1) + hinge
        return lid(r)
    def hinge_s(q): return cyl(sw(q - hinge - V(0.02, 0, 0), "xzy"), 0.09, HZ * 0.8)
    def cam_(q): return rbox(q - V(0.62, BH + 0.15, 0), (0.05, 0.18, 0.12), 0.02)
    CH = lambda q, n: {"kind": 1, "gloss": 70, "front": 0.35}
    def insmat(q, n):
        c = q - V(-0.27, BH + 0.42, 0)
        inside = (np.abs(c[..., 0]) < 0.335) & (np.abs(c[..., 2]) < 0.305) & (c[..., 1] > -0.40)
        ch = (np.abs(c[..., 0]) < 0.37) & (c[..., 1] > -0.42)
        return {"kind": 1, "gloss": 70, "front": np.where(ch, 1.1, 0.35), "mark": np.where(inside, 0, -1)}
    pose = dict(pos=(0, 0, 0), rot=(0, -32, -5))
    objs = [Obj(body, CH, R=2.5, streak=(0, 1, 0), **pose), Obj(insert, insmat, R=4, streak=(0, 1, 0), **pose),
            Obj(wheel, lambda q, n: {"kind": 1, "gloss": 30}, R=4, streak=(1, 0, 0), **pose),
            Obj(wick, lambda q, n: {"alb": 0.1, "gloss": 5, "shine": 0.2}, R=4, **pose),
            Obj(lid_open, CH, R=5, streak=(1, 0, 0), **pose), Obj(hinge_s, CH, R=4, **pose), Obj(cam_, CH, R=4, **pose)]
    return dict(objs=objs, cam=(16, -8, 0), seed=31)

# =================================================================== push pin (accent red)
@prop("push_pin")
def push_pin():
    def head(q):
        y = q[..., 1]; r = np.hypot(q[..., 0], q[..., 2])
        top = rcyl(q - V(0, 1.55, 0), 0.95, 0.20, 0.12)
        prof = 0.38 + 0.14 * ((y - 0.75) / 0.6) ** 2
        grip = np.maximum(r - prof, np.abs(y - 0.85) - 0.62)
        flange = rcyl(q - V(0, 0.22, 0), 0.62, 0.11, 0.07)
        return smin(smin(top, grip, 0.12), flange, 0.10)
    def needle(q):
        y = q[..., 1]; r = np.hypot(q[..., 0], q[..., 2])
        rr = 0.075 * np.clip((y + 2.3) / 0.5, 0.02, 1)
        return np.maximum((r - rr) * 0.9, np.abs(y + 1.05) - 1.25)
    pose = dict(rot=(10, 30, -38))
    objs = [Obj(head, lambda q, n: {"alb": 0.75, "acc": 1, "gloss": 40, "shine": 0.9}, R=2.0, streak=(0, 1, 0), **pose),
            Obj(needle, lambda q, n: {"kind": 1, "gloss": 80}, R=2.6, streak=(0, 1, 0), **pose)]
    return dict(objs=objs, cam=(20, -15, 0), accent="red", seed=41, kw=dict(acc_lo=0.10))


def hand(img_draw_target, xy, text, size, seed=0, angle=-3):
    """marker capitals: per-letter jitter of size/rotation/baseline (no script font on this box)."""
    im, = img_draw_target if isinstance(img_draw_target, tuple) else (img_draw_target,)
    rng = np.random.default_rng(seed); x, y = xy
    f = os.path.join(FONTS, "freefont/FreeSansBoldOblique.ttf")
    for ch in text:
        if ch == " ": x += size * 0.45; continue
        fs = int(size * rng.uniform(0.9, 1.1)); g = Image.new("L", (fs * 2, fs * 2), 0)
        ImageDraw.Draw(g).text((fs // 2, fs // 3), ch, font=ImageFont.truetype(f, fs), fill=255)
        g = g.rotate(angle + rng.uniform(-6, 6), resample=Image.BICUBIC)
        im.paste(0, (int(x - fs // 2), int(y - fs // 3 + rng.uniform(-3, 3))), g)
        x += ImageFont.truetype(f, fs).getlength(ch) * rng.uniform(0.92, 1.02)
def texture_img(w, h, fn):
    im = Image.new("L", (w, h), 255); fn(im, ImageDraw.Draw(im), w, h)
    return np.asarray(im, np.float32) / 255.0

# =================================================================== bourbon bottle + rocks glass
@prop("bourbon")
def bourbon():
    def labfn(im, d, w, h):
        d.rectangle((8, 8, w - 8, h - 8), outline=0, width=6); d.rectangle((22, 22, w - 22, h - 22), outline=0, width=2)
        d.text((w // 2, 70), "KENTUCKY STRAIGHT", font=font(30), fill=0, anchor="mm")
        d.text((w // 2, 150), "BOURBON", font=ImageFont.truetype(os.path.join(FONTS, "dejavu/DejaVuSerif-Bold.ttf"), 86), fill=0, anchor="mm")
        d.text((w // 2, 225), "WHISKEY", font=font(34), fill=0, anchor="mm")
        d.line((60, 262, w - 60, 262), fill=0, width=3)
        d.text((w // 2, 300), "AGED 8 YEARS  ·  86 PROOF", font=font(24), fill=0, anchor="mm")
    tex = texture_img(560, 340, labfn)
    A0 = -0.35
    def bottle(q):
        body = rcyl(q - V(0, 1.45, 0), 0.92, 1.45, 0.14)
        sh = cone_y(q - V(0, 3.15, 0), 0.92, 0.30, 0.35)
        neck = rcyl(q - V(0, 4.0, 0), 0.30, 0.65, 0.04)
        lip = torus(q - V(0, 4.55, 0), 0.30, 0.06)
        return U(smin(smin(body, sh, 0.25), neck, 0.18), lip)
    def cap(q):
        a = np.arctan2(q[..., 2], q[..., 0])
        return rcyl(q - V(0, 4.85, 0), 0.36 + 0.012 * np.clip(np.sin(a * 40) * 3, -1, 1), 0.28, 0.05)
    def label(q):
        a = np.arctan2(q[..., 0], q[..., 2]) - A0
        shell = np.abs(np.hypot(q[..., 0], q[..., 2]) - 0.935) - 0.012
        return np.maximum(np.maximum(shell, np.abs(q[..., 1] - 1.45) - 0.85), np.abs(a) - 1.25)
    def labmat(q, n):
        a = np.arctan2(q[..., 0], q[..., 2]) - A0; t = sample(tex, (a + 1.25) / 2.5, (2.30 - q[..., 1]) / 1.70)
        return {"alb": 1.3, "mark": np.where(t < 0.5, 0, -1), "gloss": 15, "shine": 0.3}
    def neckband(q):
        return np.maximum(np.abs(np.hypot(q[..., 0], q[..., 2]) - 0.31) - 0.012, np.abs(q[..., 1] - 3.95) - 0.22)
    GLASS = lambda q, n: {"kind": 1, "gloss": 90, "front": 0.0}
    bp = dict(pos=(-0.7, 0, -0.5), rot=(0, 0, 0))
    def liquor(q): return rcyl(q - V(0, 0.62, 0), 0.62, 0.30, 0.05)
    def tumbler(q):
        outer = rcyl(q - V(0, 0.80, 0), 0.80, 0.80, 0.05)
        inner = rcyl(q - V(0, 1.25, 0), 0.70, 0.95, 0.06)
        return np.maximum(outer, -inner)
    tp = dict(pos=(1.25, 0, 0.85), rot=(0, 0, 0))
    objs = [Obj(bottle, GLASS, R=5.2, streak=(0, 1, 0), **bp), Obj(cap, lambda q, n: {"kind": 1, "gloss": 40}, R=5.4, **bp),
            Obj(label, labmat, R=3, **bp), Obj(neckband, lambda q, n: {"alb": 1.2, "gloss": 10, "shine": 0.3}, R=4.5, **bp),
            Obj(liquor, lambda q, n: {"kind": 1, "gloss": 60}, R=1.2, **tp)]
    glass = [Obj(tumbler, lambda q, n: {"gloss": 90}, R=1.9, streak=(0, 1, 0), **tp)]
    return dict(objs=objs, glass=glass, cam=(18, -16, 0), seed=51)

# =================================================================== cassette tape ("Tape Zero")
@prop("cassette")
def cassette():
    def labfn(im, d, w, h):
        d.rectangle((0, 0, w, 34), fill=0)
        for k in range(3): d.line((30, 120 + 46 * k, w - 30, 120 + 46 * k), fill=0, width=2)
        d.rectangle((24, 54, 86, 116), outline=0, width=4); d.text((55, 86), "A", font=font(46), fill=0, anchor="mm")
        hand(im, (130, 52), "TAPE 0", 66, seed=3)
        hand(im, (470, 68), "10/27", 40, seed=5)
        d.text((w - 150, h - 34), "C-60", font=font(26), fill=0)
    tex = texture_img(820, 360, labfn)
    WX, WY = 1.22, 0.34      # window half size, centred y=0.12
    def shell(q):
        d = rbox(q, (2.0, 1.27, 0.24), 0.07)
        win = rbox(q - V(0, 0.12, 0.25), (WX, WY, 0.30), 0.12)
        d = np.maximum(d, -win)
        trap = extrude(poly2(q[..., 0], q[..., 1], [(-1.38, -1.27), (1.38, -1.27), (1.08, -0.78), (-1.08, -0.78)]), q[..., 2] - 0.25, 0.03) - 0.01
        d = U(d, trap)
        for hx in (-0.55, 0.55):  # capstan / guide holes in the head area
            d = np.maximum(d, -(cyl(sw(q - V(hx, -1.05, 0.3), "xzy"), 0.08, 0.2)))
        for sx, sy in ((-1.78, 1.05), (1.78, 1.05), (-1.78, -1.05), (1.78, -1.05), (0, -0.62)):
            d = np.maximum(d, -(cyl(sw(q - V(sx, sy, 0.27), "xzy"), 0.07, 0.06)))
        return d
    def label(q):
        lab = box(q - V(0, 0.28, 0.248), (1.80, 0.88, 0.008))
        hole = rbox(q - V(0, 0.12, 0.248), (WX + 0.06, WY + 0.06, 0.2), 0.14)
        return np.maximum(lab, -hole)
    def labmat(q, n):
        t = sample(tex, (q[..., 0] + 1.8) / 3.6, (1.16 - q[..., 1]) / 1.76)
        inwin = (np.abs(q[..., 0]) < WX + 0.1) & (np.abs(q[..., 1] - 0.12) < WY + 0.1)
        return {"alb": 1.35, "mark": np.where((t < 0.5) & ~inwin, 0, -1), "gloss": 12, "shine": 0.25}
    def reels(q):
        d = 1e9
        for hx, R in ((-0.85, 0.78), (0.85, 0.48)):
            d = np.minimum(d, cyl(sw(q - V(hx, 0.12, -0.10), "xzy"), R, 0.04))
        return d
    def hubs(q):
        d = 1e9
        for hx in (-0.85, 0.85):
            p = sw(q - V(hx, 0.12, -0.03), "xzy"); r = np.hypot(p[..., 0], p[..., 2]); a = np.arctan2(p[..., 2], p[..., 0])
            ring = np.maximum(cyl(p, 0.30, 0.05), -(r - 0.19 + 0.06 * (np.cos(a * 6) > 0.6)))
            d = np.minimum(d, ring)
        return d
    pose = dict(rot=(-38, 18, 8))
    objs = [Obj(shell, lambda q, n: {"alb": 0.08, "gloss": 35, "shine": 0.9}, R=2.6, streak=(1, 0, 0), **pose),
            Obj(label, labmat, R=2.6, streak=(1, 0, 0), **pose),
            Obj(reels, lambda q, n: {"alb": 0.05, "gloss": 10, "shine": 0.5}, R=2.6, **pose),
            Obj(hubs, lambda q, n: {"alb": 1.3, "gloss": 20, "shine": 0.4}, R=2.6, **pose)]
    return dict(objs=objs, cam=(20, -8, 0), seed=61)

# =================================================================== typewriter (black manual portable, unbranded)
@prop("typewriter")
def typewriter():
    rows = ["1234567890-", "QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    CW = 64
    def atlas_fn(im, d, w, h):
        for r, s in enumerate(rows):
            for c, ch in enumerate(s):
                cx, cy = c * CW + CW // 2, r * CW + CW // 2
                d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=0)
                d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=255)
                d.text((cx, cy), ch, font=font(26), fill=0, anchor="mm")
    atlas = texture_img(11 * CW, 4 * CW, atlas_fn)
    slope = math.radians(17); n_k = np.array([0, math.cos(slope), math.sin(slope)])
    kx, ky, kz = basis(n_k)
    K0 = np.array([0, 0.95, 1.05])
    KP = 0.40
    def body(q):
        y, z = q[..., 1], q[..., 2]
        prof = poly2(z, y, [(2.2, 0.0), (2.2, 0.35), (0.4, 0.95), (-0.6, 1.45), (-1.7, 1.55), (-1.9, 1.2), (-1.9, 0.0)])
        d = extrude(prof + 0.12, q[..., 0], 2.55) - 0.12
        return d
    def key_local(q):
        p = to_frame(q, K0, kx, ky, kz)
        r = np.clip(np.round(-(p[..., 1]) / KP), 0, 3)
        off = r * 0.13
        c = np.clip(np.round((p[..., 0] - off) / KP + 5), 0, np.where(r == 0, 10, 9))
        cx = (c - 5) * KP + off; cy = -r * KP
        return p, r, c, cx, cy
    def keys(q):
        p, r, c, cx, cy = key_local(q)
        lx = p[..., 0] - cx; ly = p[..., 1] - cy; lz = p[..., 2] - 0.42 - 0.02 * r
        cap = rcyl(np.stack([lx, lz, ly], -1), 0.165, 0.045, 0.02)
        stem = np.maximum(np.hypot(lx, ly) - 0.04, np.abs(lz + 0.22) - 0.22)
        space = rbox(p - V(0, -1.78, 0.30), (1.55, 0.09, 0.06), 0.04)
        return U(cap, stem, space)
    def keymat(q, n):
        p, r, c, cx, cy = key_local(q)
        u = (c * CW + CW / 2 + (p[..., 0] - cx) / 0.165 * 30) / (11 * CW); v = (r * CW + CW / 2 - (p[..., 1] - cy) / 0.165 * 30) / (4 * CW)
        t = sample(atlas, u, v)
        top = n @ n_k > 0.7
        return {"alb": 1.3, "mark": np.where(top, np.where(t < 0.5, 0, 1), 0), "gloss": 40, "shine": 0.8}
    def carriage(q):
        platen = cyl(sw(q - V(0, 1.95, -0.85), "yxz"), 0.42, 2.65)
        knobs = U(rcyl(sw(q - V(-2.95, 1.95, -0.85), "yxz"), 0.36, 0.22, 0.06), rcyl(sw(q - V(2.95, 1.95, -0.85), "yxz"), 0.36, 0.22, 0.06))
        frame_ = rbox(q - V(0, 1.62, -0.85), (2.6, 0.12, 0.55), 0.05)
        lever = U(capsule(q, (-2.75, 2.3, -0.65), (-3.15, 2.55, 0.25), 0.06), capsule(q, (-3.15, 2.55, 0.25), (-2.85, 2.6, 0.55), 0.06))
        spools = U(rcyl(q - V(-1.65, 1.5, 0.15), 0.42, 0.07, 0.03), rcyl(q - V(1.65, 1.5, 0.15), 0.42, 0.07, 0.03))
        return U(platen, knobs, frame_, lever, spools)
    def typed(im, d, w, h):
        f = ImageFont.truetype(os.path.join(FONTS, "freefont/FreeMono.ttf"), 34)
        for k, s in enumerate(["October 24, 1991", "", "Re: patient record", "The above named was seen", "at this office on the date"]):
            d.text((60, 60 + 44 * k), s, font=f, fill=0)
    ptex = texture_img(640, 520, typed)
    def paper(q):
        p = xf(q, (0.25, 3.0, -1.55), (-35, 0, 0))
        return box(p, (1.75, 1.15, 0.012))
    def papmat(q, n):
        p = xf(q, (0.25, 3.0, -1.55), (-35, 0, 0))
        t = sample(ptex, (p[..., 0] + 1.75) / 3.5, (1.15 - p[..., 1]) / 2.3 * 0.9)
        return {"alb": 2.0, "mark": np.where(t < 0.5, 0, -1), "gloss": 8, "shine": 0.2}
    ENAMEL = {"alb": 0.08, "gloss": 45, "shine": 1.1}
    objs = [Obj(body, lambda q, n: ENAMEL, R=4.2, streak=(1, 0, 0)), Obj(keys, keymat, R=4.2),
            Obj(carriage, lambda q, n: {"kind": np.where(np.abs(q[..., 0]) > 2.7, 1, 0), "alb": 0.08, "gloss": 50}, R=4.5, streak=(1, 0, 0)),
            Obj(paper, papmat, R=5.0)]
    return dict(objs=objs, cam=(32, -22, 0), seed=71)

# =================================================================== answering machine (beige, red message light)
@prop("answering_machine")
def answering_machine():
    def body(q):
        d = rbox(q - V(0, 0.42, 0), (2.2, 0.42, 1.5), 0.12)
        d = smax(d, (q[..., 1] - 0.84) + 0.12 * (q[..., 2] - 1.5) / 3.0 * -1 - 0.0, 0.05)
        lid = rbox(q - V(-1.05, 0.92, -0.15), (0.95, 0.08, 0.95), 0.05)
        d = np.maximum(d, -lid)
        for k in range(5):   # speaker slots, back right
            d = np.maximum(d, -rbox(q - V(1.25 + 0.17 * k - 0.35, 0.88, -1.0), (0.04, 0.08, 0.35), 0.03))
        return d
    def lid_(q): return rbox(q - V(-1.05, 0.80, -0.15), (0.90, 0.04, 0.90), 0.03)
    def buttons(q):
        play = rbox(q - V(0.85, 0.86, 0.75), (0.42, 0.06, 0.24), 0.05)
        sm = 1e9
        for k in range(4): sm = np.minimum(sm, rbox(q - V(0.45 + 0.42 * k - 0.15, 0.86, 0.15), (0.14, 0.05, 0.12), 0.04))
        return U(play, sm)
    def led(q): return sph(q - V(1.72, 0.84, 0.78), 0.16)
    def sticker(q): return box(xf(q, (-1.05, 0.865, 1.10), (0, 4, 0)), (0.82, 0.006, 0.26))
    def stk(im, d, w, h):
        d.rectangle((0, 0, w - 1, h - 1), outline=0, width=3)
        hand(im, (26, 30), "DO NOT ERASE. B.", 54, seed=9, angle=-2)
    stex = texture_img(640, 200, stk)
    def stkmat(q, n):
        p = xf(q, (-1.05, 0.865, 1.10), (0, 4, 0)); t = sample(stex, (p[..., 0] + 0.82) / 1.64, (p[..., 2] + 0.26) / 0.52)
        return {"alb": 1.4, "mark": np.where(t < 0.5, 0, -1), "gloss": 8, "shine": 0.2}
    def cord(q):   # unplugged line cord, loosely coiled beside the machine
        d = 1e9
        for k, (cx, cz, R) in enumerate(((3.25, 0.15, 0.80), (3.35, 0.0, 0.72), (3.15, 0.25, 0.86))):
            d = np.minimum(d, torus(xf(q, (cx, 0.06 + 0.05 * k, cz), (4 * k - 3, 0, 3 - 2 * k)), R, 0.055))
        d = np.minimum(d, capsule(q, (2.45, 0.06, 0.6), (2.15, 0.06, 1.65), 0.055))
        d = np.minimum(d, rbox(q - V(2.1, 0.1, 1.85), (0.13, 0.09, 0.2), 0.03))
        return d
    BEIGE = {"alb": 1.05, "gloss": 25, "shine": 0.35}
    objs = [Obj(body, lambda q, n: BEIGE, R=3.0, streak=(1, 0, 0)), Obj(lid_, lambda q, n: {"alb": 0.05, "gloss": 80, "shine": 1.2}, R=3),
            Obj(buttons, lambda q, n: {"alb": 0.35, "gloss": 30, "shine": 0.7}, R=3), Obj(led, lambda q, n: {"alb": 0.9, "acc": 1, "gloss": 60}, R=3),
            Obj(sticker, stkmat, R=3), Obj(cord, lambda q, n: {"alb": 0.1, "gloss": 20, "shine": 0.8}, R=5)]
    return dict(objs=objs, cam=(38, -20, 0), accent="red", seed=81)

# =================================================================== P2: portable cassette recorder (pen + hatch)
@prop("tape_recorder")
def tape_recorder():
    def body(q):
        d = rbox(q - V(0, 0.80, 0), (2.6, 0.80, 1.7), 0.20)
        d = np.maximum(d, -rbox(q - V(0.95, 1.62, -0.35), (1.35, 0.06, 0.95), 0.05))   # cassette well
        d = np.maximum(d, -rbox(q - V(-1.35, 0.85, 1.74), (1.05, 0.50, 0.06), 0.08))    # grille recess
        d = np.maximum(d, -rbox(q - V(-1.4, 1.62, -0.9), (0.38, 0.05, 0.16), 0.03))     # counter window
        return d
    def door(q):
        d = rbox(q - V(0.95, 1.55, -0.35), (1.30, 0.05, 0.90), 0.04)
        d = np.maximum(d, -rbox(q - V(0.95, 1.62, -0.35), (0.85, 0.06, 0.38), 0.1))
        return d
    def cas(q):
        d = box(q - V(0.95, 1.48, -0.35), (1.0, 0.04, 0.6))
        for hx in (0.55, 1.35): d = np.maximum(d, -(np.hypot(q[..., 0] - hx, q[..., 2] + 0.35) - 0.13))
        return d
    def keys_(q):
        d = 1e9
        for k in range(6):
            d = np.minimum(d, rbox(xf(q, (-2.15 + k * 0.46, 1.66, 1.20), (-8, 0, 0)), (0.20, 0.10, 0.42), 0.05))
        return d
    def grille(q):
        p = q - V(-1.35, 0.85, 1.68)
        gx = (np.round(p[..., 0] / 0.13)) * 0.13; gy = (np.round(p[..., 1] / 0.13)) * 0.13
        dots = np.hypot(p[..., 0] - gx, p[..., 1] - gy) - 0.035
        return np.maximum(rbox(p, (1.0, 0.45, 0.04), 0.07), -np.maximum(dots, -1)) 
    def handle(q):
        return U(capsule(q, (-2.1, 1.55, -1.45), (-1.8, 2.15, -1.45), 0.09), capsule(q, (-1.8, 2.15, -1.45), (1.8, 2.15, -1.45), 0.09),
                 capsule(q, (1.8, 2.15, -1.45), (2.1, 1.55, -1.45), 0.09))
    def knob(q): return rcyl(sw(q - V(2.62, 0.95, 0.6), "yxz"), 0.32, 0.08, 0.03)
    def front_lab(im, d, w, h):
        for k, s in enumerate(["REC", "PLAY", "REW", "F.FWD", "STOP", "PAUSE"]):
            d.text((22 + k * 100, 18), s, font=font(22), fill=0)
        d.text((40, 120), "MIC", font=font(20), fill=0); d.ellipse((50, 150, 74, 174), fill=0)
        d.text((150, 120), "VOL", font=font(20), fill=0)
    ftex = texture_img(640, 200, front_lab)
    def bodymat(q, n):
        front = n[..., 2] > 0.8
        t = sample(ftex, (q[..., 0] - 0.0) / 2.5, (1.55 - q[..., 1]) / 0.75)
        return {"alb": 0.85, "mark": np.where(front & (t < 0.5) & (q[..., 0] > 0), 0, -1), "gloss": 20, "shine": 0.4}
    objs = [Obj(body, bodymat, R=3.4, hatch=(0, 1, 0)), Obj(door, lambda q, n: {"alb": 0.7}, R=3.4, hatch=(1, 0, 1)),
            Obj(cas, lambda q, n: {"alb": 0.2}, R=3.4, hatch=(1, 0, 0)), Obj(keys_, lambda q, n: {"alb": 0.9}, R=3.4, hatch=(1, 0, 0)),
            Obj(grille, lambda q, n: {"alb": 0.45}, R=3.4, hatch=(0, 1, 0)), Obj(handle, lambda q, n: {"alb": 0.2}, R=3.4, hatch=(1, 0, 0)),
            Obj(knob, lambda q, n: {"alb": 0.3}, R=3.4, hatch=(0, 1, 0))]
    return dict(objs=objs, cam=(24, -28, 0), seed=91, style="P2", kw=dict(tone_gain=1.25))

# =================================================================== driver
def render_prop(name, size=1024, ss=2, style=None):
    spec = PROPS[name]()
    style = style or spec.get("style", "P1")
    t0 = time.time(); Rc = camera(*spec["cam"])
    objs = spec["objs"]; glass = spec.get("glass", [])
    win, W, H = frame(objs + glass, Rc, long=size, fill=spec.get("fill", 0.80))
    F = trace(objs, Rc, win, W * ss, H * ss) if objs else None
    Fg = trace(glass, Rc, win, W * ss, H * ss) if glass else None
    if F is None:
        F = {k: (np.zeros_like(v) if isinstance(v, np.ndarray) else v) for k, v in Fg.items()}
        F["t"] = np.full_like(Fg["t"], np.inf); F["idx"] = np.full_like(Fg["idx"], -1)
    kw = spec.get("kw", {})
    if style == "P2": ink, paper, acc = penhatch(F, seed=spec.get("seed", 1), **kw)
    else: ink, paper, acc = stencil(F, seed=spec.get("seed", 1), Fg=Fg, **kw)
    accent = ACCENTS.get(spec.get("accent")) if spec.get("accent") else None
    rgba, prev = compose(ink, paper, acc, ss, accent)
    os.makedirs(OUT, exist_ok=True)
    rgba.save(f"{OUT}/{name}.png"); prev.save(f"{OUT}/{name}_paper.png")
    print(f"{name}: {W}x{H} {style} {time.time()-t0:.1f}s", flush=True)

def contact(names, cols=4, cell=360):
    rows = (len(names) + cols - 1) // cols; lab = 34
    C = Image.new("RGB", (cols * cell, rows * (cell + lab)), (30, 29, 27)); d = ImageDraw.Draw(C)
    for i, n in enumerate(names):
        im = Image.open(f"{OUT}/{n}_paper.png"); im.thumbnail((cell - 8, cell - 8), Image.LANCZOS)
        x = (i % cols) * cell; y = (i // cols) * (cell + lab)
        bg = Image.new("RGB", (cell - 8, cell - 8), tuple(int(c) for c in PAPER)); bg.paste(im, ((cell - 8 - im.width) // 2, (cell - 8 - im.height) // 2))
        C.paste(bg, (x + 4, y + 4))
        d.text((x + 10, y + cell + 4), n.replace("_", " ").upper() + ("  (P2 PEN)" if PROPS[n]().get("style") == "P2" else ""), font=font(20), fill=(235, 230, 218))
    C.save(f"{HERE}/contact_v2.png"); print("contact_v2.png", C.size)

ORDER = ["rotary_phone", "handset", "keys", "pill_bottle", "cartridges", "lighter", "push_pin", "bourbon",
         "cassette", "typewriter", "answering_machine", "tape_recorder"]

if __name__ == "__main__":
    a = sys.argv[1:]; size = 1024; ss = 2
    if "--size" in a: i = a.index("--size"); size = int(a[i + 1]); del a[i:i + 2]
    if "--ss" in a: i = a.index("--ss"); ss = int(a[i + 1]); del a[i:i + 2]
    do_contact = "--contact" in a; a = [x for x in a if x != "--contact"]
    for n in (a or ([] if do_contact else list(PROPS))): render_prop(n, size, ss)
    if do_contact: contact(ORDER if "ORDER" in globals() else list(PROPS))

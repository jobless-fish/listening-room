# Inventory icons as linocut prints: paper bodies cut out of black, a heavy rough outline, gouged shading
# strokes on the shadow side, brass as the one accent. Drawn at 1024 and reduced to 256.
# Run from the project root: python3 -I art/props/items_lino.py  -> godot/assets/items/{keys,pole}.png (+ art/props/items_lino_preview.png)
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "godot", "assets", "items")
N = 1024
INK = (13, 12, 11); PAPER = (239, 233, 216); BRASS = (222, 178, 52); STEEL = (206, 202, 190)

def blank(): return Image.new("L", (N, N), 0)

def rough(mask, amt=10, seed=1):
    """Chewed lino edges: perturb the mask with blurred noise and re-threshold."""
    rnd = random.Random(seed)
    noise = Image.effect_noise((N // 4, N // 4), 90).resize((N, N), Image.BILINEAR)
    m = mask.filter(ImageFilter.GaussianBlur(amt * 0.35))
    m = ImageChops.add(m, noise.point(lambda v: int((v - 128) * 0.5)), 1, 0)
    return m.point(lambda v: 255 if v > 128 else 0)

def grow(mask, px): return mask.filter(ImageFilter.MaxFilter(px * 2 + 1)) if px < 12 else mask.filter(ImageFilter.GaussianBlur(px * 0.6)).point(lambda v: 255 if v > 20 else 0)

class Print:
    def __init__(self, seed):
        self.im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); self.r = random.Random(seed); self.seed = seed
    def part(self, draw_fn, fill, gouges=(), outline=16, cut_highlight=(), shade=9):
        m = blank(); draw_fn(ImageDraw.Draw(m))
        self.seed += 1
        body = rough(m, seed=self.seed)
        edge = rough(grow(m, outline), seed=self.seed + 50)
        self.im.paste(INK + (255,), (0, 0), edge)
        self.im.paste(fill + (255,), (0, 0), body)
        if shade:
            # the lower-right side of every form left black, with a chewed boundary, as a lino cut would leave it
            sh = ImageChops.multiply(body, ImageChops.invert(ImageChops.offset(body, -shade, -shade)))
            sh = ImageChops.multiply(rough(sh, 5, self.seed + 3), body)
            self.im.paste(INK + (255,), (0, 0), sh)
        # print speckle: ink flecks on the paper, a few bare specks
        n = Image.effect_noise((N // 3, N // 3), 120).resize((N, N), Image.NEAREST)
        fl = ImageChops.multiply(n.point(lambda v: 255 if v > 236 else 0), body)
        self.im.paste(INK + (255,), (0, 0), fl)
        if gouges:
            g = blank(); d = ImageDraw.Draw(g)
            for (pts, w) in gouges: d.line(pts, fill=255, width=int(w), joint="curve")
            g = ImageChops.multiply(rough(g, 4, self.seed + 7), body)
            self.im.paste(INK + (255,), (0, 0), g)
        for (pts, w) in cut_highlight:     # a white gouge cut back into a black area
            h = blank(); ImageDraw.Draw(h).line(pts, fill=255, width=int(w))
            self.im.paste(PAPER + (255,), (0, 0), ImageChops.multiply(rough(h, 3, self.seed + 9), body))
    def save(self, name, size):
        im = self.im.resize(size, Image.LANCZOS)
        im.save(os.path.join(OUT, name + ".png")); print("wrote", name, size)
        return im

def stick_gouges(r, a, b, w, side=1, n=26, frac=0.45, lw=(5, 9)):
    """Short strokes along the shadow side of a bar from a to b of width w."""
    ax, ay = a; bx, by = b; L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L; nx, ny = -uy * side, ux * side
    out = []
    for _ in range(n):
        t0 = r.uniform(0, 1); l = r.uniform(0.04, 0.16)
        off = w * 0.5 * r.uniform(1 - frac, 0.95)
        p0 = (ax + ux * L * t0 + nx * off, ay + uy * L * t0 + ny * off)
        p1 = (p0[0] + ux * L * l, p0[1] + uy * L * l)
        out.append(([p0, p1], r.uniform(*lw)))
    return out

def bar(d, a, b, w):
    d.line([a, b], fill=255, width=int(w))
    for p in (a, b): d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=255)

# ------------------------------------------------------------------ keys
def car_key(P, hx, hy, hr, tip, w, fill, ang_teeth=1):
    ax, ay = hx, hy; bx, by = tip; L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L; nx, ny = -uy, ux
    def blade(d):
        pts = [(ax + nx * w / 2, ay + ny * w / 2)]
        k = 0
        t = hr * 0.9
        pts.append((ax + ux * t + nx * w / 2, ay + uy * t + ny * w / 2))
        # teeth on the far side
        while t < L - w:
            depth = w * (0.22 if k % 2 else 0.05)
            pts.append((ax + ux * t + nx * (w / 2 - depth) * ang_teeth, ay + uy * t + ny * (w / 2 - depth) * ang_teeth)); t += w * 0.55; k += 1
        pts += [(bx + nx * w * 0.1, by + ny * w * 0.1), (bx - nx * w / 2 + ux * -w * 0.4, by - ny * w / 2 + uy * -w * 0.4), (ax - nx * w / 2, ay - ny * w / 2)]
        d.polygon(pts, fill=255)
    r = P.r
    P.part(blade, fill, stick_gouges(r, (ax + ux * hr, ay + uy * hr), tip, w, -1, 16, 0.5, (5, 8)) +
           [([(ax + ux * (hr + 20), ay + uy * (hr + 20)), (bx - ux * 40, by - uy * 40)], 5)])
    def head(d):
        d.rounded_rectangle([hx - hr, hy - hr * 0.86, hx + hr, hy + hr * 0.86], radius=int(hr * 0.55), fill=255)
        q = hr * 0.22; ox, oy = hx - ux * hr * 0.45, hy - uy * hr * 0.45
        d.ellipse([ox - q, oy - q, ox + q, oy + q], fill=0)
    P.part(head, fill)

def keys():
    P = Print(31)
    cx, cy, R = 560, 250, 150
    # the ring
    def ring(d):
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=255); d.ellipse([cx - R + 30, cy - R + 30, cx + R - 30, cy + R - 30], fill=0)
    P.part(ring, STEEL, [([(cx + math.cos(math.radians(a)) * (R - 10), cy + math.sin(math.radians(a)) * (R - 10)) for a in range(10, 120, 6)], 10)], 14)
    # bottle opener tag hanging to the right
    def tag(d):
        d.polygon([(690, 330), (800, 280), (862, 420), (752, 470)], fill=255); d.ellipse([712, 330, 752, 370], fill=0)
        d.polygon([(770, 380), (830, 352), (842, 384), (782, 410)], fill=0)
    P.part(tag, STEEL, [([(760, 470), (858, 425)], 8), ([(826, 300), (866, 400)], 7)])
    car_key(P, 440, 440, 82, (250, 850), 58, STEEL)
    car_key(P, 560, 470, 76, (540, 930), 54, STEEL)
    # the small brass key: bow, shaft, bit (as on the old skeleton keys)
    def brass(d):
        d.ellipse([650, 360, 760, 470], fill=255); d.ellipse([686, 396, 724, 434], fill=0)
        bar(d, (712, 466), (790, 830), 30)
        d.polygon([(780, 760), (850, 744), (866, 812), (842, 818), (838, 800), (820, 804), (824, 822), (796, 828)], fill=255)
    P.part(brass, BRASS, stick_gouges(P.r, (712, 470), (790, 830), 30, 1, 10, 0.6, (5, 7)) +
           [([(700 + math.cos(math.radians(a)) * 46, 415 + math.sin(math.radians(a)) * 46) for a in range(0, 110, 8)], 8)])
    # the ring passes in front of the key bows at the bottom
    def ring_front(d):
        d.arc([cx - R, cy - R, cx + R, cy + R], 60, 120, fill=255, width=30)
    P.part(ring_front, STEEL, (), 10)
    im = P.im.crop((150, 60, 960, 960))
    P.im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); P.im.paste(im.resize((int(810 * 1.0), 900)), (107, 62))
    return P.save("keys", (256, 232))

# ------------------------------------------------------------------ pole (an iron pry-bar hook: gooseneck with a split claw)
def catmull_open(pts, n=10):
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1]); return out

def thick(d, pts, w):
    d.line(pts, fill=255, width=int(w), joint="curve")
    for p in pts[::3]: d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=255)

def pole():
    P = Print(47)
    W = 62
    spine = catmull_open([(930, 70), (880, 128), (860, 150), (250, 760), (196, 830), (192, 896), (236, 936), (300, 930), (344, 902)], 12)
    def fn(d):
        thick(d, spine[8:], W)
        d.polygon([(880, 104), (846, 168), (940, 62), (956, 48)], fill=255)              # tapered chisel tip
        # the claw: two flat prongs with a clear V between them
        d.polygon([(300, 872), (360, 852), (476, 786), (500, 800), (420, 880), (340, 920)], fill=255)
        d.polygon([(320, 944), (380, 930), (500, 920), (512, 944), (400, 962), (300, 960)], fill=255)
        d.polygon([(390, 900), (530, 820), (530, 912)], fill=0)
    g = stick_gouges(P.r, (860, 150), (250, 760), W, -1, 50, 0.55, (6, 10)) + [([(860, 150), (250, 760)], 6)]
    g += [([(p[0] + 16, p[1] + 14) for p in spine[-40:-14]], 10), ([(380, 880), (470, 826)], 7), ([(390, 948), (480, 936)], 7)]
    P.part(fn, PAPER, g, 18, shade=14)
    return P.save("pole", (256, 256))

if __name__ == "__main__":
    p = pole()      # keys stay on the earlier icon (the user preferred it); keys() is kept for reference
    sheet = Image.new("RGB", (280, 280), (40, 40, 40))
    sheet.paste(p, (12, 12), p)
    sheet.save(os.path.join(HERE, "items_lino_preview.png"))

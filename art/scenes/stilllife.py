# Ink still-life toolkit for the close-ups: a painter's canvas with wobbly pen lines, clipped hatching,
# stipple, wood grain, canvas weave, soft cast shadows and a light pool. One light: upper left.
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE); ROOT = os.path.dirname(ART)
W, H, S = 1056, 792, 2
INK = (13, 12, 11); PAPER = (239, 233, 216); PAPER2 = (226, 218, 198)
FONTS = {"type": os.path.join(ROOT, "godot", "fonts", "SpecialElite.ttf"),
         "mono": os.path.join(ROOT, "godot", "fonts", "CourierPrime-Bold.ttf"),
         "mono_r": os.path.join(ROOT, "godot", "fonts", "CourierPrime.ttf"),
         "hand": os.path.join(ART, "fonts", "NanumPenScript.woff"),
         "marker": os.path.join(ART, "fonts", "PermanentMarker.woff")}
SH = (16, 20)   # shadow offset: the lamp is up and to the left

def grey(v): return (int(INK[0] + (PAPER[0] - INK[0]) * v), int(INK[1] + (PAPER[1] - INK[1]) * v), int(INK[2] + (PAPER[2] - INK[2]) * v))

def catmull(pts, n=8, closed=True):
    out = []; L = len(pts)
    rng = range(L) if closed else range(L - 1)
    for i in rng:
        p0 = pts[i - 1] if (closed or i > 0) else pts[0]
        p1 = pts[i]; p2 = pts[(i + 1) % L]
        p3 = pts[(i + 2) % L] if (closed or i + 2 < L) else pts[-1]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    if not closed: out.append(pts[-1])
    return out

def ellipse_pts(cx, cy, rx, ry, rot=0.0, n=64, a0=0.0, a1=360.0):
    a = math.radians(rot); out = []
    for k in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        out.append((cx + math.cos(t) * rx * math.cos(a) - math.sin(t) * ry * math.sin(a),
                    cy + math.cos(t) * rx * math.sin(a) + math.sin(t) * ry * math.cos(a)))
    return out

def quad_pt(q, u, v):
    """Point inside a quad (tl, tr, br, bl) at (u, v) in 0..1, for drawing things lying on a surface in perspective."""
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = q
    tx, ty = ax + (bx - ax) * u, ay + (by - ay) * u
    bx2, by2 = dx + (cx - dx) * u, dy + (cy - dy) * u
    return (tx + (bx2 - tx) * v, ty + (by2 - ty) * v)

class Canvas:
    def __init__(self, seed, bg=INK):
        self.im = Image.new("RGB", (W * S, H * S), bg)
        self.r = random.Random(seed)
    def P(self, x, y): return (x * S, y * S)
    def _d(self, im=None): return ImageDraw.Draw(im or self.im, "RGBA")
    def rough(self, pts, step=10, j=1.2, closed=True):
        out = []; seq = list(pts) + [pts[0]] if closed else list(pts)
        for (x0, y0), (x1, y1) in zip(seq, seq[1:]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
            for i in range(n):
                t = i / n
                out.append((x0 + (x1 - x0) * t + self.r.uniform(-j, j), y0 + (y1 - y0) * t + self.r.uniform(-j, j)))
        if not closed: out.append(seq[-1])
        return out
    # ---- primitives
    def poly(self, pts, col, a=255, j=1.0):
        self._d().polygon([self.P(*p) for p in self.rough(pts, j=j)], fill=col + (a,))
    def line(self, pts, w=2.5, col=INK, a=255, j=0.8, im=None):
        self._d(im).line([self.P(*p) for p in self.rough(pts, step=10, j=j, closed=False)], fill=col + (a,), width=max(1, int(w * S)), joint="curve")
    def broken(self, pts, w=1.6, col=PAPER, a=255, gap=0.3, seg=6):
        """A line that skips: the pen lifting as it goes."""
        i = 0
        while i < len(pts) - 1:
            n = self.r.randint(2, seg)
            if self.r.random() > gap: self.line(pts[i:i + n + 1], w * self.r.uniform(0.6, 1.3), col, a, 0.5)
            i += n
    def outline(self, pts, w=2.5, col=INK, a=255, j=0.8):
        self.line(list(pts) + [pts[0], pts[1] if len(pts) > 1 else pts[0]], w, col, a, j)
    def dot(self, x, y, r, col, a=255, im=None):
        self._d(im).ellipse([*self.P(x - r, y - r), *self.P(x + r, y + r)], fill=col + (a,))
    def mask(self, pts, blur=0):
        m = Image.new("L", self.im.size, 0); ImageDraw.Draw(m).polygon([self.P(*p) for p in pts], fill=255)
        return m.filter(ImageFilter.GaussianBlur(blur * S)) if blur else m
    def clipped(self, pts, fn, blur=0):
        """Run fn(layer) to draw on a transparent layer, then paste it clipped to the polygon."""
        layer = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); fn(layer)
        m = ImageChops.multiply(layer.split()[3], self.mask(pts, blur))
        self.im.paste(layer.convert("RGB"), (0, 0), m)
    # ---- textures
    def lit(self, pts, cx, cy, r, step=6, ang=-40, w=1.4, col=PAPER, a=255, curve=1.0):
        """Paper-coloured hatching on black, dense near the light and thinning out with distance."""
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys); span = (x1 - x0) + (y1 - y0)
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        layer = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        k = -span
        while k < span:
            mx, my = (x0 + x1) / 2 + k * -dy, (y0 + y1) / 2 + k * dx
            # broken strokes: several dashes along the line
            t = -span
            while t < span:
                ln = self.r.uniform(20, 90); gap = self.r.uniform(4, 30)
                d.line([self.P(mx + dx * t, my + dy * t), self.P(mx + dx * (t + ln), my + dy * (t + ln))], fill=col + (a,), width=max(1, int(w * S * self.r.uniform(0.6, 1.3))))
                t += ln + gap
            k += step * self.r.uniform(0.75, 1.25)
        g = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(g).ellipse([*self.P(cx - r, cy - r), *self.P(cx + r, cy + r)], fill=255)
        g = g.filter(ImageFilter.GaussianBlur(r * 0.65 * S))
        if curve != 1.0: g = g.point(lambda v: int(255 * (v / 255) ** curve))
        # threshold against noise so the falloff breaks into strokes, not a fade
        n = Image.effect_noise(self.im.size, 90).filter(ImageFilter.GaussianBlur(1.5))
        g = ImageChops.subtract(g, n.point(lambda v: v // 2))
        g = g.point(lambda v: 255 if v > 38 else 0)
        m = ImageChops.multiply(ImageChops.multiply(layer.split()[3], g), self.mask(pts))
        self.im.paste(layer.convert("RGB"), (0, 0), m)
    def hatch(self, pts, step=7, ang=-45, w=1.3, col=INK, a=255, jit=0.25):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys); span = (x1 - x0) + (y1 - y0)
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        def fn(layer):
            d = ImageDraw.Draw(layer); k = -span
            while k < span:
                sx, sy = x0 + k + span * 0 , y0
                cx, cy = (x0 + x1) / 2 + k * -dy, (y0 + y1) / 2 + k * dx
                d.line([self.P(cx - dx * span, cy - dy * span), self.P(cx + dx * span, cy + dy * span)], fill=col + (int(a * self.r.uniform(0.6, 1)),), width=max(1, int(w * S * self.r.uniform(0.7, 1.2))))
                k += step * self.r.uniform(1 - jit, 1 + jit)
        self.clipped(pts, fn)
    def stipple(self, pts, n, col=INK, rad=(0.5, 1.4), a=255, bias=None):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        def fn(layer):
            for _ in range(n):
                x = self.r.uniform(min(xs), max(xs)); y = self.r.uniform(min(ys), max(ys))
                if bias:  # thicker toward a point
                    bx, by, br = bias
                    if self.r.random() > max(0.1, 1 - math.hypot(x - bx, y - by) / br): continue
                self.dot(x, y, self.r.uniform(*rad), col, a, im=layer)
        self.clipped(pts, fn)
    def grain(self, pts, ang=0, step=9, col=INK, a=150, wav=3.0, w=1.2):
        """Wood grain: long wavy lines along the board, a knot now and then."""
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        x0, y0, x1, y1 = min(xs) - 40, min(ys) - 40, max(xs) + 40, max(ys) + 40
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        L = math.hypot(x1 - x0, y1 - y0)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        def fn(layer):
            k = -L / 2
            while k < L / 2:
                ph = self.r.uniform(0, 6); fr = self.r.uniform(0.008, 0.02)
                line = []
                for i in range(0, int(L) + 1, 8):
                    s = i - L / 2; off = k + math.sin(s * fr + ph) * wav
                    line.append((cx + dx * s - dy * off, cy + dy * s + dx * off))
                self.line(line, w * self.r.uniform(0.6, 1.3), col, int(a * self.r.uniform(0.4, 1)), j=0.3, im=layer)
                k += step * self.r.uniform(0.6, 1.5)
        self.clipped(pts, fn)
    def weave(self, pts, col=INK, a=70, step=4.5):
        self.hatch(pts, step, 8, 1.0, col, a, 0.1); self.hatch(pts, step, 98, 1.0, col, a, 0.1)
    def shadow(self, pts, dx=SH[0], dy=SH[1], blur=10, a=170):
        layer = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(layer).polygon([self.P(x + dx, y + dy) for x, y in pts], fill=a)
        layer = layer.filter(ImageFilter.GaussianBlur(blur * S))
        self.im.paste(INK, (0, 0), layer)
    def pool(self, cx, cy, rx, ry, col=PAPER, a=90):
        """A soft pool of lamplight."""
        layer = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(layer).ellipse([*self.P(cx - rx, cy - ry), *self.P(cx + rx, cy + ry)], fill=a)
        layer = layer.filter(ImageFilter.GaussianBlur(min(rx, ry) * 0.6 * S))
        self.im.paste(col, (0, 0), layer)
    def darken(self, pts, a=120, blur=30):
        layer = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(layer).polygon([self.P(*p) for p in pts], fill=a)
        self.im.paste(INK, (0, 0), layer.filter(ImageFilter.GaussianBlur(blur * S)))
    def text(self, xy, s, font="mono", size=20, col=INK, rot=0.0, anchor="la", a=255, left=False):
        f = ImageFont.truetype(FONTS[font], int(size * S))
        d = ImageDraw.Draw(self.im, "RGBA")
        bb = d.textbbox((0, 0), s, font=f, anchor=anchor)
        t = Image.new("RGBA", (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0))
        ImageDraw.Draw(t).text((20 - bb[0], 20 - bb[1]), s, font=f, fill=col + (a,))
        if rot: t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
        x, y = self.P(*xy)
        self.im.paste(t, (int(x - (20 if left else t.width / 2)), int(y - t.height / 2)), t)   # xy is the centre (or the left edge)
    def paper_sheet(self, pts, col=PAPER, shade=True, lines=None):
        if shade: self.shadow(pts, blur=6, a=150)
        self.poly(pts, col, j=0.6)
        self.stipple(pts, 300, grey(0.75), (0.4, 0.9), 120)
        self.outline(pts, 1.4, grey(0.45), 255, 0.4)
    def finish(self, name, vignette=0.55, dust=220):
        im = self.im
        v = Image.new("L", im.size, 0); ImageDraw.Draw(v).ellipse([-W * 0.15 * S, -H * 0.2 * S, W * 1.15 * S, H * 1.2 * S], fill=255)
        v = v.filter(ImageFilter.GaussianBlur(140 * S)).point(lambda x: int(255 - (255 - x) * vignette))
        im = Image.composite(im, Image.new("RGB", im.size, INK), v)
        n = Image.effect_noise(im.size, 26).point(lambda x: 128 + (x - 128) // 3)
        im = ImageChops.overlay(im, Image.merge("RGB", (n, n, n)))
        d = ImageDraw.Draw(im); rnd = random.Random(5)
        for _ in range(dust):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H); rr = rnd.uniform(0.4, 1.3)
            d.ellipse([*self.P(x - rr, y - rr), *self.P(x + rr, y + rr)], fill=PAPER if rnd.random() < 0.6 else INK)
        out = os.path.join(HERE, name); os.makedirs(out, exist_ok=True)
        im.save(os.path.join(out, "preview.png"), optimize=True); print("wrote", name)
        return im

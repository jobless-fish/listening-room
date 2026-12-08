# Ink-drawn tapes for the tape deck and the board: cassettes, micro-cassettes, black tape strips, spilled tape.
# Pen lines with a little wobble, stipple and hatching for shade, handwritten labels. Paper / ink, one accent at most.
# The reel hubs are drawn as empty rings; the deck draws the turning teeth on top (hubs in tapes.json).
# Run: python3 -I art/props/tapes/make_tapes.py   -> godot/assets/tapes/*.png + tapes.json, art/props/tapes/preview.png
import os, json, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(ART)
OUT = os.path.join(ROOT, "godot", "assets", "tapes")
os.makedirs(OUT, exist_ok=True)
INK = (13, 12, 11, 255); PAPER = (239, 233, 216, 255); SHADE = (222, 215, 196, 255)
BLUE = (90, 143, 214, 255); RED = (200, 32, 42, 255)
S = 2  # supersample
F_PEN = os.path.join(ART, "fonts", "NanumPenScript.woff")
F_MARK = os.path.join(ART, "fonts", "PermanentMarker.woff")
F_TYPE = os.path.join(ROOT, "godot", "fonts", "SpecialElite.ttf")
F_PRINT = os.path.join(ROOT, "godot", "fonts", "CourierPrime-Bold.ttf")

def font(p, size): return ImageFont.truetype(p, int(size * S))

class Pen:
    def __init__(self, im, seed):
        self.im = im; self.d = ImageDraw.Draw(im); self.r = random.Random(seed)
    def P(self, x, y): return (x * S, y * S)
    def line(self, pts, w=3, col=INK, wob=1.2):
        # a pen line: every segment broken into short steps with a slow wobble
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 14))
            ph = self.r.random() * 6
            for i in range(n + 1):
                t = i / n
                j = math.sin(t * 5 + ph) * wob * 0.6 + self.r.uniform(-wob, wob) * 0.35
                nx, ny = -(y1 - y0), (x1 - x0); L = math.hypot(nx, ny) or 1
                out.append(self.P(x0 + (x1 - x0) * t + nx / L * j, y0 + (y1 - y0) * t + ny / L * j))
        self.d.line(out, fill=col, width=int(w * S), joint="curve")
    def rrect(self, x0, y0, x1, y1, r, w=3, col=INK, fill=None):
        if fill is not None:
            self.d.rounded_rectangle([*self.P(x0, y0), *self.P(x1, y1)], r * S, fill=fill)
        pts = []
        for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            for k in range(7):
                a = math.radians(a0 + k * 15); pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
        pts.append(pts[0])
        self.line(pts, w, col)
    def circle(self, cx, cy, r, w=3, col=INK, fill=None):
        if fill is not None:
            self.d.ellipse([*self.P(cx - r, cy - r), *self.P(cx + r, cy + r)], fill=fill)
        n = max(16, int(r * 0.9))
        ph = self.r.random() * 6
        pts = [(cx + math.cos(ph + i / n * math.tau) * r, cy + math.sin(ph + i / n * math.tau) * r) for i in range(n + 2)]
        self.line(pts, w, col, wob=0.6)
    def poly(self, pts, fill):
        self.d.polygon([self.P(x, y) for x, y in pts], fill=fill)
    def stipple(self, box, density, col=INK, mask=None, rad=1.1):
        x0, y0, x1, y1 = box
        n = int((x1 - x0) * (y1 - y0) * density)
        for _ in range(n):
            x = self.r.uniform(x0, x1); y = self.r.uniform(y0, y1)
            if mask is not None and mask.getpixel((int(x * S), int(y * S))) == 0: continue
            rr = rad * self.r.uniform(0.6, 1.3)
            self.d.ellipse([*self.P(x - rr, y - rr), *self.P(x + rr, y + rr)], fill=col)
    def hatch(self, box, step, ang=-35, w=1.4, col=INK, mask=None):
        x0, y0, x1, y1 = box
        layer = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        dx = math.cos(math.radians(ang)); dy = math.sin(math.radians(ang))
        span = (x1 - x0) + (y1 - y0)
        k = -span
        while k < span:
            ax, ay = x0 + k, y0; bx, by = ax + dx * span * 2, ay + dy * span * 2
            jit = self.r.uniform(-1, 1)
            ld.line([((ax + jit) * S, ay * S), ((bx + jit) * S, by * S)], fill=col, width=int(w * S))
            k += step * self.r.uniform(0.8, 1.2)
        m = Image.new("L", self.im.size, 0); ImageDraw.Draw(m).rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=255)
        if mask is not None: m = ImageChops.multiply(m, mask)
        self.im.paste(layer, (0, 0), ImageChops.multiply(layer.split()[3], m))
    def text(self, xy, s, f, col=INK, rot=0.0, anchor="la"):
        if rot == 0:
            self.d.text(self.P(*xy), s, font=f, fill=col, anchor=anchor); return
        bb = self.d.textbbox((0, 0), s, font=f)
        t = Image.new("RGBA", (bb[2] + 20, bb[3] + 20), (0, 0, 0, 0))
        ImageDraw.Draw(t).text((10, 10), s, font=f, fill=col)
        t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
        self.im.alpha_composite(t, (int(xy[0] * S), int(xy[1] * S)))

def _teeth(p, cx, cy, r):
    p.circle(cx, cy, r * 0.42, w=2.4, col=INK, fill=INK)
    for k in range(6):
        a = k * math.tau / 6 + 0.3
        p.d.polygon([p.P(cx + math.cos(a - 0.16) * r * 0.40, cy + math.sin(a - 0.16) * r * 0.40),
                     p.P(cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62),
                     p.P(cx + math.cos(a + 0.16) * r * 0.40, cy + math.sin(a + 0.16) * r * 0.40)], fill=INK)
    p.circle(cx, cy, r * 0.2, w=1.5, col=PAPER, fill=PAPER)

def mask_rrect(size, box, r):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).rounded_rectangle([v * S for v in box], r * S, fill=255); return m

def finish(im, w, h, name):
    im = im.resize((w, h), Image.LANCZOS)
    im.save(os.path.join(OUT, name + ".png"), optimize=True)
    return im

# ------------------------------------------------------------------ the full-size cassette
def cassette(name, seed, shell="paper", label_lines=(), label_font="pen", accent=None, side="A", note=None):
    W, H = 1000, 640
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); p = Pen(im, seed)
    body = (20, 20, 980, 620)
    clear = shell == "clear"; dark = shell == "black"
    shell_fill = INK if dark else (PAPER if not clear else (236, 232, 222, 235))
    line_col = PAPER if dark else INK
    p.rrect(*body, 30, w=4, col=INK, fill=shell_fill)
    m_body = mask_rrect(im.size, body, 30)
    # shell shade: stipple on the lower right, a band of hatching along the bottom edge
    if not dark:
        p.stipple((520, 380, 980, 620), 0.010 if not clear else 0.004, mask=m_body)
        p.stipple((20, 20, 980, 70), 0.006, mask=m_body)
        p.hatch((930, 40, 980, 600), 6, ang=70, w=1.1, mask=m_body)
        p.hatch((20, 585, 980, 620), 7, ang=-55, mask=m_body)
    else:
        p.stipple((20, 20, 980, 620), 0.004, col=(60, 56, 50, 255), mask=m_body)
    if clear:
        # the inside of a clear shell: the second wall, the guide rollers, a felt pad
        p.rrect(40, 40, 960, 600, 22, w=1.6, col=(13, 12, 11, 150))
        for x in (140, 860): p.circle(x, 470, 26, w=2, col=(13, 12, 11, 170))
    # label
    lab = (70, 58, 930, 430)
    p.rrect(*lab, 14, w=3, col=line_col, fill=PAPER if not dark else (229, 222, 204, 255))
    title = (92, 78, 908, 150)
    for i in range(3):
        y = 168 + i * 34
        p.line([(92, y), (380 if i else 300, y)], w=1.3, col=(13, 12, 11, 120), wob=0.4)
        p.line([(620, y), (908, y)], w=1.3, col=(13, 12, 11, 120), wob=0.4)
    p.line([(92, 150), (908, 150)], w=1.6, col=INK, wob=0.5)
    # side letter in a box
    p.rrect(92, 162, 140, 210, 6, w=2.4, fill=PAPER)
    p.text((116, 186), side, font(F_PRINT, 34), anchor="mm")
    # title text
    col = accent or INK
    if label_font == "type":
        strip = (110, 84, 890, 142)
        p.poly([(strip[0], strip[1] + 2), (strip[2], strip[1]), (strip[2] - 2, strip[3]), (strip[0] + 3, strip[3] + 2)], (246, 242, 230, 255))
        p.line([(strip[0], strip[1] + 2), (strip[2], strip[1]), (strip[2] - 2, strip[3]), (strip[0] + 3, strip[3] + 2), (strip[0], strip[1] + 2)], w=1.2, col=(13, 12, 11, 140), wob=0.3)
        p.text((500, 113), label_lines[0], font(F_TYPE, 38), col=col, anchor="mm")
    else:
        f = font(F_MARK if label_font == "marker" else F_PEN, 52 if label_font == "marker" else 66)
        p.text((500, 114), label_lines[0], f, col=col, anchor="mm")
    if len(label_lines) > 1:
        p.text((250, 218 - 10), label_lines[1], font(F_PEN, 40), col=col, anchor="lm")
    if note:
        p.text((690, 196), note, font(F_PEN, 36), col=col, anchor="lm")
    # window: an ink slot with the two tape packs and the hubs
    win = (270, 236, 730, 352)
    p.rrect(*win, 20, w=3, col=INK, fill=INK)
    hubs = [(352, 294), (648, 294)]
    m_win = mask_rrect(im.size, win, 20)
    tape_layer = Image.new("RGBA", im.size, (0, 0, 0, 0)); tp = Pen(tape_layer, seed + 1)
    for (hx, hy), R in zip(hubs, (96, 66)):
        tp.circle(hx, hy, R, w=0, col=(0, 0, 0, 0), fill=(52, 44, 36, 255))
        for k in range(8, int(R), 7): tp.circle(hx, hy, k, w=1.0, col=(120, 106, 88, 255))
    im.paste(tape_layer, (0, 0), ImageChops.multiply(tape_layer.split()[3], m_win))
    # the counter scale between the hubs
    for i, t in enumerate(("100", "50", "0")):
        x = 440 + i * 60
        p.line([(x, 336), (x, 346)], w=1.4, col=PAPER, wob=0.2)
    for (hx, hy) in hubs:
        p.circle(hx, hy, 34, w=3, col=INK, fill=PAPER)
        _teeth(p, hx, hy, 34)
    for i, t in enumerate(("100", "50", "0")):
        p.text((440 + i * 60, 372), t, font(F_PRINT, 15), col=line_col if dark else INK, anchor="mm")
    # bezel around the window: a second line and hatching on the upper lip
    p.rrect(win[0] - 12, win[1] - 12, win[2] + 12, win[3] + 12, 26, w=1.6, col=line_col)
    p.hatch((win[0] - 10, win[1] - 11, win[2] + 10, win[1] - 2), 5, ang=-60, w=1.0, col=line_col)
    # an inner seam around the shell, dashed
    for x in range(60, 940, 22):
        p.line([(x, 452), (x + 11, 452)], w=1.3, col=line_col, wob=0.2)
    # head area: the trapezoid with the windows and guide holes
    trap = [(262, 470), (738, 470), (772, 620), (228, 620)]
    p.poly(trap, shell_fill if not clear else (230, 226, 214, 255))
    p.line(trap + [trap[0]], w=3, col=line_col)
    p.hatch((228, 470, 772, 620), 9, ang=35, w=1.0, col=line_col if dark else (13, 12, 11, 110),
            mask=None if True else None)
    for x in (318, 682): p.circle(x, 560, 15, w=2.4, col=line_col, fill=INK)
    for x in (392, 576): p.rrect(x, 500, x + 32, 530, 4, w=2, col=line_col, fill=INK)
    p.rrect(468, 520, 532, 560, 6, w=2, col=line_col, fill=PAPER if not dark else INK)
    # screws
    for (x, y) in ((56, 56), (944, 56), (56, 584), (944, 584), (500, 588)):
        p.circle(x, y, 13, w=2.2, col=line_col, fill=SHADE if not dark else (40, 38, 34, 255))
        p.line([(x - 7, y - 7), (x + 7, y + 7)], w=2, col=line_col, wob=0); p.line([(x - 7, y + 7), (x + 7, y - 7)], w=2, col=line_col, wob=0)
    out = finish(im, 760, 486, name)
    k = 760 / W
    return out, {"hubs": [[hx * k, hy * k] for hx, hy in hubs], "hub_r": 34 * k, "size": [760, 486]}

# ------------------------------------------------------------------ the micro-cassette
def micro(name, seed, label_lines=(), shell="paper", spill=False):
    W, H = 1000, 680
    im = Image.new("RGBA", (W * S, (H + (420 if spill else 0)) * S), (0, 0, 0, 0)); p = Pen(im, seed)
    body = (30, 30, 970, 650)
    dark = shell == "black"
    fill = INK if dark else PAPER; lc = PAPER if dark else INK
    p.rrect(*body, 40, w=4, col=INK, fill=fill)
    mb = mask_rrect(im.size, body, 40)
    if not dark:
        p.stipple((560, 300, 970, 650), 0.012, mask=mb); p.hatch((30, 610, 970, 650), 7, ang=-50, mask=mb)
    # label strip across the top
    lab = (80, 66, 920, 236)
    p.rrect(*lab, 12, w=3, col=lc, fill=PAPER if not dark else (229, 222, 204, 255))
    if label_lines:
        p.text((500, 140), label_lines[0], font(F_MARK, 72), anchor="mm")
    if len(label_lines) > 1:
        p.text((500, 208), label_lines[1], font(F_PEN, 40), anchor="mm")
    # window with two small packs
    win = (210, 280, 790, 520)
    p.rrect(*win, 26, w=3, col=INK, fill=INK)
    hubs = [(370, 400), (630, 400)]
    mw = mask_rrect(im.size, win, 26)
    tl = Image.new("RGBA", im.size, (0, 0, 0, 0)); tp = Pen(tl, seed + 3)
    for (hx, hy), R in zip(hubs, (110, 74)):
        tp.circle(hx, hy, R, w=0, col=(0, 0, 0, 0), fill=(52, 44, 36, 255))
        for k in range(8, int(R), 7): tp.circle(hx, hy, k, w=1.0, col=(120, 106, 88, 255))
    im.paste(tl, (0, 0), ImageChops.multiply(tl.split()[3], mw))
    for (hx, hy) in hubs:
        p.circle(hx, hy, 42, w=3, col=INK, fill=PAPER)
        _teeth(p, hx, hy, 42)
    p.rrect(win[0] - 14, win[1] - 14, win[2] + 14, win[3] + 14, 34, w=1.6, col=lc)
    p.hatch((win[0] - 12, win[1] - 13, win[2] + 12, win[1] - 2), 5, ang=-60, w=1.0, col=lc)
    # bottom edge: the tape opening
    p.rrect(400, 590, 600, 650, 6, w=2.4, col=lc, fill=INK)
    for x in (120, 880): p.circle(x, 590, 16, w=2.4, col=lc, fill=INK)
    for (x, y) in ((76, 76), (924, 76), (76, 604), (924, 604)):
        p.circle(x, y, 13, w=2, col=lc, fill=SHADE if not dark else (40, 38, 34, 255))
        p.line([(x - 7, y), (x + 7, y)], w=2, col=lc, wob=0)
    if spill:
        _spill(p, 500, 640, seed, scale=1.0)
    hh = H + (420 if spill else 0)
    out = finish(im, 560, int(560 * hh / W), name)
    k = 560 / W
    return out, {"hubs": [[hx * k, hy * k] for hx, hy in hubs], "hub_r": 42 * k, "size": [560, int(560 * hh / W)]}

def _catmull(pts, n=14):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1])
    return out

def _spill(p, x0, y0, seed, scale=1.0):
    # a ribbon of tape pulled out in loose loops: a black band that twists, a paper glint where it faces the light
    r = random.Random(seed)
    ctrl = [(x0, y0)]
    x, y = x0, y0 + 30 * scale
    for i in range(6):
        cx = x + r.uniform(-40, 140) * scale; cy = y + r.uniform(30, 70) * scale
        rad = r.uniform(70, 130) * scale
        a0 = r.uniform(0, math.tau); d = r.choice((1, -1))
        for k in range(5):
            a = a0 + d * k * math.tau / 4.6
            ctrl.append((cx + math.cos(a) * rad, cy + math.sin(a) * rad * 0.55))
        x, y = ctrl[-1]
    pts = _catmull(ctrl, 16)
    # the band: width swells and pinches where it twists
    for i in range(len(pts) - 1):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        tw = abs(math.sin(i * 0.045 + seed))
        w = 4 + 14 * tw
        p.d.line([p.P(ax, ay), p.P(bx, by)], fill=INK, width=int(w * S))
        if tw > 0.55 and i % 2 == 0:
            nx, ny = -(by - ay), (bx - ax); L = math.hypot(nx, ny) or 1
            o = w * 0.25
            p.d.line([p.P(ax + nx / L * o, ay + ny / L * o), p.P(bx + nx / L * o, by + ny / L * o)], fill=(239, 233, 216, 200), width=int(1.6 * S))

def spill_only(name, seed):
    W, H = 900, 700
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); p = Pen(im, seed)
    _spill(p, 160, 30, seed, scale=1.0)
    return finish(im, 450, 350, name)

def black_tape(name, seed, w=620, h=120):
    # a strip of black vinyl tape: torn ends, a gloss band, wrinkles catching the light
    r = random.Random(seed)
    W, H = w + 40, h + 40
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); p = Pen(im, seed)
    top = [(20 + i * (w / 12), 20 + r.uniform(-2, 2)) for i in range(13)]
    bot = [(20 + w - i * (w / 12), 20 + h + r.uniform(-2, 2)) for i in range(13)]
    left = [(20 + r.uniform(0, 14), 20 + h * t / 6) for t in range(6, -1, -1)]
    right = [(20 + w - r.uniform(0, 16), 20 + h * t / 6) for t in range(7)]
    outline = top + right + bot + left
    p.poly(outline, INK)
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([p.P(x, y) for x, y in outline], fill=255)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gp = Pen(g, seed + 9)
    # gloss: a few broken soft patches, not one band
    for _ in range(4):
        gx = r.uniform(30, w - 60); gw = r.uniform(60, 220); gy = 20 + h * r.uniform(0.15, 0.6)
        gp.d.polygon([gp.P(gx, gy), gp.P(gx + gw, gy + r.uniform(-6, 6)), gp.P(gx + gw - 10, gy + h * 0.12), gp.P(gx + 8, gy + h * 0.14)], fill=(239, 233, 216, r.randint(28, 60)))
    g = g.filter(ImageFilter.GaussianBlur(3 * S))
    gp = Pen(g, seed + 10)
    # creases: bundles of fine bright lines radiating from a few pinch points, denser near the torn ends
    pins = [(r.uniform(30, 90), r.uniform(30, 10 + h)), (w - r.uniform(10, 70), r.uniform(30, 10 + h))] + [(r.uniform(80, w - 80), r.uniform(30, 10 + h)) for _ in range(3)]
    for (px, py) in pins:
        for _ in range(r.randint(4, 8)):
            a = r.uniform(-2.6, 2.6); L = r.uniform(25, 90)
            mid = (px + math.cos(a) * L * 0.5 + r.uniform(-6, 6), py + math.sin(a) * L * 0.3)
            end = (px + math.cos(a) * L, py + math.sin(a) * L * 0.45)
            gp.line([(px, py), mid, end], w=r.uniform(0.9, 2.2), col=(239, 233, 216, r.randint(110, 230)), wob=1.0)
    # a sharp specular streak
    sy = 20 + h * r.uniform(0.2, 0.35)
    gp.line([(40, sy), (w * 0.35, sy - 3), (w * 0.5, sy + 2)], w=2.4, col=(255, 252, 240, 210), wob=1.5)
    im.paste(g, (0, 0), ImageChops.multiply(g.split()[3], m))
    return finish(im, W, H, name)

# ------------------------------------------------------------------ the set
meta = {}
ims = []
for args in [
    ("cassette_dana1", 11, "paper", ("TAPE 1 · LAKE HOUSE", "D. Ortiz  '96"), "type", None, "A", "do not tape over"),
    ("cassette_dana2", 12, "paper", ("TAPE 2: OKAFOR (APRIL '97)", "church hall"), "type", None, "A", None),
    ("cassette_lily", 13, "clear", ("LILY: SUMMER MIX", "side A ~ for the lake"), "pen", BLUE, "A", "♡ '91"),
    ("cassette_black", 14, "black", ("SIDE B",), "marker", None, "B", None),
]:
    im, mt = cassette(*args); meta[args[0]] = mt; ims.append(im)
for args in [
    ("micro_r2", 21, ("OCT 18", "sounds of the lake @ night"), "paper", False),
    ("micro_r3", 22, ("OCT 26", "kitchen door"), "paper", True),
    ("micro_machine", 23, ("MSG", "don't erase  -B."), "black", False),
]:
    im, mt = micro(*args); meta[args[0]] = mt; ims.append(im)
for i in range(4):
    ims.append(black_tape("blacktape_%d" % i, 40 + i, w=[620, 420, 520, 300][i], h=[120, 96, 110, 90][i]))
ims.append(spill_only("tape_spill", 77))
json.dump(meta, open(os.path.join(OUT, "tapes.json"), "w"), indent=1)

# contact sheet on paper
sheet = Image.new("RGBA", (1600, 2400), PAPER)
x = y = 30; rowh = 0
for im in ims:
    t = im.copy(); t.thumbnail((500, 420))
    if x + t.width > 1580: x = 30; y += rowh + 30; rowh = 0
    sheet.alpha_composite(t, (x, y)); x += t.width + 30; rowh = max(rowh, t.height)
sheet = sheet.crop((0, 0, 1600, y + rowh + 30))
sheet.convert("RGB").save(os.path.join(HERE, "preview.png"))
print("ok", len(ims))

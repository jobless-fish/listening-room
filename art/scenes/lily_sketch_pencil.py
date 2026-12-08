# C09 redrawn as a real sketchbook page: Lily's pencil doodle of Jace's car by the boathouse, Oct 19.
# Graphite that catches the paper tooth, broken and doubled strokes, loose hatching, an erased first try,
# smudges, a coffee ring and a water spot, side doodles, a spiral binding. One accent: red pencil.
# The broken lamp is the car's RIGHT headlight (viewer's left), as in the receipt and the ch4 card.
# Run from the project root: python3 -I art/scenes/lily_sketch_pencil.py -> art/scenes/cu_c09_lily_sketch/preview.png
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.dirname(HERE)
W, H, S = 1056, 792, 2
PW, PH = 900, 700                      # page size (logical)
R = random.Random(919)
F_HAND = os.path.join(ART, "fonts", "NanumPenScript.woff")

class Graphite:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.g = Image.new("L", (w * S, h * S), 0); self.d = ImageDraw.Draw(self.g)
    def P(self, x, y): return (x * S, y * S)
    def stroke(self, pts, press=0.75, w=1.8, breaks=0.12, over=9, wob=2.0, passes=2):
        """A pencil line: a few passes, each a bit off, with gaps and overshoot at the ends."""
        for p in range(passes):
            q = []
            for i, (x, y) in enumerate(pts):
                q.append((x + R.uniform(-wob, wob) * (1 + p), y + R.uniform(-wob, wob) * (1 + p)))
            # overshoot
            (x0, y0), (x1, y1) = q[0], q[1]; L = math.hypot(x1 - x0, y1 - y0) or 1
            q[0] = (x0 - (x1 - x0) / L * R.uniform(0, over), y0 - (y1 - y0) / L * R.uniform(0, over))
            (x0, y0), (x1, y1) = q[-2], q[-1]; L = math.hypot(x1 - x0, y1 - y0) or 1
            q[-1] = (x1 + (x1 - x0) / L * R.uniform(0, over), y1 + (y1 - y0) / L * R.uniform(0, over))
            # walk it in short dashes, skipping some (the pencil skipping on the tooth)
            for (ax, ay), (bx, by) in zip(q, q[1:]):
                n = max(1, int(math.hypot(bx - ax, by - ay) / 5))
                for k in range(n):
                    if R.random() < breaks * (0.6 if p == 0 else 1.6): continue
                    t0, t1 = k / n, (k + 1) / n
                    v = int(255 * press * R.uniform(0.55, 1.0) * (1.0 if p == 0 else 0.55))
                    ww = max(1, int(w * S * R.uniform(0.7, 1.2)))
                    self.d.line([self.P(ax + (bx - ax) * t0, ay + (by - ay) * t0), self.P(ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=v, width=ww)
    def poly(self, pts, closed=True, **kw):
        seq = pts + [pts[0]] if closed else pts
        for a, b in zip(seq, seq[1:]):
            mids = [a, ((a[0] * 2 + b[0]) / 3 + R.uniform(-1.5, 1.5), (a[1] * 2 + b[1]) / 3 + R.uniform(-1.5, 1.5)),
                    ((a[0] + b[0] * 2) / 3 + R.uniform(-1.5, 1.5), (a[1] + b[1] * 2) / 3 + R.uniform(-1.5, 1.5)), b]
            self.stroke(mids, **kw)
    def ellipse(self, cx, cy, rx, ry, a0=0, a1=360, **kw):
        ph = R.uniform(-20, 20)
        pts = [(cx + math.cos(math.radians(a)) * rx, cy + math.sin(math.radians(a)) * ry) for a in
               [a0 + ph + (a1 - a0 + R.uniform(10, 30)) * k / 28 for k in range(29)]]
        self.stroke(pts, **kw)
    def hatch(self, poly, step=7, ang=-55, press=0.4, w=1.3, loose=4):
        """Loose hand hatching clipped to a polygon, the strokes overshooting a little."""
        m = Image.new("L", self.g.size, 0); ImageDraw.Draw(m).polygon([self.P(x + R.uniform(-3, 3), y + R.uniform(-3, 3)) for x, y in poly], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(3 * S))           # soft edges: the hatching runs over a bit
        lay = Graphite(self.w, self.h)
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        x0, y0, x1, y1 = min(xs) - 20, min(ys) - 20, max(xs) + 20, max(ys) + 20
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); span = (x1 - x0) + (y1 - y0)
        k = -span
        while k < span:
            sx, sy = x0 + k, y0
            lay.stroke([(sx, sy), (sx + dx * span * 1.6, sy + dy * span * 1.6)], press=press, w=w, breaks=0.05, over=0, wob=loose * 0.3, passes=1)
            k += step * R.uniform(0.7, 1.35)
        self.g = ImageChops.lighter(self.g, ImageChops.multiply(lay.g, m)); self.d = ImageDraw.Draw(self.g)
    def text(self, xy, s, size, press=0.75, rot=0):
        f = ImageFont.truetype(F_HAND, int(size * S))
        bb = self.d.textbbox((0, 0), s, font=f)
        t = Image.new("L", (bb[2] + 40, bb[3] + 40), 0); ImageDraw.Draw(t).text((20, 20), s, font=f, fill=int(255 * press))
        t = t.filter(ImageFilter.GaussianBlur(0.6)).rotate(rot, expand=True, resample=Image.BICUBIC)
        x, y = self.P(*xy)
        self.g.paste(ImageChops.lighter(self.g.crop((x, y, x + t.width, y + t.height)), t), (x, y))
        self.d = ImageDraw.Draw(self.g)

def tooth(size, seed, scale=2.2):
    """Paper tooth: graphite only sticks to the high points."""
    rnd = random.Random(seed)
    n = Image.effect_noise((int(size[0] / scale), int(size[1] / scale)), 60).resize(size, Image.BICUBIC)
    fib = Image.effect_noise(size, 30).filter(ImageFilter.GaussianBlur(0.8))
    t = ImageChops.add(n, fib, scale=2.0)
    return t.point(lambda v: max(0, min(255, int((v - 30) * 1.7))))

def page():
    pw, ph = PW * S, PH * S
    g = Graphite(PW, PH)
    # --- an erased first attempt at the car, a size bigger and further left
    er = Graphite(PW, PH)
    er.poly([(60, 520), (90, 380), (170, 330), (330, 330), (400, 380), (420, 520)], press=0.5)
    er.ellipse(140, 450, 40, 30, press=0.5)
    # --- the far shore and the lake
    g.stroke([(40, 300), (130, 282), (220, 292), (300, 276), (420, 290), (520, 270), (640, 286), (760, 274), (860, 282)], press=0.42, w=1.3)
    for i in range(10):
        y = 318 + i * 11 + R.uniform(-2, 2); x0 = 60 + R.uniform(0, 60); x1 = 530 - R.uniform(0, 60)
        g.stroke([(x0, y), ((x0 + x1) / 2, y + R.uniform(-2, 2)), (x1, y)], press=0.45, w=1.1, breaks=0.3, passes=1)
    # --- the boathouse: roof, planks, the black door scribbled hard, stilts in the water
    g.poly([(520, 250), (690, 150), (868, 250)], closed=False, press=0.95, w=2.4, passes=3)
    g.poly([(540, 250), (850, 250), (850, 500), (540, 500)], press=0.95, w=2.3, passes=3)
    for x in range(562, 850, 24):
        g.stroke([(x + R.uniform(-2, 2), 254), (x + R.uniform(-3, 3), 496)], press=0.3, w=1.0, breaks=0.25, passes=1)
    g.hatch([(540, 250), (850, 250), (850, 500), (540, 500)], step=9, ang=-35, press=0.22)
    door = [(640, 362), (748, 360), (750, 500), (642, 500)]
    g.poly(door, press=0.8, w=2.0)
    g.hatch(door, step=3.2, ang=-60, press=0.85, w=1.8)
    g.hatch(door, step=4.0, ang=30, press=0.7, w=1.6)
    for x in (580, 690, 800):
        g.stroke([(x, 500), (x + R.uniform(-3, 3), 548)], press=0.55, w=1.8)
        g.stroke([(x - 14, 552), (x + 16, 550)], press=0.25, w=1.0, passes=1)
    # --- the car, front on, a bit lopsided the way a fast sketch is
    cx = 300
    body = [(cx - 182, 560), (cx - 166, 424), (cx - 92, 352), (cx + 88, 348), (cx + 168, 420), (cx + 186, 556)]
    g.poly(body, press=1.0, w=2.6, passes=3)
    ws = [(cx - 72, 364), (cx + 70, 362), (cx + 108, 420), (cx - 110, 422)]
    g.poly(ws, press=0.9, w=2.0)
    g.hatch(ws, step=6, ang=-50, press=0.35)
    g.stroke([(cx - 176, 442), (cx + 178, 440)], press=0.5, w=1.4)
    # grille
    g.poly([(cx - 58, 470), (cx + 60, 468), (cx + 60, 520), (cx - 58, 522)], press=0.55, w=1.4)
    for i in range(5):
        g.stroke([(cx - 54, 478 + i * 9), (cx + 56, 477 + i * 9)], press=0.35, w=1.0, passes=1, breaks=0.25)
    # the good lamp (car's left = viewer's right): a light ring
    g.ellipse(cx + 120, 474, 36, 27, press=0.6, w=1.6); g.ellipse(cx + 120, 474, 13, 10, press=0.4, w=1.2, passes=1)
    # the broken lamp (car's right = viewer's left): pressed hard, scribbled black, cracks drawn out of it
    g.ellipse(cx - 118, 476, 36, 28, press=0.9, w=2.2)
    g.hatch([(cx - 150, 452), (cx - 86, 452), (cx - 84, 500), (cx - 152, 500)], step=2.6, ang=-40, press=0.95, w=2.0)
    g.hatch([(cx - 148, 456), (cx - 88, 456), (cx - 88, 498), (cx - 150, 498)], step=3.0, ang=40, press=0.8, w=1.8)
    for a in (200, 240, 300, 20):
        r0 = math.radians(a); g.stroke([(cx - 118 + math.cos(r0) * 34, 476 + math.sin(r0) * 26), (cx - 118 + math.cos(r0) * 58, 476 + math.sin(r0) * 44)], press=0.6, w=1.3, passes=1)
    # the crumpled corner: zigzag bumper, a dent hatched in
    g.stroke([(cx - 182, 560), (cx - 150, 540), (cx - 112, 572), (cx - 72, 544), (cx - 24, 580), (cx + 28, 548), (cx + 78, 578), (cx + 128, 544), (cx + 186, 564)], press=0.65, w=1.7)
    g.hatch([(cx - 180, 430), (cx - 20, 430), (cx - 20, 556), (cx - 182, 556)], step=7, ang=35, press=0.3)
    # tyres
    for x in (cx - 128, cx + 132):
        g.ellipse(x, 590, 34, 22, press=0.7, w=1.8)
        for k in range(14):
            yy = 574 + k * 2.4; half = 32 * math.sqrt(max(0.05, 1 - ((yy - 590) / 22) ** 2))
            g.stroke([(x - half, yy), (x + half, yy + R.uniform(-2, 2))], press=0.85, w=2.0, passes=1, over=3, breaks=0.04)
    # ground line under it all
    g.stroke([(60, 612), (240, 616), (420, 610), (520, 614)], press=0.3, w=1.1, passes=1, breaks=0.3)
    # --- margins: the things a girl draws while thinking
    g.ellipse(810, 110, 22, 22, a0=100, a1=320, press=0.45, w=1.3)                 # a moon
    g.ellipse(822, 104, 18, 20, a0=110, a1=300, press=0.3, w=1.0, passes=1)
    for sx, sy in ((760, 70), (868, 150), (720, 120)):                              # little stars
        for a in range(0, 180, 45):
            r0 = math.radians(a); g.stroke([(sx - math.cos(r0) * 6, sy - math.sin(r0) * 6), (sx + math.cos(r0) * 6, sy + math.sin(r0) * 6)], press=0.35, w=1.0, passes=1, over=1)
    # a fish swimming off the page, bottom right
    g.stroke([(700, 640), (730, 624), (770, 630), (790, 644), (770, 656), (730, 660), (700, 640)], press=0.4, w=1.2, passes=1)
    g.stroke([(700, 640), (684, 626), (686, 656), (700, 640)], press=0.4, w=1.2, passes=1)
    g.stroke([(772, 640), (774, 642)], press=0.6, w=2.4, passes=1)
    # a spiral scribble and a tiny cassette in the top-left corner
    pts = [(96 + math.cos(t) * t * 2.6, 96 + math.sin(t) * t * 2.6) for t in [k * 0.35 for k in range(40)]]
    g.stroke(pts, press=0.35, w=1.1, passes=1, breaks=0.05)
    g.poly([(150, 70), (210, 70), (210, 108), (150, 108)], press=0.4, w=1.2, passes=1)
    g.ellipse(166, 88, 6, 6, press=0.4, w=1.0, passes=1); g.ellipse(194, 88, 6, 6, press=0.4, w=1.0, passes=1)
    # an arrow from the note to the car, and a crossed-out word
    g.stroke([(250, 660), (232, 640), (220, 618)], press=0.55, w=1.4, passes=1)
    g.stroke([(212, 630), (220, 618), (232, 628)], press=0.55, w=1.4, passes=1)
    g.text((560, 600), "R. knows?", 30, press=0.5, rot=4)
    for k in range(3):
        g.stroke([(556, 628 + k * 3), (690, 616 + k * 4)], press=0.7, w=1.6, passes=1, breaks=0.02)
    # handwriting
    g.text((700, 28), "Oct 19", 40, press=0.7, rot=-2)
    g.text((60, 636), "Jace's car? Ask him.", 44, press=0.8, rot=1.5)
    g.stroke([(268, 690), (330, 688), (392, 692)], press=0.6, w=1.6, passes=2)        # underline "Ask him"
    return g, er

def build():
    g, er = page()
    pw, ph = PW * S, PH * S
    paper = Image.new("RGB", (pw, ph), (236, 229, 210))
    # fibrous paper, a little warm toward the edges
    fib = Image.effect_noise((pw, ph), 14).point(lambda v: 128 + (v - 128) // 2)
    paper = ImageChops.overlay(paper, Image.merge("RGB", (fib, fib, fib)))
    vig = Image.new("L", (pw, ph), 0); ImageDraw.Draw(vig).rectangle([60, 60, pw - 60, ph - 60], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(120))
    paper = Image.composite(paper, Image.new("RGB", (pw, ph), (214, 200, 170)), vig)
    t = tooth((pw, ph), 3)
    # erased first attempt: faint, with the eraser's clean smear over it
    ghost = ImageChops.multiply(er.g.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: v * 0.22), t)
    erase = Image.new("L", (pw, ph), 0); ImageDraw.Draw(erase).ellipse([40 * S, 300 * S, 460 * S, 560 * S], fill=60)
    erase = erase.filter(ImageFilter.GaussianBlur(30))
    paper = Image.composite(Image.new("RGB", (pw, ph), (244, 239, 224)), paper, erase)
    # graphite smudges: the side of the hand dragged through the car and the door
    # smudge: the side of the hand dragged across the wet-ish graphite, so the real strokes smear to the right
    sm = Image.new("L", (pw, ph), 0)
    for (x0, y0, x1, y1) in ((130, 430, 330, 620), (600, 470, 860, 560)):
        box = (x0 * S, y0 * S, x1 * S, y1 * S); reg = g.g.crop(box)
        for k in range(1, 7):
            sm.paste(ImageChops.lighter(sm.crop((box[0] + k * 9 * S, box[1] + k * 2 * S, box[2] + k * 9 * S, box[3] + k * 2 * S)), reg.point(lambda v, k=k: int(v * 0.28 / k ** 0.5))), (box[0] + k * 9 * S, box[1] + k * 2 * S))
    sm = sm.filter(ImageFilter.GaussianBlur(4 * S))
    gr = ImageChops.lighter(ImageChops.multiply(g.g, t), g.g.point(lambda v: v * 0.62))   # strong strokes fill in, light ones stay grainy
    gr = ImageChops.lighter(gr, ghost); gr = ImageChops.add(gr, sm)
    graphite = Image.new("RGB", (pw, ph), (38, 37, 43))
    out = Image.composite(graphite, paper, gr.filter(ImageFilter.GaussianBlur(0.5)))
    # graphite shine: the heaviest marks catch light a little
    out = Image.blend(out, Image.composite(Image.new("RGB", (pw, ph), (96, 96, 104)), out, gr.point(lambda v: 90 if v > 220 else 0)), 0.5)
    od = ImageDraw.Draw(out, "RGBA")
    # a coffee ring off the bottom-right corner: uneven, broken, darker at the rim
    ring = Image.new("L", (pw, ph), 0); rd = ImageDraw.Draw(ring)
    cx, cy, rr = 860, 700, 92
    for k in range(6):
        a0 = R.uniform(0, 360); a1 = a0 + R.uniform(80, 220); w0 = R.uniform(1.5, 5)
        r2 = rr + R.uniform(-3, 3)
        rd.arc([(cx - r2) * S, (cy - r2 * 0.96) * S, (cx + r2) * S, (cy + r2 * 0.96) * S], a0, a1, fill=int(R.uniform(60, 120)), width=int(w0 * S))
    ring = ring.filter(ImageFilter.GaussianBlur(1.4 * S))
    fill = Image.new("L", (pw, ph), 0); ImageDraw.Draw(fill).ellipse([(cx - rr) * S, (cy - rr) * S, (cx + rr) * S, (cy + rr) * S], fill=22)
    ring = ImageChops.add(ring, fill.filter(ImageFilter.GaussianBlur(12)))
    out = Image.composite(Image.new("RGB", (pw, ph), (150, 104, 58)), out, ring)
    # a dried water drop by the lake: a faint cockled patch, no outline
    wsp = Image.new("L", (pw, ph), 0); ImageDraw.Draw(wsp).ellipse([450 * S, 392 * S, 510 * S, 430 * S], fill=30)
    out = Image.composite(Image.new("RGB", (pw, ph), (205, 194, 170)), out, wsp.filter(ImageFilter.GaussianBlur(9)))
    # red pencil: Lily's mark, two loose loops around the broken lamp, and a tick on the date
    red = Graphite(PW, PH)
    red.ellipse(182, 476, 58, 46, a0=-60, a1=330, press=0.9, w=2.6, passes=2, breaks=0.06)
    red.ellipse(184, 478, 50, 40, a0=40, a1=380, press=0.7, w=2.0, passes=1, breaks=0.1)
    red.stroke([(232, 440), (300, 404), (340, 400)], press=0.7, w=1.8, passes=1)
    rg = ImageChops.multiply(red.g, tooth((pw, ph), 9, 1.6)).filter(ImageFilter.GaussianBlur(0.5))
    out = Image.composite(Image.new("RGB", (pw, ph), (186, 44, 40)), out, rg)
    # perforations on the binding side
    od = ImageDraw.Draw(out, "RGBA")
    for y in range(30, PH - 10, 28):
        od.ellipse([18 * S, (y - 5) * S, 30 * S, (y + 5) * S], fill=(20, 18, 16, 255))
    return out

def compose():
    pg = build()
    canvas = Image.new("RGB", (W * S, H * S), (14, 13, 12))
    cd = ImageDraw.Draw(canvas)
    # the desk: a few dark grain lines
    for i in range(40):
        y = R.uniform(0, H) * S
        cd.line([(0, y), (W * S, y + R.uniform(-30, 30))], fill=(24, 22, 20), width=int(R.uniform(1, 3) * S))
    # the next pages underneath, edges showing
    for k, c in ((3, (196, 186, 162)), (2, (210, 200, 178)), (1, (222, 213, 192))):
        cd.rectangle([(78 + k * 3) * S, (50 + k * 4) * S, (78 + PW + k * 3) * S, (50 + PH + k * 4) * S], fill=c)
    # the page, a touch rotated, with a soft shadow
    mask = Image.new("L", pg.size, 255)
    rot = -1.4
    pr = pg.rotate(rot, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0)); mr = mask.rotate(rot, expand=True)
    sh = Image.new("L", canvas.size, 0); sh.paste(mr.point(lambda v: v * 0.7), (int(84 * S), int(58 * S)))
    canvas = Image.composite(Image.new("RGB", canvas.size, (0, 0, 0)), canvas, sh.filter(ImageFilter.GaussianBlur(18)))
    ox, oy = int(70 * S), int(40 * S)
    canvas.paste(pr, (ox, oy), mr)
    # the spiral wire down the left edge
    cd = ImageDraw.Draw(canvas)
    for y in range(64, 40 + PH - 4, 28):
        x = 70 + 24 + (y - 40) * math.tan(math.radians(1.4)) * 0
        cd.arc([(x - 30) * S, (y - 10) * S, (x + 8) * S, (y + 12) * S], 140, 400, fill=(150, 150, 156), width=int(4 * S))
        cd.arc([(x - 30) * S, (y - 12) * S, (x + 8) * S, (y + 10) * S], 200, 300, fill=(220, 220, 226), width=int(1.5 * S))
    return canvas

if __name__ == "__main__":
    out = os.path.join(HERE, "cu_c09_lily_sketch"); os.makedirs(out, exist_ok=True)
    im = compose(); im.save(os.path.join(out, "preview.png"), optimize=True); print("wrote", out)

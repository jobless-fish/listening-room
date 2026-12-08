"""Dream 1, "The Tape Under the Water": the hub (a black lake; a cassette reel lying in it like an island with a willow
growing out of its hub; the tape unspooling across the water past five stations; a house on the far shore and its
reflection; a moon), the red lotus (the one colour: 홍련), and Lily's door rising out of the water.
Linocut: everything is black, paper only where it is cut. Writes godot/assets/dream/*.png and data/dream_layout.json."""
import os, math, random, json
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "godot", "assets", "dream"); os.makedirs(OUT, exist_ok=True)
INK = (13, 12, 11); PAPER = (239, 233, 216); RED = (200, 20, 30)
K = 2                                     # draw at 2x
W, H = 1056 * K, 792 * K
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"

def P(x, y): return (x * K, y * K)

def taper(d, pts, w0, w1, w2, fill=255):
    """tapered stroke along a polyline (screen units), as a polygon"""
    n = len(pts); L = []; R = []
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1
        t = i / (n - 1) if n > 1 else 0
        w = (w0 + (w1 - w0) * t * 2) if t < .5 else (w1 + (w2 - w1) * (t - .5) * 2)
        nx, ny = -dy / l * w / 2, dx / l * w / 2
        L.append(P(x + nx, y + ny)); R.append(P(x - nx, y - ny))
    d.polygon(L + R[::-1], fill=fill)

def curve(pts, n=10):
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(len(pts) - 1, i + 2)]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1]); return out

def rough(mask, amt=3, seed=1):
    """chew the cut edges like a gouge in lino"""
    n = Image.effect_noise(mask.size, 90).filter(ImageFilter.GaussianBlur(amt))
    m = ImageChops.add(mask.filter(ImageFilter.GaussianBlur(amt * .7)), n.point(lambda v: (v - 128) // 3 + 0))
    return m.point(lambda v: 255 if v > 128 else 0)

# ------------------------------------------------------------------ the layout (screen units): stations along the tape
STATIONS = {
    "reverse": {"pos": [196, 548], "en": "The dock where water falls up", "ko": "물이 위로 떨어지는 선착장"},
    "splice":  {"pos": [404, 646], "en": "Cut tape, floating", "ko": "떠다니는 잘린 테이프"},
    "breath":  {"pos": [612, 520], "en": "A clock under the water", "ko": "물속의 시계"},
    "threads": {"pos": [806, 640], "en": "A raft of pins and thread", "ko": "핀과 실의 뗏목"},
    "windows": {"pos": [760, 330], "en": "The house, upside down in the water", "ko": "물에 거꾸로 비친 집"},
}
TAPE = [(330, 330), (262, 420), (196, 548), (280, 640), (404, 646), (520, 560), (612, 520), (700, 600), (806, 640), (920, 560), (1000, 520), (1080, 500)]

def hub():
    L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L)          # 255 = paper (cut away)
    rng = random.Random(7)
    HZ = 250                                                        # horizon
    # sky: a few cut lines; the moon, cut with concentric gouges
    for k in range(9):
        y = 30 + k * 22 + rng.uniform(-4, 4)
        x0 = rng.uniform(0, 700)
        taper(d, curve([(x0, y), (x0 + rng.uniform(80, 220), y + rng.uniform(-3, 3))]), .3, 1.4, .3)
    mx, my, mr = 960, 86, 44
    d.ellipse([P(mx - mr, my - mr), P(mx + mr, my + mr)], fill=255)
    for k in range(5):
        a0 = rng.uniform(0, 360)
        d.arc([P(mx - mr + 8 + k * 6, my - mr + 8 + k * 6), P(mx + mr - 8 - k * 6, my + mr - 8 - k * 6)], a0, a0 + rng.uniform(60, 140), fill=0, width=2 * K)
    # far shore: a black band with a cut edge; the house on it (black, windows dark: they light in the puzzle)
    for x in range(0, 1056, 6):
        y = HZ - 8 + 4 * math.sin(x / 40) + rng.uniform(-1.5, 1.5)
        d.line([P(x, y), P(x + 6, y)], fill=255, width=K)
    hx, hy = 760, HZ - 6
    house = [(hx - 70, hy), (hx - 70, hy - 70), (hx - 82, hy - 70), (hx, hy - 122), (hx + 82, hy - 70), (hx + 70, hy - 70), (hx + 70, hy)]
    d.line([P(*p) for p in house], fill=255, width=2 * K)
    for i in range(3):
        for j in range(3):
            wx = hx - 44 + i * 36; wy = hy - 60 + j * 0 - (2 - j) * 0
    # windows drawn as tiny outlines (the puzzle lights them)
    for i in range(3):
        for j in range(3):
            wx = hx - 46 + i * 34; wy = hy - 64 + j * 20
            d.rectangle([P(wx, wy), P(wx + 16, wy + 12)], outline=255, width=K)
    # water: long horizontal gouges, denser toward the shore and under the moon
    for k in range(70):
        y = HZ + 6 + (k / 70) ** 1.6 * (792 - HZ)
        x0 = rng.uniform(-80, 1000); ln = rng.uniform(40, 260) * (1 + (y - HZ) / 400)
        taper(d, [(x0, y), (x0 + ln * .5, y + rng.uniform(-1, 1)), (x0 + ln, y)], .2, rng.uniform(.8, 2.4), .2)
    # the moon's path on the water: broken vertical stack of cuts
    for k in range(26):
        y = HZ + 12 + k * 14; w = 40 - k * .9 + rng.uniform(-6, 6)
        taper(d, [(mx - w + rng.uniform(-6, 6), y), (mx, y), (mx + w + rng.uniform(-6, 6), y)], .3, 3.4, .3)
    # the house's reflection: the same outline upside down, broken by ripples
    ref = [(x, 2 * HZ - y + 6) for x, y in house]
    for a, b in zip(ref, ref[1:]):
        for t in range(0, 10):
            if rng.random() < .7:
                p = (a[0] + (b[0] - a[0]) * t / 10 + rng.uniform(-3, 3), a[1] + (b[1] - a[1]) * t / 10)
                q = (a[0] + (b[0] - a[0]) * (t + .8) / 10 + rng.uniform(-3, 3), a[1] + (b[1] - a[1]) * (t + .8) / 10)
                taper(d, [p, q], 1, 2.2, 1)
    # the reel island: a cassette reel lying flat (ellipse), six teeth round the hub, spokes cut out
    rx, ry = 330, 330
    d.ellipse([P(rx - 150, ry - 46), P(rx + 150, ry + 46)], fill=255)
    d.ellipse([P(rx - 140, ry - 40), P(rx + 140, ry + 40)], fill=0)
    for k in range(6):
        a = math.radians(k * 60 + 15)
        for s_ in (-.05, .05):
            pass
        pts = [(rx + math.cos(a - .07) * 120, ry + math.sin(a - .07) * 34), (rx + math.cos(a + .07) * 120, ry + math.sin(a + .07) * 34),
               (rx + math.cos(a + .16) * 52, ry + math.sin(a + .16) * 15), (rx + math.cos(a - .16) * 52, ry + math.sin(a - .16) * 15)]
        d.polygon([P(*p) for p in pts], fill=255)
    for k in range(6):                                  # the hub's drive teeth
        a = math.radians(k * 60)
        d.line([P(rx + math.cos(a) * 20, ry + math.sin(a) * 7), P(rx + math.cos(a) * 30, ry + math.sin(a) * 10)], fill=255, width=2 * K)
    d.ellipse([P(rx - 32, ry - 11), P(rx + 32, ry + 11)], fill=0)
    d.ellipse([P(rx - 32, ry - 11), P(rx + 32, ry + 11)], outline=255, width=2 * K)
    # its rim, thick, like the reel's side wall
    d.arc([P(rx - 150, ry - 46), P(rx + 150, ry + 58)], 0, 180, fill=255, width=3 * K)
    # the willow out of the hub: black trunk with a cut edge, long falling branches as cut lines into the water
    trunk = [(rx - 8, ry), (rx - 14, ry - 60), (rx - 4, ry - 120), (rx + 6, ry - 170)]
    taper(d, curve(trunk), 3, 3, 2)
    for k in range(30):
        a = -math.pi / 2 + rng.uniform(-1.4, 1.4)
        sx = rx + math.cos(a) * rng.uniform(10, 40); sy = ry - 150 - rng.uniform(0, 40)
        tx = sx + math.cos(a) * rng.uniform(40, 150)
        pts = curve([(sx, sy), ((sx + tx) / 2, sy - rng.uniform(2, 10)), (tx, sy + rng.uniform(10, 30)), (tx + rng.uniform(-6, 6), sy + 120), (tx + rng.uniform(-10, 10), ry + rng.uniform(10, 120))], 8)
        taper(d, pts, .4, rng.uniform(1.2, 2.6), .3)
    # the tape: a paper ribbon from the reel hub across the water, a thin black centre line (the oxide)
    tp = curve(TAPE, 14)
    taper(d, tp, 9, 11, 9)
    taper(d, tp, 1.2, 1.4, 1.2, 0)
    # stations: a small cut ring on the tape where something waits
    for k, st in STATIONS.items():
        x, y = st["pos"]
        if k == "windows": continue
        d.ellipse([P(x - 22, y - 9), P(x + 22, y + 9)], outline=255, width=2 * K)
    # station objects, small
    x, y = STATIONS["reverse"]["pos"]           # the dock: planks, drops going up
    for k in range(5): d.rectangle([P(x - 60 + k * 12, y - 30), P(x - 52 + k * 12, y - 26)], fill=255)
    d.rectangle([P(x - 62, y - 26), P(x - 2, y - 24)], fill=255)
    for k in range(4): d.line([P(x - 56 + k * 16, y - 24), P(x - 56 + k * 16, y + 4)], fill=255, width=2 * K)
    for k in range(6): d.ellipse([P(x - 50 + k * 10 - 2, y - 44 - k * 6 - 2), P(x - 50 + k * 10 + 2, y - 44 - k * 6 + 3)], fill=255)
    x, y = STATIONS["splice"]["pos"]            # cut strips
    for k in range(5):
        a = rng.uniform(-.4, .4); cx = x - 60 + k * 30; cy = y + 26 + rng.uniform(-8, 8)
        taper(d, [(cx - 12 * math.cos(a), cy - 12 * math.sin(a)), (cx + 12 * math.cos(a), cy + 12 * math.sin(a))], 5, 5, 5)
    x, y = STATIONS["breath"]["pos"]            # the clock face under the water: a pale ring seen through ripples
    for k in range(10):
        a0 = k * 36 + rng.uniform(-6, 6)
        d.arc([P(x - 30, y + 14), P(x + 30, y + 50)], a0, a0 + 22, fill=255, width=2 * K)
    d.line([P(x, y + 32), P(x + 4, y + 20)], fill=255, width=2 * K); d.line([P(x, y + 32), P(x + 14, y + 34)], fill=255, width=2 * K)
    x, y = STATIONS["threads"]["pos"]           # raft with pins and a tangle
    d.polygon([P(x - 50, y + 16), P(x + 46, y + 10), P(x + 54, y + 34), P(x - 44, y + 40)], outline=255, width=2 * K)
    pins = [(x - 36, y + 22), (x - 10, y + 32), (x + 16, y + 18), (x + 38, y + 30), (x - 20, y + 16), (x + 4, y + 36)]
    for a in pins:
        for b in pins:
            if rng.random() < .25: d.line([P(*a), P(*b)], fill=255, width=K)
        d.ellipse([P(a[0] - 2.5, a[1] - 2.5), P(a[0] + 2.5, a[1] + 2.5)], fill=255)
    L = rough(L, 1.2)
    im = Image.new("RGB", (W, H), INK); im.paste(Image.new("RGB", (W, H), PAPER), (0, 0), L)
    # print texture: paper grain in the ink, ink specks in the cuts
    n = Image.effect_noise((W, H), 40).convert("L").point(lambda v: 255 if v > 215 else 0)
    im = Image.composite(Image.new("RGB", (W, H), (30, 28, 26)), im, ImageChops.multiply(n, ImageChops.invert(L)).point(lambda v: v // 2))
    im = im.resize((1056 * 2, 792 * 2), Image.LANCZOS)
    im.save(os.path.join(OUT, "hub.png"), optimize=True)

def lotus():
    S = 220; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = S / 2, S * .62
    # pad: a black ellipse with a paper rim and a notch
    d.ellipse([20, cy - 4, S - 20, cy + 46], fill=INK + (255,), outline=PAPER + (255,), width=3)
    d.polygon([(cx, cy + 20), (cx + 40, cy + 6), (cx + 30, cy - 2)], fill=INK + (255,))
    # petals: red, back row then front, each with a paper cut down its middle
    def petal(a, ln, wd):
        ang = math.radians(a); tip = (cx + math.sin(ang) * ln, cy - math.cos(ang) * ln)
        l = (cx + math.cos(ang) * wd, cy + math.sin(ang) * wd); r = (cx - math.cos(ang) * wd, cy - math.sin(ang) * wd)
        pts = [r, ((r[0] + tip[0]) / 2 - math.cos(ang) * wd * .5, (r[1] + tip[1]) / 2 - math.sin(ang) * wd * .5), tip,
               ((l[0] + tip[0]) / 2 + math.cos(ang) * wd * .5, (l[1] + tip[1]) / 2 + math.sin(ang) * wd * .5), l]
        d.polygon(pts, fill=RED + (255,), outline=INK + (255,))
        d.line([(cx + math.sin(ang) * ln * .25, cy - math.cos(ang) * ln * .25), (cx + math.sin(ang) * ln * .8, cy - math.cos(ang) * ln * .8)], fill=PAPER + (255,), width=2)
    for a in (-62, 62, -36, 36): petal(a, 86, 18)
    for a in (-16, 16, 0): petal(a, 98, 20)
    im.save(os.path.join(OUT, "lotus.png"))
    # the bud (before it opens)
    b = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.ellipse([60, cy - 2, S - 60, cy + 30], fill=INK + (255,), outline=PAPER + (255,), width=3)
    d.polygon([(cx, cy - 70), (cx + 20, cy - 20), (cx, cy + 4), (cx - 20, cy - 20)], fill=INK + (255,), outline=PAPER + (255,))
    d.line([(cx, cy - 60), (cx, cy - 10)], fill=PAPER + (255,), width=2)
    b.save(os.path.join(OUT, "bud.png"))

def door():
    Wd, Hd = 300, 520; L = Image.new("L", (Wd, Hd), 0); d = ImageDraw.Draw(L)
    d.rectangle([0, 0, Wd - 1, Hd - 1], outline=255, width=6)                      # frame cut
    d.rectangle([26, 26, Wd - 27, Hd - 27], outline=255, width=3)
    for k in range(2):
        d.rectangle([48, 60 + k * 220, Wd - 49, 230 + k * 220], outline=255, width=3)
    d.ellipse([Wd - 64, Hd // 2 - 10, Wd - 44, Hd // 2 + 10], fill=255)          # knob
    # the paper sign, taped, curled
    sg = Image.new("L", (200, 86), 255); ds = ImageDraw.Draw(sg)
    f = ImageFont.truetype(SERIF_B, 26); ds.text((22, 10), "LILY:", font=f, fill=0); ds.text((22, 44), "KNOCK", font=f, fill=0)
    sg = sg.rotate(-4, expand=True, fillcolor=0)
    L.paste(sg, (50, 120))
    for x in (60, 222): d.rectangle([x, 112, x + 24, 124], fill=200)
    # water lines across the lower third: the door is still coming up out of the lake
    rng = random.Random(3)
    for k in range(10):
        y = Hd - 150 + k * 15
        d.line([(0, y), (Wd, y + rng.uniform(-3, 3))], fill=0, width=5)
    L = rough(L, 1)
    im = Image.new("RGBA", (Wd, Hd), INK + (255,)); im.paste(PAPER + (255,), (0, 0), L)
    im.save(os.path.join(OUT, "door.png"))

if __name__ == "__main__":
    hub(); lotus(); door()
    lay = {"stations": STATIONS, "tape": TAPE, "house": [760, 244]}
    json.dump(lay, open(os.path.join(ROOT, "godot", "data", "dream_layout.json"), "w"), ensure_ascii=False, indent=1)
    print("ok")

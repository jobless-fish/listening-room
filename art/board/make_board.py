"""The case board (field notebook): a black wall, pinned evidence photos, claim index cards,
question scraps, the objective note, pins. Red is the one colour, for pins, string and circles.
Writes godot/assets/board/*.png. Captions are drawn by Godot (two languages)."""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "docs"))
import make_docs3 as D                                       # fonts, paper, ink helpers

ROOT = D.ROOT; G = os.path.join(ROOT, "godot", "assets")
OUT = os.path.join(G, "board"); os.makedirs(OUT, exist_ok=True)
PAPER = D.PAPER; INK = D.INK; RED = (200, 20, 30)
SERIF_B = D.LIB_SERIF_B; SERIF = D.LIB_SERIF; MONO = D.MONO; COUR = D.COURIER

def F(path, n): return ImageFont.truetype(path, n)

# ------------------------------------------------------------------ small drawing helpers
def grain(im, amt=22, seed=0):
    n = Image.effect_noise(im.size, amt).convert("L")
    return Image.blend(im, Image.merge("RGB", (n, n, n)), .06) if im.mode == "RGB" else im

def text_lines(d, x, y, w, n, lh=14, h=6, fill=INK, seed=1, last=.6):
    """Newspaper body copy at thumbnail size: grey bars with word gaps."""
    rng = random.Random(seed)
    for i in range(n):
        ww = w if i < n - 1 else w * last; cx = x
        while cx < x + ww - 6:
            wl = rng.uniform(10, 38); wl = min(wl, x + ww - cx)
            d.rectangle([cx, y + i * lh, cx + wl, y + i * lh + h], fill=fill); cx += wl + rng.uniform(4, 7)

def halftone(gray, cell=7, ang=45):
    """Grey image -> ink dots on paper (L, 255 = ink)."""
    W, H = gray.size; big = gray.rotate(ang, expand=True, fillcolor=255)
    out = Image.new("L", big.size, 0); d = ImageDraw.Draw(out); px = big.load()
    for y in range(0, big.size[1], cell):
        for x in range(0, big.size[0], cell):
            v = px[min(x + cell // 2, big.size[0] - 1), min(y + cell // 2, big.size[1] - 1)]
            r = (1 - v / 255) * cell * .72
            if r > .4: d.ellipse([x + cell / 2 - r, y + cell / 2 - r, x + cell / 2 + r, y + cell / 2 + r], fill=255)
    out = out.rotate(-ang, expand=False)
    l = (out.size[0] - W) // 2; t = (out.size[1] - H) // 2
    return out.crop((l, t, l + W, t + H))

def red_circle(im, box, w=5, seed=3):
    """A marker loop that doesn't quite close."""
    rng = random.Random(seed); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    pts = []
    for k in range(60):
        a = -.4 + k / 59 * (2 * math.pi + .7); j = 1 + .05 * math.sin(k * .7) + rng.uniform(-.015, .015)
        pts.append((cx + rx * j * math.cos(a), cy + ry * j * math.sin(a)))
    d.line(pts, fill=RED, width=w, joint="curve")

def cover(src, W, H, focus=(.5, .5)):
    sw, sh = src.size; s = max(W / sw, H / sh); im = src.resize((round(sw * s), round(sh * s)), Image.LANCZOS)
    x = int((im.size[0] - W) * focus[0]); y = int((im.size[1] - H) * focus[1])
    return im.crop((x, y, x + W, y + H))

def on_paper(rgba, bg=PAPER):
    base = Image.new("RGB", rgba.size, bg); base.paste(rgba, (0, 0), rgba if rgba.mode == "RGBA" else None); return base

# ------------------------------------------------------------------ the photo card
CW, CH = 300, 340; PX, PY, PW, PH = 16, 16, 268, 236          # photo window; caption strip below (Godot)
def card(id_, photo, seed):
    rng = random.Random(seed)
    im = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    sh = Image.new("L", (CW, CH), 0); ImageDraw.Draw(sh).rectangle([10, 12, CW - 4, CH - 2], fill=150)
    im.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(5)))
    paper = Image.new("RGB", (CW - 12, CH - 12), (236, 231, 214))
    n = Image.effect_noise(paper.size, 30).convert("L").point(lambda v: 255 if v > 205 else 0).filter(ImageFilter.GaussianBlur(.6))
    paper = Image.composite(Image.new("RGB", paper.size, (222, 215, 196)), paper, n.point(lambda v: v // 3))
    # a dog-eared corner and a crease
    dp = ImageDraw.Draw(paper); c = rng.randint(14, 26)
    if rng.random() < .5: dp.polygon([(paper.size[0] - c, paper.size[1]), (paper.size[0], paper.size[1] - c), (paper.size[0], paper.size[1])], fill=(20, 18, 16))
    ph = photo.convert("RGB").resize((PW, PH), Image.LANCZOS)
    paper.paste(ph, (PX - 6, PY - 6))
    dp.rectangle([PX - 6, PY - 6, PX - 6 + PW - 1, PY - 6 + PH - 1], outline=(30, 28, 26), width=2)
    im.paste(paper, (6, 6))
    im.save(os.path.join(OUT, id_ + ".png"), optimize=True)

# ------------------------------------------------------------------ photos drawn for the board
S = 2   # draw at 2x, then reduce: thinner, crisper lines
def canvas(bg=PAPER): im = Image.new("RGB", (PW * S, PH * S), bg); return im, ImageDraw.Draw(im)

def ph_cassette():
    im, d = canvas((24, 22, 20)); W, H = im.size
    # wood grain of the table
    rng = random.Random(4)
    for y in range(0, H, 7): d.line([(0, y + rng.uniform(-2, 2)), (W, y + rng.uniform(-3, 3))], fill=(44, 40, 36), width=2)
    x0, y0, x1, y1 = 40, 70, W - 40, H - 40
    d.rounded_rectangle([x0 + 8, y0 + 10, x1 + 8, y1 + 10], 22, fill=(6, 6, 6))
    d.rounded_rectangle([x0, y0, x1, y1], 22, fill=(14, 13, 12), outline=PAPER, width=4)
    lx0, ly0, lx1, ly1 = x0 + 36, y0 + 26, x1 - 36, y0 + 200
    d.rectangle([lx0, ly0, lx1, ly1], fill=PAPER)
    for k in range(3): d.line([(lx0 + 14, ly0 + 70 + k * 34), (lx1 - 14, ly0 + 70 + k * 34)], fill=(170, 160, 140), width=2)
    d.text((lx0 + 20, ly0 + 10), "R3", font=F(D.COURIER, 52), fill=INK)
    d.text((lx0 + 110, ly0 + 24), "10/26  kitchen", font=F(D.COURIER, 30), fill=INK)
    wy = ly0 + 120; d.rounded_rectangle([lx0 + 70, wy, lx1 - 70, wy + 64], 30, fill=(14, 13, 12))
    for cx in (lx0 + 110, lx1 - 110):
        d.ellipse([cx - 26, wy + 6, cx + 26, wy + 58], fill=PAPER)
        d.ellipse([cx - 12, wy + 20, cx + 12, wy + 44], fill=(14, 13, 12))
        for a in range(6):
            t = a * math.pi / 3; d.line([(cx + 8 * math.cos(t), wy + 32 + 8 * math.sin(t)), (cx + 14 * math.cos(t), wy + 32 + 14 * math.sin(t))], fill=PAPER, width=4)
    d.text((lx0 + 140, wy + 10), "SIDE A", font=F(MONO, 18), fill=PAPER)
    for k in range(5): d.ellipse([x0 + 120 + k * 60, y1 - 40, x0 + 132 + k * 60, y1 - 28], fill=PAPER)
    return im

def ph_waveform():
    im, d = canvas(); W, H = im.size; rng = random.Random(142)
    d.rectangle([0, 0, W, 60], fill=INK); d.text((20, 12), "DANA ORTIZ  TAPE 1   SIDE B", font=F(MONO, 26), fill=PAPER)
    mid = H // 2 + 20
    for x in range(20, W - 20, 3):
        t = (x - 20) / (W - 40); a = 16 + 40 * abs(math.sin(t * 9 + rng.uniform(0, .6))) * rng.uniform(.4, 1)
        if .47 < t < .49: a = 150
        if .50 < t < .62: a = 70 * (1 - (t - .63) / .11) + rng.uniform(0, 30)
        d.line([(x, mid - a), (x, mid + a)], fill=INK, width=2)
    for k in range(6):
        x = 20 + k * (W - 40) / 5; d.line([(x, H - 70), (x, H - 56)], fill=INK, width=2)
        d.text((x - 28, H - 50), "01:%02d" % (30 + k * 5), font=F(MONO, 20), fill=INK)
    xm = 20 + .48 * (W - 40); red_circle(im, (xm - 46, mid - 170, xm + 110, mid + 170), 6)
    d.text((xm + 70, 80), "01:42", font=F(D.COURIER, 34), fill=RED)
    return im

def clipping(head, sub, body_seed, w, h, hl=None, date=None, photo=None):
    im = Image.new("RGB", (w, h), (226, 220, 200)); d = ImageDraw.Draw(im)
    fh = F(SERIF_B, 44)
    y = 22
    if date: d.text((24, y), date, font=F(SERIF, 20), fill=INK); y += 30; d.line([(24, y), (w - 24, y)], fill=INK, width=2); y += 10
    for ln in head:
        d.text((24, y), ln, font=fh, fill=INK); y += 48
    if sub: d.text((24, y + 2), sub, font=F(SERIF, 22), fill=INK); y += 36
    if photo is not None:
        ph = halftone(cover(photo, w - 48, 150).convert("L"), 6)
        im.paste(Image.new("RGB", ph.size, INK), (24, y), ph); d.rectangle([24, y, w - 25, y + 149], outline=INK, width=2); y += 164
    cols = 2; cw = (w - 48 - 16) / cols
    for c in range(cols): text_lines(d, 24 + c * (cw + 16), y, cw, int((h - y - 20) / 16), 16, 6, INK, body_seed + c)
    if hl:
        hx, hy, txt = hl
        d.rectangle([hx - 4, hy - 4, hx + d.textlength(txt, font=F(SERIF, 24)) + 4, hy + 28], fill=(226, 220, 200))
        d.text((hx, hy), txt, font=F(SERIF, 24), fill=INK)
    return im

def torn(im, seed=1, amt=6):
    W, H = im.size; rng = random.Random(seed); m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    pts = [(x, rng.uniform(0, amt)) for x in range(0, W + 1, 10)] + [(W - rng.uniform(0, amt), y) for y in range(0, H + 1, 10)] + \
          [(x, H - rng.uniform(0, amt)) for x in range(W, -1, -10)] + [(rng.uniform(0, amt), y) for y in range(H, -1, -10)]
    dm.polygon(pts, fill=255); out = im.convert("RGBA"); out.putalpha(m); return out

def ph_source_helen():
    im, d = canvas((24, 22, 20))
    c = clipping(["A FAMILY'S", "GRIEF"], "by Pete Lund", 11, 430, 420, (40, 300, "\"a close family friend\""), "County Courier · Oct 31, 1991")
    c = torn(c, 5).rotate(4, expand=True, resample=Image.BICUBIC)
    im.paste(c, (50, 20), c); red_circle(im, (60, 300, 470, 380), 6, 7)
    return im

def ph_widow():
    im, d = canvas((24, 22, 20))
    lake = Image.linear_gradient("L").resize((400, 200)).point(lambda v: 60 + v // 2)
    ld = ImageDraw.Draw(lake); ld.rectangle([0, 120, 400, 200], fill=40)
    for k in range(8): ld.line([(0, 128 + k * 9), (400, 126 + k * 9)], fill=90, width=2)
    ld.polygon([(250, 120), (300, 70), (350, 120)], fill=20); ld.rectangle([262, 90, 340, 122], fill=20)
    c = clipping(["THE WIDOW", "HALE"], "Part 2 · by Pete Lund", 21, 440, 440, None, "County Courier · March 4, 1976", lake.convert("RGB"))
    c = torn(c, 9).rotate(-5, expand=True, resample=Image.BICUBIC)
    im.paste(c, (40, 10), c)
    return im

def ph_same_source():
    im, d = canvas((24, 22, 20))
    a = clipping(["THE WIDOW", "HALE"], None, 31, 330, 400, (30, 250, "close family friend"), "1976")
    b = clipping(["A FAMILY'S", "GRIEF"], None, 41, 330, 400, (30, 250, "close family friend"), "1991")
    a = torn(a, 2).rotate(7, expand=True, resample=Image.BICUBIC); b = torn(b, 3).rotate(-6, expand=True, resample=Image.BICUBIC)
    a = a.resize((a.size[0] * 3 // 4, a.size[1] * 3 // 4)); b = b.resize((b.size[0] * 3 // 4, b.size[1] * 3 // 4))
    im.paste(a, (6, 40), a); im.paste(b, (282, 60), b)
    red_circle(im, (14, 218, 262, 266), 5, 1); red_circle(im, (288, 236, 532, 284), 5, 2)
    d.line([(262, 244), (290, 258)], fill=RED, width=5)
    return im

def ph_sheriff():
    im, d = canvas((232, 228, 214)); W, H = im.size
    d.rectangle([0, 0, W, 64], fill=INK); d.text((20, 14), "LAKE CO. SHERIFF · DISPATCH LOG", font=F(MONO, 24), fill=PAPER)
    d.text((20, 78), "OCT 26 1991", font=F(D.COURIER, 28), fill=INK)
    rows = [("22:05", "NOISE COMPLAINT  CO RD 9"), ("", "   UNFOUNDED."), ("23:40", "CALL FROM LAKESIDE RES."), ("", "   MARLOW.  R/P: H. HALE"), ("23:41", "UNIT 3, AMBULANCE DISP."), ("23:58", "UNIT ON SCENE.")]
    y = 128
    for i, (t, txt) in enumerate(rows):
        d.line([(16, y + 40), (W - 16, y + 40)], fill=(150, 144, 130), width=2); d.line([(110, y - 6), (110, y + 40)], fill=(150, 144, 130), width=2)
        d.text((20, y), t, font=F(D.COURIER, 26), fill=INK); d.text((124, y), txt, font=F(D.COURIER, 24), fill=INK); y += 48
    red_circle(im, (8, 214, 116, 268), 6, 4)
    return im

def ph_bill():
    im, d = canvas((232, 228, 214)); W, H = im.size
    d.text((20, 16), "LAKE TELEPHONE CO.", font=F(SERIF_B, 30), fill=INK); d.line([(20, 56), (W - 20, 56)], fill=INK, width=2)
    d.text((20, 64), "ITEMIZED CALLS · OCTOBER 1991", font=F(MONO, 20), fill=INK)
    rows = [("10/25", "21:05", "DAYTON, OH", "14"), ("10/26", "16:48", "LAKESHORE BUS LINES", "2"), ("10/26", "19:10", "LAKEVIEW MTR INN", "6"), ("10/29", "09:40", "SHERIFF'S DEPT.", "4")]
    y = 104
    for r in rows:
        d.text((20, y), r[0], font=F(D.COURIER, 22), fill=INK); d.text((104, y), r[1], font=F(D.COURIER, 22), fill=INK)
        d.text((190, y), r[2], font=F(D.COURIER, 22), fill=INK); d.text((W - 50, y), r[3], font=F(D.COURIER, 22), fill=INK); y += 36
    red_circle(im, (10, 168, W - 14, 210), 6, 8)
    ph = Image.open(os.path.join(G, "props", "rotary_phone.png")).convert("RGBA")
    ph = ph.resize((300, int(300 * ph.size[1] / ph.size[0])), Image.LANCZOS).rotate(-8, expand=True, resample=Image.BICUBIC)
    im.paste(ph, (W - ph.size[0] + 40, H - ph.size[1] + 70), ph)
    return im

def ph_doc(name, box, circle=None, rot=0):
    src = Image.open(os.path.join(G, "docs", name + ".png")).convert("RGBA")
    crop = src.crop(box); crop = on_paper(crop, (24, 22, 20))
    im = cover(crop, PW * S, PH * S)
    if circle: red_circle(im, circle, 6, hash(name) % 9)
    return im

def ph_cu(path, box):
    src = Image.open(os.path.join(G, path)).convert("RGB")
    return cover(src.crop(box), PW * S, PH * S)

def ph_item(name, bg=(24, 22, 20), scale=.9):
    im, d = canvas(bg); src = Image.open(os.path.join(G, "items", name + ".png")).convert("RGBA")
    k = min(im.size[0] * scale / src.size[0], im.size[1] * scale / src.size[1]); src = src.resize((int(src.size[0] * k), int(src.size[1] * k)), Image.LANCZOS)
    im.paste(src, ((im.size[0] - src.size[0]) // 2, (im.size[1] - src.size[1]) // 2), src); return im

def ph_typewriter():
    im = ph_cu("closeups/cu_c12_base.png", (380, 520, 1200, 1188))
    d = ImageDraw.Draw(im)
    return im

def ph_lawyer():
    im, d = canvas((24, 22, 20)); src = Image.open(os.path.join(G, "docs", "d_lawyer_letter.png")).convert("RGB")
    src = src.resize((int(src.size[0] * .62), int(src.size[1] * .62)), Image.LANCZOS).convert("RGBA").rotate(-7, expand=True, resample=Image.BICUBIC)
    im.paste(src, (60, -60), src)
    return im

def ph_photocopy():
    """Pete's copy: a xerox of a xerox, skewed on the glass, toner dirt, black edges."""
    im, d = canvas((20, 19, 18)); src = Image.open(os.path.join(G, "docs", "d_forged.png")).convert("L")
    src = src.point(lambda v: 0 if v < 120 else 255).resize((int(src.size[0] * .66), int(src.size[1] * .66)), Image.LANCZOS)
    src = ImageOps.autocontrast(src).rotate(5, expand=True, fillcolor=30, resample=Image.BICUBIC)
    n = Image.effect_noise(src.size, 80).point(lambda v: 0 if v > 225 else 255)
    src = ImageChops.multiply(src, n.convert("L"))
    im.paste(Image.merge("RGB", (src, src, src)), (40, -30))
    return im

PHOTOS = {
    "ev_phone_motel": ph_bill,
    "ev_pete_photocopy": ph_photocopy,
    "ev_source_helen": ph_source_helen,
    "ev_pete_widow": ph_widow,
    "ev_recorder": lambda: ph_item("tape_recorder"),
    "ev_take_care": ph_cassette,
    "ev_click_water": ph_waveform,
    "ev_dawn_vs_2340": ph_sheriff,
    "ev_same_source": ph_same_source,
    "ev_genuine": lambda: ph_doc("d_genuine", (20, 380, 640, 820)),
    "ev_closing": lambda: ph_doc("d_clinic_closing", (0, 0, 520, 440)),
    "ev_forgery": lambda: ph_doc("d_forged", (0, 0, 640, 520), (40, 40, 560, 200)),
    "ev_typewriter": ph_typewriter,
    "ev_copy_receipt": lambda: ph_doc("d_copy_receipt", (0, 0, 320, 300)),
    "ev_lawyer": ph_lawyer,
}

# ------------------------------------------------------------------ the board pieces
def board_bg():
    W, H = 2112, 1584; rng = random.Random(91)
    im = Image.new("RGB", (W, H), (16, 15, 14))
    n = Image.effect_noise((W, H), 40).convert("L").point(lambda v: 255 if v > 190 else 0).filter(ImageFilter.GaussianBlur(1.2))
    im = Image.composite(Image.new("RGB", (W, H), (30, 28, 26)), im, n.point(lambda v: v // 2))
    # old paper pinned and torn away, under everything: ghosts of earlier cases
    for k in range(16):
        w, h = rng.randint(260, 620), rng.randint(220, 640)
        sc = Image.new("RGB", (w, h), (38, 36, 33)); ds = ImageDraw.Draw(sc)
        for j in range(rng.randint(0, 3)):
            y = rng.randint(30, h - 60); ds.rectangle([30, y, w - rng.randint(30, 160), y + rng.randint(18, 34)], fill=(24, 23, 21))
        text_lines(ds, 30, rng.randint(40, 120), w - 60, rng.randint(3, 12), 26, 8, (31, 30, 28), k)
        sc = torn(sc, k, 12).rotate(rng.uniform(-12, 12), expand=True, resample=Image.BICUBIC)
        im.paste(sc, (rng.randint(-200, W - 100), rng.randint(-200, H - 100)), sc)
    # pin holes and scratches
    d = ImageDraw.Draw(im)
    for _ in range(140):
        x, y = rng.uniform(0, W), rng.uniform(0, H); d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(6, 6, 6))
    for _ in range(60):
        x, y = rng.uniform(0, W), rng.uniform(0, H); a = rng.uniform(0, math.pi); l = rng.uniform(40, 300)
        d.line([(x, y), (x + l * math.cos(a), y + l * math.sin(a))], fill=(58, 55, 50), width=1)
    # vignette
    v = Image.radial_gradient("L").resize((W, H)).point(lambda p: int(p * .75))
    im = Image.composite(Image.new("RGB", (W, H), (4, 4, 4)), im, v)
    im.save(os.path.join(OUT, "board_bg.png"), optimize=True)

def index_card():
    W, H = 460, 250; im = Image.new("RGBA", (W + 16, H + 16), (0, 0, 0, 0))
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rectangle([10, 12, W + 10, H + 12], fill=160)
    im.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(5)))
    p = Image.new("RGB", (W, H), (238, 234, 222)); d = ImageDraw.Draw(p)
    d.line([(0, 52), (W, 52)], fill=RED, width=3)
    for y in range(86, H, 34): d.line([(0, y), (W, y)], fill=(150, 170, 190) if False else (178, 172, 160), width=2)
    im.paste(grain(p), (4, 4)); im.save(os.path.join(OUT, "claim_card.png"), optimize=True)

def scrap():
    W, H = 400, 140; p = Image.new("RGB", (W, H), (230, 226, 210)); d = ImageDraw.Draw(p)
    for y in range(30, H, 28): d.line([(0, y), (W, y)], fill=(170, 164, 150), width=2)
    for y in range(14, H, 28): d.ellipse([10, y - 6, 22, y + 6], fill=(16, 15, 14))      # spiral holes torn off
    t = torn(p, 17, 8); t.save(os.path.join(OUT, "question_scrap.png"), optimize=True)

def note():
    W, H = 600, 330; p = Image.new("RGB", (W, H), (228, 218, 186)); d = ImageDraw.Draw(p)
    for y in range(70, H, 32): d.line([(24, y), (W - 24, y)], fill=(190, 180, 150), width=2)
    t = torn(p, 23, 5).rotate(-1.5, expand=True, resample=Image.BICUBIC)
    tape = Image.new("RGBA", (180, 50), (236, 232, 214, 170)); tape = torn(tape.convert("RGB"), 4, 5); tape.putalpha(150)
    t.alpha_composite(tape.rotate(-4, expand=True), (W // 2 - 90, -8))
    t.save(os.path.join(OUT, "note.png"), optimize=True)

def pin():
    S2 = 64; im = Image.new("RGBA", (S2, S2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("L", (S2, S2), 0); ImageDraw.Draw(sh).ellipse([22, 26, 50, 54], fill=200)
    im.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(3)))
    d.ellipse([16, 16, 46, 46], fill=(120, 10, 16)); d.ellipse([18, 16, 44, 42], fill=RED)
    d.ellipse([24, 21, 32, 29], fill=(244, 200, 196))
    im.save(os.path.join(OUT, "pin.png"))

if __name__ == "__main__":
    board_bg(); index_card(); scrap(); note(); pin()
    for i, (k, fn) in enumerate(PHOTOS.items()):
        card(k, fn(), i * 7 + 1)
    # contact sheet for review
    ks = list(PHOTOS); sheet = Image.new("RGB", (5 * CW, 3 * CH), (16, 15, 14))
    for i, k in enumerate(ks):
        c = Image.open(os.path.join(OUT, k + ".png")); sheet.paste(c, ((i % 5) * CW, (i // 5) * CH), c)
    sheet.save(os.path.join(HERE, "contact.png")); print("ok", len(ks))

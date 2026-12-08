"""Chapter 3 documents, typeset (not drawn): the clues live in the pixels.
  d_forged         photocopy: pasted letterhead inside a faint gray rectangle (A3), typed on Richard's Royal:
                   worn e (filled loop), jumping r (sits high), broken g (tail gone); traced signature (A2)
  d_genuine        1987 clinic letter: same letterhead, typed on the clinic's machine (clean), the SAME signature
  d_clinic_closing County Courier clipping, May 29 1990
  d_copy_receipt   Mill Street Copy thermal receipt, Oct 24 1991
  d_lawyer_letter  Whitcomb & Pryor, Nov 18 1996
  test_<n>         P7 test sheets typed on the study Royal (same defects), one per test sentence
Writes godot/assets/docs/<id>.png and godot/data/docs3.json: per doc {size, fields{id:[x,y,w,h]}, glyphs[[ch,x,y,w,h,defect]]}.
Run from the repo root: python3 -I art/docs/make_docs3.py"""
import os, math, json, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "godot", "assets", "docs"); os.makedirs(OUT, exist_ok=True)
FONTS = os.path.join(ROOT, "godot", "fonts")
PAPER = (239, 233, 216); INK = (13, 12, 11)
COURIER = os.path.join(FONTS, "CourierPrime.ttf")
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def ff(name):
    for d in ("/usr/share/fonts/truetype/liberation", "/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/crosextra", "/usr/share/fonts/truetype/freefont"):
        p = os.path.join(d, name)
        if os.path.exists(p): return p
    raise FileNotFoundError(name)
LIB_SERIF = ff("LiberationSerif-Regular.ttf"); LIB_SERIF_B = ff("LiberationSerif-Bold.ttf"); LIB_SERIF_I = ff("LiberationSerif-Italic.ttf")
MONO = ff("DejaVuSansMono.ttf")

DB = {}

# ------------------------------------------------------------------ typewriter
class Typer:
    """types glyph by glyph onto an L-mode ink layer (255 = ink). defects: set of 'e','r','g'."""
    def __init__(self, layer, size=21, defects=(), seed=1, pitch=None, darkness=(170, 255)):
        self.L = layer; self.f = ImageFont.truetype(COURIER, size); self.size = size
        self.defects = set(defects); self.rng = random.Random(seed)
        self.pitch = pitch or self.f.getlength("M"); self.dark = darkness; self.glyphs = []
        asc, desc = self.f.getmetrics(); self.asc = asc; self.desc = desc
    def glyph(self, ch):
        pad = 6; w = int(self.pitch) + pad * 2; h = self.asc + self.desc + pad * 2
        g = Image.new("L", (w, h), 0); d = ImageDraw.Draw(g)
        d.text((pad, pad), ch, font=self.f, fill=255)
        base = pad + self.asc
        dy = 0
        if ch == "e" and "e" in self.defects:
            # worn e: the loop is filled in (ink clogged the counter)
            g = fill_counters(g)
        if ch == "r" and "r" in self.defects:
            dy = -2                                  # jumping r: sits a hair above the baseline
        if ch == "g" and "g" in self.defects:
            # broken g: the tail is gone (everything below the baseline + 3, left of the stem)
            px = g.load(); bb = g.getbbox()
            if bb:
                stem = bb[0] + (bb[2] - bb[0]) * .78
                for yy in range(base + 2, h):
                    for xx in range(w):
                        if xx < stem: px[xx, yy] = 0
        return g, pad, dy
    def type(self, x, y, text, track=None):
        """y = baseline. returns end x."""
        for ch in text:
            if ch != " ":
                g, pad, dy = self.glyph(ch)
                jit = self.rng.uniform(-.6, .6)
                k = self.rng.randint(*self.dark)
                g = g.point(lambda v: v * k // 255)
                ox = int(x - pad); oy = int(y - self.asc - pad + dy + jit)
                self.L.paste(ImageChops.lighter(self.L.crop((ox, oy, ox + g.width, oy + g.height)), g), (ox, oy))
                bb = g.getbbox()
                if bb and track is not None:
                    defect = ch in self.defects
                    track.append([ch, ox + bb[0], oy + bb[1], bb[2] - bb[0], bb[3] - bb[1], defect])
            x += self.pitch
        return x

def fill_counters(g):
    """fill every enclosed background region of a glyph (its counters)"""
    w, h = g.size
    m = g.point(lambda v: 255 if v > 90 else 0)
    outside = m.copy(); ImageDraw.floodfill(outside, (0, 0), 128)
    px = outside.load(); gp = g.load()
    for yy in range(h):
        for xx in range(w):
            if px[xx, yy] == 0: gp[xx, yy] = 255
    # clogged: the ink spreads a little past the loop too
    return ImageChops.lighter(g, g.filter(ImageFilter.MaxFilter(3)).point(lambda v: v * 6 // 10))

# ------------------------------------------------------------------ signature (traced: identical in both docs)
SIG = [  # strokes in a 220x70 box: R . A l d e n
    [(8, 62), (10, 40), (13, 12), (14, 6)],
    [(14, 8), (30, 4), (38, 14), (30, 28), (16, 32)],          # R bowl  <- the ink skip lives here
    [(18, 32), (30, 46), (40, 62), (46, 64)],
    [(52, 60), (53, 61)],                                       # dot
    [(64, 62), (78, 14), (84, 10), (90, 30), (98, 62)],          # A
    [(70, 42), (96, 38)],
    [(98, 62), (106, 40), (112, 8), (116, 6), (114, 30), (112, 60), (120, 62)],   # l loop
    [(120, 62), (132, 46), (142, 46), (140, 62), (130, 62), (134, 50), (146, 20), (148, 10), (146, 40), (148, 62), (156, 60)],  # d
    [(156, 60), (166, 50), (170, 44), (162, 46), (160, 58), (172, 62)],          # e
    [(172, 62), (178, 48), (184, 46), (186, 60), (190, 48), (198, 46), (202, 62), (214, 58)],  # n + tail
]
SKIP = (1, .42, .62)     # stroke 1, from t=.42 to .62: the pen skipped

def catmull(p, n=12):
    out = []
    for i in range(len(p) - 1):
        p0 = p[max(i - 1, 0)]; p1 = p[i]; p2 = p[i + 1]; p3 = p[min(i + 2, len(p) - 1)]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    out.append(p[-1]); return out

def signature(layer, x, y, scale=1.0, wobble=0):
    d = ImageDraw.Draw(layer)
    for si, st in enumerate(SIG):
        pts = catmull([(x + px * scale, y + py * scale) for px, py in st])
        n = len(pts)
        for i in range(n - 1):
            t = i / max(n - 1, 1)
            if si == SKIP[0] and SKIP[1] < t < SKIP[2]: continue
            w = max(1, int((2.6 - 1.2 * abs(t - .5)) * scale))
            d.line([pts[i], pts[i + 1]], fill=235, width=w)
    return (x, y, 220 * scale, 70 * scale)

# ------------------------------------------------------------------ page helpers
def page(w, h, seed=1):
    rng = random.Random(seed)
    im = Image.new("RGB", (w, h), PAPER)
    # paper tooth
    noise = Image.effect_noise((w, h), 18).point(lambda v: 255 if v > 200 else 0).filter(ImageFilter.GaussianBlur(.6))
    im = Image.composite(Image.new("RGB", (w, h), (226, 219, 200)), im, noise.point(lambda v: v // 3))
    return im

def ink_onto(im, layer, col=INK):
    return Image.composite(Image.new("RGB", im.size, col), im, layer)

def letterhead(layer, x, y, w, suite=False):
    d = ImageDraw.Draw(layer)
    f1 = ImageFont.truetype(LIB_SERIF_B, 25); f2 = ImageFont.truetype(LIB_SERIF, 15)
    t = "RIDGEWAY WOMEN'S CLINIC"; tw = d.textlength(t, font=f1)
    d.text((x + (w - tw) / 2, y), t, font=f1, fill=255)
    d.line([(x + 60, y + 36), (x + w - 60, y + 36)], fill=255, width=2)
    d.line([(x + 60, y + 40), (x + w - 60, y + 40)], fill=255, width=1)
    t2 = "214 Mill Street" + (", Suite B" if suite else "") + "  ·  Ridgeway  ·  Tel. 555-0148"
    tw = d.textlength(t2, font=f2); d.text((x + (w - tw) / 2, y + 46), t2, font=f2, fill=255)
    # a small caduceus-free emblem: a plain ring with a cross
    cx = x + 40; cy = y + 24
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=255, width=2)
    d.line([(cx, cy - 9), (cx, cy + 9)], fill=255, width=3); d.line([(cx - 9, cy), (cx + 9, cy)], fill=255, width=3)

def save(id_, im, fields, glyphs=None, extra=None):
    im.save(os.path.join(OUT, id_ + ".png"), optimize=True)
    DB[id_] = {"size": list(im.size), "fields": {k: [int(v) for v in r] for k, r in fields.items()}}
    if glyphs is not None: DB[id_]["glyphs"] = glyphs
    if extra: DB[id_].update(extra)
    print(id_, im.size)

# ------------------------------------------------------------------ d_genuine (1987, clean machine; Rose was 16, so it goes to her father)
def genuine():
    W, H = 640, 820
    im = page(W, H, 3); L = Image.new("L", (W, H), 0)
    letterhead(L, 40, 44, W - 80, suite=True)
    t = Typer(L, 19, defects=(), seed=5, darkness=(200, 250)); f = {}
    y = 170
    t.type(70, y, "March 14, 1987"); f["date"] = (66, y - 18, 160, 24)
    y += 52; t.type(70, y, "Dear Mr. Marlow,"); f["salutation"] = (66, y - 18, 200, 24)
    body = ["Rose's routine visit is complete and", "there is nothing to report. Please", "schedule her next appointment at the", "front desk."]
    y0 = y + 40
    for i, line in enumerate(body): t.type(70, y0 + i * 30, line)
    f["body"] = (66, y0 - 20, 470, 30 * len(body) + 4)
    y = y0 + 30 * len(body) + 34
    t.type(70, y, "Sincerely,")
    sx, sy = 70, y + 18
    f["signature"] = signature(L, sx, sy)
    t.type(70, sy + 100, "R. Alden, M.D.")
    f["address"] = (40, 86, W - 80, 24)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.35)))
    # one fold line across the page
    d = ImageDraw.Draw(im); d.line([(0, 300), (W, 296)], fill=(222, 214, 194), width=2)
    save("d_genuine", im, f)

# ------------------------------------------------------------------ d_forged (photocopy, Royal defects, traced signature)
def forged():
    W, H = 640, 820
    L = Image.new("L", (W, H), 0)
    # the pasted letterhead: a cut-out original, so the copier caught its edge -> faint gray rectangle
    lh = (30, 34, W - 60, 92)
    letterhead(L, 40, 44, W - 80, suite=False)
    t = Typer(L, 19, defects=("e", "r", "g"), seed=8, darkness=(190, 255)); f = {}; gl = []
    x0 = 66; y = 178
    t.type(x0, y, "Patient:  Rose A. Marlow", gl); t.type(x0 + 360, y, "DOB: 04/02/1970", gl); f["patient"] = (x0 - 4, y - 18, 520, 24)
    y += 40; e = t.type(x0, y, "Date of visit:  ", gl); e2 = t.type(e, y, "October 9, 1991", gl); f["visit_date"] = (e - 4, y - 18, e2 - e + 8, 26)
    y += 40; t.type(x0, y, "Test:  serum hCG", gl)
    y += 40; t.type(x0, y, "Findings:  positive. Pregnant, 8 weeks.", gl); f["findings"] = (x0 - 4, y - 18, 480, 26)
    y += 40; t.type(x0, y, "Patient counseled. Follow-up arranged.", gl)
    y += 40; t.type(x0, y, "Notes:  patient to return in two weeks.", gl)
    y += 70
    f["signature"] = signature(L, x0, y)
    y += 96; e = t.type(x0, y, "Physician:  ", gl); t.type(e, y, "R. Alden, M.D.", gl); f["physician"] = (x0 - 4, y - 18, 330, 26)
    y += 40; t.type(x0, y, "(copy)", gl)
    # copier: base page, then toner. the faint rectangle around the letterhead + edge grime + specks
    im = page(W, H, 9)
    cop = Image.new("L", (W, H), 0); dc = ImageDraw.Draw(cop)
    dc.rectangle(lh[:2] + (lh[0] + lh[2], lh[1] + lh[3]), outline=70, width=2)          # the gray rectangle (A3)
    dc.line([(lh[0] + 4, lh[1] + lh[3] + 2), (lh[0] + lh[2], lh[1] + lh[3] + 2)], fill=40, width=1)   # its shadow edge
    rng = random.Random(4)
    for _ in range(1400):
        x = rng.randint(0, W - 1); yy = rng.randint(0, H - 1); r = rng.choice((0, 0, 0, 1))
        dc.ellipse([x - r, yy - r, x + r, yy + r], fill=rng.randint(60, 200))
    for k in range(18):   # dark copier edges
        dc.line([(0, k), (W, k)], fill=max(0, 150 - k * 9)); dc.line([(W - 1 - k, 0), (W - 1 - k, H)], fill=max(0, 120 - k * 7))
    dc.line([(0, 612), (W, 618)], fill=50, width=3)   # roller streak
    ink = ImageChops.lighter(L.filter(ImageFilter.GaussianBlur(.6)).point(lambda v: min(255, int(v * 1.15))), cop)
    im = ink_onto(im, ink, (24, 22, 20))
    # copies flatten the paper: slightly lower contrast, gray cast
    im = Image.blend(im, Image.new("RGB", im.size, (205, 200, 188)), .12)
    f["copy_border"] = (lh[0] - 8, lh[1] - 8, lh[2] + 16, lh[3] + 16)
    save("d_forged", im, f, gl)

# ------------------------------------------------------------------ test sheets (P7): typed on the study Royal
TESTS = ["The quick brown fox jumps over the lazy dog.", "Pack my box with five dozen liquor jugs.", "How quickly daft jumping zebras vex."]
def tests():
    for i, s in enumerate(TESTS):
        W, H = 640, 300
        im = page(W, H, 20 + i); L = Image.new("L", (W, H), 0); gl = []
        t = Typer(L, 19, defects=("e", "r", "g"), seed=30 + i, darkness=(200, 255))
        words = s.split(" "); lines = [""]
        for w_ in words:
            if t.pitch * len((lines[-1] + " " + w_).strip()) > W - 120: lines.append(w_)
            else: lines[-1] = (lines[-1] + " " + w_).strip()
        for k, ln in enumerate(lines): t.type(60, 90 + k * 40, ln, gl)
        im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.45)))
        save(f"test_{i}", im, {"line": (50, 60, W - 100, 40 * len(lines) + 10)}, gl, {"text": s})

# ------------------------------------------------------------------ d_clinic_closing (newspaper clipping)
def closing():
    W, H = 520, 640
    im = Image.new("RGB", (W, H), (228, 222, 204)); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fm = ImageFont.truetype(LIB_SERIF_B, 15); fh = ImageFont.truetype(LIB_SERIF_B, 34); fb = ImageFont.truetype(LIB_SERIF, 17); fi = ImageFont.truetype(LIB_SERIF_I, 15)
    d.text((34, 30), "COUNTY COURIER  ·  TUESDAY, MAY 29, 1990  ·  PAGE 6", font=fm, fill=255); f["dateline"] = (30, 26, 460, 24)
    d.line([(30, 56), (W - 30, 56)], fill=255, width=2)
    hl = ["Ridgeway Women's", "Clinic to Close", "June 30"]
    for k, ln in enumerate(hl): d.text((34, 68 + k * 40), ln, font=fh, fill=255)
    f["headline"] = (30, 64, 420, 124)
    d.text((34, 196), "Dr. Alden retires after 26 years", font=fi, fill=255)
    body = ["RIDGEWAY. Dr. Ruth Alden, who has", "served the county for twenty-six", "years, announced her retirement", "this week. The clinic at 214 Mill", "Street will close its doors on", "June 30.", "", "Patient records will be transferred", "to the county health office, Alden", "said. \"I have delivered half this", "town,\" she told the Courier. \"The", "other half I have scolded.\""]
    y = 232
    for k, ln in enumerate(body):
        d.text((34, y + k * 25), ln, font=fb, fill=255)
    f["closing_date"] = (30, y + 3 * 25 - 2, 340, 3 * 25 + 4)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.3)), (30, 28, 26))
    # ragged scissor edge: cut the outline, transparent outside
    rng = random.Random(7); m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    poly = []
    for x in range(0, W + 1, 26): poly.append((x, rng.randint(0, 8)))
    for y_ in range(0, H + 1, 26): poly.append((W - rng.randint(0, 8), y_))
    for x in range(W, -1, -26): poly.append((x, H - rng.randint(0, 8)))
    for y_ in range(H, -1, -26): poly.append((rng.randint(0, 8), y_))
    dm.polygon(poly, fill=255)
    im = im.convert("RGBA"); im.putalpha(m)
    save("d_clinic_closing", im, f)

# ------------------------------------------------------------------ d_copy_receipt (crumpled thermal strip)
def _mesh_warp(img, n=6, amp=9, seed=5):
    rng = random.Random(seed); W, H = img.size
    gx = [[(i * W / n + (rng.uniform(-amp, amp) if 0 < i < n else 0), j * H / n + (rng.uniform(-amp, amp) if 0 < j < n else 0))
           for i in range(n + 1)] for j in range(n + 1)]
    mesh = []
    for j in range(n):
        for i in range(n):
            box = (int(i * W / n), int(j * H / n), int((i + 1) * W / n), int((j + 1) * H / n))
            q = gx[j][i] + gx[j + 1][i] + gx[j + 1][i + 1] + gx[j][i + 1]
            mesh.append((box, q))
    return img.transform(img.size, Image.MESH, mesh, Image.BICUBIC)

def receipt():
    W, H = 320, 470; PW = 250; X0 = 35
    rng = random.Random(24)
    L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fm = ImageFont.truetype(MONO, 15); fb = ImageFont.truetype(MONO, 19)
    def row(y, t, fnt=fm, center=False, x=X0 + 14):
        if center: x = X0 + (PW - d.textlength(t, font=fnt)) / 2
        for k, ch in enumerate(t):     # thermal head: each glyph a hair off its neighbours
            d.text((x, y + rng.uniform(-.6, .6)), ch, font=fnt, fill=rng.randint(170, 215)); x += d.textlength(ch, font=fnt)
    row(34, "MILL STREET COPY", fb, True); row(60, "118 Mill St  Ridgeway", center=True); row(80, "TEL 555-0192", center=True)
    row(102, "* * * * * * * * * * * *", center=True)
    row(128, "10/24/91  16:12  REG 1"); f["datetime"] = (X0 + 8, 124, PW - 16, 24)
    row(160, "COPY B/W LTR"); row(182, "  3 @ .10          .30"); f["copies"] = (X0 + 8, 156, PW - 16, 50)
    row(214, "SUBTOTAL           .30"); row(234, "TAX 6.5%           .02"); row(256, "TOTAL              .32")
    row(282, "CASH              1.00"); row(302, "CHANGE             .68")
    row(330, "- - - - - - - - - - - -", center=True); row(352, "NO. ITEMS 3   CLERK 04")
    row(386, "Thank you!", fb, True); row(412, "COME AGAIN", center=True)
    fade = Image.linear_gradient("L").rotate(-20, expand=False).resize((W, H)).point(lambda v: 255 - v // 3)
    L = ImageChops.multiply(L, fade).filter(ImageFilter.GaussianBlur(.45))
    # paper silhouette: crumpled strip with torn teeth top and bottom
    S = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(S)
    top = [(X0 + i * PW / 14, 16 + rng.uniform(-5, 5)) for i in range(15)]
    bot = [(X0 + PW - i * PW / 20, H - 22 + (8 if i % 2 else 0) + rng.uniform(-3, 3)) for i in range(21)]
    right = [(X0 + PW + rng.uniform(-6, 6), 16 + k * (H - 38) / 8) for k in range(1, 8)]
    left = [(X0 + rng.uniform(-6, 6), H - 22 - k * (H - 38) / 8) for k in range(1, 8)]
    ds.polygon(top + right + bot + left, fill=255)
    paper = Image.new("RGB", (W, H), (243, 240, 231))
    # crease shading: a few folds, each a soft dark band with a lit edge beside it
    sh = Image.new("L", (W, H), 0); dsh = ImageDraw.Draw(sh)
    for (y1, y2) in [(112, 96), (238, 262), (318, 300), (372, 380)]:
        dsh.line([(X0, y1), (X0 + PW, y2)], fill=150, width=7)
    for _ in range(7):
        x1 = X0 + rng.uniform(0, PW); y1 = rng.uniform(20, H - 30)
        dsh.line([(x1, y1), (x1 + rng.uniform(-60, 60), y1 + rng.uniform(-40, 40))], fill=110, width=3)
    sh = sh.filter(ImageFilter.GaussianBlur(2.2))
    paper = Image.composite(Image.new("RGB", (W, H), (196, 190, 176)), paper, sh)
    im = ink_onto(paper, L, (44, 40, 48))
    im = _mesh_warp(im, 7, 13, 7); S = _mesh_warp(S, 7, 13, 7)
    # pen outline round the crumple, like a drawn object
    edge = ImageChops.subtract(S, S.filter(ImageFilter.MinFilter(5)))
    im = ink_onto(im, edge.point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.GaussianBlur(.5)))
    im = im.convert("RGBA"); im.putalpha(S)
    save("d_copy_receipt", im, f)

# ------------------------------------------------------------------ d_lawyer_letter
def lawyer():
    W, H = 640, 820
    im = page(W, H, 40); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fh = ImageFont.truetype(LIB_SERIF_B, 26); fs = ImageFont.truetype(LIB_SERIF, 14); fb = ImageFont.truetype(LIB_SERIF, 18)
    t = "WHITCOMB & PRYOR"; tw = d.textlength(t, font=fh); d.text(((W - tw) / 2, 48), t, font=fh, fill=255)
    t = "ATTORNEYS AT LAW  ·  40 COURT SQUARE, SUITE 300"; tw = d.textlength(t, font=fs); d.text(((W - tw) / 2, 84), t, font=fs, fill=255)
    d.line([(60, 110), (W - 60, 110)], fill=255, width=1)
    y = 150
    d.text((70, y), "October 18, 1996", font=fb, fill=255); f["date"] = (66, y - 2, 200, 26)
    d.text((70, y + 40), "Ms. Dana Ortiz", font=fb, fill=255)
    d.text((70, y + 84), "Dear Ms. Ortiz:", font=fb, fill=255)
    body = ["We represent Mrs. Helen Hale. It has come to our", "attention that you intend to broadcast material", "concerning her family.", "",
            "Any broadcast that implies wrongdoing by Mrs. Hale", "will be treated as defamation.", "", "Mrs. Hale has suffered enough."]
    y0 = y + 128
    for k, ln in enumerate(body): d.text((70, y0 + k * 28), ln, font=fb, fill=255)
    f["client"] = (66, y0 - 2, 470, 28); f["threat"] = (66, y0 + 4 * 28 - 2, 470, 56); f["suffered"] = (66, y0 + 7 * 28 - 2, 300, 28)
    y = y0 + 8 * 28 + 30
    d.text((70, y), "Sincerely,", font=fb, fill=255)
    dd = ImageDraw.Draw(L); px = 70; py = y + 40
    sig = catmull([(px, py + 20), (px + 20, py - 6), (px + 34, py + 22), (px + 60, py), (px + 90, py + 18), (px + 140, py + 4), (px + 190, py + 12)])
    for a, b in zip(sig, sig[1:]): dd.line([a, b], fill=230, width=2)
    d.text((70, py + 44), "A. Whitcomb", font=fb, fill=255)
    # handled paper: hairline scratches and specks
    rng = random.Random(96); dd2 = ImageDraw.Draw(L)
    for _ in range(26):
        x1, y1 = rng.uniform(0, W), rng.uniform(0, H); ang = rng.uniform(1.1, 2.0); ln = rng.uniform(40, 220)
        dd2.line([(x1, y1), (x1 + ln * math.cos(ang), y1 + ln * math.sin(ang))], fill=rng.randint(40, 110), width=1)
    for _ in range(140):
        x1, y1 = rng.uniform(0, W), rng.uniform(0, H); r = rng.choice([.5, .6, .8, 1, 1.6])
        dd2.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=rng.randint(60, 170))
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.3)))
    # Dana's station stamped it on arrival: the one red on the page
    st = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(st); fs2 = ImageFont.truetype(LIB_SERIF_B, 22); fs3 = ImageFont.truetype(MONO, 15)
    bx, by = 360, 640
    ds.rectangle([bx, by, bx + 214, by + 84], outline=255, width=3); ds.rectangle([bx + 6, by + 6, bx + 208, by + 78], outline=255, width=1)
    ds.text((bx + 22, by + 12), "RECEIVED", font=fs2, fill=255); ds.text((bx + 22, by + 40), "OCT 21 1996", font=fs3, fill=255)
    ds.text((bx + 22, by + 58), "WKRL NEWSROOM", font=fs3, fill=255)
    st = st.rotate(-6, center=(bx + 107, by + 42), resample=Image.BICUBIC)
    st = ImageChops.multiply(st, Image.effect_noise((W, H), 60).point(lambda v: 255 if v > 95 else 90))
    im = ink_onto(im, st.filter(ImageFilter.GaussianBlur(.5)), (200, 20, 30))
    f["stamp"] = (bx - 6, by - 14, 226, 112)
    save("d_lawyer_letter", im, f)

def ghost_line():
    """3.6: 'she did not know' typed by nobody onto the blank sheet of the C12 close-up (1056x792 overlay).
    Also splits the close-up into base (bg+mid+props) and cloth (fg) for the cloth-slide."""
    W, H = 2112, 1584                       # the close-up layers are rendered at 2x
    L = Image.new("L", (W, H), 0); gl = []
    t = Typer(L, 44, defects=("e", "r", "g"), seed=99, darkness=(215, 255))
    x0 = 2 * 400; y0 = 2 * 150
    t.type(x0, y0, "she did not know", gl)
    ink = L.filter(ImageFilter.GaussianBlur(.8))
    im = Image.new("RGBA", (W, H), INK + (0,)); im.putalpha(ink)
    im.save(os.path.join(ROOT, "godot", "assets", "closeups", "cu_c12_ghostline.png"), optimize=True)
    xs = [g[1] for g in gl]; xe = [g[1] + g[3] for g in gl]
    DB["ghostline"] = {"size": [W, H], "x0": min(xs), "x1": max(xe)}
    src = os.path.join(ROOT, "art", "scenes", "cu_c12_typewriter")
    base = Image.new("RGBA", (W, H), INK + (255,))
    for l in ("bg", "mid", "props"):
        lay = Image.open(os.path.join(src, f"layer_{l}.png")).convert("RGBA"); base.alpha_composite(lay)
    base.convert("RGB").resize((1584, 1188), Image.LANCZOS).save(os.path.join(ROOT, "godot", "assets", "closeups", "cu_c12_base.png"), optimize=True)
    Image.open(os.path.join(src, "layer_fg.png")).resize((1584, 1188), Image.LANCZOS).save(os.path.join(ROOT, "godot", "assets", "closeups", "cu_c12_cloth.png"), optimize=True)

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "godot", "assets", "closeups"), exist_ok=True)
    ghost_line()
    genuine(); forged(); tests(); closing(); receipt(); lawyer()
    json.dump(DB, open(os.path.join(ROOT, "godot", "data", "docs3.json"), "w"), indent=1)
    print("ok")

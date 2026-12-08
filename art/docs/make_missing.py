# Rose Marlow MISSING flyer, 1991, and its nightmare (glitch) version for the chapter 4 dream.
# The portrait is painted from soft shapes into a grey "school photo", then photocopied: coarse 45-degree
# halftone, crushed contrast, toner specks. Shoulders up only. The flyer itself is ink on paper; the one
# accent is red (marker circle and tape) on the in-game copy.
# Run: python3 -I art/docs/make_missing.py   ->  godot/assets/docs/missing_rose.png, missing_rose_glitch.png
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "godot", "assets", "docs"); os.makedirs(OUT, exist_ok=True)
FONTS = os.path.join(ROOT, "godot", "fonts")
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
KO_B = os.path.join(FONTS, "NanumGothicCoding-Bold.ttf")
INK = (13, 12, 11); PAPER = (239, 233, 216); RED = (200, 32, 42)

PW, PH = 760, 940   # portrait canvas

def soft(shape_fn, blur):
    im = Image.new("L", (PW, PH), 0); d = ImageDraw.Draw(im); shape_fn(d)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(im, np.float32) / 255.0

def lay(base, mask, val):
    return base * (1 - mask) + val * mask

def portrait(seed=3):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    # studio backdrop: mottled grey, lighter behind the head (light from the left)
    g = 0.60 - 0.16 * (xx / PW) + 0.12 * np.exp(-(((xx - 300) / 260) ** 2 + ((yy - 330) / 300) ** 2))
    mott = np.asarray(Image.fromarray((rng.random((PH // 24, PW // 24)) * 255).astype(np.uint8)).resize((PW, PH), Image.BICUBIC), np.float32) / 255
    g += (mott - 0.5) * 0.08
    cx = 380
    # back hair first: two soft masses either side, behind the neck, ending in uneven points at the jaw
    def back(d):
        d.ellipse([cx - 186, 150, cx + 184, 470], fill=255)
        d.polygon([(cx - 184, 320), (cx - 178, 520), (cx - 160, 596), (cx - 140, 584), (cx - 122, 606), (cx - 100, 560), (cx - 96, 420)], fill=255)
        d.polygon([(cx + 182, 320), (cx + 174, 520), (cx + 152, 590), (cx + 132, 578), (cx + 112, 598), (cx + 94, 556), (cx + 92, 420)], fill=255)
    g = lay(g, soft(back, 2.5), 0.10)
    # shoulders: dark wool coat, rounded, the near (left) shoulder a little higher and closer
    def coat_s(d):
        d.polygon([(cx - 64, 606), (cx - 150, 632), (cx - 238, 666), (cx - 300, 704), (cx - 334, 770), (cx - 344, PH),
                   (cx + 340, PH), (cx + 330, 780), (cx + 296, 714), (cx + 232, 674), (cx + 146, 640), (cx + 60, 612)], fill=255)
    coat = soft(coat_s, 3)
    g = lay(g, coat, 0.12 + 0.10 * np.clip(1 - xx / PW, 0, 1) * np.clip((yy - 640) / 160, 0, 1))
    for pts, v in [([(cx - 70, 640), (cx - 40, 760), (cx - 56, 940)], 0.07), ([(cx + 72, 644), (cx + 44, 770), (cx + 62, 940)], 0.07)]:
        g = lay(g, soft(lambda d, p=pts: d.line(p, fill=255, width=8), 3) * 0.8, v)
    g = lay(g, soft(lambda d: d.line([(cx - 140, 640), (cx - 240, 676), (cx - 300, 730)], fill=255, width=6), 4) * 0.7, 0.42)  # light on the near shoulder
    # neck
    neck = soft(lambda d: d.polygon([(cx - 60, 500), (cx + 54, 500), (cx + 66, 640), (cx - 72, 640)], fill=255), 3)
    g = lay(g, neck, 0.66 - 0.30 * np.clip((xx - (cx - 30)) / 90, 0, 1))
    g = lay(g, neck * soft(lambda d: d.ellipse([cx - 100, 470, cx + 100, 600], fill=255), 16) * 0.6, 0.30)  # chin shadow
    # sweater crew neck
    knit = soft(lambda d: d.ellipse([cx - 104, 580, cx + 98, 712], fill=255), 2) - soft(lambda d: d.ellipse([cx - 76, 576, cx + 70, 670], fill=255), 2)
    g = lay(g, np.clip(knit, 0, 1) * (yy > 618), 0.50 - 0.20 * np.clip((xx - cx) / 120, 0, 1))
    # headphones round the neck: thin band, cups tilted, sitting on the collar
    g = lay(g, soft(lambda d: d.arc([cx - 108, 560, cx + 102, 690], 15, 165, fill=255, width=8), 1.2), 0.08)
    for ex, ey, rot, v in [(cx - 104, 650, 24, 0.12), (cx + 100, 648, -24, 0.07)]:
        cup = Image.new("L", (130, 130), 0); dd = ImageDraw.Draw(cup)
        dd.ellipse([38, 26, 92, 104], fill=255)
        cup_in = Image.new("L", (130, 130), 0); ImageDraw.Draw(cup_in).ellipse([50, 40, 82, 90], fill=255)
        hl = Image.new("L", (130, 130), 0); ImageDraw.Draw(hl).arc([40, 28, 90, 102], 140, 220, fill=255, width=4)
        for m_, val in [(cup, v), (cup_in, v + 0.18), (hl, 0.62)]:
            m_ = m_.rotate(rot, resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.4))
            big = Image.new("L", (PW, PH), 0); big.paste(m_, (int(ex - 65), int(ey - 65)))
            g = lay(g, np.asarray(big, np.float32) / 255 * (0.6 if val == 0.62 else 1.0), val)
    g = lay(g, soft(lambda d: d.line([(cx - 112, 690), (cx - 128, 780), (cx - 110, 860), (cx - 126, 940)], fill=255, width=3), 1), 0.06)
    # face: soft oval with a narrower, rounded jaw
    def face_s(d):
        d.ellipse([cx - 134, 220, cx + 130, 520], fill=255)
        d.ellipse([cx - 112, 380, cx + 106, 582], fill=255)
    face = soft(face_s, 3)
    lx = np.clip((xx - (cx - 140)) / 280, 0, 1)
    skin = 0.82 - 0.44 * lx ** 1.5
    skin += 0.06 * np.exp(-(((xx - (cx - 64)) / 50) ** 2 + ((yy - 440) / 42) ** 2))
    skin -= 0.10 * np.clip((yy - 520) / 70, 0, 1)
    g = lay(g, face, skin)
    far = soft(lambda d: d.polygon([(cx + 60, 260), (cx + 132, 330), (cx + 116, 500), (cx + 64, 560), (cx + 80, 420)], fill=255), 20)
    g = lay(g, far * face * 0.7, 0.28)
    # eyes
    for ex, ey, s, near in [(cx - 60, 396, 1.0, True), (cx + 58, 398, 0.94, False)]:
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.ellipse([ex - 48, ey - 30, ex + 46, ey + 22], fill=255), 10) * face * 0.42, 0.36 if near else 0.24)
        w = 32 * s; h = 12 * s
        white = soft(lambda d, ex=ex, ey=ey: d.polygon([(ex - w, ey + 2), (ex - w * 0.4, ey - h), (ex + w * 0.5, ey - h), (ex + w, ey), (ex + w * 0.3, ey + h * 0.8), (ex - w * 0.5, ey + h * 0.8)], fill=255), 1.2)
        g = lay(g, white, 0.80 if near else 0.58)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 11 * s], fill=255), 1) * white, 0.24)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.ellipse([ex - 5 * s, ey - 5 * s, ex + 5 * s, ey + 4 * s], fill=255), 0.8), 0.04)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.ellipse([ex - 8 * s, ey - 8 * s, ex - 3 * s, ey - 3 * s], fill=255), 0.6), 0.95)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.line([(ex - w - 2, ey + 3), (ex - w * 0.4, ey - h - 2), (ex + w * 0.5, ey - h - 2), (ex + w + 2, ey)], fill=255, width=5), 1), 0.06)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.arc([ex - w, ey - h - 14, ex + w, ey + 6], 200, 340, fill=255, width=3), 1.5) * 0.55, 0.32)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.arc([ex - w, ey - 10, ex + w, ey + h + 4], 20, 160, fill=255, width=2), 1) * 0.4, 0.38)
        g = lay(g, soft(lambda d, ex=ex, ey=ey: d.line([(ex - 40, ey - 32 + (2 if near else 0)), (ex - 6, ey - 41), (ex + 38, ey - 36)], fill=255, width=8), 2) * 0.85, 0.12)
    # nose
    g = lay(g, soft(lambda d: d.polygon([(cx + 6, 404), (cx + 26, 414), (cx + 30, 480), (cx + 12, 482)], fill=255), 7) * 0.8, 0.32)
    g = lay(g, soft(lambda d: d.line([(cx - 10, 404), (cx - 14, 472)], fill=255, width=6), 4) * 0.5, 0.88)
    g = lay(g, soft(lambda d: d.ellipse([cx - 22, 472, cx + 20, 498], fill=255), 5) * 0.4, 0.86)
    for nx in (cx - 17, cx + 13):
        g = lay(g, soft(lambda d, nx=nx: d.ellipse([nx - 7, 489, nx + 6, 497], fill=255), 1.5) * 0.9, 0.16)
    g = lay(g, soft(lambda d: d.polygon([(cx + 4, 500), (cx + 40, 494), (cx + 30, 516), (cx + 2, 512)], fill=255), 6) * 0.55, 0.32)
    # mouth: closed, level
    g = lay(g, soft(lambda d: d.line([(cx - 40, 538), (cx - 10, 534), (cx + 8, 535), (cx + 36, 540)], fill=255, width=4), 1.2), 0.14)
    g = lay(g, soft(lambda d: d.chord([cx - 36, 524, cx + 34, 544], 180, 360, fill=255), 2) * 0.55, 0.46)
    g = lay(g, soft(lambda d: d.chord([cx - 30, 532, cx + 28, 558], 0, 180, fill=255), 2) * 0.5, 0.64)
    g = lay(g, soft(lambda d: d.ellipse([cx - 16, 562, cx + 16, 574], fill=255), 4) * 0.35, 0.42)
    # front hair: crown with a side part on her right, bangs swept toward the far side, ends of the bob over the cheeks
    def crown(d):
        d.chord([cx - 176, 140, cx + 172, 420], 180, 360, fill=255)
        d.polygon([(cx - 176, 280), (cx - 140, 330), (cx - 90, 300), (cx - 30, 272), (cx + 70, 292), (cx + 130, 330), (cx + 172, 280)], fill=255)
    g = lay(g, soft(crown, 2.5), 0.10)
    def bangs(d):  # a swept fringe: long on the far side, opening at the part over the near brow
        d.polygon([(cx - 70, 200), (cx + 160, 250), (cx + 140, 348), (cx + 96, 352), (cx + 60, 330), (cx + 10, 322), (cx - 40, 308), (cx - 74, 296)], fill=255)
        d.polygon([(cx - 70, 200), (cx - 170, 270), (cx - 156, 360), (cx - 122, 330), (cx - 98, 298)], fill=255)
    g = lay(g, soft(bangs, 2.5), 0.11)
    for side in (-1, 1):  # the curtains over the cheeks, cut a little ragged at the jaw
        def cur(d, s=side):
            d.polygon([(cx + s * 128, 320), (cx + s * 180, 330), (cx + s * 178, 520), (cx + s * 164, 594), (cx + s * 146, 582), (cx + s * 132, 602), (cx + s * 116, 560), (cx + s * 108, 470), (cx + s * 120, 400)], fill=255)
        g = lay(g, soft(cur, 2.5), 0.09)
    # sheen: one soft band across the crown, plus a few long strands
    band = soft(lambda d: d.arc([cx - 150, 168, cx + 140, 420], 205, 265, fill=255, width=26), 10)
    g = lay(g, band * 0.55, 0.50)
    for i in range(14):
        a0 = math.radians(210 + i * 4.0); r = rng.uniform(120, 150)
        x0, y0 = cx - 6 + math.cos(a0) * (r - 60), 300 + math.sin(a0) * (r - 60) * 0.9
        x1, y1 = cx - 6 + math.cos(a0) * r, 300 + math.sin(a0) * r * 0.9
        g = lay(g, soft(lambda d: d.line([(x0, y0), (x1, y1)], fill=255, width=2), 1.2) * 0.45, 0.56)
    for i in range(10):
        x = cx - 170 + rng.uniform(0, 40); y0 = rng.uniform(360, 420)
        g = lay(g, soft(lambda d, x=x, y0=y0: d.line([(x, y0), (x + rng.uniform(-4, 8), y0 + rng.uniform(100, 170))], fill=255, width=2), 1.2) * 0.4, 0.34)
    g += rng.normal(0, 0.02, g.shape).astype(np.float32)
    return Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))

def halftone(gray, cell=9, angle=45, gamma=1.0, contrast=1.35):
    """Classic AM halftone: a dot per cell on a rotated grid, area = darkness."""
    a = np.asarray(gray, np.float32) / 255.0
    a = np.clip((a - 0.5) * contrast + 0.5, 0, 1) ** gamma
    H, W = a.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = math.radians(angle)
    u = (xx * math.cos(t) + yy * math.sin(t)) / cell; v = (-xx * math.sin(t) + yy * math.cos(t)) / cell
    fu = u - np.floor(u) - 0.5; fv = v - np.floor(v) - 0.5
    dist = np.sqrt(fu ** 2 + fv ** 2)
    blur = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(cell * 0.35)), np.float32) / 255
    dark = 1 - blur
    r = np.sqrt(dark / math.pi) * 1.08          # dot radius in cell units for that coverage
    ink = dist < r
    big = dark > 0.78                           # very dark: dots merge, show the paper holes instead
    ink |= big & (dist > np.sqrt((1 - dark) / math.pi) * 1.1)
    return ink

def font(p, s): return ImageFont.truetype(p, s)

def condensed(text, path, size, squeeze=0.72, fill=INK):
    f = font(path, size); bb = f.getbbox(text)
    im = Image.new("L", (bb[2] + 4, bb[3] + 6), 0); ImageDraw.Draw(im).text((2 - bb[0], 2), text, font=f, fill=255)
    im = im.resize((int(im.width * squeeze), im.height), Image.LANCZOS)
    return im

def paste_ink(canvas, mask, xy, col=INK):
    c = Image.new("RGB", mask.size, col); canvas.paste(c, xy, mask)

def toner(canvas, seed, n=900):
    rng = random.Random(seed); d = ImageDraw.Draw(canvas)
    W, H = canvas.size
    for _ in range(n):
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.choice([0.6, 0.8, 1.0, 1.4, 2.0])
        d.ellipse([x - r, y - r, x + r, y + r], fill=INK)
    # copier streak and edge shadow
    for x in (rng.uniform(80, W - 80),):
        d.line([(x, 0), (x + rng.uniform(-6, 6), H)], fill=(60, 58, 54), width=1)

def flyer(lang="en"):
    W, H = 1275, 1720
    cv = Image.new("RGB", (W, H), PAPER)
    global LAY; LAY = {}
    ko = lang == "ko"
    # MISSING
    head = condensed("실종" if ko else "MISSING", KO_B if ko else SANS_B, 250 if ko else 236, 0.92 if ko else 0.74)
    paste_ink(cv, head, ((W - head.width) // 2, 40))
    rule_y = 40 + head.height + 6
    d = ImageDraw.Draw(cv)
    d.rectangle([90, rule_y, W - 90, rule_y + 10], fill=INK)
    # photo box with the halftoned portrait
    p = portrait().crop((70, 110, 690, 900))     # tighter: head and shoulders
    pw = 480; ph = int(pw * p.height / p.width)
    p = p.resize((pw, ph), Image.LANCZOS)
    ink = halftone(p, cell=7.0)
    pim = Image.fromarray(np.where(ink, 0, 255).astype(np.uint8))
    px, py = (W - pw) // 2, rule_y + 34
    LAY["photo"] = (px, py, pw, ph); LAY["eye_y"] = py + int((396 - 110) * pw / 620)
    paste_ink(cv, Image.eval(pim, lambda v: 255 - v), (px, py))
    d.rectangle([px - 4, py - 4, px + pw + 4, py + ph + 4], outline=INK, width=5)
    # name and details
    y = py + ph + 24
    name = condensed("로즈 말로" if ko else "ROSE MARLOW", KO_B if ko else SANS_B, 100, 0.9 if ko else 0.8)
    paste_ink(cv, name, ((W - name.width) // 2, y)); y += name.height + 14
    if ko:
        lines = ["21세 · 키 165cm · 마른 체격", "짙은 갈색 단발머리 · 갈색 눈",
                 "마지막 목격: 1991년 10월 26일 (토) 밤, 레이크 로드",
                 "어두운 울 코트, 목에 헤드폰을 걸고 있었음"]
        bf = font(KO_B, 38)
    else:
        lines = ["AGE 21  ·  5'5\"  ·  SLIM BUILD", "DARK BROWN HAIR, CHIN LENGTH  ·  BROWN EYES",
                 "LAST SEEN SATURDAY NIGHT, OCT. 26, 1991, LAKE ROAD",
                 "DARK WOOL COAT, HEADPHONES AROUND HER NECK"]
        bf = font(SANS_B, 38)
    for i, ln in enumerate(lines):
        if i == 2: LAY["seen_y"] = y
        m = condensed(ln, KO_B if ko else SANS_B, 35, 0.96 if ko else 0.84)
        paste_ink(cv, m, ((W - m.width) // 2, y)); y += m.height + 8
    y += 14
    d.rectangle([90, y, W - 90, y + 4], fill=INK); y += 24
    note = ("로즈는 혼란스러운 상태일 수 있으며 치료가 필요할 수 있습니다.\n로즈가 잘못한 일은 없습니다. 그저 집에 돌아오기만을 바랍니다." if ko else
            "Rose may be confused and in need of medical care.\nShe is not in any trouble. We just want her home.")
    nf = font(KO_B if ko else font_path_serif_i(), 30 if ko else 32)
    for ln in note.split("\n"):
        tw = d.textlength(ln, font=nf); d.text(((W - tw) / 2, y), ln, font=nf, fill=INK); y += 40
    y += 16
    call = condensed("목격하신 분은 연락 주십시오" if ko else "IF YOU HAVE SEEN ROSE PLEASE CALL", KO_B if ko else SANS_B, 46, 0.95 if ko else 0.8)
    paste_ink(cv, call, ((W - call.width) // 2, y)); y += call.height + 4
    sh = condensed(("레이크 카운티 보안관실  (218) 555-0142" if ko else "LAKE COUNTY SHERIFF  (218) 555-0142"), KO_B if ko else SANS_B, 58, 0.95 if ko else 0.8)
    paste_ink(cv, sh, ((W - sh.width) // 2, y)); y += sh.height + 10
    fam = ("또는 말로 가족  (218) 555-0177" if ko else "OR THE MARLOW FAMILY  (218) 555-0177")
    ff_ = font(SANS if not ko else KO_B, 32); tw = d.textlength(fam, font=ff_); d.text(((W - tw) / 2, y), fam, font=ff_, fill=INK)
    # tear-off phone tabs along the bottom, three already torn
    ty = H - 150
    d.line([(60, ty), (W - 60, ty)], fill=INK, width=2)
    n = 10; tabw = (W - 120) / n
    for i in range(n):
        x0 = 60 + i * tabw
        if i in (2, 3, 7):
            d.rectangle([x0 + 1, ty + 2, x0 + tabw - 1, H], fill=(25, 23, 21))   # gone: the board shows through
            for k in range(6):
                d.line([(x0 + k * tabw / 6, ty + 2), (x0 + (k + 0.5) * tabw / 6, ty + 8)], fill=PAPER, width=2)
            continue
        if i: d.line([(x0, ty), (x0, H)], fill=INK, width=2)
        tab = Image.new("L", (190, 34), 0)
        ImageDraw.Draw(tab).text((2, 2), "ROSE  555-0142" if not ko else "로즈 555-0142", font=font(SANS_B if not ko else KO_B, 22), fill=255)
        tab = tab.rotate(90, expand=True)
        paste_ink(cv, tab, (int(x0 + tabw / 2 - 17), ty + 8))
    toner(cv, 7)
    # photocopy: slight blur, then threshold back to two tones (keeps it ink-and-paper)
    g = cv.convert("L").filter(ImageFilter.GaussianBlur(0.7))
    g = g.point(lambda v: 0 if v < 120 else 255)
    out = Image.composite(Image.new("RGB", cv.size, PAPER), Image.new("RGB", cv.size, INK), g)
    # the tear area outside the tabs is board, keep it dark
    return out

def font_path_serif_i():
    return "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

def on_wall(fl, seed=1):
    """The copy as found: taped up, sun-faded corner, red marker circle round the date, red tape."""
    rng = random.Random(seed)
    W, H = fl.size
    im = fl.copy(); d = ImageDraw.Draw(im, "RGBA")
    # red marker: someone circled LAST SEEN (Dana, 1999)
    y = LAY["seen_y"]
    d.ellipse([110, y - 12, W - 110, y + 52], outline=RED + (255,), width=7)
    d.line([(W - 140, y + 40), (W - 80, y + 84)], fill=RED + (255,), width=6)
    # red tape strips at the top corners
    for (x, yy, a) in [(-30, -10, 36), (W - 150, -14, -36)]:
        t = Image.new("RGBA", (180, 50), RED + (235,)); t = t.rotate(a, expand=True)
        im.paste(t, (x, yy), t)
    return im

def glitch(fl, seed=11, ko=False):
    """Chapter 4 nightmare: the face will not hold still. Rows slip, the eyes go, MISSING repeats."""
    rng = np.random.default_rng(seed)
    a = np.asarray(fl, np.uint8).copy(); H, W, _ = a.shape
    # horizontal tearing in bands
    y = 0
    while y < H:
        h = int(rng.integers(6, 60)); sh = int(rng.normal(0, 40)) if rng.random() < 0.45 else 0
        a[y:y + h] = np.roll(a[y:y + h], sh, axis=1); y += h
    im = Image.fromarray(a)
    d = ImageDraw.Draw(im)
    # her eyes: a black bar, like a redaction, slipping off true
    px, py, pw, ph = LAY["photo"]; ey = LAY["eye_y"]
    d.polygon([(px - 30, ey - 22), (px + pw + 40, ey - 30), (px + pw + 42, ey + 30), (px - 28, ey + 40)], fill=INK)
    # red channel ghost (the one accent): a displaced red copy of the ink, 14 px right
    ink = np.asarray(fl.convert("L"), np.uint8) < 100
    red = np.zeros((H, W, 4), np.uint8); red[..., 0], red[..., 1], red[..., 2] = RED
    red[..., 3] = np.roll(ink, 14, axis=1) * 70
    im = Image.alpha_composite(im.convert("RGBA"), Image.fromarray(red))
    # MISSING bleeds down the page, smaller each time
    d = ImageDraw.Draw(im)
    for i, s in enumerate([110, 70, 46]):
        m = condensed(("아직도 실종" if i == 0 else "실종") if ko else ("STILL MISSING" if i == 0 else "MISSING"), KO_B if ko else SANS_B, s, 0.9 if ko else 0.74)
        y = py + ph - 150 + i * 120
        paste_ink(im, m, (int((W - m.width) / 2 + rng.normal(0, 30)), y), RED if i == 0 else INK)
    # VHS scanlines
    sl = np.asarray(im, np.uint8).copy(); sl[::3, :, :3] = (sl[::3, :, :3] * 0.55).astype(np.uint8)
    return Image.fromarray(sl).convert("RGB")

if __name__ == "__main__":
    for lang in ("en", "ko"):
        fl = flyer(lang)
        fl.save(os.path.join(OUT, f"missing_rose_{lang}_clean.png"))
        on_wall(fl).save(os.path.join(OUT, f"missing_rose_{lang}.png"))
        glitch(fl, ko=(lang == "ko")).save(os.path.join(OUT, f"missing_rose_glitch_{lang}.png"))
    portrait().save(os.path.join(HERE, "_missing_portrait_gray.png"))
    print("ok")

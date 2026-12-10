"""itch.io page images, built from the cover so the whole page is one picture.

  banner.png          1920x540  the page banner (itch shows it up to 960 wide, so this is 2x for sharp screens)
  banner_960.png       960x270  the same at 1x, if itch shows the 2x one too big
  background_tile.png  600x550  page background, tiles without seams: dim blind light and rain on ink
  page_preview.png              a rough mock of the page, only to judge the look (not uploaded)

and, for posting on Discord (release/discord/):
  discord_banner.png  1920x1080  16:9, reads at the ~550 px Discord shows in chat; also fits a server banner

The banner takes the listener, the headphones and the wall shadow from the cover (build/cover_2x.png, written by
make_cover.py) and lets the blind's beams run on to the left, where the title sits; the listener faces the title.
Run from the repository root, after make_cover.py:  python3 -I art/cover/make_itch_images.py
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "release", "itch")
INK = (12, 11, 10); PAPER = (240, 235, 220); RED = (206, 18, 28)
FONT_T = os.path.join(ROOT, "godot", "fonts", "SpecialElite.ttf")
FONT_B = os.path.join(ROOT, "godot", "fonts", "CourierPrime-Bold.ttf")
TH = math.radians(17); P = 46; WB = 22            # the blind, in cover pixels (as in make_cover.py)
random.seed(1999); np.random.seed(1999)


def spaced(font, text, sp): return sum(font.getlength(c) for c in text) + sp * (len(text) - 1)


def draw_spaced(dr, x, y, font, text, sp, fill, shadow=None):
    for c in text:
        if shadow:
            dr.text((x + shadow[0], y + shadow[1]), c, font=font, fill=INK + (255,))
        dr.text((x, y), c, font=font, fill=fill)
        x += font.getlength(c) + sp


def finish(img, sigma=6.0, blur=1.1):
    img = img.filter(ImageFilter.GaussianBlur(blur))
    a = np.array(img).astype(np.float32) + np.random.normal(0, sigma, (img.height, img.width, 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGB")


# ------------------------------------------------------------------ banner
def banner():
    src = Image.open(os.path.join(ROOT, "build", "cover_2x.png")).convert("RGB")   # cover at 2x: 2520x2000
    BW, BH = 3840, 1080                                   # drawn at 2x of 1920x540
    CX0, CX1, CY0, CY1 = 548, 1260, 8, 648                # the part of the cover we keep (cover pixels)
    k = BH / ((CY1 - CY0) * 2)                            # 2x cover pixels -> 2x banner pixels
    crop = src.crop((CX0 * 2, CY0 * 2, CX1 * 2, CY1 * 2))
    cw = round(crop.width * k); crop = crop.resize((cw, BH), Image.LANCZOS)
    SX = BW - cw                                          # where the cover part starts in the banner
    s = 2 * k                                             # cover pixels -> banner 2x pixels

    def to_cover(bx, by): return ((bx - SX) / s + CX0, by / s + CY0)

    def to_banner(cx, cy): return ((cx - CX0) * s + SX, (cy - CY0) * s)

    img = Image.new("RGB", (BW, BH), INK)
    # rain that shows only inside the beams, the beams running on from the cover's part
    rain = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); rd = ImageDraw.Draw(rain)
    left_w = SX / s; n = int(3600 * (left_w + 120) * (CY1 - CY0) / (1360 * 732))
    for _ in range(n):
        cx = random.uniform(CX0 - left_w - 60, CX0 + 40); cy = random.uniform(CY0 - 60, CY1 + 10)
        L = random.uniform(18, 70)
        x0, y0 = to_banner(cx, cy); x1, y1 = to_banner(cx - L * .18, cy + L)
        rd.line([(x0, y0), (x1, y1)], fill=PAPER + (int(random.uniform(90, 230)),), width=max(1, int(random.uniform(.7, 1.6) * s)))
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
    cxg, cyg = to_cover(xx, yy)
    v = -cxg * math.sin(TH) + cyg * math.cos(TH)
    beam = np.where((v % P) < WB, 1.0, .07)
    ra = np.array(rain); ra[..., 3] = (ra[..., 3] * beam).astype(np.uint8)
    rain = Image.fromarray(ra, "RGBA"); img.paste(rain, (0, 0), rain)
    # a dark bed under the type, so it reads over the beams
    shade = Image.new("L", (BW, BH), 0)
    ImageDraw.Draw(shade).rectangle([200, 250, SX - 120, BH - 230], fill=225)
    shade = shade.filter(ImageFilter.GaussianBlur(90))
    img.paste(Image.new("RGB", (BW, BH), INK), (0, 0), shade)
    dr = ImageDraw.Draw(img, "RGBA")
    # the title: "THE" small over "LISTENING ROOM", the tagline under a red rule; all inside a 60 px (1x) margin
    MX = 120
    maxw = SX - MX - 70
    size = 300
    while True:
        f = ImageFont.truetype(FONT_T, size); sp = size * .035
        tw = spaced(f, "LISTENING ROOM", sp)
        if tw <= maxw:
            break
        size -= 2
    bb = f.getbbox("LISTENING ROOM")
    fa = ImageFont.truetype(FONT_T, int(size * .36)); asp = size * .16; ab = fa.getbbox("THE")
    fs = ImageFont.truetype(FONT_B, int(size * .17)); tsp = size * .023; tb = fs.getbbox("SOME TAPES ARE STILL RECORDING.")
    gap_the, gap_rule, gap_tag = size * .11, size * .14, size * .12
    block = (ab[3] - ab[1]) + gap_the + (bb[3] - bb[1]) + gap_rule + 8 + gap_tag + (tb[3] - tb[1])
    top = (BH - block) / 2
    tx = MX + (maxw - tw) / 2
    the_y = top - ab[1]
    title_y = top + (ab[3] - ab[1]) + gap_the - bb[1]
    rule_y = title_y + bb[3] + gap_rule
    tag_y = rule_y + 8 + gap_tag - tb[1]
    draw_spaced(dr, tx + bb[0] - ab[0], the_y, fa, "THE", asp, PAPER, (4, 6))
    the_w = spaced(fa, "THE", asp); mid = the_y + (ab[1] + ab[3]) / 2
    dr.rectangle([tx + bb[0] - ab[0] + the_w + 30, mid - 4, tx + bb[0] - ab[0] + the_w + 150, mid + 4], fill=RED)
    draw_spaced(dr, tx, title_y, f, "LISTENING ROOM", sp, PAPER, (8, 10))
    tl = spaced(fs, "SOME TAPES ARE STILL RECORDING.", tsp)
    cxm = tx + tw / 2
    dr.rectangle([cxm - 68, rule_y, cxm + 68, rule_y + 8], fill=RED)
    draw_spaced(dr, cxm - tl / 2, tag_y, fs, "SOME TAPES ARE STILL RECORDING.", tsp, PAPER + (215,))
    img = finish(img)
    img.paste(crop, (SX, 0))
    out = img.resize((1920, 540), Image.LANCZOS)
    out.save(os.path.join(OUT, "banner.png"), optimize=True)
    out.resize((960, 270), Image.LANCZOS).save(os.path.join(OUT, "banner_960.png"), optimize=True)
    print("banner title size (2x)", size, "| type from x", round(tx / 2), "to", round((tx + tw) / 2), "| cover part from x", round(SX / 2))
    return out


# ------------------------------------------------------------------ background tile
def background():
    TW, THh = 600, 550
    Pb = TW * math.sin(TH) / 2                            # stripe period that repeats across the tile (87.7 px)
    yy, xx = np.mgrid[0:THh, 0:TW].astype(np.float32)
    v = -xx * math.sin(TH) + yy * math.cos(TH)
    band = (v % Pb) < Pb * .40
    img = np.zeros((THh, TW, 3), np.float32); img[:] = INK
    img[band] = np.array(INK) * .955 + np.array(PAPER) * .045
    rain = Image.new("RGBA", (TW, THh), (0, 0, 0, 0)); rd = ImageDraw.Draw(rain)
    for _ in range(260):
        x = random.uniform(0, TW); y = random.uniform(0, THh); L = random.uniform(14, 46)
        al = int(random.uniform(40, 120))
        for ox in (-TW, 0, TW):
            for oy in (-THh, 0, THh):
                rd.line([(x + ox, y + oy), (x + ox - L * .18, y + oy + L)], fill=PAPER + (al,), width=1)
    ra = np.array(rain).astype(np.float32)
    ra[..., 3] *= np.where(band, .42, .08)
    a = ra[..., 3:4] / 255
    img = img * (1 - a) + ra[..., :3] * a
    img += np.random.normal(0, 2.2, (THh, TW, 1))
    tile = Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB")
    tile.save(os.path.join(OUT, "background_tile.png"), optimize=True)
    return tile


# ------------------------------------------------------------------ rough page preview (not for upload)
def preview(ban, tile):
    PW, PH = 1600, 1500
    page = Image.new("RGB", (PW, PH), INK)
    for y in range(0, PH, tile.height):
        for x in range(0, PW, tile.width):
            page.paste(tile, (x, y))
    col_x = (PW - 960) // 2
    dr = ImageDraw.Draw(page, "RGBA")
    dr.rectangle([col_x, 0, col_x + 960, PH], fill=INK)
    page.paste(ban.resize((960, 270), Image.LANCZOS), (col_x, 0))
    fb = ImageFont.truetype(FONT_B, 15); ft = ImageFont.truetype(FONT_T, 34)
    y = 300
    dr.text((col_x + 28, y), "THE LISTENING ROOM", font=ft, fill=PAPER)
    y += 58
    dr.rectangle([col_x + 28, y, col_x + 228, y + 40], fill=RED)
    dr.text((col_x + 58, y + 11), "Download Now", font=fb, fill=PAPER)
    dr.text((col_x + 240, y + 11), "Name your own price", font=fb, fill=PAPER + (170,))
    y += 70
    lines = ["November 1999. You produce radio documentaries, and the phone rings.",
             "The Marlow house on Lake Road has been sold. On Monday morning",
             "everything left inside goes to the dump.", "",
             "In the fall of 1991, the sisters Rose and Lily died at the lake.",
             "The paper called it grief and shame, and everyone agreed.",
             "So why did someone pay lawyers to keep it that way?", "", "FEATURES"]
    for ln in lines:
        dr.text((col_x + 28, y), ln, font=fb, fill=PAPER + (225,)); y += 24
    for k in range(18):
        w = random.randint(380, 560)
        dr.rectangle([col_x + 28, y + 6, col_x + 28 + w, y + 13], fill=PAPER + (60,)); y += 24
    shots = sorted(os.listdir(os.path.join(OUT, "screenshots")))[:4]
    sy = 300
    for name in shots:
        im = Image.open(os.path.join(OUT, "screenshots", name)).convert("RGB")
        im = im.resize((300, int(im.height * 300 / im.width)), Image.LANCZOS)
        page.paste(im, (col_x + 960 - 28 - 300, sy)); sy += im.height + 14
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    page.save(os.path.join(ROOT, "build", "itch_page_preview.png"), optimize=True)
    print("preview -> build/itch_page_preview.png")


# ------------------------------------------------------------------ Discord banner (16:9)
def discord_banner():
    """Title stacked on the left, the listener on the right, and the facts a Discord reader needs at a glance
    (free, itch.io, Windows, English/Korean). Type is large because Discord shows the picture ~550 px wide."""
    src = Image.open(os.path.join(ROOT, "build", "cover_2x.png")).convert("RGB")
    W1, H1 = 1920, 1080; S2 = 2                          # final size; the drawn part is made at 2x
    CX0, CX1, CY0, CY1 = 520, 1260, 0, 770               # the part of the cover we keep (cover pixels), lake included
    HZ = 652                                              # the waterline in the cover
    k = H1 / (CY1 - CY0)                                  # cover pixels -> final pixels
    crop = src.crop((CX0 * 2, CY0 * 2, CX1 * 2, CY1 * 2))
    cw = round((CX1 - CX0) * k); crop = crop.resize((cw, H1), Image.LANCZOS)
    SX = W1 - cw                                          # where the cover part starts (final pixels)
    BW, BH = W1 * S2, H1 * S2; s = k * S2

    def to_banner(cx, cy): return ((cx - CX0) * s + SX * S2, (cy - CY0) * s)

    img = Image.new("RGB", (BW, BH), INK)
    rain = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); rd = ImageDraw.Draw(rain)
    left_w = SX / k; n = int(3600 * (left_w + 120) * (HZ + 80 - CY0) / (1360 * 732))
    for _ in range(n):
        cx = random.uniform(CX0 - left_w - 60, CX0 + 40); cy = random.uniform(CY0 - 60, HZ + 20)
        L = random.uniform(18, 70)
        x0, y0 = to_banner(cx, cy); x1, y1 = to_banner(cx - L * .18, cy + L)
        rd.line([(x0, y0), (x1, y1)], fill=PAPER + (int(random.uniform(90, 230)),), width=max(1, int(random.uniform(.7, 1.6) * s)))
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
    cxg = (xx - SX * S2) / s + CX0; cyg = yy / s + CY0
    v = -cxg * math.sin(TH) + cyg * math.cos(TH)
    beam = np.where((v % P) < WB, 1.0, .07)
    ra = np.array(rain); ra[..., 3] = (ra[..., 3] * beam).astype(np.uint8)
    rain = Image.fromarray(ra, "RGBA"); img.paste(rain, (0, 0), rain)
    # the lake carries on to the left: light along the waterline, ripple cuts, rain rings
    dr = ImageDraw.Draw(img, "RGBA")
    for _ in range(int(34 * left_w / 1260) + 6):
        cx = random.uniform(CX0 - left_w, CX0 + 10); L = random.uniform(20, 140)
        a0, b0 = to_banner(cx, HZ + random.uniform(-1, 2)); a1, b1 = to_banner(cx + L, HZ + random.uniform(-1, 2))
        dr.line([(a0, b0), (a1, b1)], fill=PAPER + (int(random.uniform(120, 255)),), width=int(random.uniform(1, 3) * s))
    for _ in range(int(520 * left_w / 1260 * (CY1 - HZ) / (1000 - HZ))):
        cy = random.uniform(HZ + 8, CY1); t = (cy - HZ) / (1000 - HZ)
        cx = random.uniform(CX0 - left_w - 40, CX0); L = random.uniform(14, 90) * (.5 + t); th = random.uniform(.8, 2.8) * (.4 + t)
        al = int(random.uniform(50, 210) * (1 - t * .7))
        pts = [to_banner(cx, cy), to_banner(cx + L * .5, cy - th * .6), to_banner(cx + L, cy), to_banner(cx + L * .5, cy + th * .4)]
        dr.polygon(pts, fill=PAPER + (al,))
    for _ in range(int(40 * left_w / 1260)):
        cx = random.uniform(CX0 - left_w, CX0); cy = random.uniform(HZ + 6, CY1)
        a0, b0 = to_banner(cx - 9, cy - 2.5); a1, b1 = to_banner(cx + 9, cy + 2.5)
        dr.arc([a0, b0, a1, b1], 0, 360, fill=PAPER + (int(random.uniform(30, 90)),), width=S2)
    MX, MY = 96 * S2, 84 * S2                             # safe margin for the type
    tw_max = SX * S2 - MX - 64 * S2
    WL = HZ * s                                           # the waterline in the drawn canvas
    shade = Image.new("L", (BW, BH), 0)
    ImageDraw.Draw(shade).rectangle([MX - 60, MY, SX * S2 - 40, WL - 70 * S2], fill=225)
    shade = shade.filter(ImageFilter.GaussianBlur(110))
    img.paste(Image.new("RGB", (BW, BH), INK), (0, 0), shade)
    dr = ImageDraw.Draw(img, "RGBA")
    size = 500
    while True:
        f = ImageFont.truetype(FONT_T, size); sp = size * .03
        if spaced(f, "LISTENING", sp) <= tw_max:
            break
        size -= 2
    bL = f.getbbox("LISTENING"); bR = f.getbbox("ROOM")
    fa = ImageFont.truetype(FONT_T, int(size * .40)); asp = size * .18; ab = fa.getbbox("THE")
    fs = ImageFont.truetype(FONT_B, int(size * .17)); tsp = size * .02
    tag = "SOME TAPES ARE STILL RECORDING."
    while spaced(fs, tag, tsp) > tw_max:
        fs = ImageFont.truetype(FONT_B, fs.size - 2)
    tb = fs.getbbox(tag)
    x0 = MX
    y = MY + 40 * S2
    draw_spaced(dr, x0 + bL[0] - ab[0], y - ab[1], fa, "THE", asp, PAPER, (5, 7))
    the_w = spaced(fa, "THE", asp); mid = y + (ab[3] - ab[1]) / 2
    dr.rectangle([x0 + the_w + 40, mid - 5, x0 + the_w + 200, mid + 5], fill=RED)
    y += (ab[3] - ab[1]) + size * .16
    draw_spaced(dr, x0, y - bL[1], f, "LISTENING", sp, PAPER, (10, 13))
    y += (bL[3] - bL[1]) + size * .14
    draw_spaced(dr, x0, y - bR[1], f, "ROOM", sp, PAPER, (10, 13))
    y += (bR[3] - bR[1]) + size * .2
    dr.rectangle([x0, y, x0 + 150, y + 10], fill=RED)
    y += 10 + size * .12
    draw_spaced(dr, x0, y - tb[1], fs, tag, tsp, PAPER + (220,))
    title_bottom = y + tb[3] - tb[1]
    # the facts, above the waterline: FREE ON ITCH.IO, then platform and languages (Korean in Nanum)
    fi = ImageFont.truetype(FONT_B, int(size * .27)); fk = ImageFont.truetype(os.path.join(ROOT, "godot", "fonts", "NanumGothicCoding-Bold.ttf"), int(size * .245))
    fl = ImageFont.truetype(FONT_B, int(size * .21))
    line2 = [("WINDOWS · ENGLISH / ", fl), ("한국어", fk)]
    l2h = max(fl.getbbox("WINDOWS")[3], fk.getbbox("한국어")[3])
    yb = WL - 64 * S2 - l2h
    xx_ = x0
    for txt, ft in line2:
        dr.text((xx_, yb + (l2h - ft.getbbox(txt)[3])), txt, font=ft, fill=PAPER + (225,))
        xx_ += ft.getlength(txt)
    ib = fi.getbbox("FREE ON ITCH.IO")
    yi = yb - 22 * S2 - ib[3]
    dr.text((x0, yi), "FREE", font=fi, fill=RED)
    dr.text((x0 + fi.getlength("FREE "), yi), "ON ITCH.IO", font=fi, fill=PAPER)
    img = finish(img).resize((W1, H1), Image.LANCZOS)
    # the cover part fades in over its first 90 px, so the drawn rain and lake run into it without a seam
    ramp = np.tile(np.clip(np.arange(cw, dtype=np.float32) / 90, 0, 1), (H1, 1))
    img.paste(crop, (SX, 0), Image.fromarray((ramp * 255).astype(np.uint8), "L"))
    out_dir = os.path.join(ROOT, "release", "discord"); os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "discord_banner.png"), optimize=True)
    print("discord banner: title size (2x)", size, "| title right", round((x0 + spaced(f, "LISTENING", sp)) / S2),
          "| title bottom", round(title_bottom / S2), "| facts top", round((yi + ib[1]) / S2), "| waterline", round(WL / S2), "| cover part from", SX)


if __name__ == "__main__":
    b = banner()
    t = background()
    preview(b, t)
    discord_banner()

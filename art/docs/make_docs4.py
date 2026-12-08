"""Chapters 4 and 5 documents, typeset: d_bus_stub, d_almanac, d_body_shop, d_obit, d_county_report.
Same helpers and paper as make_docs3 (ink #0d0c0b on paper #efe9d8; one red at most per page).
Run from the repo root: python3 -I art/docs/make_docs4.py"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_docs3 import (page, ink_onto, save, catmull, _mesh_warp, Typer, LIB_SERIF, LIB_SERIF_B, LIB_SERIF_I, MONO,
                        COURIER, INK, PAPER, OUT)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

RED = (200, 20, 30)

def ragged(W, H, seed, step=26, amp=8):
    rng = random.Random(seed); m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m); poly = []
    for x in range(0, W + 1, step): poly.append((x, rng.randint(0, amp)))
    for y in range(0, H + 1, step): poly.append((W - rng.randint(0, amp), y))
    for x in range(W, -1, -step): poly.append((x, H - rng.randint(0, amp)))
    for y in range(H, -1, -step): poly.append((rng.randint(0, amp), y))
    dm.polygon(poly, fill=255); return m

def handled(L, W, H, seed, n=20, specks=110):
    rng = random.Random(seed); d = ImageDraw.Draw(L)
    for _ in range(n):
        x1, y1 = rng.uniform(0, W), rng.uniform(0, H); a = rng.uniform(1.1, 2.0); ln = rng.uniform(30, 180)
        d.line([(x1, y1), (x1 + ln * math.cos(a), y1 + ln * math.sin(a))], fill=rng.randint(40, 100), width=1)
    for _ in range(specks):
        x1, y1 = rng.uniform(0, W), rng.uniform(0, H); r = rng.choice([.5, .7, 1, 1.4])
        d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=rng.randint(60, 160))

# ------------------------------------------------------------------ bus ticket, unpunched, folded in four (fare: northern Minnesota to Dayton)
def bus_stub():
    W, H = 560, 300
    im = Image.new("RGB", (W, H), (232, 224, 200)); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fh = ImageFont.truetype(LIB_SERIF_B, 28); fm = ImageFont.truetype(MONO, 18); fs = ImageFont.truetype(MONO, 13)
    d.rectangle([14, 14, W - 14, H - 14], outline=255, width=2)
    d.text((34, 28), "LAKESHORE BUS LINES", font=fh, fill=255)
    d.text((36, 64), "PASSENGER TICKET  ·  NOT TRANSFERABLE", font=fs, fill=255)
    d.line([(30, 86), (W - 150, 86)], fill=255, width=1)
    rows = [("PASSENGER", "R. MARLOW"), ("DEPART", "SAT OCT 26  9:15 PM"), ("FROM", "RIDGEWAY DEPOT"), ("TO", "DAYTON, OH"), ("FARE", "$96.00  PAID")]
    for k, (a, b) in enumerate(rows):
        d.text((36, 100 + k * 32), a, font=fs, fill=200); d.text((150, 96 + k * 32), b, font=fm, fill=255)
    f["passenger"] = (146, 94, 260, 28); f["depart"] = (146, 126, 300, 28); f["to"] = (146, 190, 260, 28)
    # the stub side: perforation and the empty punch circle
    for y in range(20, H - 20, 9): d.ellipse([W - 140, y, W - 136, y + 4], fill=255)
    for yy, word in ((40, "DRIVER"), (58, "PUNCH")):     # intercity buses had drivers, not conductors
        d.text((W - 80 - d.textlength(word, font=fs) / 2, yy), word, font=fs, fill=255)
    d.ellipse([W - 110, 96, W - 50, 156], outline=255, width=2)
    d.text((W - 116, 166), "No. 0417", font=fs, fill=255)
    f["punch"] = (W - 116, 90, 74, 74)
    handled(L, W, H, 26, 10, 60)
    # fold creases (folded in four, kept in a jacket pocket eight years)
    sh = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sh)
    ds.line([(W // 2, 0), (W // 2 + 6, H)], fill=120, width=5); ds.line([(0, H // 2), (W, H // 2 - 4)], fill=120, width=5)
    sh = sh.filter(ImageFilter.GaussianBlur(2))
    im = Image.composite(Image.new("RGB", (W, H), (200, 192, 170)), im, sh)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.35)))
    im = im.convert("RGBA"); im.putalpha(ragged(W, H, 5, 30, 4))
    save("d_bus_stub", im, f)

# ------------------------------------------------------------------ almanac page, pinned to a beam
def almanac():
    W, H = 470, 640
    im = Image.new("RGB", (W, H), (222, 208, 176)); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fh = ImageFont.truetype(LIB_SERIF_B, 24); fb = ImageFont.truetype(LIB_SERIF, 15); fbb = ImageFont.truetype(LIB_SERIF_B, 15); fi = ImageFont.truetype(LIB_SERIF_I, 13)
    d.text((30, 26), "OCTOBER 1991", font=fh, fill=255)
    d.text((30, 58), "Lake Country Almanac  ·  Northern edition", font=fi, fill=255)
    d.line([(26, 82), (W - 26, 82)], fill=255, width=2)
    d.text((30, 92), "DAY", font=fbb, fill=255); d.text((120, 92), "SUNSET", font=fbb, fill=255); d.text((240, 92), "MOONRISE", font=fbb, fill=255); d.text((360, 92), "MOON", font=fbb, fill=255)
    # Lake County, Minnesota, local clock time (USNO): full moon Wed Oct 23; clocks go back at 2 a.m. Sun Oct 27
    rows = [("Tu 22", "6:07", "5:20 PM", ""), ("We 23", "6:06", "5:48 PM", "full"), ("Th 24", "6:04", "6:23 PM", ""), ("Fr 25", "6:02", "7:08 PM", ""),
            ("Sa 26", "6:01", "8:05 PM", "waning"), ("Su 27", "4:59*", "8:12 PM", ""), ("Mo 28", "4:57", "9:27 PM", "")]
    y = 122
    for k, r in enumerate(rows):
        fnt = fbb if r[0] == "Sa 26" else fb
        for x, t in zip((30, 120, 240, 360), r): d.text((x, y + k * 30), t, font=fnt, fill=255)
        if r[0] == "Sa 26": f["moonrise"] = (234, y + k * 30 - 4, 110, 28); f["sat26"] = (26, y + k * 30 - 4, 420, 28)
    d.line([(26, y + 7 * 30 + 6), (W - 26, y + 7 * 30 + 6)], fill=255, width=1)
    notes = ["Hunter's Moon past full. Frost likely", "in low ground after midnight. Calm", "water at moonrise; wind from the NW", "toward morning.",
             "* Clocks go back one hour, 2 a.m. Sunday.", "",
             "\"A late moon is a lantern for those", "who have already gone out.\""]
    for k, ln in enumerate(notes): d.text((30, y + 7 * 30 + 20 + k * 24), ln, font=fi if k >= 6 else fb, fill=255)
    handled(L, W, H, 91, 14, 90)
    # brown edges and a drawing-pin hole at the top
    edge = Image.new("L", (W, H), 0); de = ImageDraw.Draw(edge); de.rectangle([0, 0, W, H], outline=255, width=26)
    edge = edge.filter(ImageFilter.GaussianBlur(14))
    im = Image.composite(Image.new("RGB", (W, H), (170, 140, 96)), im, edge.point(lambda v: v * 2 // 3))
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.35)), (34, 28, 22))
    dd = ImageDraw.Draw(im); dd.ellipse([W // 2 - 6, 8, W // 2 + 6, 20], fill=(30, 26, 22))
    im = _mesh_warp(im, 5, 6, 3)
    im = im.convert("RGBA"); im.putalpha(_mesh_warp(ragged(W, H, 12, 24, 10), 5, 6, 3))
    save("d_almanac", im, f)

# ------------------------------------------------------------------ body-shop receipt, carbon copy
def body_shop():
    W, H = 520, 680
    im = page(W, H, 61); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fh = ImageFont.truetype(LIB_SERIF_B, 30); fs = ImageFont.truetype(LIB_SERIF, 14); fl = ImageFont.truetype(MONO, 13)
    d.text((34, 30), "DALE'S AUTO BODY", font=fh, fill=255)
    d.text((36, 68), "Collision · Paint · Glass   ·   Co. Rd. 9, Ridgeway   ·   555-0130", font=fs, fill=255)
    d.line([(30, 92), (W - 30, 92)], fill=255, width=2)
    for k, lab in enumerate(["DATE", "CUSTOMER", "VEHICLE"]):
        d.text((36, 110 + k * 40), lab, font=fl, fill=200); d.line([(130, 130 + k * 40), (W - 40, 130 + k * 40)], fill=150, width=1)
    # handwritten entries (ballpoint, Dale's block capitals)
    hand = Image.new("L", (W, H), 0); dh = ImageDraw.Draw(hand); fhd = ImageFont.truetype(LIB_SERIF_I, 22)
    dh.text((140, 104), "10 / 21 / 91", font=fhd, fill=230); f["date"] = (136, 100, 200, 30)
    dh.text((140, 144), "H. HALE", font=fhd, fill=230); f["customer"] = (136, 140, 160, 30)
    dh.text((140, 184), "89 Ford Escort  (white)", font=fhd, fill=230); f["vehicle"] = (136, 180, 300, 30)
    d.rectangle([30, 236, W - 30, 520], outline=255, width=1)
    d.text((40, 244), "DESCRIPTION OF WORK", font=fl, fill=255); d.text((W - 120, 244), "AMOUNT", font=fl, fill=255)
    d.line([(30, 264), (W - 30, 264)], fill=255, width=1); d.line([(W - 130, 236), (W - 130, 520)], fill=255, width=1)
    lines = [("Front fender, R, straighten + fill", "118.00"), ("Headlight assembly, RIGHT, replace", "164.00"), ("Grille, clean / reseat", "20.00"), ("Paint touch-up, white", "110.00")]
    for k, (a, b) in enumerate(lines):
        dh.text((44, 276 + k * 40), a, font=ImageFont.truetype(LIB_SERIF_I, 19), fill=230); dh.text((W - 116, 276 + k * 40), b, font=ImageFont.truetype(LIB_SERIF_I, 19), fill=230)
        if "RIGHT" in a: f["headlight"] = (40, 272 + k * 40, 330, 30)
    d.text((W - 230, 534), "TOTAL", font=fl, fill=255); dh.text((W - 116, 528), "412.00", font=fhd, fill=230); f["total"] = (W - 236, 524, 210, 34)
    d.text((40, 590), "Rec'd by: ____________", font=fl, fill=255); dh.text((150, 578), "Dale", font=fhd, fill=210)
    handled(L, W, H, 63, 12, 90)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.35)))
    im = ink_onto(im, hand.filter(ImageFilter.GaussianBlur(.5)), (30, 40, 90))        # blue ballpoint
    # the PAID IN FULL / CASH stamp, the one red
    st = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(st); fst = ImageFont.truetype(LIB_SERIF_B, 26)
    bx, by = 250, 600
    ds.rectangle([bx, by, bx + 230, by + 58], outline=255, width=3)
    ds.text((bx + 12, by + 4), "PAID IN FULL", font=fst, fill=255); ds.text((bx + 72, by + 32), "— CASH —", font=ImageFont.truetype(MONO, 16), fill=255)
    st = st.rotate(5, center=(bx + 115, by + 29), resample=Image.BICUBIC)
    st = ImageChops.multiply(st, Image.effect_noise((W, H), 60).point(lambda v: 255 if v > 95 else 90))
    im = ink_onto(im, st.filter(ImageFilter.GaussianBlur(.5)), RED)
    f["cash_hale"] = (bx - 6, by - 10, 244, 78)
    save("d_body_shop", im, f)

# ------------------------------------------------------------------ obituary clipping, kept folded
def obit():
    W, H = 420, 560
    im = Image.new("RGB", (W, H), (226, 220, 202)); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fm = ImageFont.truetype(LIB_SERIF_B, 13); fh = ImageFont.truetype(LIB_SERIF_B, 27); fb = ImageFont.truetype(LIB_SERIF, 16)
    d.text((26, 24), "COUNTY COURIER · TUESDAY, OCT. 22, 1991 · PAGE 4", font=fm, fill=255)
    d.line([(22, 46), (W - 22, 46)], fill=255, width=2)
    for k, ln in enumerate(["Custodian, 54, killed", "on County Road 9"]): d.text((26, 58 + k * 34), ln, font=fh, fill=255)
    body = ["RIDGEWAY. Walter Kemp, 54, a", "custodian at Ridge Elementary for", "twenty-two years, was killed Friday", "night while riding his bicycle on", "County Road 9 near Lake Road.", "",
            "Sheriff's deputies are asking for", "any information about the driver.", "", "Mr. Kemp is survived by a", "daughter, June. Services will be", "held Saturday at St. Brendan's."]
    for k, ln in enumerate(body): d.text((26, 140 + k * 26), ln, font=fb, fill=255)
    f["road"] = (22, 214, 300, 54); f["driver"] = (22, 290, 340, 52); f["june"] = (22, 368, 330, 52)
    handled(L, W, H, 71, 8, 70)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.3)), (30, 28, 26))
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).line([(0, H // 2), (W, H // 2 + 6)], fill=130, width=6)
    im = Image.composite(Image.new("RGB", (W, H), (190, 184, 168)), im, sh.filter(ImageFilter.GaussianBlur(2.4)))
    im = im.convert("RGBA"); im.putalpha(ragged(W, H, 21))
    save("d_obit", im, f)

# ------------------------------------------------------------------ county incident report (Dana's photocopy)
def county_report():
    W, H = 640, 820
    im = page(W, H, 81); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); f = {}
    fh = ImageFont.truetype(LIB_SERIF_B, 21); fs = ImageFont.truetype(LIB_SERIF, 13)
    t = "COUNTY SHERIFF'S DEPARTMENT"; d.text(((W - d.textlength(t, font=fh)) / 2, 40), t, font=fh, fill=255)
    t = "INCIDENT REPORT  ·  No. 91-1042"; d.text(((W - d.textlength(t, font=fh)) / 2, 68), t, font=fh, fill=255)
    d.line([(50, 100), (W - 50, 100)], fill=255, width=2)
    T = Typer(L, 18, (), seed=14, darkness=(190, 255))
    rows = [("NATURE", "Fatal collision, vehicle / bicycle"), ("LOCATION", "County Road 9 near Lake Road"), ("DATE/TIME", "Fri 10/18/91  approx. 23:15"),
            ("VICTIM", "Walter Kemp, 54, Ridgeway"), ("DISCOVERED", "10/19/91 05:02, milk truck driver")]
    y = 140
    for k, (a, b) in enumerate(rows):
        d.text((60, y + k * 34 - 14), a, font=fs, fill=200); T.type(190, y + k * 34, b)
    f["road"] = (186, y + 34 - 22, 400, 30); f["time"] = (186, y + 68 - 22, 360, 30)
    y = 330
    d.text((60, y - 14), "EVIDENCE RECOVERED", font=fs, fill=200)
    ev = ["1. Fragments of a RIGHT headlight lens,", "   clear, Ford pattern.", "2. White paint transfer on bicycle frame.", "3. Tire marks, northbound, no braking."]
    for k, ln in enumerate(ev): T.type(80, y + 20 + k * 30, ln)
    f["lens"] = (76, y + 20 - 22, 470, 60); f["paint"] = (76, y + 20 + 60 - 22, 470, 30)
    y = 500
    d.text((60, y - 14), "VEHICLE", font=fs, fill=200); T.type(190, y, "Not identified.")
    d.text((60, y + 40 - 14), "STATUS", font=fs, fill=200); T.type(190, y + 40, "OPEN")
    f["status"] = (186, y + 40 - 22, 120, 30)
    d.text((60, 600), "Reporting deputy:  R. Sauer  #114", font=fs, fill=255)
    # photocopy: grey toner haze along the edge, a staple shadow, Dana's pencil tick in the margin
    handled(L, W, H, 83, 24, 200)
    haze = Image.new("L", (W, H), 0); ImageDraw.Draw(haze).rectangle([0, 0, W, H], outline=150, width=30)
    L = ImageChops.lighter(L, haze.filter(ImageFilter.GaussianBlur(18)))
    dd = ImageDraw.Draw(L); dd.line([(30, 30), (54, 26)], fill=255, width=3)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.4)), (24, 22, 22))
    p = Image.new("L", (W, H), 0); dp = ImageDraw.Draw(p)
    dp.line([(40, y + 4), (50, y + 14), (66, y - 10)], fill=200, width=3)
    im = ink_onto(im, p, (90, 86, 80))
    save("d_county_report", im, f)

if __name__ == "__main__":
    bus_stub(); almanac(); body_shop(); obit(); county_report()
    print("ok")

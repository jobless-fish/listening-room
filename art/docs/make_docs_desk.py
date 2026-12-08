"""Chapter 1 desk papers, typeset: Dana's box on the coffee table.
  d_series_1976  County Courier clipping, Thu March 4 1976, THE WIDOW HALE part 2 (older, yellower newsprint)
  d_story_1991   County Courier clipping, Thu Oct 31 1991, A Family's Grief
  d_blotter      Sheriff's daily log, Sat Oct 26 1991, page 14 (a photocopy)
The words come from godot/data/slice01.json (the same lines the desk compares), so text and picture never drift.
Rendered at 2x; godot/data/docs3.json gets {size, scale, fields{field:[x,y,w,h]}, lines{head|b<i>:[x,y,w,h]}}
per doc in image pixels ("lines" covers every block, so the desk can translate the line under the pointer).
Same helpers and paper as make_docs3/4 (ink #0d0c0b on paper #efe9d8; no red: the desk paints its own marks).
Run from the repo root: python3 -I art/docs/make_docs_desk.py"""
import os, sys, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_docs3 import page, ink_onto, Typer, LIB_SERIF, LIB_SERIF_B, LIB_SERIF_I, COURIER, OUT, ROOT
from make_docs4 import ragged, handled
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

S = 2                      # render scale: the desk shows these at about half size
SLICE = os.path.join(ROOT, "godot", "data", "slice01.json")
META = os.path.join(ROOT, "godot", "data", "docs3.json")

def F(path, size):
    return ImageFont.truetype(path, int(size * S))

def curly(text):
    """typeset quotes: \"x\" -> “x”, it's -> it’s"""
    out = ""; opened = False
    for i, ch in enumerate(text):
        if ch == '"':
            out += "”" if opened else "“"; opened = not opened
        elif ch == "'":
            out += "’" if i > 0 and text[i - 1].isalnum() else "‘"
        else:
            out += ch
    return out

def wrap(d, text, font, width):
    words = text.split(" "); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or cur == "":
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def justify(d, x, y, line, font, width, last=False):
    words = line.split(" ")
    if last or len(words) < 2:
        d.text((x, y), line, font=font, fill=255); return
    total = sum(d.textlength(w, font=font) for w in words)
    gap = (width - total) / (len(words) - 1)
    if gap > d.textlength("  ", font=font) * 1.6:      # a short line: don't stretch it into a ladder
        d.text((x, y), line, font=font, fill=255); return
    cx = x
    for w in words:
        d.text((cx, y), w, font=font, fill=255); cx += d.textlength(w, font=font) + gap

def show_through(L, W, H, seed, x0, x1, y0, y1, lh):
    """the other side of the newsprint: faint mirrored lines of type"""
    rng = random.Random(seed); d = ImageDraw.Draw(L)
    y = y0
    while y < y1:
        if rng.random() > 0.12:
            a = x0 + rng.uniform(0, 6 * S); b = x1 - (rng.uniform(0, 90 * S) if rng.random() < 0.2 else rng.uniform(0, 6 * S))
            x = a
            while x < b:
                wl = rng.uniform(14, 52) * S
                d.rectangle([x, y, min(x + wl, b), y + 5 * S], fill=rng.randint(6, 10))
                x += wl + 5 * S
        y += lh

def clipping(doc_id, blocks, masthead, headline, deck, byline, seed, W=380, yellow=(233, 222, 192), cont=None):
    W = W * S; M = 24 * S; CW = W - 2 * M
    fm = F(LIB_SERIF_B, 10.5); fh = F(LIB_SERIF_B, 31); fd = F(LIB_SERIF_I, 15.5); fby = F(LIB_SERIF_B, 10.5)
    fb = F(LIB_SERIF, 15.5); fdrop = F(LIB_SERIF_B, 40); fi = F(LIB_SERIF_I, 12)
    probe = ImageDraw.Draw(Image.new("L", (10, 10)))
    LH = int(21.5 * S)
    # lay out first, to know the height
    headline = curly(headline)
    hl = wrap(probe, headline, fh, CW); dl = wrap(probe, deck, fd, CW)
    y = 24 * S + 16 * S + 8 * S                         # masthead + rule
    y_head = y; y += len(hl) * 36 * S + 4 * S
    y_deck = y; y += len(dl) * 21 * S + 10 * S
    y_by = y; y += 30 * S
    drop_w = probe.textlength(blocks[0]["text"][0], font=fdrop) + 6 * S
    paras = []
    for k, b in enumerate(blocks):
        text = curly(b["text"])
        if k == 0:
            first = wrap(probe, text[1:], fb, CW - drop_w)
            # the first two lines sit beside the drop cap, the rest run full width
            head = first[:2]; rest = " ".join(first[2:])
            lines = [(drop_w, l) for l in head] + [(0, l) for l in wrap(probe, rest, fb, CW)] if rest else [(drop_w, l) for l in head]
        else:
            lines = [(0, l) for l in wrap(probe, text, fb, CW)]
        paras.append((b, lines, y))
        y += len(lines) * LH + 7 * S
    if cont:
        y_cont = y + 2 * S; y += 26 * S
    H = y + 22 * S

    im = page(W, H, seed)
    im = Image.composite(Image.new("RGB", (W, H), yellow), im, Image.new("L", (W, H), 150))
    L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); fields = {}; lines_r = {"head": (M - 6 * S, 18 * S, CW + 12 * S, y_by + 24 * S - 18 * S)}
    st = Image.new("L", (W, H), 0)
    show_through(st, W, H, seed + 1, M, W - M, y_by + 6 * S, H - 20 * S, LH)
    L = ImageChops.lighter(L, st.filter(ImageFilter.GaussianBlur(1.2 * S))); d = ImageDraw.Draw(L)
    t = masthead; d.text(((W - d.textlength(t, font=fm)) / 2, 24 * S), t, font=fm, fill=235)
    d.line([(M, 24 * S + 16 * S), (W - M, 24 * S + 16 * S)], fill=255, width=2 * S)
    d.line([(M, 24 * S + 19 * S), (W - M, 24 * S + 19 * S)], fill=255, width=S)
    for k, l in enumerate(hl): d.text((M, y_head + k * 36 * S), l, font=fh, fill=255)
    for k, l in enumerate(dl): d.text((M, y_deck + k * 21 * S), l, font=fd, fill=240)
    d.text((M, y_by), byline, font=fby, fill=235)
    d.line([(M, y_by + 20 * S), (M + 46 * S, y_by + 20 * S)], fill=200, width=S)
    for k, (b, lines, py) in enumerate(paras):
        if k == 0:
            d.text((M, py - 6 * S), curly(b["text"])[0], font=fdrop, fill=255)
        for j, (dx, l) in enumerate(lines):
            justify(d, M + dx, py + j * LH, l, fb, CW - dx, last=(j == len(lines) - 1))
        lines_r["b%d" % k] = (M - 6 * S, py - 3 * S, CW + 12 * S, len(lines) * LH + 4 * S)
        if b.get("field"):
            fields[b["field"]] = lines_r["b%d" % k]
    if cont:
        d.text((W - M - d.textlength(cont, font=fi), y_cont), cont, font=fi, fill=230)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.35 * S)), (30, 28, 26))
    # age: a darker rim and a fold across the middle
    rim = Image.new("L", (W, H), 0); ImageDraw.Draw(rim).rectangle([0, 0, W, H], outline=90, width=26 * S)
    im = ink_onto(im, rim.filter(ImageFilter.GaussianBlur(14 * S)), (150, 120, 70))
    fold = Image.new("L", (W, H), 0); fy = int(H * 0.52)
    ImageDraw.Draw(fold).line([(0, fy), (W, fy + 3 * S)], fill=60, width=2 * S)
    im = ink_onto(im, fold.filter(ImageFilter.GaussianBlur(1.5 * S)), (120, 105, 80))
    im = im.convert("RGBA"); im.putalpha(ragged(W, H, seed + 2, step=22 * S, amp=5 * S))
    return im, fields, lines_r

def blotter(doc_id, blocks, seed=91):
    W = 440 * S; M = 30 * S
    probe = ImageDraw.Draw(Image.new("L", (10, 10)))
    fh = F(LIB_SERIF_B, 17); fs = F(LIB_SERIF, 10.5); fsb = F(LIB_SERIF_B, 10.5)
    TS = 14.5
    col_t = M + 8 * S; col_e = M + 74 * S; EW = W - M - 10 * S - col_e
    typer_probe = ImageFont.truetype(COURIER, int(TS * S)); pitch = typer_probe.getlength("M")
    per_line = int(EW // pitch)
    rows = []; y = 164 * S; LH = int(21 * S)
    for b in blocks:
        t = b["text"]; tm, _, rest = t.partition(" — ")
        lines = []; cur = ""
        for w in rest.split(" "):
            nt = (cur + " " + w).strip()
            if len(nt) <= per_line or cur == "": cur = nt
            else: lines.append(cur); cur = w
        if cur: lines.append(cur)
        rows.append((b, tm, lines, y)); y += len(lines) * LH + 12 * S
    y_end = y + 10 * S
    blank = 1                                              # the rest of the page: ruled, empty
    H = y_end + blank * 34 * S + 70 * S

    im = page(W, H, seed); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); fields = {}; lines_r = {"head": (M, 24 * S, W - 2 * M, 124 * S)}
    t = "COUNTY SHERIFF'S DEPARTMENT"; d.text(((W - d.textlength(t, font=fh)) / 2, 30 * S), t, font=fh, fill=255)
    t = "DAILY LOG  ·  DISPATCH"; d.text(((W - d.textlength(t, font=fsb)) / 2, 56 * S), t, font=fsb, fill=230)
    d.line([(M, 78 * S), (W - M, 78 * S)], fill=255, width=2 * S)
    d.text((M, 92 * S), "DATE", font=fs, fill=200); d.text((W - M - 80 * S, 92 * S), "PAGE", font=fs, fill=200)
    T = Typer(L, int(TS * S), (), seed=seed, darkness=(185, 255))
    T.type(M + 40 * S, 104 * S, "Sat 10/26/91")
    T.type(W - M - 44 * S, 104 * S, "14")
    d.line([(M + 38 * S, 108 * S), (M + 170 * S, 108 * S)], fill=150, width=S)
    d.line([(W - M - 46 * S, 108 * S), (W - M, 108 * S)], fill=150, width=S)
    # column heads and rules
    d.rectangle([M, 124 * S, W - M, 144 * S], outline=230, width=S)
    d.text((col_t, 128 * S), "TIME", font=fsb, fill=230); d.text((col_e, 128 * S), "ENTRY / DISPOSITION", font=fsb, fill=230)
    d.line([(col_e - 8 * S, 124 * S), (col_e - 8 * S, H - 50 * S)], fill=170, width=S)
    d.line([(M, 124 * S), (M, H - 50 * S)], fill=170, width=S); d.line([(W - M, 124 * S), (W - M, H - 50 * S)], fill=170, width=S)
    for k, (b, tm, lines, ry) in enumerate(rows):
        lines_r["b%d" % k] = (M + 3 * S, ry - 17 * S, W - 2 * M - 6 * S, len(lines) * LH + 6 * S)
        T.type(col_t, ry, tm)
        for j, l in enumerate(lines):
            T.type(col_e, ry + j * LH, l)
        d.line([(M, ry + (len(lines) - 1) * LH + 8 * S), (W - M, ry + (len(lines) - 1) * LH + 8 * S)], fill=120, width=S)
        if b.get("field"):
            fields[b["field"]] = (M + 3 * S, ry - 17 * S, W - 2 * M - 6 * S, len(lines) * LH + 6 * S)
    for k in range(blank):
        yy = y_end + (k + 1) * 34 * S
        d.line([(M, yy), (W - M, yy)], fill=120, width=S)
    d.line([(M, H - 50 * S), (W - M, H - 50 * S)], fill=170, width=S)
    d.text((M, H - 40 * S), "Desk officer:  ____________", font=fs, fill=200)
    # photocopy: toner haze at the edges, a hair and specks, a staple shadow at the corner
    handled(L, W, H, seed + 3, 18, 260)
    haze = Image.new("L", (W, H), 0); ImageDraw.Draw(haze).rectangle([0, 0, W, H], outline=150, width=34 * S)
    L = ImageChops.lighter(L, haze.filter(ImageFilter.GaussianBlur(20 * S)))
    dd = ImageDraw.Draw(L); dd.line([(22 * S, 24 * S), (52 * S, 19 * S)], fill=255, width=3 * S)
    im = ink_onto(im, L.filter(ImageFilter.GaussianBlur(.45 * S)), (24, 22, 22))
    im = Image.composite(Image.new("RGB", (W, H), (226, 224, 218)), im, Image.new("L", (W, H), 70))   # copier paper: cooler, flatter
    return im.convert("RGBA"), fields, lines_r

def main():
    sl = json.load(open(SLICE, encoding="utf-8"))
    docs = {d["id"]: d for d in sl["docs"]}
    meta = json.load(open(META, encoding="utf-8"))
    out = {}
    im, f, ln = clipping("d_series_1976", docs["d_series_1976"]["blocks"],
                     "COUNTY COURIER  ·  THURSDAY, MARCH 4, 1976  ·  PAGE 3",
                     "THE WIDOW HALE", "Part Two: a quiet house on the lake",
                     "BY PETE LUND, COURIER STAFF", 1976, yellow=(228, 212, 172), cont="See HALE, Page 8")
    out["d_series_1976"] = (im, f, ln)
    im, f, ln = clipping("d_story_1991", docs["d_story_1991"]["blocks"],
                     "COUNTY COURIER  ·  THURSDAY, OCTOBER 31, 1991  ·  PAGE 1",
                     "A Family's Grief", "Sisters found in lake behind family home",
                     "BY PETE LUND, COURIER STAFF", 1991, yellow=(236, 229, 208))
    out["d_story_1991"] = (im, f, ln)
    im, f, ln = blotter("d_blotter", docs["d_blotter"]["blocks"])
    out["d_blotter"] = (im, f, ln)
    for k, (im, f, ln) in out.items():
        im.save(os.path.join(OUT, k + ".png"), optimize=True)
        meta[k] = {"size": list(im.size), "scale": S, "fields": {n: [int(v) for v in r] for n, r in f.items()},
                   "lines": {n: [int(v) for v in r] for n, r in ln.items()}}
        print(k, im.size, meta[k]["fields"])
    json.dump(meta, open(META, "w"), indent=1)

if __name__ == "__main__":
    main()

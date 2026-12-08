# Flat-ink inserts in the poster style: big black masses, paper light, a few pen lines, one accent.
#   cu_c15_white_car   P11 - the white car on the county road, 1991 (broken headlight, the ditch)
#   cu_c16_porch_door  ch5 dusk - the door opens; Helen small in the slab of porch light, a long shadow
#   cu_c17_two_chairs  ch5 - two empty chairs under the study lamp, the recorder on one seat
# Run from the project root: python3 -I art/scenes/noir_inserts.py  -> art/scenes/<name>/preview.png
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, S = 1056, 792, 2
INK = (13, 12, 11); PAPER = (239, 233, 216)
AMBER = (224, 170, 60); RED = (200, 32, 42)

class Ink:
    """A mono sheet (0 ink .. 255 paper) plus an accent layer drawn over it."""
    def __init__(self, seed, ground=0):
        self.m = Image.new("L", (W * S, H * S), ground); self.d = ImageDraw.Draw(self.m)
        self.acc = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); self.ad = ImageDraw.Draw(self.acc)
        self.r = random.Random(seed)
    def P(self, x, y): return (x * S, y * S)
    def _rough(self, pts, step=10, j=1.6, closed=True):
        out = []; seq = pts + [pts[0]] if closed else pts
        for (x0, y0), (x1, y1) in zip(seq, seq[1:]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
            for i in range(n):
                t = i / n
                out.append((x0 + (x1 - x0) * t + self.r.uniform(-j, j), y0 + (y1 - y0) * t + self.r.uniform(-j, j)))
        if not closed: out.append(seq[-1])
        return out
    def poly(self, pts, v, j=1.6):
        self.d.polygon([self.P(x, y) for x, y in self._rough(pts, j=j)], fill=v)
    def line(self, pts, w=2.5, v=0, j=0.9):
        self.d.line([self.P(x, y) for x, y in self._rough(pts, step=12, j=j, closed=False)], fill=v, width=max(1, int(w * S)), joint="curve")
    def ell(self, cx, cy, rx, ry, v, rot=0.0, n=64, j=1.2):
        a = math.radians(rot)
        pts = [(cx + math.cos(t) * rx * math.cos(a) - math.sin(t) * ry * math.sin(a),
                cy + math.cos(t) * rx * math.sin(a) + math.sin(t) * ry * math.cos(a)) for t in (k / n * math.tau for k in range(n))]
        self.poly(pts, v, j)
        return pts
    def ring(self, cx, cy, rx, ry, w, v, rot=0.0, a0=0.0, a1=360.0):
        a = math.radians(rot); pts = []
        for k in range(73):
            t = math.radians(a0 + (a1 - a0) * k / 72)
            pts.append((cx + math.cos(t) * rx * math.cos(a) - math.sin(t) * ry * math.sin(a),
                        cy + math.cos(t) * rx * math.sin(a) + math.sin(t) * ry * math.cos(a)))
        self.line(pts, w, v, j=0.6)
    def scratch(self, mask_pts, n, ang, ln, w=1.6, v=0, box=None):
        """Long loose pen strokes at a shallow angle, clipped to a polygon (the taxi-page scribble)."""
        layer = Image.new("L", self.m.size, 0); ld = ImageDraw.Draw(layer)
        xs = [p[0] for p in mask_pts]; ys = [p[1] for p in mask_pts]
        x0, y0, x1, y1 = box or (min(xs), min(ys), max(xs), max(ys))
        for _ in range(n):
            x = self.r.uniform(x0 - 60, x1); y = self.r.uniform(y0, y1)
            a = math.radians(ang + self.r.uniform(-7, 7)); L = ln * self.r.uniform(0.5, 1.3)
            bend = self.r.uniform(-14, 14)
            pts = [(x + math.cos(a) * L * t, y + math.sin(a) * L * t + math.sin(t * math.pi) * bend) for t in (k / 10 for k in range(11))]
            ld.line([self.P(*p) for p in pts], fill=255, width=max(1, int(w * S * self.r.uniform(0.6, 1.2))), joint="curve")
        mk = Image.new("L", self.m.size, 0); ImageDraw.Draw(mk).polygon([self.P(*p) for p in mask_pts], fill=255)
        hit = ImageChops.multiply(layer, mk)
        self.m.paste(v, (0, 0), hit)
    def drip(self, x, y, ln, w=4):
        pts = [(x + self.r.uniform(-1.2, 1.2), y + ln * k / 8) for k in range(9)]
        self.line(pts, w, 0, j=0.5)
        self.d.ellipse([*self.P(x - w * 0.9, y + ln - w * 0.4), *self.P(x + w * 0.9, y + ln + w * 1.4)], fill=0)
    def acc_ell(self, cx, cy, rx, ry, col, a=255):
        self.ad.ellipse([*self.P(cx - rx, cy - ry), *self.P(cx + rx, cy + ry)], fill=col + (a,))
    def acc_poly(self, pts, col, a=255):
        self.ad.polygon([self.P(*p) for p in pts], fill=col + (a,))
    def finish(self, name, glow=None):
        # soft brush edge: slight blur then a steep curve, so corners round off like a marker on paper
        m = self.m.filter(ImageFilter.GaussianBlur(1.1 * S))
        m = m.point(lambda v: 0 if v < 70 else 255 if v > 185 else int((v - 70) / 115 * 255))
        lut_r = [int(INK[0] + (PAPER[0] - INK[0]) * v / 255) for v in range(256)]
        lut_g = [int(INK[1] + (PAPER[1] - INK[1]) * v / 255) for v in range(256)]
        lut_b = [int(INK[2] + (PAPER[2] - INK[2]) * v / 255) for v in range(256)]
        im = Image.merge("RGB", (m.point(lut_r), m.point(lut_g), m.point(lut_b))).convert("RGBA")
        if glow:  # a soft halo under the accent
            g = self.acc.filter(ImageFilter.GaussianBlur(glow * S)); im = Image.alpha_composite(im, g)
        im = Image.alpha_composite(im, self.acc)
        # paper grain and a little ink dust
        rnd = random.Random(7)
        n = Image.effect_noise(im.size, 22).point(lambda v: 128 + (v - 128) // 3)
        im = ImageChops.overlay(im.convert("RGB"), Image.merge("RGB", (n, n, n)))
        dd = ImageDraw.Draw(im)
        for _ in range(260):
            x = rnd.uniform(0, W); y = rnd.uniform(0, H); rr = rnd.uniform(0.4, 1.4)
            c = PAPER if rnd.random() < 0.5 else INK
            dd.ellipse([*self.P(x - rr, y - rr), *self.P(x + rr, y + rr)], fill=c)
        im = im.resize((W * 2, H * 2), Image.LANCZOS) if S != 2 else im
        out = os.path.join(HERE, name); os.makedirs(out, exist_ok=True)
        im.save(os.path.join(out, "preview.png"), optimize=True)
        print("wrote", name)
        return im

# ---------------------------------------------------------------- C15 the white car
def c15():
    k = Ink(1501, ground=0)
    # night: a few poles and the guard rail, white on black
    for x, w in ((120, 9), (540, 6), (980, 12)):
        k.line([(x, 0), (x + 3, 175)], w, 255)
    k.line([(0, 150), (1056, 132)], 3, 255)
    k.line([(0, 160), (1056, 142)], 1.5, 200)
    # the body: the front at the left, cropped by the frame on the right like a page panel
    body = [(26, 318), (70, 300), (250, 292), (300, 284), (372, 192), (744, 180), (790, 186), (892, 272),
            (1056, 286), (1056, 560), (1028, 560), (1012, 512), (968, 470), (900, 466), (850, 500), (834, 560),
            (318, 560), (300, 506), (252, 468), (180, 466), (126, 500), (112, 560), (40, 556), (20, 470)]
    k.poly(body, 255)
    k.line(body + [body[0]], 3.2, 0)
    # windows: black, the front one starred where something hit it
    fw = [(392, 210), (566, 204), (566, 286), (322, 290)]; rw = [(586, 204), (742, 198), (840, 280), (586, 286)]
    k.poly(fw, 0); k.poly(rw, 0)
    k.line([(576, 196), (576, 552)], 3, 0)          # B pillar / door seam
    k.line([(318, 292), (318, 540)], 2.2, 0)        # front door seam
    k.line([(840, 286), (850, 470)], 2.2, 0)        # rear door seam
    cx, cy = 470, 246                               # the spider in the side glass
    for i in range(22):
        a = i / 22 * math.tau + k.r.uniform(-0.12, 0.12); L = k.r.uniform(44, 130)
        pts = [(cx + math.cos(a) * L * t + k.r.uniform(-2, 2), cy + math.sin(a) * L * t + k.r.uniform(-2, 2)) for t in (0, .35, .7, 1)]
        pts = [(min(max(x, 330), 562), min(max(y, 208), 284)) for x, y in pts]
        k.line(pts, 1.8, 255, j=0.4)
    for rr in (12, 26, 44, 66):
        k.ring(cx, cy, rr, rr * 0.8, 1.1, 255, a0=k.r.uniform(0, 90), a1=k.r.uniform(200, 320))
    k.ell(cx, cy, 7, 6, 255)
    # trim, handles, mirror, sign-less roof
    k.line([(40, 398), (1056, 404)], 2.2, 0)
    k.poly([(486, 330), (540, 330), (540, 344), (486, 344)], 0)
    k.poly([(740, 334), (792, 334), (792, 348), (740, 348)], 0)
    k.poly([(330, 276), (362, 262), (370, 292), (338, 300)], 0)
    # the dent in the fender behind the headlight, crushed chrome
    k.line([(120, 330), (150, 350), (138, 372), (176, 388)], 2.6, 0)
    k.line([(150, 350), (190, 344)], 1.6, 0)
    # the headlight: a cracked lens; the one accent is the light it still gives off
    k.poly([(30, 324), (98, 318), (104, 366), (34, 372)], 0)
    k.poly([(38, 330), (92, 326), (96, 360), (42, 364)], 255)
    hx, hy = 64, 344
    for i in range(9):
        a = i / 9 * math.tau + 0.3
        k.line([(hx, hy), (hx + math.cos(a) * 30, hy + math.sin(a) * 18)], 1.5, 0, j=0.3)
    k.acc_poly([(38, 330), (92, 326), (96, 360), (42, 364)], AMBER, 150)
    k.acc_poly([(0, 300), (40, 328), (44, 364), (0, 402)], AMBER, 40)
    # the scribble: loose lines over the lower body, like the shape was drawn in a hurry
    lower = [(20, 410), (1056, 416), (1056, 556), (834, 556), (850, 500), (900, 470), (968, 474), (1012, 514), (1028, 556),
             (318, 556), (300, 506), (252, 470), (180, 470), (126, 500), (112, 556), (40, 552), (20, 470)]
    k.scratch(lower, 110, -8, 300, 1.5)
    k.scratch([(300, 300), (1056, 296), (1056, 400), (300, 400)], 26, -14, 260, 1.2)
    # shade: the sill in shadow, heavy scribble low on the body
    k.scratch([(20, 500), (1056, 506), (1056, 556), (20, 556)], 160, -3, 220, 2.2)
    # window frames and the far door glass, a reflection streak across both windows
    for poly in (fw, rw):
        k.line(poly + [poly[0]], 2.0, 255)
    k.line([(600, 214), (700, 210), (780, 264)], 1.4, 170)
    k.poly([(640, 206), (668, 206), (610, 284), (588, 284)], 130)
    # chrome: the bumper and the wheel-arch lips
    k.poly([(14, 500), (110, 504), (108, 522), (12, 518)], 0)
    k.line([(18, 506), (104, 510)], 1.6, 255)
    k.ring(215, 560, 104, 100, 2.4, 0, a0=180, a1=360)
    k.ring(931, 560, 104, 100, 2.4, 0, a0=180, a1=360)
    # the tyres: black on black, only a paper rim and the hubcap catch the light
    for wx in (215, 931):
        k.ring(wx, 572, 82, 80, 2.0, 200, a0=190, a1=350)
        k.ell(wx, 572, 40, 39, 220); k.ell(wx, 572, 30, 29, 0); k.ell(wx, 572, 8, 8, 220)
        for i in range(6):
            a = i / 6 * math.tau
            k.line([(wx + math.cos(a) * 12, 572 + math.sin(a) * 12), (wx + math.cos(a) * 28, 572 + math.sin(a) * 27)], 2.2, 220, j=0.2)
    # drips off the sill, down into the black
    for x, ln in ((402, 38), (418, 64), (432, 22), (618, 30), (980, 44)):
        k.drip(x, 548, ln, 3.2)
    # the ditch: black water, one paper reflection snaking toward us
    ribbon = []
    for i in range(30):
        t = i / 29; y = 572 + t * 220
        x = 430 + math.sin(t * 7.5) * (30 + t * 70) + t * 40
        ribbon.append((x, y, 6 + t * 14 + abs(math.sin(t * 11)) * 10))
    left = [(x - w, y) for x, y, w in ribbon]; right = [(x + w * 0.6, y) for x, y, w in ribbon][::-1]
    k.poly(left + right, 255, j=2.2)
    for x, y, w in ribbon[3:26:5]:                   # flat puddle shapes off the main run
        k.poly([(x - w * 3, y), (x - w, y - 7), (x + w * 2.4, y - 3), (x + w * 1.2, y + 6)], 255, j=1.4)
    # a bicycle wheel, bent, half under the water at the bottom right; no rider in the picture
    k.ring(842, 716, 118, 54, 2.6, 255, rot=-8, a0=170, a1=380)
    k.ring(842, 716, 104, 46, 1.2, 200, rot=-8, a0=190, a1=350)
    for i in range(11):
        a = math.radians(190 + i * 15)
        k.line([(842, 716), (842 + math.cos(a) * 110, 716 + math.sin(a) * 50 - (6 if i == 5 else 0))], 1.0, 210, j=0.4)
    k.ell(842, 716, 8, 5, 255)
    k.poly([(700, 792), (1056, 760), (1056, 792)], 0)
    # we must be looking at the car's RIGHT side (the broken right headlight), so it faces the right of the frame
    k.m = k.m.transpose(Image.FLIP_LEFT_RIGHT); k.acc = k.acc.transpose(Image.FLIP_LEFT_RIGHT)
    return k.finish("cu_c15_white_car", glow=14)

# ---------------------------------------------------------------- C16 the door opens
def c16():
    k = Ink(1601, ground=0)
    # the doorway: a tall leaning slab of porch light with the screen-door bars
    slab = [(176, 40), (346, 40), (322, 566), (136, 610)]
    k.poly(slab, 255)
    k.line([(196, 56), (330, 56), (310, 556), (158, 592), (196, 56)], 1.8, 0)
    k.line([(206, 66), (320, 66), (300, 550), (168, 582), (206, 66)], 1.2, 0)
    for t in (0.28, 0.52, 0.76):
        a = (196 + (158 - 196) * t, 56 + (592 - 56) * t); b = (330 + (310 - 330) * t, 56 + (556 - 56) * t)
        k.poly([(a[0], a[1] - 5), (b[0], b[1] - 5), (b[0], b[1] + 5), (a[0], a[1] + 5)], 0)
        k.line([(a[0] + 8, a[1] - 10), (b[0] - 8, b[1] - 10)], 1.0, 0)
    # the light spills onto the floorboards and runs to the bottom right
    floor = [(136, 610), (322, 566), (1000, 792), (420, 792)]
    k.poly(floor, 255)
    for i in range(1, 9):
        t = i / 9
        a = (136 + (322 - 136) * t, 610 + (566 - 610) * t); b = (420 + (1000 - 420) * t, 792)
        k.line([a, b], 1.4, 0, j=0.5)
    # the rug's edge: one hard black band across the light
    k.poly([(560, 640), (586, 642), (476, 792), (442, 792)], 0)
    # Helen: small, in a long coat and a hat, a handbag on her arm; feet at the threshold
    fx, fy = 236, 588
    coat = [(fx - 22, fy - 4), (fx - 18, fy - 76), (fx - 12, fy - 98), (fx + 12, fy - 98), (fx + 20, fy - 74), (fx + 24, fy - 4)]
    k.poly(coat, 0, j=0.6)
    k.poly([(fx - 14, fy - 4), (fx - 10, fy + 8), (fx - 4, fy + 8), (fx - 4, fy - 4)], 0, j=0.3)
    k.poly([(fx + 6, fy - 4), (fx + 8, fy + 8), (fx + 15, fy + 8), (fx + 14, fy - 4)], 0, j=0.3)
    k.poly([(fx - 7, fy - 98), (fx - 6, fy - 106), (fx + 6, fy - 106), (fx + 7, fy - 98)], 0, j=0.3)   # neck
    k.ell(fx, fy - 116, 11, 13, 0, j=0.4)                                                                # head
    k.poly([(fx - 22, fy - 120), (fx + 22, fy - 122), (fx + 16, fy - 126), (fx + 10, fy - 140), (fx - 10, fy - 140), (fx - 16, fy - 125)], 0, j=0.5)  # hat
    k.poly([(fx + 20, fy - 60), (fx + 36, fy - 58), (fx + 34, fy - 38), (fx + 20, fy - 40)], 0, j=0.5)  # bag
    # her shadow: long, thrown into the house ahead of her
    sh = [(fx - 14, fy + 8), (fx + 15, fy + 8), (fx + 160, fy + 96), (fx + 296, fy + 168), (fx + 330, fy + 186),
          (fx + 318, fy + 200), (fx + 286, fy + 194), (fx + 150, fy + 118), (fx + 40, fy + 46)]
    k.poly(sh, 0, j=1.0)
    k.ell(fx + 322, fy + 192, 18, 12, 0, rot=30)
    # the porch bulb above the door: the accent
    k.acc_ell(262, 22, 9, 9, AMBER, 255)
    k.acc_ell(262, 22, 30, 22, AMBER, 70)
    # the hall in the dark: one hairline of the stair rail, nothing else
    k.line([(640, 300), (1056, 150)], 1.2, 70)
    k.line([(660, 300), (660, 560)], 1.0, 55)
    return k.finish("cu_c16_porch_door", glow=18)

# ---------------------------------------------------------------- C17 two chairs
def c17():
    k = Ink(1701, ground=0)
    # the lamp: a dark dome with a paper rim where the bulb lights its lip
    k.poly([(456, 40), (600, 40), (626, 120), (430, 120)], 92)
    k.ell(528, 40, 72, 30, 92)
    k.scratch([(456, 40), (600, 40), (626, 120), (430, 120)], 30, 80, 60, 1.2, 60)
    k.line([(528, 0), (528, 14)], 3, 120)
    k.ell(528, 120, 98, 13, 255)
    # the pool of light on the floor, broken by the chairs' shadows
    k.ell(528, 690, 360, 92, 255)
    # chair A (left, facing us): slatted back, white seat, thin legs; its shadow a black wedge in the pool
    k.poly([(300, 694), (420, 668), (560, 720), (460, 760)], 0, j=1.0)
    ax, ay = 300, 560
    k.poly([(ax, ay - 160), (ax + 112, ay - 160), (ax + 112, ay - 148), (ax, ay - 148)], 255)
    for i in range(6):
        x = ax + 10 + i * 18
        k.poly([(x, ay - 146), (x + 8, ay - 146), (x + 8, ay - 64), (x, ay - 64)], 255)
    for x in (ax, ax + 104):
        k.poly([(x, ay - 160), (x + 8, ay - 160), (x + 8, ay + 4), (x, ay + 4)], 150)
    k.poly([(ax - 8, ay - 10), (ax + 120, ay - 10), (ax + 136, ay + 16), (ax + 6, ay + 16)], 255)   # seat
    k.poly([(ax + 6, ay + 16), (ax + 136, ay + 16), (ax + 136, ay + 24), (ax + 6, ay + 24)], 120)
    for x0, y1 in ((ax + 2, 686), (ax + 128, 690), (ax + 30, 670), (ax + 114, 668)):
        k.line([(x0 + 4, ay + 24), (x0 + 4, y1)], 5, 0 if y1 > 680 else 150)
    k.line([(ax + 8, 640), (ax + 130, 642)], 3, 0)
    # chair B (right, turned three-quarters): a single top rail, open back
    bx, by = 600, 590
    k.poly([(bx + 160, 742), (bx + 40, 704), (bx + 170, 690), (bx + 290, 720)], 0, j=1.0)
    k.line([(bx + 8, by - 190), (bx + 10, by + 4)], 6, 150)
    k.line([(bx + 118, by - 196), (bx + 120, by - 4)], 6, 150)
    k.line([(bx + 4, by - 192), (bx + 122, by - 198)], 7, 255)
    k.ell(bx + 128, by - 198, 5, 5, 255)
    k.poly([(bx - 6, by), (bx + 112, by - 14), (bx + 160, by + 14), (bx + 30, by + 32)], 255)        # seat
    k.poly([(bx + 30, by + 32), (bx + 160, by + 14), (bx + 160, by + 22), (bx + 30, by + 40)], 120)
    for x0, top, y1 in ((bx + 4, by + 6, 712), (bx + 34, by + 40, 744), (bx + 152, by + 22, 724), (bx + 110, by - 6, 690)):
        k.line([(x0, top), (x0 + 2, y1)], 5, 0)
    k.line([(bx + 8, 672), (bx + 154, 664)], 3, 0)
    # the recorder on the left seat: small, black, its one red light (the accent)
    k.poly([(ax + 40, ay - 34), (ax + 92, ay - 34), (ax + 94, ay - 8), (ax + 38, ay - 8)], 0)
    k.ell(ax + 54, ay - 22, 6, 6, 255); k.ell(ax + 76, ay - 22, 6, 6, 255)
    k.acc_ell(ax + 88, ay - 30, 3.2, 3.2, RED, 255)
    k.acc_ell(ax + 88, ay - 30, 12, 12, RED, 60)
    return k.finish("cu_c17_two_chairs", glow=4)

if __name__ == "__main__":
    ims = [c15(), c16(), c17()]
    sheet = Image.new("RGB", (W * 3 + 40, H + 20), PAPER)
    for i, im in enumerate(ims):
        sheet.paste(im.resize((W, H), Image.LANCZOS), (10 + i * (W + 10), 10))
    sheet.save(os.path.join(HERE, "noir_inserts_sheet.png"))

"""Local helpers on top of art/lib/ink.py (not part of the shared lib)."""
import sys, math, random
sys.path.insert(0, "art/lib")
from ink import *

class Cam:
    """one-point perspective; 1 unit = 1 px at Z=1, eye at (0,0)."""
    def __init__(self, vp=(530, 350)): self.vp = vp
    def __call__(self, X, Y, Z): return (self.vp[0] + X / Z, self.vp[1] + Y / Z)

def cr(points, closed=False):
    """catmull-rom through points -> svg path d"""
    p = list(points)
    if len(p) < 3: return "M" + "L".join(f"{f(x)},{f(y)}" for x, y in p)
    n = len(p); d = f"M{f(p[0][0])},{f(p[0][1])}"
    rng = range(n if closed else n - 1)
    for i in rng:
        p0 = p[(i - 1) % n] if (closed or i > 0) else p[0]
        p1 = p[i]; p2 = p[(i + 1) % n]
        p3 = p[(i + 2) % n] if (closed or i + 2 < n) else p[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d + ("Z" if closed else "")

def taper(pts, w0=1, w1=3, w2=0.5, col=PAPER, op=1, filt="ink"):
    """variable-width brush stroke along polyline (width ramps w0 -> w1 (mid) -> w2)."""
    n = len(pts)
    if n < 2: return ""
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1
        t = i / (n - 1); w = (w0 + (w1 - w0) * t * 2) if t < .5 else (w1 + (w2 - w1) * (t - .5) * 2)
        nx, ny = -dy / m * w / 2, dx / m * w / 2
        L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
    poly = L + R[::-1]
    return f'<polygon points="{pts_(poly)}" fill="{col}" fill-opacity="{op}" filter="url(#{filt})"/>'
pts_ = pts

def wob(a, b, n=8, amp=2.0):
    """jittery polyline from a to b"""
    out = []
    for i in range(n + 1):
        t = i / n; out.append((a[0] + (b[0] - a[0]) * t + random.uniform(-amp, amp) * (0 < i < n),
                               a[1] + (b[1] - a[1]) * t + random.uniform(-amp, amp) * (0 < i < n)))
    return out

def blot(cx, cy, r, k=11, jit=.45, sq=.8):
    out = []
    for i in range(k):
        a = i / k * 6.283; rr = r * random.uniform(1 - jit, 1 + jit * .5)
        out.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr * sq))
    return out

def blot_svg(s, cx, cy, r, fill=PAPER, op=.25, dots=False, col=PAPER):
    pl = blot(cx, cy, r)
    if dots: return s.dots(pl, 6, 1.3, col, 20, .8)
    return f'<path d="{cr(pl, True)}" fill="{fill}" fill-opacity="{op}" filter="url(#ink)"/>'

def crack(s, a, b, col=PAPER, w=2.2, op=.8, branch=True):
    pl = wob(a, b, 9, 5); out = [taper(pl, w, w * .9, .3, col, op)]
    if branch:
        k = random.randint(3, 6); x, y = pl[k]
        e = (x + random.uniform(-40, 40), y + random.uniform(10, 40))
        out.append(taper(wob((x, y), e, 5, 3), w * .7, w * .5, .2, col, op))
    return "".join(out)

def cobweb(s, corner, d1, d2, col=PAPER, op=.6, rings=4):
    """cobweb fan in a corner. corner=(x,y); d1,d2 = unit-ish direction vectors along both walls (screen)"""
    out = []; L = 70
    ends = []
    for k in range(5):
        t = k / 4; dx = d1[0] * (1 - t) + d2[0] * t; dy = d1[1] * (1 - t) + d2[1] * t
        m = math.hypot(dx, dy); dx, dy = dx / m, dy / m; e = (corner[0] + dx * L, corner[1] + dy * L)
        ends.append((dx, dy)); out.append(s.L(corner, e, .9, col, op))
    for r in range(1, rings + 1):
        rr = L * r / (rings + .3); pts_l = []
        for (dx, dy) in ends: pts_l.append((corner[0] + dx * rr, corner[1] + dy * rr))
        for i in range(len(pts_l) - 1):
            a, b = pts_l[i], pts_l[i + 1]; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            mx -= (mx - corner[0]) * .12; my -= (my - corner[1]) * .12
            out.append(f'<path d="M{f(a[0])},{f(a[1])}Q{f(mx)},{f(my)} {f(b[0])},{f(b[1])}" stroke="{col}" stroke-opacity="{op}" stroke-width=".8" fill="none"/>')
    return "".join(out)

def box(C, x0, x1, y0, y1, z0, z1, front=INK, side=INK, top=INK, sw=2.4, edge=PAPER, fx=None):
    """axis-aligned box in cam space; draws only camera-facing faces. fills may be 'none'."""
    out = []
    def P(poly, fill): return f'<polygon points="{pts(poly)}" fill="{fill}" stroke="{edge}" stroke-width="{sw}" stroke-linejoin="round" filter="url(#ink)"/>'
    if x1 < 0: out.append(P([C(x1, y0, z0), C(x1, y0, z1), C(x1, y1, z1), C(x1, y1, z0)], side))
    if x0 > 0: out.append(P([C(x0, y0, z0), C(x0, y0, z1), C(x0, y1, z1), C(x0, y1, z0)], side))
    if y0 > 0: out.append(P([C(x0, y0, z0), C(x1, y0, z0), C(x1, y0, z1), C(x0, y0, z1)], top))
    if y1 < 0: out.append(P([C(x0, y1, z0), C(x1, y1, z0), C(x1, y1, z1), C(x0, y1, z1)], top))
    out.append(P([C(x0, y0, z0), C(x1, y0, z0), C(x1, y1, z0), C(x0, y1, z0)], front))
    return "".join(out)

def rule_lines(s, a, b, n, col=PAPER, w=1, op=.5, jit=3):
    """n parallel-ish broken lines between segment a-b (used for hatching bands)"""
    return ""

def scratch_hatch(s, poly, ang, gap, col=PAPER, w=1.0, op=.7):
    return s.ang_lines(poly, ang, gap, col, w, op, .25)

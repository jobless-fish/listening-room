"""lightcast: one light source per scene, cast through an opening onto the room by ray marching.
Everything lit comes out of the same rays, so lit planes, cast shadows and stripes agree.

Scene space = inkx.Cam space (screen = vp + (X/Z, Y/Z)). Z is depth; X/Y are 'pixels at Z=1'.
  room  = Room(x0,x1,y0,y1,z0,z1, holes)   inside is air; leaving it hits a wall (or a hole -> ray lost)
  boxes = [Box(name, x0,x1,y0,y1,z0,z1)]   solid occluders; the face a ray enters is lit
  light = Directional(d) or Point(S)
  aperture = list of planar quads (4 3D points) the light comes through (window panes, door glass ...)
cast() returns {surface_key: [(screen_quad, travel), ...]} with surface_key = 'name:axis±'.
"""
import math, random

class Room:
    def __init__(self, x0, x1, y0, y1, z0, z1, holes=()):
        self.b = (x0, x1, y0, y1, z0, z1); self.holes = holes   # holes: (key, test(p)->bool)

class Box:
    def __init__(self, name, x0, x1, y0, y1, z0, z1):
        self.name = name; self.b = (x0, x1, y0, y1, z0, z1)
    def inside(self, p):
        x0, x1, y0, y1, z0, z1 = self.b
        return x0 <= p[0] <= x1 and y0 <= p[1] <= y1 and z0 <= p[2] <= z1

class Directional:
    def __init__(self, d): self.d = d
    def dir(self, p): return self.d
class Point:
    def __init__(self, S): self.S = S
    def dir(self, p):
        d = (p[0] - self.S[0], p[1] - self.S[1], p[2] - self.S[2]); return d

AX = ("x", "y", "z")
def _face(prev, cur, b):
    # which slab of box b did we cross going prev -> cur
    for i in range(3):
        lo, hi = b[2 * i], b[2 * i + 1]
        if prev[i] < lo <= cur[i]: return AX[i] + "-"
        if prev[i] > hi >= cur[i]: return AX[i] + "+"
    return "?"

class Caster:
    def __init__(self, cam, room, boxes, light, zscale=600.0, tmax=4.0):
        self.cam = cam; self.room = room; self.boxes = boxes; self.light = light; self.zs = zscale; self.tmax = tmax
    def solid(self, prev, p):
        x0, x1, y0, y1, z0, z1 = self.room.b
        if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1 and z0 <= p[2] <= z1):
            for key, test in self.room.holes:
                if test(p): return "LOST"
            if p[0] < x0: return "lwall"
            if p[0] > x1: return "rwall"
            if p[1] < y0: return "ceil"
            if p[1] > y1: return "floor"
            if p[2] > z1: return "back"
            return "LOST"
        for bx in self.boxes:
            if bx.inside(p): return bx.name + ":" + _face(prev, p, bx.b)
        return None
    def hit(self, p0):
        d = self.light.dir(p0)
        ax, ay, az = abs(d[0]) + 1e-9, abs(d[1]) + 1e-9, abs(d[2]) + 1e-9
        dt = min(3.0 / ax, 3.0 / ay, .003 / az)
        t = 0.0; prev = p0
        while t < self.tmax:
            t += dt; p = (p0[0] + d[0] * t, p0[1] + d[1] * t, p0[2] + d[2] * t)
            k = self.solid(prev, p)
            if k:
                lo, hi = t - dt, t
                for _ in range(10):   # refine to the surface
                    m = (lo + hi) / 2; q = (p0[0] + d[0] * m, p0[1] + d[1] * m, p0[2] + d[2] * m)
                    qp = (p0[0] + d[0] * lo, p0[1] + d[1] * lo, p0[2] + d[2] * lo)
                    if self.solid(qp, q): hi = m
                    else: lo = m
                q = (p0[0] + d[0] * hi, p0[1] + d[1] * hi, p0[2] + d[2] * hi)
                if k == "LOST": return None
                trav = math.sqrt((q[0] - p0[0]) ** 2 + (q[1] - p0[1]) ** 2 + ((q[2] - p0[2]) * self.zs) ** 2)
                return (k, q, trav)
            prev = p
        return None
    def scr(self, q):
        z = max(q[2], .02); return (self.cam.vp[0] + q[0] / z, self.cam.vp[1] + q[1] / z)

def _bil(Q, u, v):
    a = [Q[0][i] + (Q[1][i] - Q[0][i]) * u for i in range(3)]
    b = [Q[3][i] + (Q[2][i] - Q[3][i]) * u for i in range(3)]
    return tuple(a[i] + (b[i] - a[i]) * v for i in range(3))

def cast(c, aperture, n=14, depth=2, seams=True):
    out = {}
    for Q in aperture:
        cache = {}
        def H(u, v):
            k = (round(u, 6), round(v, 6))
            if k not in cache: cache[k] = c.hit(_bil(Q, u, v))
            return cache[k]
        def cell(u0, v0, du, dv, lvl):
            hs = [H(u0, v0), H(u0 + du, v0), H(u0 + du, v0 + dv), H(u0, v0 + dv)]
            if all(hs) and len({h[0] for h in hs}) == 1:
                out.setdefault(hs[0][0], []).append(([c.scr(h[1]) for h in hs], sum(h[2] for h in hs) / 4))
            elif lvl > 0 and any(hs):
                for a in (0, 1):
                    for b in (0, 1): cell(u0 + a * du / 2, v0 + b * dv / 2, du / 2, dv / 2, lvl - 1)
            elif all(hs) and seams:
                # a finest cell straddling a fold of the room (wall/ceiling, top/side of a box): keep it, so
                # lit surfaces meet without a dark seam; shadow edges (hit / no hit) are still left open
                ks = [h[0] for h in hs]
                base = lambda k: k.split(":")[0]
                if len({base(k) for k in ks}) == 1 or all(":" not in k for k in ks):
                    out.setdefault(max(set(ks), key=ks.count), []).append(([c.scr(h[1]) for h in hs], sum(h[2] for h in hs) / 4))
        for i in range(n):
            for j in range(n): cell(i / n, j / n, 1 / n, 1 / n, depth)
    return out

def render(quads, near, far, col="#efe9d8", cut=None):
    """quads -> svg. travel < near: crisp brush; near..far: three drybrush steps; > far (or > cut): dropped."""
    bins = {"brush": [], "dryA": [], "dryB": [], "dryC": []}
    for q, t in quads:
        if cut and t > cut: continue
        if t < near: k = "brush"
        else:
            f = (t - near) / max(far - near, 1e-6)
            if f > 1: continue
            k = "dryA" if f < .33 else ("dryB" if f < .66 else "dryC")
        bins[k].append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in q) + "Z")
    s = ""
    for k, ds in bins.items():
        if ds: s += f'<path d="{"".join(ds)}" fill="{col}" stroke="{col}" stroke-width="1.1" stroke-linejoin="round" filter="url(#{k})"/>'
    return s

def haze(c, aperture, n=120, col="#efe9d8", r=(.6, 1.6), op=(.25, .7), tmax_frac=1.0):
    """dust motes floating inside the shaft volume"""
    out = []
    for _ in range(n * 3):
        if len(out) >= n: break
        Q = random.choice(aperture); p0 = _bil(Q, random.random(), random.random())
        h = c.hit(p0)
        if not h: continue
        d = c.light.dir(p0); k, q, trav = h
        # param of hit along d
        tt = (q[2] - p0[2]) / d[2] if abs(d[2]) > 1e-9 else (q[0] - p0[0]) / d[0]
        tm = random.uniform(.1, .95) * tt * tmax_frac
        p = (p0[0] + d[0] * tm, p0[1] + d[1] * tm, p0[2] + d[2] * tm)
        if p[2] < .2: continue
        x, y = c.scr(p)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(*r):.1f}" fill-opacity="{random.uniform(*op):.2f}"/>')
    return f'<g fill="{col}">{"".join(out)}</g>'

def pick(res, prefix):
    """all quads whose surface key starts with prefix"""
    o = []
    for k, v in res.items():
        if k.startswith(prefix): o += v
    return o

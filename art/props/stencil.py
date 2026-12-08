# Prop family v2: screenprint / stencil objects (P1) and pen-hatch objects (P2).
# Pipeline: signed-distance solids -> orthographic ray-march -> view-space lighting ->
#   P1: threshold into solid ink mass + hard paper highlights (specular streaks, rim lines, occlusion gaps),
#       roughened with noise-displaced thresholds, dry-brush streak noise running along the form,
#       screen grain, pinholes and specks.  Metal = ink with sharp white environment streaks.
#   P2: pen contour lines + form-following hatch / cross-hatch, solid black only in the deepest shadow.
# See STYLE.md.  Geometry lives in props_v2.py.
import numpy as np, math
from PIL import Image

INK = np.array([13, 12, 11], np.float32)        # cardlib.py INK  #0d0c0b
PAPER = np.array([243, 239, 227], np.float32)   # cardlib.py PAPER #f3efe3
ACCENTS = {"amber": (196, 112, 24), "red": (200, 20, 30)}

# ------------------------------------------------------------------ transforms / primitives
def rotm(ax=0, ay=0, az=0):
    ax, ay, az = map(math.radians, (ax, ay, az))
    X = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]])
    Y = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]])
    Z = np.array([[math.cos(az), -math.sin(az), 0], [math.sin(az), math.cos(az), 0], [0, 0, 1]])
    return Z @ Y @ X

def V(*a): return np.array(a, np.float64)
def L2(*c): return np.sqrt(sum(x * x for x in c))
def sw(p, order):   # swizzle, e.g. sw(p,'xzy') makes local y = world z
    k = {"x": 0, "y": 1, "z": 2}; return np.stack([p[..., k[c]] for c in order], -1)
def xf(p, t=(0, 0, 0), r=None):   # move point into a child frame (translate, then rotate by r=(ax,ay,az))
    q = p - np.array(t)
    return q if r is None else q @ rotm(*r)

def box(p, b):
    q = np.abs(p) - np.array(b); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0)
def rbox(p, b, r): return box(p, np.array(b) - r) - r
def cyl(p, r, h):   # axis y, half-height h
    dx = np.hypot(p[..., 0], p[..., 2]) - r; dy = np.abs(p[..., 1]) - h
    return np.minimum(np.maximum(dx, dy), 0) + np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))
def rcyl(p, r, h, rr): return cyl(p, r - rr, h - rr) - rr
def ell(p, r):
    r = np.array(r); k0 = np.linalg.norm(p / r, axis=-1); k1 = np.linalg.norm(p / (r * r), axis=-1)
    return k0 * (k0 - 1) / (k1 + 1e-9)
def sph(p, r): return np.linalg.norm(p, axis=-1) - r
def torus(p, R, r): return np.hypot(np.hypot(p[..., 0], p[..., 2]) - R, p[..., 1]) - r
def capsule(p, a, b, r):
    a = np.array(a); b = np.array(b); pa = p - a; ba = b - a
    h = np.clip((pa @ ba) / (ba @ ba), 0, 1); return np.linalg.norm(pa - h[..., None] * ba, axis=-1) - r
def cone_y(p, r0, r1, h):   # capped cone along y from y=-h (radius r0) to y=+h (radius r1), approx
    rr = r0 + (r1 - r0) * np.clip((p[..., 1] + h) / (2 * h), 0, 1)
    k = math.cos(math.atan2(abs(r0 - r1), 2 * h))
    return np.maximum((np.hypot(p[..., 0], p[..., 2]) - rr) * k, np.abs(p[..., 1]) - h)
def helix(p, R, r, pitch):   # axis y, infinite; clip with max(...) outside
    a = np.arctan2(p[..., 2], p[..., 0])
    y = p[..., 1] - pitch * a / (2 * np.pi)
    y = (y + pitch / 2) % pitch - pitch / 2
    return np.hypot(np.hypot(p[..., 0], p[..., 2]) - R, y) - r
def extrude(d2, z, h):
    wx = d2; wy = np.abs(z) - h
    return np.minimum(np.maximum(wx, wy), 0) + np.hypot(np.maximum(wx, 0), np.maximum(wy, 0))
def poly2(x, y, Vs):
    Vs = np.asarray(Vs, np.float64); d = (x - Vs[0, 0]) ** 2 + (y - Vs[0, 1]) ** 2; s = np.ones_like(x)
    j = len(Vs) - 1
    for i in range(len(Vs)):
        ex, ey = Vs[j] - Vs[i]; wx = x - Vs[i, 0]; wy = y - Vs[i, 1]
        h = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1)
        bx = wx - ex * h; by = wy - ey * h; d = np.minimum(d, bx * bx + by * by)
        c1 = y >= Vs[i, 1]; c2 = y < Vs[j, 1]; c3 = ex * wy > ey * wx
        s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s); j = i
    return s * np.sqrt(d)
def smin(a, b, k): h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def U(*ds):
    r = ds[0]
    for d in ds[1:]: r = np.minimum(r, d)
    return r

# ------------------------------------------------------------------ scene objects
class Obj:
    """sdf(q) and mat(q, nq) work in the object's local frame. mat returns dict with any of:
       alb (0..1 albedo), kind (0 matte, 1 metal), acc (accent index 0/1), mark (-1 none, 0 force ink, 1 force paper),
       gloss (spec exponent), shine (spec strength), hatch (local hatch coordinate for P2, optional)."""
    def __init__(s, sdf, mat=None, pos=(0, 0, 0), rot=(0, 0, 0), R=3.0, streak=(0, 1, 0), glass=False,
                 acc=None, hatch=(0, 1, 0), name=""):
        s.f = sdf; s.mat = mat or (lambda q, n: {}); s.pos = np.array(pos, np.float64); s.M = rotm(*rot)
        s.R = R; s.streak = np.array(streak, np.float64); s.streak /= np.linalg.norm(s.streak)
        s.hatch = np.array(hatch, np.float64); s.glass = glass; s.acc = acc; s.name = name
    def local(s, P): return (P - s.pos) @ s.M
    def dist(s, P):
        c = np.linalg.norm(P - s.pos, axis=-1) - s.R
        m = c < 0.05
        if m.any():
            c = c.copy(); c[m] = s.f(s.local(P[m]))
        return c

def scene_dist(objs, P):
    best = np.full(P.shape[0], 1e9); idx = np.full(P.shape[0], -1)
    for i, o in enumerate(objs):
        d = o.dist(P); m = d < best; best = np.where(m, d, best); idx = np.where(m, i, idx)
    return best, idx

def camera(elev=25, azim=-30, roll=0):
    return rotm(0, azim, 0) @ rotm(-elev, 0, 0) @ rotm(0, 0, roll)   # local->world

def trace(objs, Rc, win, W, H, steps=220, D=30.0):
    x0, x1, y0, y1 = win
    xs = x0 + (np.arange(W) + 0.5) / W * (x1 - x0); ys = y1 - (np.arange(H) + 0.5) / H * (y1 - y0)
    X, Y = np.meshgrid(xs, ys); X = X.ravel(); Y = Y.ravel(); N = X.size
    right, up, back = Rc[:, 0], Rc[:, 1], Rc[:, 2]
    ro = X[:, None] * right + Y[:, None] * up + back * D; rd = -back
    pix = (x1 - x0) / W; eps = 0.25 * pix
    t = np.zeros(N); hit = np.zeros(N, bool); act = np.arange(N)
    for _ in range(steps):
        P = ro[act] + rd * t[act, None]
        d, _ = scene_dist(objs, P)
        h = d < eps; hit[act[h]] = True
        t[act[~h]] += d[~h] * 0.85
        keep = (~h) & (t[act] < 2 * D)
        act = act[keep]
        if act.size == 0: break
    t[~hit] = np.inf
    F = {"hit": hit.reshape(H, W), "t": t.reshape(H, W), "pix": pix, "W": W, "H": H}
    hi = np.nonzero(hit)[0]
    P = ro[hi] + rd * t[hi, None]
    _, idx = scene_dist(objs, P)
    e = max(0.5 * pix, 1e-3); n = np.zeros_like(P)
    for k in range(3):
        dv = np.zeros(3); dv[k] = e
        n[:, k] = scene_dist(objs, P + dv)[0] - scene_dist(objs, P - dv)[0]
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    nv = n @ Rc                                    # view-space normals (z toward camera)
    fields = dict(alb=np.ones(len(hi)), kind=np.zeros(len(hi), int), acc=np.zeros(len(hi), int),
                  mark=np.full(len(hi), -1), gloss=np.full(len(hi), 40.0), shine=np.ones(len(hi)), front=np.zeros(len(hi)),
                  streak=np.zeros(len(hi)), hatch=np.zeros(len(hi)), hatch2=np.zeros(len(hi)))
    sx = np.zeros((len(hi), 3))
    for i, o in enumerate(objs):
        m = idx == i
        if not m.any(): continue
        q = o.local(P[m]); nq = n[m] @ o.M
        r = o.mat(q, nq)
        for k in ("alb", "kind", "acc", "mark", "gloss", "shine", "front"):
            if k in r: fields[k][m] = np.broadcast_to(r[k], (m.sum(),))
        if o.acc and "acc" not in r: fields["acc"][m] = 1
        sx[m] = q
        fields["streak"][m] = streak_noise(q, o.streak, i)
        hz = r.get("hatch", q @ o.hatch); fields["hatch"][m] = hz
        fields["hatch2"][m] = r.get("hatch2", q @ np.cross(o.hatch, (0.3, 0.2, 1.0)))
    def full(a, fill=0):
        out = np.full((N,) + a.shape[1:], fill, a.dtype); out[hi] = a; return out.reshape((H, W) + a.shape[1:])
    F["n"] = full(nv); F["idx"] = full(idx, -1)
    for k, v in fields.items(): F[k] = full(v, -1 if k == "mark" else 0)
    return F

_SN = {}
def streak_noise(q, axis, seed, K=14):
    """fibrous noise in local coords: long along `axis`, fine across it (dry-brush drag along the form)."""
    if seed not in _SN:
        rng = np.random.default_rng(100 + seed); a = axis / np.linalg.norm(axis)
        ks = []
        for _ in range(K):
            u = rng.standard_normal(3); u -= (u @ a) * a; u /= np.linalg.norm(u)
            ks.append(u * rng.uniform(25, 80) + a * rng.uniform(0.3, 2.0))
        _SN[seed] = (np.array(ks), rng.uniform(0, 2 * np.pi, K))
    ks, ph = _SN[seed]
    return np.sin(q @ ks.T + ph).sum(-1) / math.sqrt(K / 2)

# ------------------------------------------------------------------ image helpers
def blur(a, s):
    if s <= 0: return a
    H_, W_ = a.shape; A = np.fft.rfft2(a); fy = np.fft.fftfreq(H_)[:, None]; fx = np.fft.rfftfreq(W_)[None, :]
    return np.fft.irfft2(A * np.exp(-2 * (math.pi * s) ** 2 * (fx ** 2 + fy ** 2)), (H_, W_))
def fnoise(rng, H, W, s): n = blur(rng.standard_normal((H, W)), s); return n / (n.std() + 1e-9)
def shift(a, dy, dx, fill):
    out = np.full_like(a, fill); H_, W_ = a.shape
    ys = slice(max(dy, 0), H_ + min(dy, 0)); xs = slice(max(dx, 0), W_ + min(dx, 0))
    yd = slice(max(-dy, 0), H_ + min(-dy, 0)); xd = slice(max(-dx, 0), W_ + min(-dx, 0))
    out[ys, xs] = a[yd, xd]; return out
def minfilt(a, r, fill=np.inf):
    out = a.copy(); ri = int(math.ceil(r))
    for dy in range(-ri, ri + 1):
        for dx in range(-ri, ri + 1):
            if dx * dx + dy * dy <= r * r and (dx or dy): out = np.minimum(out, shift(a, dy, dx, fill))
    return out

# ------------------------------------------------------------------ lighting (view space)
def _n(v): v = np.array(v, np.float64); return v / np.linalg.norm(v)
KEY = _n((-0.55, 0.70, 0.50)); BACK = _n((0.75, 0.35, -0.55)); VIEW = np.array([0, 0, 1.0])

def shade(F, key=KEY, back=BACK, rim_k=1.0):
    n = F["n"]; hit = F["hit"]
    dif = np.clip(n @ key, 0, 1)
    h = _n(key + VIEW); spec = np.clip(n @ h, 0, 1) ** F["gloss"] * F["shine"]
    fres = 1 - np.clip(n[..., 2], 0, 1)
    rim = np.clip(n @ back, 0, 1) * fres ** 1.5 * rim_k
    r = 2 * n[..., 2:3] * n - VIEW            # reflection of the view ray
    H_, W_ = hit.shape; gy, gx = np.mgrid[0:H_, 0:W_]
    sx = (gx - W_ / 2) / max(H_, W_) * 2; sy = -(gy - H_ / 2) / max(H_, W_) * 2
    par = F.get("parallax", 0.35)               # near environment: flat mirror faces still catch a band
    rx = r[..., 0] + par * sx; ry = r[..., 1] + par * sy
    # studio: one big softbox up-left + two thin strip lights -> hard bands on metal
    rz = r[..., 2]
    env = np.clip((r @ _n((-0.6, 0.75, 0.3)) - 0.86) * 12, 0, 1)                       # softbox up-left
    env = np.maximum(env, np.clip((1 - np.abs(rx + 0.40) * 3.2) * 3, 0, 1) * (rz > -0.2))       # vertical strip left
    env = np.maximum(env, np.clip((1 - np.abs(rx - 0.62) * 10) * 3, 0, 1) * (rz > -0.4))       # thin strip right
    env = np.maximum(env, np.clip((1 - np.abs(ry - 0.38) * 8) * 3, 0, 1) * (rz > 0.0))        # horizontal strip
    matte = F["alb"] * (0.12 + 0.95 * dif) + spec + 0.8 * rim
    metal = 0.95 * env + spec + 0.6 * rim + 0.18 * dif + F["front"] * np.clip(n @ _n((-0.3, 0.45, 0.85)), 0, 1) ** 3
    v = np.where(F["kind"] == 1, metal, matte)
    return np.where(hit, v, 0), dict(dif=dif, spec=spec, rim=rim, fres=fres, env=env)

# ------------------------------------------------------------------ P1: stencil
def stencil(F, seed=1, T=0.5, acc_lo=0.16, gap=2.6, edge=1.6, rough=1.0, streak_amt=0.22, stipple=0.0,
            pinholes=1.0, specks=1.0, Fg=None):
    """returns three coverage maps (ink, paper, accent) at render resolution."""
    rng = np.random.default_rng(seed); H, W = F["hit"].shape; s = W / 1024.0
    hit = F["hit"]; v, L = shade(F)
    # threshold noise: soft blotches + fine screen grain + streaks along the form
    nz = 0.10 * rough * fnoise(rng, H, W, 6 * s) + 0.04 * rough * fnoise(rng, H, W, 0.8 * s) \
        + streak_amt * F["streak"] * (0.5 + 0.5 * fnoise(rng, H, W, 30 * s)) * np.exp(-((v - T) / 0.45) ** 2)
    val = v + nz
    paper = hit & (val > T)
    if stipple > 0:   # narrow mid-tone band rendered as stipple dots
        band = hit & (val > T - stipple) & ~paper
        dots = rng.random((H, W)) < ((val - (T - stipple)) / stipple) ** 1.5 * 0.55
        paper |= band & dots
    accz = F["acc"] > 0
    paper &= ~accz | (v + 0.5 * nz > T + 0.08)                     # accent parts: cleaner highlight edge
    acc = accz & hit & ~paper & (v + 0.12 * nz > acc_lo)
    mk = F["mark"]; paper = np.where(mk == 1, True, np.where(mk == 0, False, paper)); acc &= mk != 0
    # occlusion gaps: paper line just behind any nearer edge (separates overlapping parts)
    t = F["t"]; dz = 0.035 * (np.nanmax(np.where(hit, t, np.nan)) - np.nanmin(np.where(hit, t, np.nan)) + 1)
    near = minfilt(t, gap * s)
    gp = hit & (near < t - dz)
    gp &= fnoise(rng, H, W, 3 * s) > -1.3          # gaps break up occasionally
    paper |= gp; acc &= ~gp
    # silhouette: soft coverage pushed through noise -> torn edge; then an ink keyline inside it
    cov = blur(hit.astype(float), 1.0 * s) + 0.16 * rough * fnoise(rng, H, W, 1.2 * s) + 0.10 * rough * fnoise(rng, H, W, 5 * s)
    shape = cov > 0.5
    keyline = blur(hit.astype(float), edge * s) < 0.92
    kl_break = fnoise(rng, H, W, 2.5 * s) > 1.6     # dry spots let a highlight touch the edge
    paper &= ~(keyline & ~kl_break); acc &= ~(keyline & ~kl_break)
    ink = shape & ~paper & ~acc
    paper &= shape; acc &= shape
    if Fg is not None:
        ink, paper, acc = glass_over(Fg, F, ink, paper, acc, shape, rng, s, T)
        shape = ink | paper | acc
    # ink pinholes (screen didn't fill) and black specks in paper zones
    if pinholes:
        ph = (rng.random((H, W)) < 0.006 * pinholes) & (fnoise(rng, H, W, 10 * s) > 1.0)
        ph = blur(ph.astype(float), 0.6 * s) > 0.12
        ink2 = ink & ~ph; paper |= ink & ph; ink = ink2
    if specks:
        sp = (rng.random((H, W)) < 0.0015 * specks)
        sp = blur(sp.astype(float), 0.5 * s) > 0.15
        ink |= paper & sp; paper &= ~sp; acc &= ~(ink)
        # stray screen debris just outside the object
        halo = blur(shape.astype(float), 25 * s) > 0.02
        deb = (rng.random((H, W)) < 0.00004 * specks) & halo & ~shape
        deb = blur(deb.astype(float), 0.7 * s) > 0.1
        ink |= deb
    return ink, paper, acc

def glass_over(Fg, F, ink, paper, acc, shape, rng, s, T):
    """composite a glass pass (tumbler, amber vial) over the opaque stencil."""
    gh = Fg["hit"] & (Fg["t"] < F["t"] - 1e-3)
    v, L = shade(Fg)
    fres = L["fres"]; H, W = gh.shape
    tint = Fg["acc"] > 0
    edge = fres + 0.12 * fnoise(rng, H, W, 1.5 * s) + 0.10 * Fg["streak"] > 0.80
    hl = (L["env"] + L["spec"] + 0.10 * fnoise(rng, H, W, 1.0 * s) + 0.25 * Fg["streak"]) > 0.72
    behind_ink = ink & gh
    g_ink = gh & (edge | behind_ink) & ~hl
    g_acc = gh & tint & ~g_ink & ~hl
    g_pap = gh & ~g_ink & ~g_acc
    keyline = (blur(Fg["hit"].astype(float), 1.4 * s) < 0.9) & gh
    tg = np.where(Fg["hit"], Fg["t"], np.inf); near = minfilt(tg, 2.0 * s)
    keyline |= gh & (near < tg - 0.08)
    g_ink |= keyline; g_acc &= ~keyline; g_pap &= ~keyline
    cov = blur(Fg["hit"].astype(float), 1.0 * s) + 0.14 * fnoise(rng, H, W, 1.2 * s) > 0.5
    g_ink &= cov; g_acc &= cov; g_pap &= cov
    ink = (ink & ~gh) | g_ink; acc = (acc & ~gh) | g_acc; paper = (paper & ~gh) | g_pap
    return ink, paper, acc

# ------------------------------------------------------------------ P2: pen and hatch
def penhatch(F, seed=1, spacing=10.0, lw=2.1, tone_gain=1.0):
    rng = np.random.default_rng(seed); H, W = F["hit"].shape; s = W / 1024.0
    hit = F["hit"]; n = F["n"]; v, L = shade(F)
    tone = np.clip((F["alb"] * (0.42 + 0.75 * L["dif"]) + 0.5 * L["spec"]) * tone_gain, 0, 1)
    tone = np.where(F["kind"] == 1, np.clip(0.35 + 0.6 * L["env"] + L["spec"], 0, 1), tone)
    tone += 0.03 * fnoise(rng, H, W, 20 * s)
    def lines(f, per_px, width):
        gy, gx = np.gradient(f); g = np.hypot(gx, gy) + 1e-9
        fr = f / per_px; d = np.abs(fr - np.round(fr)) * per_px / g   # px distance to nearest line
        return np.where(hit, d < width / 2, False) & (g * spacing * s < per_px * 1.8)
    wob = 0.6 * fnoise(rng, H, W, 18 * s)
    pxu = F["pix"]                                   # world units per pixel
    per = spacing * s * pxu
    h1 = lines(F["hatch"] + per * wob * 0.15, per, lw * s)
    h2 = lines(F["hatch2"] + per * wob * 0.15, per * 1.1, lw * 0.9 * s)
    h3 = lines(F["hatch"] + per * 0.5, per, lw * 0.9 * s)
    ink = (h1 & (tone < 0.62)) | (h2 & (tone < 0.40)) | (h3 & (tone < 0.26)) | (hit & (tone < 0.06))
    ink |= hit & (F["mark"] == 0); ink &= ~(F["mark"] == 1)
    # contours: silhouette, depth jumps, creases, part boundaries
    t = np.where(hit, F["t"], 1e3); idx = F["idx"]
    e = np.zeros((H, W), bool)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        t2 = shift(t, dy, dx, 1e3); n2 = np.stack([shift(n[..., k], dy, dx, 0) for k in range(3)], -1); i2 = shift(idx, dy, dx, -1)
        jump = np.abs(t2 - t) > 0.05 * (1 + 0 * t)
        crease = ((n * n2).sum(-1) < 0.80) & hit & (i2 >= 0)
        part = (i2 != idx)
        e |= jump | crease | part
    e = blur(e.astype(float), 0.9 * s)
    sil = blur(hit.astype(float), 2.2 * s); silline = (sil > 0.08) & (sil < 0.92)
    width_noise = 0.12 * fnoise(rng, H, W, 6 * s)
    ink |= ((e + width_noise > 0.22) & (e > 0.06)) | (silline & (fnoise(rng, H, W, 4 * s) > -1.8))
    shape = blur(hit.astype(float), 1.0 * s) > 0.5
    paper = shape & ~ink
    ink &= shape | (e > 0.3) | silline
    return ink, paper, np.zeros_like(ink)

# ------------------------------------------------------------------ framing + output
def frame(objs, Rc, long=1024, fill=0.80, probe=320, extent=8.0, aspect=None):
    F = trace(objs, Rc, (-extent, extent, -extent, extent), probe, probe, steps=120)
    ys, xs = np.nonzero(F["hit"])
    if xs.size == 0: raise RuntimeError("nothing in view")
    px = 2 * extent / probe
    x0 = -extent + xs.min() * px; x1 = -extent + (xs.max() + 1) * px
    y1 = extent - ys.min() * px; y0 = extent - (ys.max() + 1) * px
    bw, bh = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if aspect is None:
        a = bw / bh
        if a >= 1: W, H = long, max(int(round(long / a / 8)) * 8, int(long * 0.55))
        else: H, W = long, max(int(round(long * a / 8)) * 8, int(long * 0.55))
    else:
        W, H = (long, int(long / aspect)) if aspect >= 1 else (int(long * aspect), long)
    scale = max(bw / (W * fill), bh / (H * fill))        # units per px
    return (cx - W * scale / 2, cx + W * scale / 2, cy - H * scale / 2, cy + H * scale / 2), W, H

def paper_tex(H, W, seed=7):
    rng = np.random.default_rng(seed); s = W / 1024
    f = 0.5 * fnoise(rng, H, W, 0.7 * s) + 0.8 * fnoise(rng, H, W, 6 * s) + 0.6 * fnoise(rng, H, W, 40 * s)
    img = PAPER[None, None, :] + f[..., None] * np.array([2.6, 2.6, 2.4])
    fib = (rng.random((H, W)) < 0.0006); fib = blur(fib.astype(float), 0.6 * s) > 0.08
    img[fib] -= 26
    return np.clip(img, 0, 255)

def compose(ink, paper, acc, ss, accent_rgb=None, bg=None):
    def down(m):
        m = m.astype(np.float32); H, W = m.shape
        return m[:H - H % ss, :W - W % ss].reshape(H // ss, ss, W // ss, ss).mean((1, 3))
    i, p, a = down(ink), down(paper), down(acc)
    alpha = np.clip(i + p + a, 0, 1)
    A = np.array(accent_rgb or (0, 0, 0), np.float32)
    rgb = (i[..., None] * INK + p[..., None] * PAPER + a[..., None] * A) / np.maximum(alpha, 1e-6)[..., None]
    rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    if bg is None: bg = paper_tex(*alpha.shape)
    prev = bg * (1 - alpha[..., None]) + rgb * alpha[..., None]
    return Image.fromarray(rgba, "RGBA"), Image.fromarray(prev.astype(np.uint8), "RGB")

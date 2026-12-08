"""noirkit: Sin City style helpers on top of ink.py (ink.py itself is untouched).

Vocabulary
  mass(poly)            solid black shape with a ragged brush edge
  lit(poly)             paper-white plane (where light lands), ragged edge
  bands(A,B,C,D,n,duty) quads that split a quad into parallel stripes (blind / banister / mullion shadows)
  flicks(...)           white scratched strokes (wet-ink scraping) clipped to a shape, denser toward a light point
  drag(a,b,inward,...)  short black brush drags biting into a white plane from one edge
  rim(points,w)         tapered white rim-light along one side of a silhouette
  streaks(...)          rain / fog / light streaks
Call nk_defs(s) once per scene (adds the brush and drybrush filters).
"""
import sys, math, random
sys.path.insert(0, "art/lib")
from ink import *

def nk_defs(s, seed=7):
    s.defs.append(
        f'<filter id="brush" x="-4%" y="-4%" width="108%" height="108%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{seed}" result="n1"/>'
        f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="7" result="d1"/>'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="1" seed="{seed+3}" result="n2"/>'
        f'<feDisplacementMap in="d1" in2="n2" scale="3.2"/></filter>')
    # dry brush: breaks the stroke into speckles where the noise is low
    s.defs.append(
        f'<filter id="dry" x="-6%" y="-6%" width="112%" height="112%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="{seed+1}" result="n1"/>'
        f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="4" result="d1"/>'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.7 0.18" numOctaves="2" seed="{seed+5}" result="n2"/>'
        f'<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -7 4.1" result="m"/>'
        f'<feComposite in="d1" in2="m" operator="in"/></filter>')
    # falloff steps for light travelling away from its opening: progressively more broken drybrush
    for nm, off, fq in (("dryA", 5.0, "0.5 0.2"), ("dryB", 4.2, "0.6 0.2"), ("dryC", 3.5, "0.7 0.22")):
        s.defs.append(
            f'<filter id="{nm}" x="-6%" y="-6%" width="112%" height="112%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{seed}" result="n1"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="6" result="d1"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="{fq}" numOctaves="2" seed="{seed+5}" result="n2"/>'
            f'<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -7 {off}" result="m"/>'
            f'<feComposite in="d1" in2="m" operator="in"/></filter>')
    # light glow (soft) used sparingly for bulbs / headlights
    s.defs.append('<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>')
    s.defs.append('<filter id="blur3" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>')

def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

def rag(poly, step=14, amp=2.2, closed=True):
    """subdivide polygon edges and jitter: hand-cut edge"""
    out = []; n = len(poly)
    for i in range(n if closed else n - 1):
        a = poly[i]; b = poly[(i + 1) % n]; d = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, int(d / step))
        for j in range(k):
            p = lerp(a, b, j / k)
            out.append((p[0] + random.uniform(-amp, amp), p[1] + random.uniform(-amp, amp)) if j else p)
    if not closed: out.append(poly[-1])
    return out

def poly_svg(poly, fill, op=1, filt="brush", extra=""):
    return f'<polygon points="{pts(poly)}" fill="{fill}" fill-opacity="{op}" filter="url(#{filt})"{extra}/>'

def mass(poly, op=1, filt="brush", r=True): return poly_svg(rag(poly) if r else poly, INK, op, filt)
def lit(poly, col=PAPER, op=1, filt="brush", r=True): return poly_svg(rag(poly, 12, 1.6) if r else poly, col, op, filt)

def bands(A, B, C, D, n, duty=.5, jit=.12, start=0.0):
    """split quad A-B-C-D (AB and DC are the long edges the stripes cross) into n bands.
    returns list of quads (the 'on' part of each band, fraction = duty)."""
    out = []
    for i in range(n):
        t0 = (i + start) / n; t1 = (i + start + duty * random.uniform(1 - jit, 1 + jit)) / n
        t0 = max(0, min(1, t0)); t1 = max(0, min(1, t1))
        if t1 <= t0: continue
        out.append([lerp(A, B, t0), lerp(A, B, t1), lerp(D, C, t1), lerp(D, C, t0)])
    return out

def _inside(p, poly):
    x, y = p; c = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-9) + x1: c = not c
    return c

def flick_poly(x, y, ang, ln, w, bend=.12):
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    b = random.uniform(-bend, bend) * ln
    return [(x + nx * w / 2, y + ny * w / 2),
            (x + dx * ln * .45 + nx * (w * .32 + b), y + dy * ln * .45 + ny * (w * .32 + b)),
            (x + dx * ln + nx * b * .6, y + dy * ln + ny * b * .6),
            (x + dx * ln * .45 + nx * (-w * .32 + b), y + dy * ln * .45 + ny * (-w * .32 + b)),
            (x - nx * w / 2, y - ny * w / 2)]

def flicks(s, poly, n, ang=None, ajit=10, ln=(8, 26), w=(1.2, 2.6), light=None, fall=260, col=PAPER, op=(.6, 1), filt="ink", clip=True, toward=None):
    """white scratches clipped to poly. ang=None: direction toward point `toward` (default s.VP)
    light=(x,y): density falls off with distance (exp(-d/fall))."""
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]; out = []; tries = 0
    while len(out) < n and tries < n * 40:
        tries += 1
        p = (random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys)))
        if not _inside(p, poly): continue
        if light and random.random() > math.exp(-math.hypot(p[0] - light[0], p[1] - light[1]) / fall): continue
        if ang is None:
            tw = toward or s.VP; a = math.degrees(math.atan2(tw[1] - p[1], tw[0] - p[0])) + random.choice((0, 180))
        else: a = ang + random.uniform(-ajit, ajit) + random.choice((0, 180))
        out.append(f'<polygon points="{pts(flick_poly(p[0], p[1], a, random.uniform(*ln), random.uniform(*w)))}" fill-opacity="{random.uniform(*op):.2f}"/>')
    g = f'<g fill="{col}" filter="url(#{filt})">{"".join(out)}</g>'
    if clip: return f'<g clip-path="url(#{s.clip(poly)})">{g}</g>'
    return g

def drag(a, b, inward, n=10, ln=(6, 22), w=(1.5, 4), col=INK, op=1, filt="ink"):
    """black brush drags from edge a-b, pointing in direction `inward` (degrees)"""
    out = []
    for _ in range(n):
        p = lerp(a, b, random.random()); ang = inward + random.uniform(-8, 8)
        out.append(f'<polygon points="{pts(flick_poly(p[0], p[1], ang, random.uniform(*ln), random.uniform(*w), .06))}"/>')
    return f'<g fill="{col}" fill-opacity="{op}" filter="url(#{filt})">{"".join(out)}</g>'

def taper(pl, w0=1, w1=3, w2=.5, col=PAPER, op=1, filt="ink"):
    n = len(pl)
    if n < 2: return ""
    L, R = [], []
    for i, (x, y) in enumerate(pl):
        a = pl[max(i - 1, 0)]; b = pl[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1
        t = i / (n - 1); w = (w0 + (w1 - w0) * t * 2) if t < .5 else (w1 + (w2 - w1) * (t - .5) * 2)
        L.append((x - dy / m * w / 2, y + dx / m * w / 2)); R.append((x + dy / m * w / 2, y - dx / m * w / 2))
    return f'<polygon points="{pts(L + R[::-1])}" fill="{col}" fill-opacity="{op}" filter="url(#{filt})"/>'

def seg(a, b, k=6, amp=1.2):
    return [(lerp(a, b, i / k)[0] + (random.uniform(-amp, amp) if 0 < i < k else 0),
             lerp(a, b, i / k)[1] + (random.uniform(-amp, amp) if 0 < i < k else 0)) for i in range(k + 1)]

def rim(a, b, w=3, col=PAPER, op=1, filt="ink", k=6):
    """tapered rim light from a to b (thick in the middle)"""
    return taper(seg(a, b, k), w * .3, w, w * .2, col, op, filt)

def rimpath(pl, w=3, col=PAPER, op=1, filt="ink"): return taper(pl, w * .3, w, w * .2, col, op, filt)

def streaks(box, n, ang=100, ln=(20, 90), w=(.6, 1.6), col=PAPER, op=(.15, .6), filt="none"):
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); out = []
    for _ in range(n):
        x = random.uniform(box[0], box[2]); y = random.uniform(box[1], box[3]); l = random.uniform(*ln)
        out.append(f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x + dx * l)}" y2="{f(y + dy * l)}" stroke-width="{random.uniform(*w):.2f}" stroke-opacity="{random.uniform(*op):.2f}"/>')
    fl = f' filter="url(#{filt})"' if filt != "none" else ""
    return f'<g stroke="{col}" stroke-linecap="round"{fl}>{"".join(out)}</g>'

def speck(box, n, r=(.6, 1.8), col=PAPER, op=(.3, .9), poly=None):
    out = []; k = 0
    while k < n:
        x = random.uniform(box[0], box[2]); y = random.uniform(box[1], box[3])
        if poly and not _inside((x, y), poly): continue
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{random.uniform(*r):.1f}" fill-opacity="{random.uniform(*op):.2f}"/>'); k += 1
    return f'<g fill="{col}">{"".join(out)}</g>'

def G(i, body): return f'<g id="{i}">{body}</g>'
def hs(name, *items): return f'<g id="hs_{name}">{"".join(items)}</g>'
def clipg(s, poly, body): return f'<g clip-path="url(#{s.clip(poly)})">{body}</g>'
def rect(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def text(x, y, t, size=14, col=INK, rot=0, anchor="middle", w="bold", op=1, fam="DejaVu Sans Mono, monospace", filt="ink"):
    return f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{col}" fill-opacity="{op}" text-anchor="{anchor}" transform="rotate({rot} {f(x)} {f(y)})" filter="url(#{filt})">{t}</text>'

def finish(s, out, grain=.22):
    s.fg.append(s.grain(grain)); pin_hotspots(s, out); s.save(out)

def clip_convex(subject, clip):
    """Sutherland-Hodgman: clip polygon `subject` by convex polygon `clip` (either winding)."""
    def side(a, b, p): return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    n = len(clip); sgn = 1 if sum(side(clip[i], clip[(i + 1) % n], clip[(i + 2) % n]) for i in range(n)) > 0 else -1
    out = list(subject)
    for i in range(n):
        a, b = clip[i], clip[(i + 1) % n]; inp = out; out = []
        if not inp: break
        for j in range(len(inp)):
            p, q = inp[j], inp[(j + 1) % len(inp)]
            ip, iq = side(a, b, p) * sgn >= 0, side(a, b, q) * sgn >= 0
            if ip: out.append(p)
            if ip != iq:
                dp, dq = side(a, b, p), side(a, b, q); t = dp / (dp - dq)
                out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out

def hitbox(x, y, w, h):
    """invisible rect that pins a hotspot group's bbox to the v1 position (no pixels drawn)"""
    return f'<rect class="hitbox" x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="none"/>'

def pin_hotspots(s, outdir):
    """add an invisible v1-sized hitbox to every hs_* group so bboxes stay where the game expects them"""
    import json, os, re
    key = os.path.basename(os.path.normpath(outdir))
    try: table = json.load(open("art/scenes/_v1/hotspots_v1.json")).get(key, {})
    except FileNotFoundError: return
    for i, chunk in enumerate(s.props):
        for hid, (x, y, w, h) in table.items():
            tag = f'<g id="{hid}">'
            if tag in chunk and 'class="hitbox"' not in chunk.split(tag, 1)[1][:200]:
                chunk = chunk.replace(tag, tag + hitbox(x, y, w, h), 1)
        s.props[i] = chunk

def save(s, outdir):
    pin_hotspots(s, outdir); s.save(outdir)

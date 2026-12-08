"""pure: enforce 'ink + paper + one accent' on a finished scene.svg.
- every fill/stroke colour that is not INK, PAPER or the accent snaps to INK or PAPER (by luminance)
- opacity < CUT: the element is dropped (or a <g> hidden); opacity >= CUT: made fully opaque
- glows / gradients / grain overlays are removed (they make greys)
Texture filters (brush / dry*) stay: their alpha is thresholded noise, i.e. paper texture, not a grey."""
import re

INK, PAPER = "#0d0c0b", "#efe9d8"
CUT = .4
_TAG = re.compile(r"<(/?)([a-zA-Z]+)([^<>]*?)(/?)>", re.S)
_OP = re.compile(r'\s(fill-opacity|stroke-opacity|opacity)="([0-9.]+)"')
_COL = re.compile(r'(fill|stroke|stop-color)="(#[0-9a-fA-F]{3,6})"')

def _lum(h):
    h = h.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return .3 * r + .59 * g + .11 * b

def purify(path, acc):
    src = open(path).read()
    keep = {INK, PAPER, acc.lower()}
    head, body = src.split("</defs>", 1) if "</defs>" in src else ("", src)
    out = []; pos = 0; skip_depth = 0; stack = []
    def fixcol(m):
        k, c = m.group(1), m.group(2).lower()
        if c in keep: return m.group(0)
        return f'{k}="{INK if _lum(c) < .35 else PAPER}"'
    for m in _TAG.finditer(body):
        text = body[pos:m.start()]; pos = m.end()
        close, name, attrs, selfc = m.group(1), m.group(2), m.group(3), m.group(4)
        if skip_depth:
            if close: skip_depth -= 1
            elif not selfc: skip_depth += 1
            continue
        out.append(text)
        if close:
            out.append(m.group(0)); continue
        bad = ('url(#grain)' in attrs or 'url(#glow)' in attrs or 'url(#ledglow)' in attrs or 'url(#soft)' in attrs)
        ops = [float(v) for _, v in _OP.findall(attrs)]
        if bad or (ops and min(ops) < CUT):
            if not selfc: skip_depth = 1
            continue
        attrs = _OP.sub("", attrs)
        attrs = _COL.sub(fixcol, attrs)
        out.append(f"<{name}{attrs}{selfc}>")
    out.append(body[pos:])
    open(path, "w").write(head + ("</defs>" if head else "") + "".join(out))

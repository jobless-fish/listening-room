# local helpers for S04-S06 scenes (does not touch art/lib/ink.py)
import sys, random, math
sys.path.insert(0,"art/lib")
from ink import *
def ellpoly(cx,cy,rx,ry,n=18,j=0.15):
    return [(cx+math.cos(i/n*6.283)*rx*random.uniform(1-j,1+j),cy+math.sin(i/n*6.283)*ry*random.uniform(1-j,1+j)) for i in range(n)]
def crack(s,x,y,ang,ln,col=PAPER,w=1.3,op=.8,fork=True):
    out=[f"M{f(x)},{f(y)}"]; a=math.radians(ang); px,py=x,y; tot=0
    while tot<ln:
        st=random.uniform(8,22); a+=random.uniform(-.5,.5)
        px+=math.cos(a)*st; py+=math.sin(a)*st; tot+=st; out.append(f"L{f(px)},{f(py)}")
        if fork and random.random()<.25:
            b=a+random.choice((-1,1))*random.uniform(.5,1); out.append(f"M{f(px)},{f(py)}L{f(px+math.cos(b)*14)},{f(py+math.sin(b)*14)}M{f(px)},{f(py)}")
    return f'<path d="{"".join(out)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" filter="url(#ink)"/>'
def stain(s,cx,cy,rx,ry,col=PAPER,gap=6,r=1.3,op=.7):
    poly=ellpoly(cx,cy,rx,ry,14,.25); return s.dots(poly,gap,r,col,op=op)
def web(x,y,dx,dy,R,col=PAPER,op=.7):
    # cobweb fan in corner: spokes and arcs; (dx,dy) signs point into the room
    out=[]; angs=[0,22,45,68,90]
    pts=[]
    for a in angs:
        r=math.radians(a); ex=x+dx*math.cos(r)*R; ey=y+dy*math.sin(r)*R; out.append(f"M{f(x)},{f(y)}L{f(ex)},{f(ey)}"); pts.append((a,r))
    for k in (.3,.55,.8):
        d="M"
        for i,(a,r) in enumerate(pts):
            px=x+dx*math.cos(r)*R*k; py=y+dy*math.sin(r)*R*k
            sag=1-.1*math.sin(i*1.3)
            d+=("" if i==0 else "Q"+f(x+dx*math.cos(r-.4)*R*k*.8)+","+f(y+dy*math.sin(r-.4)*R*k*.8)+" ")+f"{f(px)},{f(py)} "
        out.append(d)
    return f'<path d="{"".join(out)}" fill="none" stroke="{col}" stroke-width=".9" stroke-opacity="{op}" stroke-linecap="round"/>'
def sw(a=1,b=3): return random.uniform(a,b)
def hatch_rect(s,x0,y0,x1,y1,ang,gap,col,w=1.1,op=.8,brk=.2):
    return s.ang_lines([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],ang,gap,col,w,op,brk)
def wobL(s,a,b,w=2,col=INK,op=1):
    # slightly broken line: two segments with varied width
    m=random.uniform(.35,.65); mx=a[0]+(b[0]-a[0])*m+random.uniform(-1.5,1.5); my=a[1]+(b[1]-a[1])*m+random.uniform(-1.5,1.5)
    return s.L(a,(mx,my),w*random.uniform(.8,1.2),col,op)+s.L((mx,my),b,w*random.uniform(.8,1.2),col,op)
def hs(name,content): return f'<g id="hs_{name}">{content}</g>'
def txt(x,y,t,size,fill=INK,rot=0,weight="bold",fam="DejaVu Sans Mono, monospace",anchor="middle",op=1):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" fill-opacity="{op}" font-family="{fam}" font-weight="{weight}" text-anchor="{anchor}" transform="rotate({rot} {f(x)} {f(y)})" filter="url(#ink)">{t}</text>'
# axis-aligned lines have a zero-size bbox and vanish under an SVG filter: nudge them
_L0=Scene.L
def _L(self,a,b,w=2,col=INK,op=1,filt="ink"):
    a=(a[0],a[1]); b=(b[0],b[1])
    if abs(a[0]-b[0])<.6: b=(a[0]+.7,b[1])
    if abs(a[1]-b[1])<.6: b=(b[0],a[1]+.7)
    return _L0(self,a,b,w,col,op,filt)
Scene.L=_L

# local helpers for room scenes (S07-S09); does not modify art/lib/ink.py
import sys, random, math
sys.path.insert(0,"art/lib")
from ink import *

def blob(cx,cy,r,n=9,j=.35):
    p=[]
    for i in range(n):
        a=i/n*6.283; rr=r*random.uniform(1-j,1+j); p.append((cx+math.cos(a)*rr*1.4,cy+math.sin(a)*rr*.7))
    return p
def stains(s,layer,box,n,col=INK,op=.35,rmax=40):
    for _ in range(n):
        x=random.uniform(box[0],box[2]); y=random.uniform(box[1],box[3])
        layer.append(s.P(blob(x,y,random.uniform(8,rmax)),col,0,op=op*random.uniform(.5,1),filt="soft" if random.random()<.5 else "ink"))
def crack(s,layer,x,y,ln=90,col=INK,w=1.4,op=.8,ang=90):
    d=f"M{f(x)},{f(y)}"; a=math.radians(ang)
    for _ in range(int(ln/12)):
        a+=random.uniform(-.7,.7); x+=math.cos(a)*random.uniform(6,16); y+=math.sin(a)*random.uniform(6,16); d+=f"L{f(x)},{f(y)}"
    layer.append(s.path(d,"none",w,col,op))
def rect(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def hatch(s,layer,poly,ang=60,gap=7,col=INK,w=1.2,op=.8,brk=.2): layer.append(s.ang_lines(poly,ang,gap,col,w,op,brk))
def shadow(s,layer,poly,col=INK,op=.55): layer.append(s.P(poly,col,0,op=op))
def txt(x,y,t,size=14,col=INK,rot=0,anchor="middle",w="bold",op=1):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans Mono, monospace" font-weight="{w}" font-size="{size}" fill="{col}" fill-opacity="{op}" text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{t}</text>'
def hs(name,*items): return f'<g id="hs_{name}">{"".join(items)}</g>'
def paper_edge(s,layer,x,y,w,h,col=PAPER,sw=2.2,curl=6):
    """a sheet of paper with a curled corner"""
    layer.append(s.P([(x,y),(x+w,y),(x+w,y+h-curl),(x+w-curl,y+h),(x,y+h)],col,sw))
    layer.append(s.P([(x+w-curl,y+h),(x+w,y+h-curl),(x+w-curl,y+h-curl)],INK,1,op=.7))
def floor_lines(s,layer,poly,n,col=PAPER,w=1.3,op=.6,y0=None,y1=H,x0=-16,x1=18,step=78):
    c=s.clip(poly); o=[]
    for i in range(x0,x1):
        x=s.VP[0]+i*step; a=(s.VP[0]+(x-s.VP[0])*.3,s.VP[1]+ (y0-s.VP[1])*1 if y0 else s.VP[1]+60)
        o.append(f'M{f(a[0])},{f(a[1])}L{f(x)},{f(y1)}')
    layer.append(f'<g clip-path="url(#{c})"><path d="{"".join(o)}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" fill="none"/></g>')
def finish(s,out,n_dust=45,box=(300,200,800,780),g=.28):
    s.fg.append(s.dust(n_dust,box)); s.fg.append(s.grain(g)); s.save(out)

def sL(s,a,b,w=2,col=INK,op=1):
    """line safe for the ink filter (axis-aligned lines have an empty bbox and vanish)"""
    a=(a[0],a[1]); b=(b[0],b[1])
    if abs(a[0]-b[0])<.5: b=(b[0]+.8,b[1])
    if abs(a[1]-b[1])<.5: b=(b[0],b[1]+.8)
    return s.L(a,b,w,col,op)

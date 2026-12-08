import sys; sys.path.insert(0,"art/lib")
from ink import *
import random, math
def water(s,poly,col=PAPER,n=60,w=(1,3),ln=(30,120),op=.9,seed=None):
    """still water: horizontal white strokes, thicker toward the bottom"""
    c=s.clip(poly); xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; out=[]
    y0,y1=min(ys),max(ys)
    for _ in range(n):
        t=random.random()**.8; y=y0+(y1-y0)*t; x=random.uniform(min(xs)-40,max(xs)); l=random.uniform(*ln)*(0.5+t)
        ww=w[0]+(w[1]-w[0])*t
        out.append(f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x+l)}" y2="{f(y)}" stroke="{col}" stroke-width="{ww:.1f}" stroke-opacity="{op*random.uniform(.5,1):.2f}" stroke-linecap="round"/>')
    return f'<g clip-path="url(#{c})" filter="url(#ink)">{"".join(out)}</g>'
def plank_lines(s,poly,x0,x1,ybase,ytop,col=PAPER,w=1.6,op=.7):
    pass
def grain_lines(s,poly,ang=90,gap=9,col=PAPER,w=1,op=.6,brk=.25):
    return s.ang_lines(poly,ang,gap,col,w,op,brk)
def knot(s,x,y,r=5,col=PAPER,op=.7):
    return s.ell(x,y,r,r*1.6,"none",1.2,col,op)
def rope_coil(s,cx,cy,rx,ry,turns,col,w=2.6):
    o=[]
    for i in range(turns):
        k=i/turns; o.append(s.ell(cx,cy+i*2.2,rx*(1-k*.45),ry*(1-k*.45),"none",w,col))
    return "".join(o)
def moon(s,cx,cy,r,acc):
    o=[]
    for i,(rr,op) in enumerate([(r*3.2,.08),(r*2.4,.12),(r*1.7,.2),(r*1.3,.3)]):
        o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(rr)}" fill="{acc}" fill-opacity="{op}"/>')
    o.append(s.ell(cx,cy,r,r,PAPER,0))
    # crater cut
    o.append(s.ell(cx-r*.3,cy-r*.2,r*.22,r*.18,INK,0,op=.18))
    return "".join(o)
def hl(s,x0,x1,y,w,col=PAPER,op=1):
    """horizontal line as a thin polygon (a zero-height <line> breaks the ink filter box)"""
    return s.P([(x0,y-w/2),(x1,y-w/2),(x1,y+w/2),(x0,y+w/2)],col,0,op=op)
def circ(cx,cy,r,n=28): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]

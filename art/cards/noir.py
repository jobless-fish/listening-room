"""Noir (Sin City-adjacent) helpers for the chapter/ending cards. Cards only; not shared with art/lib/ink.py.
Black mass, hard white cuts, ragged brush edges, one accent colour."""
import math, random
from cardlib import *

RED="#c8141e"; YEL="#d9c23a"; BLUE="#5f9fd6"

def rag(pts,amp=3.0,step=7,closed=True,smooth=2):
    """subdivide a polyline/polygon and push each point sideways by smoothed noise -> torn brush edge"""
    src=list(pts)+([pts[0]] if closed else [])
    out=[]
    for i in range(len(src)-1):
        (x0,y0),(x1,y1)=src[i],src[i+1]; L=math.hypot(x1-x0,y1-y0); n=max(1,int(L/step))
        nx,ny=(-(y1-y0)/(L or 1),(x1-x0)/(L or 1))
        for k in range(n):
            t=k/n; out.append([x0+(x1-x0)*t,y0+(y1-y0)*t,nx,ny])
    if not closed: out.append([src[-1][0],src[-1][1],out[-1][2],out[-1][3]])
    noise=[random.gauss(0,1) for _ in out]
    for _ in range(smooth):
        noise=[(noise[i-1]+noise[i]*2+noise[(i+1)%len(noise)])/4 for i in range(len(noise))]
    # occasional sharp tooth (dry brush bite)
    res=[]
    for (x,y,nx,ny),z in zip(out,noise):
        a=amp*z*1.8+(amp*random.uniform(1.5,3) if random.random()<.04 else 0)
        res.append((x+nx*a,y+ny*a))
    return res

def mass(c,pts,fill=INK,amp=3,step=7):
    c.shape(P(rag(pts,amp,step)),fill,"none",0)

def brush(c,pts,w0,w1,col=INK,amp=1.6,n=10,dry=0,drycol=None):
    """tapered brush stroke along spline(pts); dry>0 adds streak gaps of drycol near the tail"""
    ctr=spline(pts,n); poly,L,R=ribbon(ctr,w0,w1)
    c.shape(P(rag(poly,amp,5)),col,"none",0)
    if dry:
        drycol=drycol or PAPER
        for k in range(dry):
            off=random.uniform(-.4,.4); t0=random.uniform(.35,.8)
            seg=[]
            for i in range(int(t0*(len(ctr)-1)),len(ctr)):
                (lx,ly),(rx,ry)=L[i],R[i]; seg.append((lx*(.5+off)+rx*(.5-off),ly*(.5+off)+ry*(.5-off)))
            if len(seg)>2: c.shape(P(seg,False),"none",drycol,random.uniform(.6,1.6))

def splat(c,cx,cy,r,col=RED,drops=14,dirang=None,spread=1.0,lobes=11):
    pts=[]
    for k in range(lobes*3):
        a=k/(lobes*3)*6.283; rr=r*(1+.35*math.sin(a*lobes/2+random.uniform(0,1))*random.uniform(.4,1))
        if random.random()<.15: rr*=random.uniform(1.2,1.7)
        pts.append((cx+math.cos(a)*rr,cy+math.sin(a)*rr*.85))
    c.shape(P(rag(pts,r*.05,4)),col,"none",0)
    for _ in range(drops):
        a=random.uniform(0,6.283) if dirang is None else dirang+random.gauss(0,.5*spread)
        d=r*random.uniform(1.2,3.2); s=r*random.uniform(.05,.22)
        x,y=cx+math.cos(a)*d,cy+math.sin(a)*d
        c.circ(x,y,s,col,"none",0)
        if random.random()<.4:  # elongated tail toward centre
            c.shape(P([(x+math.cos(a+1.57)*s*.8,y+math.sin(a+1.57)*s*.8),(x-math.cos(a)*s*4,y-math.sin(a)*s*4),(x+math.cos(a-1.57)*s*.8,y+math.sin(a-1.57)*s*.8)]),col,"none",0)

def drip(c,x,y,L,w=4,col=RED):
    c.shape(P([(x-w/2,y),(x+w/2,y),(x+w*.35,y+L),(x-w*.35,y+L)]),col,"none",0)
    c.circ(x,y+L,w*.75,col,"none",0)

def rain(c,n,box=(0,0,W,H),ang=78,ln=(20,70),col=PAPER,op=(.15,.6),w=(.6,1.6)):
    x0,y0,x1,y1=box; a=math.radians(ang); o=[]
    for _ in range(n):
        x=random.uniform(x0,x1); y=random.uniform(y0,y1); l=random.uniform(*ln)
        o.append(f'<path d="M{f(x)},{f(y)}l{f(math.cos(a)*l)},{f(math.sin(a)*l)}" stroke="{col}" stroke-width="{random.uniform(*w):.2f}" stroke-opacity="{random.uniform(*op):.2f}" stroke-linecap="round"/>')
    c.add("".join(o))

def cone(apex,ang,spread,L,near=0):
    """light cone polygon from apex along ang (deg), half-angle spread (deg)"""
    a=math.radians(ang); s=math.radians(spread)
    return [(apex[0]+math.cos(a-s)*near,apex[1]+math.sin(a-s)*near),
            (apex[0]+math.cos(a-s)*L,apex[1]+math.sin(a-s)*L),
            (apex[0]+math.cos(a)*L*1.04,apex[1]+math.sin(a)*L*1.04),
            (apex[0]+math.cos(a+s)*L,apex[1]+math.sin(a+s)*L),
            (apex[0]+math.cos(a+s)*near,apex[1]+math.sin(a+s)*near)]

def smoke(c,x,y,h,col=PAPER,drift=60,turns=2.2,w=10,op=.9,seed_off=0):
    """curling smoke: tapering ribbon that thins upward and curls"""
    pts=[]
    for k in range(40):
        t=k/39
        pts.append((x+math.sin(t*turns*6.283+seed_off)*drift*t**1.3+t*drift*.6, y-h*t))
    poly,L,R=ribbon(pts,w*.25,w,wf=lambda t:w*(.25+math.sin(t*3.14)**.7*.9))
    c.shape(P(rag(poly,.8,5)),col,"none",0,fop=op)
    c.shape(P(L,False),"none",col,.7,op=op*.6)

def cutlines(c,box,ang,n,col=PAPER,w=(1,3),ln=(40,200),op=1):
    """hard white slashes (speed/rim cuts)"""
    x0,y0,x1,y1=box; a=math.radians(ang)
    for _ in range(n):
        x=random.uniform(x0,x1); y=random.uniform(y0,y1); l=random.uniform(*ln); ww=random.uniform(*w)
        c.shape(P([(x,y-ww/2),(x+math.cos(a)*l,y+math.sin(a)*l),(x,y+ww/2)]),col,"none",0,fop=op)

def title(c,x,y,t,size=42,col=PAPER,bar=None,ls=4,pad=14):
    """title text; optional solid bar behind it (bar=colour)"""
    if bar:
        wch=size*.6+ls; tw=len(t)*wch
        c.txt.insert(0,f'<path d="{P(rag([(x-tw/2-pad,y-size*.86),(x+tw/2+pad,y-size*.9),(x+tw/2+pad+4,y+size*.3),(x-tw/2-pad-2,y+size*.32)],1.5,6))}" fill="{bar}"/>')
    c.text(x,y,t,size,col=col,ls=ls)

def ink_text(c,x,y,t,size,col=INK,anchor="start",wt="normal",ls=1.2,rot=0,op=1,fam="FreeMono"):
    c.txt.append(f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-size="{size}" font-weight="{wt}" text-anchor="{anchor}" fill="{col}" fill-opacity="{op}" letter-spacing="{ls}" transform="rotate({rot} {f(x)} {f(y)})">{t}</text>')

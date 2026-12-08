import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
RED="#d8231c"
c=Card("ending_full_truth","paper",acc=RED,seed=77)
WL=470            # water line
CXs=528
sx0,sx1,sy0,sy1=CXs-250,CXs+250,170,330
# rays behind sign
for k in range(90):
    a=random.uniform(0,6.283); r0=random.uniform(200,260); r1=r0+random.uniform(40,230)
    p=(CXs+math.cos(a)*r0*1.3,250+math.sin(a)*r0*.8); q=(CXs+math.cos(a)*r1*1.3,250+math.sin(a)*r1*.8)
    if q[1]<WL-20 and p[1]<WL-20: c.line(p,q,random.uniform(.7,1.6),RED,random.uniform(.4,.9))
# halftone glow ring
ring=P([(0,0),(W,0),(W,WL-10),(0,WL-10)])
c.dots(ring,(0,0,W,WL),10,3.2,15,dens=rad(CXs,250,250,440,.55,0.0),col=RED)
def sign(closed):
    # panel
    body=f"M{sx0+22},{sy0}L{sx1-22},{sy0}Q{sx1},{sy0} {sx1},{sy0+22}L{sx1},{sy1-22}Q{sx1},{sy1} {sx1-22},{sy1}L{sx0+22},{sy1}Q{sx0},{sy1} {sx0},{sy1-22}L{sx0},{sy0+22}Q{sx0},{sy0} {sx0+22},{sy0}Z"
    c.shape(body,RED,INK,5)
    inner=f"M{sx0+16},{sy0+16}L{sx1-16},{sy0+16}L{sx1-16},{sy1-16}L{sx0+16},{sy1-16}Z"
    c.shape(inner,"none",INK,1.6)
    bb=(sx0,sy0,sx1,sy1)
    c.hatch(body,bb,40,4.2,.9,INK,dens=ramp(sx0,sy0,sx1,sy1,0,.65))
    c.dots(body,bb,9,2.4,30,dens=ramp(sx0,0,sx1,0,.6,0),col=PAPER)
    for sxx,syy in ((sx0+10,sy0+10),(sx1-10,sy0+10),(sx0+10,sy1-10),(sx1-10,sy1-10)):
        c.circ(sxx,syy,5,PAPER,INK,1.4)
    ex=sx0+92; ey=(sy0+sy1)/2
    c.circ(ex,ey,50,PAPER,INK,3.5) if False else None
    if not closed:
        c.eye(ex,ey,104,46,RED,sw=2.4,iris_fill=INK)
    else:
        c.shape(f"M{ex-52},{ey}C{ex-20},{ey+30} {ex+20},{ey+30} {ex+52},{ey}",stroke=INK,sw=5)
        for k in range(7):
            t=k/6; x=ex-44+88*t; y=ey+22*math.sin(3.14*t)*.9+2
            c.line((x,y),(x+(t-.5)*10,y+14),2)
# casing, chains & bracket
c.line((CXs-170,sy0),(CXs-120,0),3); c.line((CXs+170,sy0),(CXs+120,0),3)
c.line((CXs-166,sy0),(CXs-116,0),1.2,PAPER); c.line((CXs+166,sy0),(CXs+116,0),1.2,PAPER)
sign(False)
c.txt.append(f'<text x="{CXs-30}" y="{(sy0+sy1)/2+34}" font-family="FreeMono" font-weight="bold" font-size="74" fill="{PAPER}" stroke="{INK}" stroke-width="2.4" paint-order="stroke" letter-spacing="-2">ON AIR</text>')
# water
lake=P([(0,WL),(W,WL),(W,H),(0,H)])
# far shore
for x in range(0,W,22):
    hh=random.uniform(8,22); c.shape(f"M{x},{WL}Q{x+5},{WL-hh*1.6} {x+11},{WL}Z",INK,INK,.6)
c.poly([(180,WL),(180,WL-20),(196,WL-32),(212,WL-20),(212,WL)],fill=PAPER,sw=1.6); c.poly([(188,WL-6),(196,WL-6),(196,WL-14),(188,WL-14)],fill=RED,sw=.8)
c.line((0,WL),(W,WL),2)
c.hatch(lake,(0,WL,W,H),0,6,.9,INK,dens=ramp(0,WL,0,H,.55,.2),seglen=(30,150),jit=.5)
# reflection (vertical flip, rippled)
c.add(f'<g filter="url(#ripple)"><g transform="translate(0 {2*WL}) scale(1 -1)">')
sign(True)
c.add('</g></g>')
c.txt.append(f'<g filter="url(#ripple)"><g transform="translate(0 {2*WL}) scale(1 -1)"><text x="{CXs-30}" y="{(sy0+sy1)/2+34}" font-family="FreeMono" font-weight="bold" font-size="74" fill="{PAPER}" stroke="{INK}" stroke-width="2.4" paint-order="stroke" letter-spacing="-2">ON AIR</text></g></g>')
# glow reflected in water (red streak lines)
for k in range(26):
    y=WL+random.uniform(8,300); w=random.uniform(30,200)*(1-(y-WL)/380)
    c.line((CXs-w+random.uniform(-30,30),y),(CXs+w+random.uniform(-30,30),y),random.uniform(.8,2.4),RED,.8)
# ripple rings from a drop at left
for k in range(1,6):
    c.shape(f"M{200-k*40},{660}a{k*40},{k*7} 0 1,0 {k*80},0a{k*40},{k*7} 0 1,0 {-k*80},0Z",stroke=INK,sw=1,op=.7)
c.shape("M200,14L856,14L856,72L200,72Z",PAPER,INK,2)
c.text(W/2,56,"ENDING: THE FULL TRUTH",38,ls=4)
c.grain(500)
print(c.save())

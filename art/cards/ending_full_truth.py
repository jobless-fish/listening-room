import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ending: the full truth. The studio's ON AIR light burning over the black lake where it happened;
# its red reflection breaking up on the water. Red is the one accent (sign + its reflection).
c=Card("ending_full_truth","ink",acc=RED,seed=707)
CX=528; sx0,sx1,sy0,sy1=CX-250,CX+250,170,330; WL=520
# hard red light cuts radiating from the sign
for k in range(46):
    a=random.uniform(0,6.283); r0=random.uniform(250,280); r1=r0+random.uniform(60,300)
    p=(CX+math.cos(a)*r0*1.1,250+math.sin(a)*r0*.62); q=(CX+math.cos(a)*r1*1.1,250+math.sin(a)*r1*.62)
    if p[1]<WL-10 and q[1]<WL-10 and min(p[1],q[1])>112:
        w=random.uniform(1,5); nx,ny=-math.sin(a)*w,math.cos(a)*w
        c.shape(P([(p[0]+nx,p[1]+ny),(q[0],q[1]),(p[0]-nx,p[1]-ny)]),RED,"none",0,fop=random.uniform(.5,1))
# cables up into the dark (rim-lit)
for x0,x1 in ((CX-170,CX-120),(CX+170,CX+120)):
    c.line((x0,sy0),(x1,0),5,INK); c.line((x0+3,sy0),(x1+3,0),1.2,PAPER,.8)
def sign(dy=0,flip=False):
    pts=[(sx0,sy0),(sx1,sy0),(sx1,sy1),(sx0,sy1)]
    c.shape(P(rag(pts,1.5,6)),INK,"none",0)
    c.shape(P(rag([(sx0+14,sy0+14),(sx1-14,sy0+14),(sx1-14,sy1-14),(sx0+14,sy1-14)],1.5,6)),RED,"none",0)
    c.hatch(P([(sx0+14,sy0+14),(sx1-14,sy0+14),(sx1-14,sy1-14),(sx0+14,sy1-14)]),(sx0,sy0,sx1,sy1),35,5,1.1,INK,dens=ramp(sx0,sy0,sx1,sy1,.0,.55),seglen=(20,60))
    for x,y in ((sx0+7,sy0+7),(sx1-7,sy0+7),(sx0+7,sy1-7),(sx1-7,sy1-7)): c.circ(x,y,4,PAPER,"none",0)
sign()
c.txt.append(f'<text x="{CX}" y="{(sy0+sy1)/2+36}" font-family="FreeMono" font-weight="bold" font-size="104" text-anchor="middle" fill="{PAPER}" stroke="{INK}" stroke-width="3" paint-order="stroke" letter-spacing="6">ON AIR</text>')
# ---------------- far shore: reeds and the dark house, rim-lit
c.shape(P(rag([(0,WL-6),(W,WL-10),(W,WL+4),(0,WL+4)],1.5,6)),INK,"none",0)
for k in range(110):
    x=random.choice([random.uniform(-10,330),random.uniform(720,W+10)]); h=random.uniform(30,150)
    brush(c,[(x,WL+4),(x+random.uniform(-8,8),WL-h*.5),(x+random.uniform(-26,26),WL-h)],5,1,INK,amp=.4,n=5)
    if random.random()<.35: c.curve([(x+2,WL),(x+2,WL-h*.5),(x+random.uniform(-10,10),WL-h*.9)],1,PAPER,.5,5)
# house on the far shore, one window red
hx=880
mass(c,[(hx,WL-2),(hx,WL-60),(hx+40,WL-96),(hx+80,WL-60),(hx+80,WL-2)],INK,1)
c.shape(P(rag([(hx,WL-60),(hx+40,WL-96),(hx+80,WL-60)],1,5),False),"none",PAPER,1.4,op=.7)
c.shape(P([(hx+30,WL-40),(hx+44,WL-40),(hx+44,WL-24),(hx+30,WL-24)]),RED,"none",0)
c.line((0,WL+2),(W,WL-2),1.6,PAPER,.7)
# ---------------- water: white cuts, red broken reflection of the sign
for k in range(160):
    y=random.uniform(WL+8,H); x=random.uniform(-40,W)
    l=random.uniform(20,140)*(.4+(y-WL)/(H-WL)); w=random.uniform(.8,3)*(.4+(y-WL)/(H-WL))
    c.shape(P([(x,y),(x+l*.5,y-w*.6),(x+l,y),(x+l*.5,y+w*.4)]),PAPER,"none",0,fop=random.uniform(.15,.6))
for k in range(30):  # reflection: red bars, breaking up with depth
    t=k/29; y=WL+18+t*250; half=(250-t*80)*random.uniform(.6,1.05)
    x=CX+random.uniform(-20,20)
    segs=random.randint(1,3+int(t*4))
    for s in range(segs):
        a=x-half+random.uniform(0,half*2*.7); b=a+random.uniform(20,half*2/segs)
        th=random.uniform(3,9)*(1-t*.5)
        c.shape(P(rag([(a,y),(b,y-1),(b,y+th),(a,y+th)],.8,5)),RED,"none",0,fop=.95-t*.4)
# two pairs of eyes in the black water, watching the light (no faces, no bodies)
def eyes(x,y,s,look=(0,0),lid=0.0):
    for dx in (-s*1.5,s*1.5):
        al=[(x+dx-s,y),(x+dx,y-s*.42*(1-lid)),(x+dx+s,y),(x+dx,y+s*.36)]
        c.shape(P(spline(al+al[:3],5)[5:-5]),PAPER,"none",0)
        c.circ(x+dx+look[0],y+look[1]+1,s*.28,INK,"none",0)
eyes(190,612,15,(3,0))
eyes(300,650,13,(2,4),lid=.45)
# mirrored, rippled letters in the reflection
c.txt.append(f'<g filter="url(#ripple)" opacity=".55"><g transform="translate(0 {2*WL+70}) scale(1 -1)"><text x="{CX}" y="{(sy0+sy1)/2+36}" font-family="FreeMono" font-weight="bold" font-size="104" text-anchor="middle" fill="{INK}" letter-spacing="6">ON AIR</text></g></g>')
title(c,W/2,78,"ENDING: THE FULL TRUTH",38,PAPER,bar=INK,ls=4)
c.grain(600,PAPER)
print(c.save())

import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
CY_="#43b8d0"
c=Card("card_ch4","ink",acc=CY_,seed=44)
# backdrop: faint falling-rain white strokes
c.hatch(P([(0,0),(W,0),(W,H),(0,H)]),(0,0,W,H),84,11,.6,PAPER,dens=rad(380,300,150,560,0,.16),seglen=(20,60))
MX=360
# ---- mic head
hc=(MX,215); hr=88
c.circ(*hc,hr,INK,PAPER,3)
hd=f"M{hc[0]-hr},{hc[1]}a{hr},{hr} 0 1,0 {2*hr},0a{hr},{hr} 0 1,0 {-2*hr},0Z"
hb=(hc[0]-hr,hc[1]-hr,hc[0]+hr,hc[1]+hr)
c.hatch(hd,hb,45,7,.8,PAPER,dens=lambda x,y:.9)
c.hatch(hd,hb,-45,7,.8,PAPER,dens=lambda x,y:.9)
# big eye behind the mesh
c.eye(hc[0],hc[1],150,46,CY_,sw=2)
c.hatch(hd,hb,45,6,.7,PAPER,dens=lambda x,y:.5,op=.8); c.hatch(hd,hb,-45,6,.7,PAPER,dens=lambda x,y:.5,op=.8)
# collar ring
c.shape(f"M{MX-62},{hc[1]+hr-8}L{MX+62},{hc[1]+hr-8}L{MX+48},{hc[1]+hr+28}L{MX-48},{hc[1]+hr+28}Z",PAPER,INK,2.6)
c.hatch(f"M{MX-62},{hc[1]+hr-8}L{MX+62},{hc[1]+hr-8}L{MX+48},{hc[1]+hr+28}L{MX-48},{hc[1]+hr+28}Z",(MX-62,hc[1]+hr-8,MX+62,hc[1]+hr+28),80,4,.8,INK,dens=ramp(MX-60,0,MX+60,0,0,1))
# ---- handle
top=hc[1]+hr+28; bot=585
hd2=f"M{MX-44},{top}L{MX+44},{top}L{MX+38},{bot}L{MX-38},{bot}Z"
c.shape(hd2,PAPER,INK,2.8)
c.hatch(hd2,(MX-44,top,MX+44,bot),82,4,.9,INK,dens=ramp(MX-44,0,MX+44,0,.05,1))
c.dots(hd2,(MX-44,top,MX+44,bot),7,1.6,20,dens=ramp(MX-44,0,MX,0,.7,0))
# ---- hand: back of hand + sleeve (comes from the right)
back=[(MX+20,330),(600,310),(720,350),(790,420),(W+10,360),(W+10,640),(790,600),(700,540),(560,530),(MX+20,520)]
bd=P(spline(back,4))
c.shape(bd,PAPER,INK,2.8)
bb=bbox(back)
c.hatch(bd,bb,70,5,.8,INK,dens=ramp(560,320,560,540,.0,.85),seglen=(20,50))
# tendons
for k in range(4):
    c.curve([(520,360+k*38),(600,365+k*36),(690,392+k*30)],1,INK,.8,6)
# sleeve: dark with halftone
sl=[(790,404),(W+10,340),(W+10,660),(790,610)]
sd=P(sl)
c.shape(sd,"#1b1a18",PAPER,2.6)
c.dots(sd,bbox(sl),9,2.6,35,dens=ramp(790,0,W,0,.2,1),col=PAPER)
c.curve([(795,408),(805,500),(795,606)],2,PAPER,1,6)
# fingers wrapped around the handle (front view, knuckles on the left)
for i,yy in enumerate((372,418,462,506)):
    x0=MX-100+i*6; x1=560
    d=f"M{x0+18},{yy-20}L{x1},{yy-20}L{x1},{yy+20}L{x0+18},{yy+20}Q{x0-10},{yy+20} {x0-10},{yy}Q{x0-10},{yy-20} {x0+18},{yy-20}Z"
    c.shape(d,PAPER,INK,2.6)
    c.hatch(d,(x0-10,yy-20,x1,yy+20),20,3.3,.9,INK,dens=ramp(0,yy-20,0,yy+20,.05,1.0))
    for t in (.26,.58):
        xx=x0+(x1-x0)*t; c.curve([(xx,yy-19),(xx+4,yy),(xx,yy+19)],1.1,INK,.9,4)
    c.dots(d,(x0-10,yy-20,x0+60,yy+20),6,1.2,30,dens=lambda x,y:.5)
# thumb over the top
c_th=finger(c,[(580,330),(480,318),(400,328),(335,342)],54,40,nail=True,shade_side=1)
# ---- cable -> water
cab=spline([(MX,bot),(MX+6,630),(MX-10,670),(MX+28,715),(MX+34,760)],12)
pol,Lc,Rc=ribbon(cab[:22],34,24)
cd=P(pol); c.shape(cd,INK,PAPER,2.4)
for k in range(0,len(Lc),2):
    c.line(Lc[k],Rc[min(k+1,len(Rc)-1)],1.1,PAPER,.9)
# strands unravel into water
STR=cab[20:]
for k,off in enumerate((-13,-6,0,6,13)):
    pts=[(x+off*(1+i*.12)+math.sin(i*.9+k)*3,y) for i,(x,y) in enumerate(STR)]
    c.curve(pts,1.4,PAPER,.9,3)
# water column widening to the lake
wx=MX+30; ytop=660
ys_=[ytop-20+i*(775-ytop+20)/12 for i in range(13)]
Lw=[(wx-14-(y-ytop+20)*.17+math.sin(i*1.3)*5,y) for i,y in enumerate(ys_)]
Rw=[(wx+14+(y-ytop+20)*.17+math.sin(i*1.1+2)*5,y) for i,y in enumerate(ys_)]
col=P(spline(Lw,5)+spline(Rw,5)[::-1])
c.shape(col,CY_,"none",0,fop=.4)
c.hatch(col,(wx-90,ytop-20,wx+90,780),88,4.5,.9,PAPER,dens=lambda x,y:.9,seglen=(10,40))
# lake surface and ripples
LY=760
lake=P([(0,LY-70),(W,LY-70),(W,H),(0,H)])
c.hatch(lake,(0,LY-70,W,H),0,7,.8,PAPER,dens=ramp(0,LY-70,0,H,.1,.55),seglen=(18,80),jit=.5)
for k in range(1,9):
    rx=60*k+30; ry=9*k+5
    for sg in range(5):
        a0=random.uniform(0,6.28); sp=random.uniform(.6,1.4)
        pts=[(wx+math.cos(a0+sp*t/7)*rx,LY+math.sin(a0+sp*t/7)*ry) for t in range(8)]
        pp=[p for p in pts if 0<p[0]<W]
        if len(pp)>2: c.curve(pp,1.3,CY_ if k%2 else PAPER,max(.3,1-k*.09),3)
# reflected eye in the ripples (in-world reflection, small)
c.eye(760,740,120,30,CY_,sw=1.4,look=(0,2))
# bubbles
for k in range(14):
    c.circ(wx+random.uniform(-60,60),random.uniform(650,740),random.uniform(2,6),"none",PAPER,1)
c.text(W/2,60,"CHAPTER 4: LILY AND THE WATER",42,ls=3,col=PAPER)
c.grain(700,PAPER)
print(c.save())

import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
c=Card("card_ch1","paper",acc="#58b08a",seed=11)
HZ=372
# sky haze lines near horizon
sky=P([(0,250),(W,250),(W,HZ),(0,HZ)])
c.hatch(sky,(0,250,W,HZ),0,6,.7,dens=ramp(0,250,0,HZ,0,.7),seglen=(40,160))
# ground
gr=P([(0,HZ),(W,HZ),(W,H),(0,H)])
c.hatch(gr,(0,HZ,W,H),0,5,.9,dens=ramp(0,H,0,HZ,.05,1.0),seglen=(20,90),jit=.5)
c.hatch(gr,(0,HZ,W,H),-8,9,.7,dens=ramp(0,H,0,HZ,0,.7),seglen=(20,60))
c.line((0,HZ),(W,HZ),1.6)
# far trees + house
for x in range(40,W,26):
    hh=random.uniform(10,26)
    c.shape(f"M{x},{HZ}Q{x+6},{HZ-hh*1.6} {x+13},{HZ}Z",INK,INK,.8)
# house on horizon (centre-right)
hx=640
c.poly([(hx,HZ),(hx,HZ-22),(hx+14,HZ-34),(hx+28,HZ-22),(hx+28,HZ)],fill=PAPER,sw=1.6)
c.poly([(hx+4,HZ-6),(hx+10,HZ-6),(hx+10,HZ-14),(hx+4,HZ-14)],fill=c.acc,sw=1)
c.line((hx+22,HZ-30),(hx+22,HZ-40),2)
# river / tape ribbon
ctr=spline([(520,600),(700,660),(880,600),(840,520),(660,478),(560,455),(740,424),(860,404),(780,390),(690,382),(655,377)],22)
ys=[p[1] for p in ctr]
poly,Lb,Rb=ribbon(ctr,0,0,wf=lambda t:.5*(ys[min(int(t*(len(ys)-1)),len(ys)-1)]-HZ)+3)
d=P(poly)
c.shape(d,PAPER,INK,2.6)
c.shape(d,c.acc,"none",0,fop=.30)
bb=bbox(poly)
c.hatch(d,bb,0,4.2,.9,dens=ramp(0,H,0,HZ,.15,.9),seglen=(10,36))
# along-flow ripple lines
n=len(ctr)
for off in (-.32,-.12,.14,.34):
    seg=[];
    for i in range(0,n-1):
        t=i/(n-1)
        if random.random()<.82:
            a=Lb[i];b=Rb[i]; q=(.5+off, ); 
            x=a[0]*(.5+off)+b[0]*(.5-off); y=a[1]*(.5+off)+b[1]*(.5-off)
            seg.append((x,y))
        else:
            if len(seg)>1: c.curve(seg,.9,INK,.8,3)
            seg=[]
    if len(seg)>1: c.curve(seg,.9,INK,.8,3)
# sprocket / tape-edge ticks across ribbon
for i in range(4,n-2,5):
    a,b=Lb[i],Rb[i]; c.line(a,b,.8,INK,.55)
# cassette in foreground (bottom-left, cropped)
# cast shadow on ground
sh=P([(30,700),(600,640),(640,780),(20,792)])
c.cross(sh,bbox([(30,640),(640,792)]),4,.9,angs=(30,-30),dens=ramp(0,640,0,792,.3,1))
cassette(c,300,610,w=500,rot=-9,label="TAPE 0",eye_acc=c.acc)
# tape leaves cassette bottom and merges into ribbon
# reeds foreground right
for k in range(26):
    x=random.uniform(760,W); y0=H+5; y1=random.uniform(560,700); b=random.uniform(-30,30)
    c.shape(f"M{f(x)},{y0}Q{f(x+b*.3)},{f((y0+y1)/2)} {f(x+b)},{f(y1)}",stroke=INK,sw=random.uniform(1,2.2))
c.text(W/2,92,"CHAPTER 1: TAPE ZERO",44,ls=4)
c.line((300,108),(756,108),1.2,INK,.7)
c.grain(500)
print(c.save())

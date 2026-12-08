import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
OL="#b3a447"
c=Card("ending_tidy_story","paper",acc=OL,seed=88)
CX=528; HZ=520
# ground
gr=P([(0,HZ),(W,HZ),(W,H),(0,H)])
c.hatch(gr,(0,HZ,W,H),0,5.5,.8,INK,dens=ramp(0,H,0,HZ,.05,.85),seglen=(20,90),jit=.5)
c.line((0,HZ),(W,HZ),1.6)
for x in range(0,W,30):
    hh=random.uniform(8,18); c.shape(f"M{x},{HZ}Q{x+6},{HZ-hh*1.6} {x+13},{HZ}Z",INK,INK,.6)
# road from phone base unrolling toward viewer
ctr=spline([(CX,440),(CX-10,500),(CX+30,580),(CX+10,670),(CX,792)],20)
ys=[p[1] for p in ctr]
poly,L,R=ribbon(ctr,0,0,wf=lambda t:8+(ys[min(int(t*(len(ys)-1)),len(ys)-1)]-440)*.85)
c.shape(P(poly),PAPER,INK,2.8)
c.hatch(P(poly),bbox(poly),90,4,.8,INK,dens=ramp(0,440,0,792,.5,.05),seglen=(10,28))
c.dots(P(poly),bbox(poly),8,1.6,15,dens=ramp(0,440,0,792,0,.8))
# centre dashes
for i in range(8,len(ctr)-4,9):
    a,b=ctr[i],ctr[min(i+4,len(ctr)-1)]
    c.line(a,b,2+ (i/len(ctr))*5,OL,1)
# the missing piece: clean-cut gap
gi0,gi1=int(len(ctr)*.55),int(len(ctr)*.8)
gp=[L[gi0]]+[(L[k][0]+random.uniform(-4,4),L[k][1]) for k in range(gi0,gi1)][::5]+[L[gi1]]+[R[gi1]]+[(R[k][0]+random.uniform(-4,4),R[k][1]) for k in range(gi0,gi1)][::-5]+[R[gi0]]
gp=[L[gi0],L[gi1],R[gi1],R[gi0]]
gd=P(gp)
c.shape(gd,INK,INK,3)
gb=bbox(gp)
c.hatch(gd,gb,0,6,.8,PAPER,dens=ramp(0,gb[1],0,gb[3],.7,.15),seglen=(8,26))
# scissor-cut edge marks
for edge in ((L[gi0],R[gi0]),(L[gi1],R[gi1])):
    c.line(edge[0],edge[1],2.4)
    for k in range(10):
        t=k/9; x=edge[0][0]*(1-t)+edge[1][0]*t; y=edge[0][1]*(1-t)+edge[1][1]*t
        c.line((x,y-3),(x,y+3),1.2)
# eye looking up out of the void
mx=(gb[0]+gb[2])/2; my=(gb[1]+gb[3])/2
c.eye(mx,my,min(150,gb[2]-gb[0]-30),30,OL,sw=1.6,look=(0,-3))
# --- telephone
# base
base=f"M{CX-210},{420}Q{CX-215},{300} {CX-150},{268}L{CX+150},{268}Q{CX+215},{300} {CX+210},{420}Q{CX},{446} {CX-210},{420}Z"
c.shape(base,PAPER,INK,3.4)
bb=(CX-215,268,CX+215,446)
c.hatch(base,bb,60,4,.9,INK,dens=ramp(CX-100,0,CX+215,0,0,.9))
c.dots(base,bb,8,2.1,30,dens=ramp(CX-215,0,CX-60,0,.75,0))
# cradle forks
for sx in (-1,1):
    c.shape(P([(CX+sx*150,268),(CX+sx*118,236),(CX+sx*96,238),(CX+sx*118,270)]),PAPER,INK,2.4)
# dial plate
DY=352; DR=98
c.circ(CX,DY,DR+10,PAPER,INK,3)
c.circ(CX,DY,DR,INK,INK,0)
for k in range(10):
    a=math.radians(-60+k*29); c.circ(CX+math.cos(a)*74,DY+math.sin(a)*74,13,PAPER,PAPER,1.4)
c.circ(CX,DY,48,PAPER,INK,2.4)
c.eye(CX,DY,92,32,OL,sw=1.8,look=(2,-2))
c.circ(CX,DY,DR+10,"none",INK,3.4)
# handset on top
hs=[(CX-220,230),(CX-170,176),(CX-60,160),(CX+60,160),(CX+170,176),(CX+220,230)]
hl=spline(hs,10); poly2,L2,R2=ribbon(hl,40,40)
c.shape(P(poly2),PAPER,INK,3)
c.hatch(P(poly2),bbox(poly2),70,3.6,.9,INK,dens=ramp(0,150,0,240,.0,.9))
for sx,px in ((-1,CX-226),(1,CX+226)):
    cp=f"M{px-34},{232}Q{px-44},{190} {px-8},{186}L{px+8},{186}Q{px+44},{190} {px+34},{232}Q{px},{268} {px-34},{232}Z"
    c.shape(cp,PAPER,INK,3)
    c.hatch(cp,(px-44,186,px+44,268),60,3.4,.9,INK,dens=ramp(px-44,0,px+44,0,0 if sx<0 else .9,.9 if sx<0 else 0))
    for k in range(5): c.circ(px+(k-2)*10,236,2.2,INK,INK,0)
# ringing arcs off the earpiece
for k in range(1,5):
    r=20+k*16
    for side,px in ((-1,CX-226),(1,CX+226)):
        c.curve([(px+side*(r*.9)+side*30, 210-r*.8),(px+side*(r+34),212),(px+side*(r*.9)+side*30,214+r*.8)],1.5,INK,1-k*.15,4)
# cord stubs: coil loops where it leaves the base
for k in range(6):
    y=436+k*10; c.curve([(CX-26,y),(CX,y+9),(CX+26,y)],2,INK,1,5)
c.shape("M200,14L856,14L856,72L200,72Z",PAPER,INK,2)
c.text(W/2,56,"ENDING: THE TIDY STORY",38,ls=4)
c.grain(500)
print(c.save())

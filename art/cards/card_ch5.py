import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ch5: Helen's world the night before the hearing. Radio glowing cold blue in the dark;
# bourbon, a spilled bottle of Valium, a cigarette whose smoke curls into a question.
# Props in 1-bit photocopy treatment (black mass, chrome/glass as white bands). No figure, no hand.
c=Card("card_ch5","ink",acc=BLUE,seed=505)
# ---------------- a pool of lamp light on the table: objects read as black against it
TY=600
pool=[(560+math.cos(k/40*6.283)*540,660+math.sin(k/40*6.283)*150) for k in range(40)]
c.shape(P(rag(pool,3,8)),PAPER,"none",0)
c.hatch(P(pool),(0,500,W,H),-3,6,1.2,INK,dens=lambda x,y:max(0,min(1,(((x-560)/540)**2+((y-660)/150)**2-.45)*1.8)),seglen=(30,120))
# ---------------- radio (back left): black box, white cuts, dial = the accent
RX0,RY0,RX1,RY1=60,250,440,536
c.shape(P(rag([(RX0,RY0),(RX1,RY0),(RX1,RY1),(RX0,RY1)],1.5,6)),INK,PAPER,2.4)
c.shape(P(rag([(RX0+6,RY0+6),(RX1-6,RY0+6)],1,6),False),"none",PAPER,1.2,op=.6)
DX0,DY0,DX1,DY1=RX0+30,RY0+30,RX1-30,RY0+120
c.shape(P([(DX0,DY0),(DX1,DY0),(DX1,DY1),(DX0,DY1)]),BLUE,INK,3)
c.hatch(P([(DX0,DY0),(DX1,DY0),(DX1,DY1),(DX0,DY1)]),(DX0,DY0,DX1,DY1),0,4,1,INK,dens=ramp(0,DY0+40,0,DY1,.0,.35),seglen=(30,90))
for k in range(41):
    x=DX0+16+k*(DX1-DX0-32)/40; L=16 if k%5==0 else 8
    c.line((x,DY1-10),(x,DY1-10-L),1.6 if k%5==0 else 1,INK)
for k,t in enumerate(("88","92","96","100","104","108")):
    x=DX0+16+k*8*(DX1-DX0-32)/40
    ink_text(c,x,DY0+30,t,18,INK,anchor="middle",wt="bold",ls=0)
c.line((DX0+232,DY0+4),(DX0+226,DY1-4),3.4,INK)          # needle
# blue glow spilling out of the dial
# speaker slits
for k in range(7):
    y=DY1+34+k*16
    c.shape(P(rag([(RX0+40,y),(RX0+240,y-1),(RX0+240,y+5),(RX0+40,y+6)],.8,5)),PAPER,"none",0,fop=.9-k*.08)
for kx in (330,410):
    c.circ(kx,RY1-70,30,INK,PAPER,2.2)
    c.shape(f"M{kx-22},{RY1-88}A30,30 0 0,1 {kx+14},{RY1-96}","none",PAPER,5)
    c.line((kx,RY1-70),(kx+16,RY1-90),3,PAPER)
c.shape(P(rag([(RX0+10,RY1),(RX1+30,RY1),(RX1+60,RY1+40),(RX0+30,RY1+40)],1.2,6)),INK,"none",0)  # cast shadow
# ---------------- bourbon tumbler (photocopy glass: black mass, white reflection bands)
GC,GT,GB,GR0,GR1=640,380,640,78,66
body=[(GC-GR0,GT),(GC+GR0,GT),(GC+GR1,GB),(GC-GR1,GB)]
c.shape(P(rag(body,.8,5)),INK,"none",0)
c.shape(f"M{GC-GR1},{GB}a{GR1},16 0 1,0 {2*GR1},0Z",INK,"none",0)
for xa,xb,op in ((-70,-58,1),(-48,-44,.7),(30,46,1),(54,58,.8)):
    c.shape(P(rag([(GC+xa,GT+14),(GC+xb,GT+14),(GC+xb*.86,GB-26),(GC+xa*.86,GB-26)],.8,6)),PAPER,"none",0,fop=op)
LV=470
c.shape(f"M{GC-74},{LV}a74,14 0 1,0 148,0a74,14 0 1,0 -148,0Z",INK,PAPER,2.6)        # bourbon surface
c.shape(P([(GC-30,LV-36),(GC+20,LV-44),(GC+28,LV+4),(GC-24,LV+10)]),INK,PAPER,2.4)   # ice
c.shape(f"M{GC-GR0},{GT}a{GR0},16 0 1,0 {2*GR0},0a{GR0},16 0 1,0 {-2*GR0},0Z","none",PAPER,3)   # rim
c.shape(f"M{GC-GR1+6},{GB-14}a{GR1-6},12 0 1,0 {2*GR1-12},0","none",PAPER,4)          # heavy base
# ---------------- Valium bottle on its side, cap off, pills spilled toward the edge
BX0,BX1,BY0,BY1=170,440,648,726
c.shape(P(rag([(BX0,BY0),(BX1,BY0),(BX1,BY1),(BX0,BY1)],1,5)),INK,"none",0)
c.shape(P(rag([(BX0+6,BY0+8),(BX1-6,BY0+8),(BX1-6,BY0+16),(BX0+6,BY0+16)],.8,5)),PAPER,"none",0)  # reflection band
c.shape(P(rag([(BX0+40,BY0+24),(BX1-50,BY0+24),(BX1-50,BY1-10),(BX0+40,BY1-10)],.8,5)),PAPER,"none",0) # label
ink_text(c,BX0+52,BY0+44,"HALE, H.",15,INK,wt="bold",ls=1)
ink_text(c,BX0+52,BY0+64,"DIAZEPAM 5 MG",15,INK,wt="bold",ls=1)
c.line((BX0+52,BY0+72),(BX1-62,BY0+72),1,INK)
c.shape(P(rag([(BX1,BY0-4),(BX1+20,BY0-4),(BX1+20,BY1+4),(BX1,BY1+4)],.8,4)),INK,PAPER,2)      # neck
# cap lying nearby
c.shape(f"M104,620a34,14 0 1,0 68,0a34,14 0 1,0 -68,0Z",INK,PAPER,2)
for k in range(7): c.line((110+k*9,624),(112+k*9,636),1.4,PAPER)
# pills
random.seed(55)
for k in range(26):
    t=random.random(); x=BX1+30+t*300+random.uniform(-30,30); y=BY0+30+t*30+random.uniform(-30,30)
    a=random.uniform(0,180)
    c.add(f'<g transform="rotate({a:.0f} {f(x)} {f(y)})">')
    c.shape(f"M{f(x-9)},{f(y)}a9,6 0 1,0 18,0a9,6 0 1,0 -18,0Z",PAPER,INK,1.2)
    c.line((x,y-5),(x,y+5),1.2,INK)
    c.add('</g>')
# ---------------- ashtray + cigarette, smoke curling into a question mark
AX,AY=860,690
c.shape(f"M{AX-90},{AY}a90,26 0 1,0 180,0a90,26 0 1,0 -180,0Z",INK,PAPER,2.4)
c.shape(f"M{AX-70},{AY+2}a70,17 0 1,0 140,0a70,17 0 1,0 -140,0Z","none",PAPER,1.2,op=.6)
c.shape(P([(AX-30,AY-2),(AX+110,AY-44),(AX+114,AY-34),(AX-26,AY+8)]),PAPER,INK,1.4)
c.shape(P([(AX+86,AY-37),(AX+110,AY-44),(AX+114,AY-34),(AX+90,AY-27)]),INK,"none",0)
TX,TY2=AX+112,AY-40
QX,QY,QR=850,196,70
pts=[(TX,TY2)]
for k in range(1,12):
    t=k/11; pts.append((TX+(QX-TX)*t+math.sin(t*7)*26*(1-t), TY2+(QY+QR+40-TY2)*t))
pts+= [(QX,QY+QR+10)]
pts+= [(QX+math.cos(math.radians(a))*QR,QY+math.sin(math.radians(a))*QR) for a in range(90,-215,-15)]
path=spline(pts,6)
for k,(dw,op,off) in enumerate(((16,.9,0),(6,.45,9),(4,.35,-10),(3,.3,16))):
    pp=[(x+off*math.sin(i*.13),y) for i,(x,y) in enumerate(path)]
    poly,L,R=ribbon(pp,2,2,wf=lambda t,dw=dw:1.5+dw*math.sin(min(1,t*1.15)*3.0)**1.5)
    c.shape(P(rag(poly,.7,4)),PAPER,"none",0,fop=op)
# the dot: a detached puff
c.shape(P(rag([(QX-14+math.cos(a/10*6.283)*16,QY+QR+100+math.sin(a/10*6.283)*9) for a in range(10)],1.2,3)),PAPER,"none",0,fop=.0)
title(c,W/2,90,"CHAPTER 5: THE HEARING",40,PAPER,ls=4)
c.grain(600,PAPER)
print(c.save())

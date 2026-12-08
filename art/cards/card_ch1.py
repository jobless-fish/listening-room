import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ch1: TAPE 0 on the coffee table in the closed house, light through the blinds in hard bands;
# its tape pulled out and spilling off the table like lake water (cold blue accent).
c=Card("card_ch1","ink",acc=BLUE,seed=101)
# ---------------- table top (lit plane) seen from above, blind-light bands
TB=[(60,150),(1000,170),(1056,792),(0,792)]
c.shape(P(rag(TB,2,8)),PAPER,"none",0)
c.hatch(P(TB),(0,150,W,H),88,7,1.2,INK,dens=lambda x,y:.3,seglen=(60,220),jit=.3)   # wood grain
# ---------------- cassette (hard ink)
CX,CY,CW,ROT=420,420,520,-12
ch=CW*.63; x0,y0=CX-CW/2,CY-ch/2; x1,y1=x0+CW,y0+ch
c.add(f'<g transform="rotate({ROT} {CX} {CY})">')
c.shape(P(rag([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],1.2,6)),INK,"none",0)
c.shape(P(rag([(x0+10,y0+10),(x1-10,y0+10),(x1-10,y1-10),(x0+10,y1-10)],1,6)),PAPER,"none",0)
lx0,ly0,lx1,ly1=x0+34,y0+26,x1-34,y0+ch*.42
c.shape(P([(lx0,ly0),(lx1,ly0),(lx1,ly1),(lx0,ly1)]),INK,PAPER,3)
# window + reels
wx0,wy0,wx1,wy1=x0+CW*.2,y0+ch*.5,x1-CW*.2,y0+ch*.82
c.shape(P(rag([(wx0,wy0),(wx1,wy0),(wx1,wy1),(wx0,wy1)],1,6)),INK,"none",0)
for rx,R in ((wx0+(wx1-wx0)*.27,40),(wx0+(wx1-wx0)*.73,22)):
    ry=(wy0+wy1)/2
    c.circ(rx,ry,R,"none",PAPER,1.4)
    c.circ(rx,ry,16,PAPER,"none",0); c.circ(rx,ry,9,INK,"none",0)
    for k in range(6):
        a=k*1.047; c.line((rx+math.cos(a)*9,ry+math.sin(a)*9),(rx+math.cos(a)*14,ry+math.sin(a)*14),2.4,INK)
# trapezoid + screws
c.shape(P([(x0+CW*.22,y1-10),(x0+CW*.28,y1-44),(x1-CW*.28,y1-44),(x1-CW*.22,y1-10)]),INK,"none",0)
for sx,sy in ((x0+24,y0+24),(x1-24,y0+24),(x0+24,y1-24),(x1-24,y1-24)):
    c.circ(sx,sy,6,INK,"none",0); c.line((sx-4,sy),(sx+4,sy),1.6,PAPER)
c.txt.append(f'<g transform="rotate({ROT} {CX} {CY})"><text x="{f(lx0+18)}" y="{f(ly1-14)}" font-family="FreeMono" font-weight="bold" font-size="46" letter-spacing="8" fill="{PAPER}">TAPE 0</text></g>')
c.add('</g>')
# ---------------- blind shadow bands over everything (hard, ragged)
for k in range(-3,8):
    yA=60+k*150; th=58+k*3
    band=[(-60,yA),(W+60,yA-560),(W+60,yA-560+150-th),(-60,yA+150-th)]
    c.shape(P(rag(band,2.2,7)),INK,"none",0,fop=.97)
# black falloff in the far corners
c.shape(P(rag([(0,0),(W,0),(W,150),(0,150)],3,8)),INK,"none",0)
c.shape(P(rag([(0,520),(140,792),(0,792)],3,8)),INK,"none",0)
# ---------------- the tape: pulled out of the cassette, spilling off the table edge like water
def tape(pts,w=12,op=1,n=16):
    ctr=spline(pts,n); m=len(ctr)
    poly,L,R=ribbon(ctr,w,w,wf=lambda t:w*(.25+.75*abs(math.cos(t*m/9))))   # twisting ribbon
    c.shape(P(poly),BLUE,"none",0,fop=op)
    c.shape(P(L,False),"none",INK,1.1,op=.9); c.shape(P(R,False),"none",INK,.8,op=.7)
ex,ey=468,548
random.seed(7)
for k in range(11):
    x,y=ex+random.uniform(-30,40),ey+random.uniform(-6,6); pts=[(x,y)]
    ph=random.uniform(0,6.28); amp=random.uniform(20,60)
    for j in range(1,12):
        t=j/11
        pts.append((ex+t*(560+k*28)+math.sin(t*9+ph)*amp, ey+t*(300-k*14)+math.cos(t*7+ph)*amp*.6))
    tape(pts,random.uniform(5,13),random.uniform(.8,1),12)
# glints
for k in range(50):
    x=random.uniform(480,1000); y=random.uniform(560,792)
    c.line((x,y),(x+random.uniform(4,12),y-random.uniform(1,5)),1.6,PAPER,.9)
title(c,W/2,78,"CHAPTER 1: TAPE ZERO",44,PAPER,ls=5)
c.grain(600,PAPER)
print(c.save())

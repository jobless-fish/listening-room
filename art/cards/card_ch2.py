import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ch2: Rose's unpunched bus ticket (DOC d_bus_stub, script/04) floating on black lake water at night,
# half drowned, torn, one drop of red. No hand, no figure.
c=Card("card_ch2","ink",acc=RED,seed=202)
# ---------------- water: broken white moon-cuts on black
for k in range(140):
    y=random.uniform(150,H); x=random.uniform(-40,W)
    l=random.uniform(20,120)*(.4+y/H); w=random.uniform(.8,3.2)*(.3+y/H)
    c.shape(P([(x,y),(x+l*.5,y-w*.6),(x+l,y),(x+l*.5,y+w*.4)]),PAPER,"none",0,fop=random.uniform(.25,.9)*(0.4 if 330<x<760 else 1))
# reeds along the far shore (black on a thin grey band of mist)
c.shape(P(rag([(0,120),(W,112),(W,150),(0,156)],2,8)),"#26231f","none",0)
for k in range(70):
    x=random.uniform(-10,W+10); h=random.uniform(30,120)
    brush(c,[(x,150),(x+random.uniform(-6,6),150-h*.5),(x+random.uniform(-16,16),150-h)],4,.8,INK,amp=.4,n=5)
# ---------------- ticket, rotated, lower right edge under water
CX,CY,TW,TH,ROT=520,430,640,300,-8
c.add(f'<g transform="rotate({ROT} {CX} {CY})">')
x0,y0=CX-TW/2,CY-TH/2; x1,y1=x0+TW,y0+TH
tear=[(x0,y0)]+[(x0+random.uniform(-14,10),y0+k*TH/16) for k in range(1,16)]+[(x0,y1)]
TK=tear+[(x1-20,y1+6),(x1,y1-40),(x1+4,y0+30),(x1-30,y0-2)]
tk=P(rag(TK,1.2,6)); c.shape(tk,PAPER,"none",0)
tclip=c.cid(tk)
c.add(f'<g clip-path="url(#{tclip})">')
# lake water stain: tide line and the drowned part
WL=lambda x:y0+TH*.9-(x-x0)*.22
wet=[(x0-30,WL(x0-30))]+[(x0+k*TW/20,WL(x0+k*TW/20)+random.uniform(-6,6)) for k in range(21)]+[(x1+40,y1+60),(x0-30,y1+60)]
c.shape(P(rag(wet,2,6)),INK,"none",0,fop=.9)
c.shape(P(rag(wet[:22],2,6),False),"none","#7a6a48",5,op=.9)
for k in range(30):   # ripple cuts across the submerged part
    x=random.uniform(x0,x1); y=random.uniform(WL(x)+12,y1)
    c.shape(P([(x,y),(x+30,y-1.5),(x+60,y)]),PAPER,"none",0,fop=.55)
# foxing / water bloom above the tide line
c.dots(tk,(x0,y0,x1,y1),10,2.6,20,col=INK,dens=lambda x,y:max(0,1-abs(y-WL(x)+30)/60)*.45)
# perforation + stub
px=x0+TW*.78
for yy in range(int(y0)+8,int(y1),13): c.circ(px,yy,2.8,INK,"none",0)
c.shape(P([(x0+18,y0+20),(px-18,y0+20),(px-18,y0+52),(x0+18,y0+52)]),INK,"none",0)
c.add('</g>')
T=lambda x,y,t,s,wt="bold",col=INK,ls=3,rot=0: c.txt.append(f'<g transform="rotate({ROT} {CX} {CY})"><text x="{f(x)}" y="{f(y)}" font-family="FreeMono" font-weight="{wt}" font-size="{s}" letter-spacing="{ls}" fill="{col}" transform="rotate({rot} {f(x)} {f(y)})">{t}</text></g>')
T(x0+30,y0+45,"LAKESHORE BUS LINES",24,col=PAPER,ls=5)
T(x0+30,y0+104,"PASSENGER: R. MARLOW",26)
T(x0+30,y0+146,"DEPART: SAT OCT 26  9:15 PM",20,wt="normal",ls=1.5)
T(x0+30,y0+182,"TO: DAYTON, OH",24)
T(px+22,y0+40,"ONE WAY",22,ls=3,rot=90)
c.add('</g>')
# ---------------- one drop of red, falling, and its bloom on the name
DX,DY=622,352
c.shape(f"M{DX},{DY-150}C{DX+9},{DY-128} {DX+11},{DY-112} {DX},{DY-104}C{DX-11},{DY-112} {DX-9},{DY-128} {DX},{DY-150}Z",RED,"none",0)
splat(c,DX,DY,13,RED,drops=9,spread=1)
c.shape(f"M{DX-40},{DY+10}C{DX-10},{DY+30} {DX+30},{DY+20} {DX+52},{DY+46}","none",RED,2.2,op=.75)
# ripples ringing the ticket
for r in (1.0,1.18,1.4):
    c.shape(f"M{CX-360*r},{CY+150}C{CX-200*r},{CY+150+40*r} {CX+220*r},{CY+120+40*r} {CX+380*r},{CY+70}","none",PAPER,1.6/r,op=.6/r)
title(c,W/2,70,"CHAPTER 2: ROSE",44,PAPER,ls=5)
c.grain(600,PAPER)
print(c.save())

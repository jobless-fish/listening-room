import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
AMB="#f0a030"
c=Card("card_ch2","ink",acc=AMB,seed=22)
CX,CY,TW,TH,ROT=500,400,700,350,-9
HX,HY,HR=CX-10,CY+18,104
x0,y0=CX-TW/2,CY-TH/2
c.add(f'<g transform="rotate({ROT} {CX} {CY})">')
# soft ground hatching in the black (white lines fading outward)
c.hatch(P([(0,0),(W,0),(W,H),(0,H)]),(0,0,W,H),-12,9,.7,PAPER,dens=rad(CX,CY,260,520,.0,.22),seglen=(30,90))
# ticket body with notched/perforated right stub
body=f"M{x0},{y0}L{x0+TW},{y0}L{x0+TW},{y0+TH}L{x0},{y0+TH}Z"
c.shape(body,PAPER,INK,0)
# zigzag torn edge on the left
tear=[(x0,y0)]+[(x0-8 if k%2 else x0+4, y0+k*TH/14) for k in range(1,14)]+[(x0,y0+TH)]
c.poly(tear+[(x0+TW,y0+TH),(x0+TW,y0)],fill=PAPER,sw=2.6)
bb=(x0-8,y0,x0+TW,y0+TH); dd=P(tear+[(x0+TW,y0+TH),(x0+TW,y0)])
# paper aging halftone near edges
c.dots(dd,bb,9,2.4,15,dens=lambda x,y: max(0,min(1,(abs(x-CX)/(TW/2))**3*.9+(abs(y-CY)/(TH/2))**4*.6-.1)))
# perforation line and stub
px=x0+TW*.8
for yy in range(int(y0)+6,int(y0+TH),12): c.circ(px,yy,2.6,INK,INK,0)
# accent stripe
c.shape(f"M{x0+14},{y0+22}L{x0+TW*.8-16},{y0+22}L{x0+TW*.8-16},{y0+46}L{x0+14},{y0+46}Z",c.acc,INK,1.8)
c.hatch(f"M{x0+14},{y0+22}L{x0+TW*.8-16},{y0+22}L{x0+TW*.8-16},{y0+46}L{x0+14},{y0+46}Z",(x0,y0+22,x0+TW*.8,y0+46),45,4,.8,INK)
c.txt.append(f'<g transform="rotate({ROT} {CX} {CY})"><text x="{x0+22}" y="{y0+40}" font-family="FreeMono" font-weight="bold" font-size="20" letter-spacing="6" fill="{INK}">COUNTY LINE BUS CO.</text>'
 f'<text x="{x0+24}" y="{y0+TH-62}" font-family="FreeMono" font-weight="bold" font-size="30" letter-spacing="5" fill="{INK}">ONE WAY</text>'
 f'<text x="{x0+24}" y="{y0+TH-28}" font-family="FreeMono" font-weight="bold" font-size="22" letter-spacing="4" fill="{INK}">ADMIT ONE</text>'
 f'<text x="{px+16}" y="{y0+TH*.3}" font-family="FreeMono" font-weight="bold" font-size="24" letter-spacing="4" fill="{INK}" transform="rotate(90 {px+16} {y0+TH*.3})">No. 0417</text></g>')
# eye logo on stub
c.eye(px+70,y0+60,92,24,c.acc,sw=1.5)
# wet ripples spreading from the hole onto the ticket
for k in range(1,6):
    r=HR+k*18+ (k%2)*4
    segs=random.randint(3,5)
    for sgm in range(segs):
        a0=random.uniform(0,6.283); span=random.uniform(.5,1.3)
        pts=[(HX+math.cos(a0+span*t/6)*r,HY+math.sin(a0+span*t/6)*r*.86) for t in range(7)]
        c.curve(pts,1.2 if k<3 else .9,INK,max(.25,1-k*.15),3)
c.hatch(dd,bb,-35,3.4,.7,INK,dens=rad(HX,HY,HR,HR+120,.7,0))
# the hole: lake inside
hole=f"M{HX-HR},{HY}a{HR},{HR*.9} 0 1,0 {2*HR},0a{HR},{HR*.9} 0 1,0 {-2*HR},0Z"
c.shape(hole,INK,INK,5)
hb=(HX-HR,HY-HR,HX+HR,HY+HR)
# stars/sky hatch (white lines) top half, moon amber
c.circ(HX+34,HY-52,22,c.acc,INK,1.5)
c.hatch(P([(HX-HR,HY-HR),(HX+HR,HY-HR),(HX+HR,HY-8),(HX-HR,HY-8)]).replace('Z','Z'),hb,0,5,.7,PAPER,dens=ramp(0,HY-HR,0,HY-8,.0,.5))
# far shore
c.shape(f"M{HX-HR},{HY-10}L{HX-60},{HY-22}L{HX-20},{HY-14}L{HX+30},{HY-26}L{HX+HR},{HY-12}L{HX+HR},{HY}L{HX-HR},{HY}Z",INK,PAPER,1.2)
# water lines (white)
wat=P([(HX-HR,HY-8),(HX+HR,HY-8),(HX+HR,HY+HR),(HX-HR,HY+HR)])
c.hatch(wat,hb,0,6,.9,PAPER,dens=ramp(0,HY,0,HY+HR,.9,.35),seglen=(10,40))
# moon reflection
for k in range(8):
    yy=HY+8+k*11; w=26-k*1.8+random.uniform(-4,4)
    c.line((HX+34-w,yy),(HX+34+w,yy),2.2-k*.15,AMB)
# dock + two rods
c.poly([(HX-HR,HY+48),(HX-8,HY+40),(HX-8,HY+48),(HX-HR,HY+60)],fill=PAPER,sw=1.2)
for k in range(4): c.line((HX-HR+k*26,HY+55-k*3),(HX-HR+k*26+2,HY+75-k*2),1.5,PAPER)
c.curve([(HX-80,HY+44),(HX-30,HY-30),(HX+20,HY-62)],1.3,PAPER)
c.curve([(HX-70,HY+44),(HX-10,HY-14),(HX+50,HY-30)],1.3,PAPER)
c.shape(hole,"none",INK,5)
c.shape(hole,"none",PAPER,1.2)
c.add('</g>')
# fingers pinching the ticket stub (from bottom right)
BX,BY=W+40,H+60
f1=finger(c,[(BX,BY),(900,660),(800,540),(748,478)],84,44,nail=True,shade_side=1)
f2=finger(c,[(BX,BY-110),(990,580),(870,480),(790,430)],84,40,nail=False,shade_side=-1)
# cuff
cuff=P([(BX-150,BY-10),(W+20,BY-210),(W+20,H),(BX-210,H)])
c.text(W/2,64,"CHAPTER 2: ROSE",44,ls=4,col=PAPER)
c.grain(700,PAPER)
print(c.save())

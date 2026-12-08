import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ch4: the boathouse, midnight. The '89 Escort's grille in Helen's flashlight cone; the hose; hair in the grille;
# what the water carries runs red into the floor drain. No body, no figure (Helen = one hand).
c=Card("card_ch4","ink",acc=RED,seed=404)
# ---------------- light cone (paper) from the flashlight, upper left
APX=(150,128)
CONE=cone(APX,37,23,1150,near=10)
cpath=P(rag(CONE,4,9))
c.shape(cpath,PAPER,"none",0)
clip=c.cid(cpath)
# falloff: hatch darkening toward the far edges of the cone
c.hatch(cpath,(0,100,W,H),38,4.2,1.2,INK,dens=lambda x,y:max(0,min(1,(math.hypot(x-APX[0],y-APX[1])-820)/300)),seglen=(20,60))
c.hatch(cpath,(0,100,W,H),-52,5,1.1,INK,dens=lambda x,y:max(0,min(1,abs(math.atan2(y-APX[1],x-APX[0])-math.radians(37))/math.radians(23)*1.6-1.0)),seglen=(10,40))
# ---------------- floor planks (black lines; invisible outside the light)
VP=(560,150); FY=505
for k in range(-14,22):
    x=560+k*95
    c.line((VP[0]+(x-VP[0])*.0+ (x-VP[0])*((FY-VP[1])/(H-VP[1])),FY),(x,H),2.2 if k%2 else 1.4,INK)
for y in (560,628,715):
    c.line((0,y),(W,y),1.0,INK,.8)
# floor drain
DX,DY=598,712
c.shape(f"M{DX-70},{DY}a70,26 0 1,0 140,0a70,26 0 1,0 -140,0Z",INK,"none",0)
for k in range(-4,5):
    c.line((DX+k*13,DY-24+abs(k)*1.2),(DX+k*13,DY+24-abs(k)*1.2),3.2,PAPER)
c.shape(f"M{DX-70},{DY}a70,26 0 1,0 140,0a70,26 0 1,0 -140,0Z","none",INK,6)
# rain beyond the open boathouse door (behind the car)
rain(c,200,(230,90,W,250),ang=80,ln=(20,60),op=(.12,.5))
# ---------------- the car: white '89 Escort hatchback, dead front-on, in the flashlight
CX=588
def LR(pts): return [(CX+dx,y) for dx,y in pts]
def MR(pts): return [(CX-dx,y) for dx,y in pts]
def SYM(half):  # half = left side points top->bottom as (dx<0,y); returns closed outline
    return LR(half)+MR(half[::-1])
def ink(pts,fill=PAPER,sw=3.2,amp=1.0,closed=True):
    c.shape(P(rag(pts,amp,6,closed),closed),fill,INK,sw)
# outline of the whole car body (left half, roof -> sill)
BODY=[(-6,132),(-196,136),(-208,142),(-264,276),(-296,294),(-318,330),(-330,370),(-334,432),(-348,436),(-352,500),(-338,506),(-330,550)]
SIL=SYM(BODY)
GLASS=[(-182,152),(182,152),(232,272),(-232,272)]
HOOD=SYM([(-6,280),(-252,280),(-290,300),(-312,334),(-322,368)])
BUMP=SYM([(-6,436),(-340,436),(-350,446),(-352,494),(-340,502)])
VAL=SYM([(-6,502),(-336,502),(-330,550)])
# ground shadow + tyres (behind the body)
mass(c,[(CX-300,552),(CX+300,552),(CX+320,596),(CX-320,598)],INK,3)
TYRES=[]
for s in (-1,1):
    xa,xb=sorted((CX+s*256,CX+s*354))
    t=[(xa,500),(xb,500),(xb+3,612),(xb-10,630),(xa+10,630),(xa-3,612)]
    TYRES.append(t); mass(c,t,INK,1.2)
# the whole body as one black mass (what the light doesn't reach)
mass(c,SIL,INK,1.2)
for s in (-1,1):  # door mirrors
    m=[(CX+s*262,282),(CX+s*300,252),(CX+s*336,250),(CX+s*342,258),(CX+s*340,288),(CX+s*300,296)]
    mass(c,m,INK,1)
# ---- dark side: thin paper rim lines keep the silhouette readable
c.shape(P(rag(SIL,.8,6)),"none",PAPER,2.0)
for s in (-1,1):
    c.shape(P(rag([(CX+s*262,282),(CX+s*300,252),(CX+s*336,250),(CX+s*342,258),(CX+s*340,288),(CX+s*300,296)],.6,5)),"none",PAPER,1.8)
    pass
for t in TYRES:
    c.shape(P(rag(t[1:],.6,5,False),False),"none",PAPER,1.6,op=.8)
c.shape(P(rag(LR(GLASS),.8,6)),"none",PAPER,1.3,op=.7)
for y in (280,368,436,502): c.line((CX-320,y),(CX+320,y),1.1,PAPER,.45)
for x0,x1 in ((-326,-298),(-294,-178),(178,294),(298,326)):
    c.shape(P([(CX+x0,378),(CX+x1,378),(CX+x1,432),(CX+x0,432)]),"none",PAPER,1.2,op=.55)
# ---------------- LIT car (only inside the cone)
c.add(f'<g clip-path="url(#{clip})">')
# body panels: paper
ink(SIL,PAPER,4.4,1.0)
# fender sides falling away from the light: hatched strips
for s in (-1,1):
    side=[(CX+s*264,276),(CX+s*296,294),(CX+s*318,330),(CX+s*330,370),(CX+s*334,432),(CX+s*312,432),(CX+s*306,372),(CX+s*296,334),(CX+s*276,300)]
    c.hatch(P(side),bbox(side),70 if s<0 else 110,4,1.2,INK)
# roof edge + windscreen (black glass, one reflection, mirror, wipers)
ink(LR(GLASS),INK,3.6,.8)
c.shape(P(rag([(CX-150,156),(CX-104,156),(CX-196,268),(CX-236,268)],1,6)),PAPER,"none",0,fop=.92)
c.shape(P(rag([(CX-88,156),(CX-74,156),(CX-160,268),(CX-176,268)],.8,6)),PAPER,"none",0,fop=.85)
c.line((CX-6,140),(CX-4,160),3,INK)
c.shape(P(rag([(CX-38,160),(CX+38,160),(CX+42,176),(CX-42,178)],.6,5)),INK,PAPER,2.4)  # rear-view mirror
c.line((CX-4,140),(CX-2,160),2.2,PAPER)
for (x0,y0),(x1,y1) in (((CX-214,270),(CX+18,250)),((CX-4,270),(CX+212,256))):
    c.line((x0,y0),(x1,y1),5.5,INK); c.line((x0,y0-2),(x1,y1-2),2.2,PAPER)  # blade
    c.line((x0+20,y0+6),(x0+40,y0-2),4,PAPER); c.circ(x0+18,y0+6,5,INK,PAPER,1.6)  # arm + pivot
# A-pillars / roof line weight
for s in (-1,1): c.curve([(CX+s*196,138),(CX+s*226,206),(CX+s*262,276)],5,INK,1,6)
# hood: shade toward the windscreen, crease lines, cowl vent strip
ink(HOOD,PAPER,3.6,.8)
c.hatch(P(HOOD),(CX-330,280,CX+330,370),0,3.8,1.2,INK,dens=ramp(0,284,0,318,.9,0),seglen=(30,110))
c.hatch(P(HOOD),(CX-330,280,CX+330,370),0,5,1.0,INK,dens=ramp(0,350,0,364,0,.6),seglen=(20,80))
for s in (-1,1):
    c.curve([(CX+s*250,284),(CX+s*262,320),(CX+s*270,362)],1.8,INK,.9,6)
    for k in range(10):
        x=CX+s*(28+k*9); c.line((x,286),(x,293),3.2,INK)
c.shape(P(rag([(CX-330,364),(CX+330,364),(CX+334,374),(CX-334,374)],.6,6)),INK,"none",0)  # hood lip shadow
# headlight band
def lamp(x0,x1,y0=378,y1=434,corner=False,cracked=False):
    pts=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    ink(pts,PAPER,3.6,.6)
    if corner:
        c.hatch(P(pts),bbox(pts),90,3.2,1.1,INK,dens=lambda x,y:.75); return
    c.shape(P([(x0+3,y0+3),(x1-3,y0+3),(x1-3,y0+12),(x0+3,y0+10)]),INK,"none",0)  # shadow under the hood lip
    for k in range(1,9): c.line((x0+(x1-x0)*k/9,y0+14),(x0+(x1-x0)*k/9,y1-4),1.0,INK,.7)
    cx_,cy_=(x0+x1)/2,(y0+y1)/2+5
    c.circ(cx_,cy_,16,"none",INK,2.2)
    if not cracked:
        c.shape(P(rag([(x0+12,y0+16),(x0+40,y0+16),(x0+28,y1-6),(x0+10,y1-6)],.5,4)),PAPER,"none",0,fop=.95)
        return
    # cracked lens: impact star, radial cracks, broken rings, two missing shards
    ix,iy=x0+(x1-x0)*.62,y0+(y1-y0)*.55
    c.shape(P([(ix,iy),(ix+16,iy-20),(ix+30,iy-12)]),INK,"none",0)
    c.shape(P([(ix,iy),(ix-26,iy+22),(ix-6,iy+24)]),INK,"none",0)
    for k in range(11):
        a=k/11*6.283+random.uniform(-.2,.2); L=random.uniform(34,70); pts=[(ix,iy)]
        for j in range(1,4): pts.append((ix+math.cos(a+random.uniform(-.25,.25))*L*j/3,iy+math.sin(a+random.uniform(-.25,.25))*L*j/3))
        c.shape(P(pts,False),"none",INK,2.0)
    for r in (12,26):
        for k in range(6):
            a0=k/6*6.283+random.uniform(0,.5); a1=a0+random.uniform(.4,.8)
            c.line((ix+math.cos(a0)*r,iy+math.sin(a0)*r),(ix+math.cos(a1)*r,iy+math.sin(a1)*r),1.6,INK)
    c.circ(ix,iy,4,INK,"none",0)
lamp(CX-330,CX-296,corner=True); lamp(CX-294,CX-178,cracked=True)
lamp(CX+178,CX+294); lamp(CX+296,CX+330,corner=True)
# grille: black recess, two mesh rows, blank oval badge
gx0,gx1=CX-172,CX+172
ink([(gx0,378),(gx1,378),(gx1,434),(gx0,434)],INK,3.6,.6)
for y0,y1 in ((384,403),(409,428)):
    row=[(gx0+8,y0),(gx1-8,y0),(gx1-8,y1),(gx0+8,y1)]
    c.shape(P(row),"none",PAPER,1.6)
    rid=c.cid(P(row)); c.add(f'<g clip-path="url(#{rid})">')
    for k in range(-4,46):
        x=gx0+k*8.5; c.line((x,y0),(x+19,y1),1.1,PAPER,.85); c.line((x+19,y0),(x,y1),1.1,PAPER,.85)
    c.add('</g>')
c.shape(f"M{CX-38},406a38,15 0 1,0 76,0a38,15 0 1,0 -76,0Z",INK,PAPER,2.8)
c.shape(f"M{CX-30},406a30,10 0 1,0 60,0a30,10 0 1,0 -60,0Z","none",PAPER,1.0)
# bumper: heavy black wraparound with a lit top edge and a rub strip, plate recess
ink(BUMP,INK,3.6,.8)
c.shape(P(rag([(CX-340,440),(CX+340,440),(CX+338,447),(CX-338,447)],.8,6)),PAPER,"none",0)
c.shape(P(rag([(CX-346,468),(CX-98,468),(CX-98,472),(CX-346,473)],.6,6)),PAPER,"none",0,fop=.9)
c.shape(P(rag([(CX+98,468),(CX+346,468),(CX+346,473),(CX+98,472)],.6,6)),PAPER,"none",0,fop=.9)
for k in range(4): c.line((CX-330+k*6,452),(CX-330+k*6,496),1,PAPER,.5); c.line((CX+330-k*6,452),(CX+330-k*6,496),1,PAPER,.5)
c.shape(P([(CX-90,444),(CX+90,444),(CX+90,508),(CX-90,508)]),INK,PAPER,2.0)
plate=[(CX-56,452),(CX+56,452),(CX+56,504),(CX-56,504)]
ink(plate,PAPER,3,.5)
c.shape(P([(CX-50,457),(CX+50,457),(CX+50,465),(CX-50,465)]),INK,"none",0)  # state band
for k in range(5):  # scraped, unreadable number
    x=CX-44+k*19; c.shape(P(rag([(x,472),(x+12,471),(x+11,496),(x+1,497)],1.2,3)),INK,"none",0,fop=.9)
c.line((CX-48,486),(CX+44,478),3.4,PAPER)
for x in (CX-46,CX+46): c.circ(x,460,2,PAPER,"none",0)
# valance (body colour) with the lower intake
ink(VAL,PAPER,3.6,.8)
c.hatch(P(VAL),(CX-340,502,CX+340,550),-20,4.2,1.1,INK,dens=ramp(0,504,0,550,.25,.95))
ink([(CX-150,516),(CX+150,516),(CX+142,534),(CX-142,534)],INK,2.4,.5)
for s in (-1,1): ink([(CX+s*236,516),(CX+s*290,516),(CX+s*292,530),(CX+s*236,530)],PAPER,2.4,.4)
# door mirrors (body colour, lit)
for s in (-1,1):
    m=[(CX+s*262,282),(CX+s*300,252),(CX+s*336,250),(CX+s*342,258),(CX+s*340,288),(CX+s*300,296)]
    ink(m,PAPER,3.4,.6); c.hatch(P(m),bbox(m),60,3.6,1.1,INK,dens=ramp(0,252,0,296,.2,.9))
# tyres caught by the light: hard paper contour + tread blocks
for s,t in zip((-1,1),TYRES):
    c.shape(P(rag(t[1:],.6,5,False),False),"none",PAPER,3.0)
    xa,xb=t[0][0],t[1][0]
    for k in range(5):
        x=xa+(xb-xa)*(.18+k*.16); c.line((x,566),(x+1,622),1.6,PAPER,.55)
    c.curve([(xa+10,560),((xa+xb)/2,556),(xb-10,560)],2.0,PAPER,.8,6)
# falloff toward the cone's edges also eats into the car
c.hatch(P(SIL),(CX-360,130,CX+360,560),38,4.0,1.3,INK,dens=lambda x,y:max(0,min(1,abs(math.atan2(y-APX[1],x-APX[0])-math.radians(37))/math.radians(23)*2.4-1.7)),seglen=(10,40))
c.add('</g>')
# ---------------- blood on the grille (accent) and hair caught in it
splat(c,CX+40,400,20,RED,drops=22,dirang=math.radians(200),spread=1.2)
splat(c,CX+110,414,9,RED,drops=8)
splat(c,CX-70,392,7,RED,drops=6)
for x,L,w in ((CX+20,60,5),(CX+38,96,6),(CX+58,80,4),(CX+84,44,4),(CX+112,70,5),(CX-60,36,3),(CX-100,24,3)):
    drip(c,x,432,L,w,RED)
# hair: strands hooked on the mesh rows, hanging
for k in range(46):
    x=random.uniform(CX-40,CX+150); y=random.choice((388,402,412,426))
    L=random.uniform(20,80); sway=random.uniform(-22,22)
    pts=[(x,y),(x+sway*.3,y+L*.35),(x-sway*.4,y+L*.7),(x+sway*.5,y+L)]
    c.curve(pts,2.0,INK,.8,8)
    c.curve(pts,.9,PAPER,.9,8)
for k in range(10):  # wound around a mesh row
    x=random.uniform(CX-20,CX+130); y=random.choice((403,428))
    c.curve([(x,y-4),(x+12,y+5),(x+26,y-3),(x+40,y+6)],1.2,PAPER,1,6)
# ---------------- water carrying it to the drain (out from under the car)
def stream(pts,w,col,op=1):
    poly,L,R=ribbon(spline(pts,10),w,w*.7)
    c.shape(P(rag(poly,1.2,5)),col,"none",0,fop=op)
for x in (CX+26,CX+44,CX+66,CX+112):  # red running down the bumper face and valance
    c.shape(P(rag([(x-2.5,500),(x+2.5,500),(x+2,560),(x-2,560)],.6,4)),RED,"none",0)
stream([(CX+40,556),(CX+30,610),(CX+18,660),(DX,700)],16,RED)
stream([(CX+70,556),(CX+64,610),(CX+30,660),(DX+6,700)],9,RED)
stream([(CX-40,560),(CX-30,620),(CX-10,670),(DX-8,704)],6,RED)
stream([(CX+112,558),(CX+120,610),(CX+60,670),(DX+18,704)],5,RED)
for k in range(14):
    x=random.uniform(CX-40,CX+110); y=random.uniform(640,690)
    c.line((x,y),(x+random.uniform(8,30),y+random.uniform(-2,2)),1.4,PAPER,.9)
c.shape(f"M{DX-46},{DY-4}C{DX-30},{DY-20} {DX+30},{DY-18} {DX+40},{DY}C{DX+30},{DY+14} {DX-20},{DY+12} {DX-10},{DY+2}","none",RED,7)
c.shape(f"M{DX-58},{DY+6}C{DX-40},{DY+22} {DX+20},{DY+24} {DX+56},{DY+8}","none",RED,4)
# ---------------- the hose: comes in from the upper right (held offscreen), spraying the grille
hose=spline([(1080,150),(1050,210),(1020,270),(1000,306)],10)
poly,L,R=ribbon(hose,20,18)
c.shape(P(rag(poly,1,6)),INK,"none",0)
c.shape(P(L,False),"none",PAPER,2.2)
NZ=(984,326)
nz=[(994,304),(1016,322),(994,344),(972,328)]
c.shape(P(nz),INK,PAPER,2.2)
for k in range(60):
    a=math.radians(random.uniform(158,190)); l=random.uniform(80,240)
    x0,y0=NZ; c.line((x0+math.cos(a)*20,y0+math.sin(a)*20),(x0+math.cos(a)*l,y0+math.sin(a)*l),random.uniform(.6,2.2),PAPER,random.uniform(.4,1))
for k in range(80):
    a=math.radians(random.uniform(150,200)); l=random.uniform(60,300)
    c.circ(NZ[0]+math.cos(a)*l,NZ[1]+math.sin(a)*l,random.uniform(.8,2.6),PAPER,"none",0)
# ---------------- Helen's hand and flashlight (silhouette + rim)
ax=math.radians(37); ux,uy=math.cos(ax),math.sin(ax); nx,ny=-uy,ux
def at(t,o): return (APX[0]-ux*t+nx*o, APX[1]-uy*t+ny*o)
# coat sleeve
mass(c,[at(150,-60),at(110,-48),at(115,52),at(175,70),(-20,260),(-20,0)],INK,2)
c.shape(P(rag([at(110,-48),at(150,-62),(-20,-10)],1,6),False),"none",PAPER,2.6)
c.shape(P(rag([at(115,52),at(175,72),(-20,262)],1,6),False),"none",PAPER,1.4,op=.7)
# flashlight body
fb=[at(0,-15),at(130,-13),at(130,13),at(0,15)]
c.shape(P(fb),INK,PAPER,2.6)
c.shape(P([at(0,-20),at(22,-20),at(22,20),at(0,20)]),INK,PAPER,2.6)
c.shape(P([at(-2,-17),at(2,-17),at(2,17),at(-2,17)]),PAPER,"none",0)
c.line(at(30,-9),at(120,-9),2,PAPER,.8)
# the hand: a black fist silhouette around the barrel, read only by hard white cuts
fist=[at(36,-20),at(44,-40),at(70,-50),at(98,-48),at(122,-36),at(128,-18),at(126,20),at(112,34),at(60,36),at(38,24)]
c.shape(P(rag(spline(fist+fist[:3],6)[6:-6],1.2,5)),INK,"none",0)
# knuckle ridge catching the light: short broken white cuts
for t0,t1,o in ((46,64,-44),(70,90,-49),(94,114,-45),(116,126,-32)):
    c.shape(P(rag([at(t0,o),at((t0+t1)/2,o-4),at(t1,o),at((t0+t1)/2,o+1.5)],.6,4)),PAPER,"none",0)
# finger gaps (dark grooves with a thin lit edge)
for t in (66,91,114):
    c.curve([at(t,-44),at(t+2,-28),at(t+1,-16)],1.2,PAPER,.7,4)
# tendons on the back of the hand, toward the wrist
for o in (-30,-18,-6):
    c.curve([at(128,o*.9),at(150,o*1.1),at(170,o*1.3)],1.1,PAPER,.55,4)
c.curve([at(40,26),at(70,40),at(110,32)],1.6,PAPER,.8,6)   # thumb rim
cutlines(c,(APX[0]+4,APX[1]-6,APX[0]+20,APX[1]+6),37,6,PAPER,(2,5),(80,220))
# ---------------- rain beyond the open boathouse door (top band)
title(c,612,64,"CHAPTER 4: LILY AND THE WATER",38,PAPER,ls=3)
c.grain(500,PAPER)
print(c.save())

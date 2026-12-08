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
# ---------------- the car: black mass
body=[(150,512),(150,420),(170,345),(250,300),(300,236),(780,232),(840,296),(915,342),(930,420),(930,512)]
mass(c,body,INK,2.5)
# wheels / under-shadow
for wx in (230,850):
    mass(c,[(wx-70,470),(wx+70,470),(wx+74,560),(wx-74,560)],INK,2)
mass(c,[(120,540),(950,540),(935,500),(140,500)],INK,3)
# ---------------- lit parts (only where the cone lands)
c.add(f'<g clip-path="url(#{clip})">')
# hood plane (lit, with dark reflection streaks)
hood=[(262,300),(830,296),(908,340),(178,344)]
c.shape(P(rag(hood,1.2,6)),PAPER,"none",0)
c.hatch(P(hood),(170,290,915,345),0,3.4,1.3,INK,dens=ramp(0,296,0,344,.9,.1),seglen=(30,90))
for x0,x1 in ((330,300),(520,505),(700,720)):
    c.shape(P(rag([(x0,298),(x0+30,298),(x1+40,343),(x1,343)],1,6)),INK,"none",0)
c.line((545,298),(543,343),2,INK)
# hood front edge + bumper top highlight
c.shape(P(rag([(176,342),(912,340),(906,352),(182,355)],1.2,6)),PAPER,"none",0)
c.shape(P(rag([(158,428),(924,426),(920,446),(162,449)],1.5,6)),PAPER,"none",0)
c.shape(P(rag([(166,462),(918,460),(914,468),(170,470)],1,6)),PAPER,"none",0)
# headlights (rectangular, '89 Escort)
for x0,x1 in ((182,372),(712,902)):
    hl=[(x0,366),(x1,366),(x1-6,410),(x0+6,410)]
    c.shape(P(rag(hl,1,6)),PAPER,"none",0)
    for k in range(1,7): c.line((x0+(x1-x0)*k/7,368),(x0+(x1-x0)*k/7-3,408),1.4,INK)
    c.line((x0+4,388),(x1-4,388),1.2,INK)
    c.shape(P([(x0+(x1-x0)*.55,368),(x1-10,368),(x1-30,384),(x0+(x1-x0)*.5,384)]),INK,"none",0,fop=.85)
# grille slats
gx0,gx1=392,692
for k,y in enumerate((366,382,398,414)):
    c.shape(P(rag([(gx0,y),(gx1,y-1),(gx1-2,y+9),(gx0+2,y+10)],1.2,5)),PAPER,"none",0)
# plate (blank, scratched)
c.shape(P(rag([(470,476),(616,476),(614,512),(472,512)],1,6)),PAPER,"none",0)
c.shape(P([(476,481),(610,481),(608,507),(478,507)]),"none",INK,2)
for k in range(6): c.line((488+k*20,486),(500+k*20,502),2.2,INK)
c.add('</g>')
# rim light on the dark side (outside cone)
c.shape(P(rag([(780,232),(840,296),(915,342),(930,420)],1,6),False),"none",PAPER,1.8,op=.85)
c.shape(P(rag([(300,236),(780,232)],1,6),False),"none",PAPER,1.2,op=.5)
# windshield cut
c.shape(P(rag([(360,250),(420,250),(330,330),(290,330)],1.5,6)),PAPER,"none",0,fop=.9)
c.shape(P(rag([(445,250),(462,250),(372,330),(355,330)],1,6)),PAPER,"none",0,fop=.9)
# ---------------- blood on the grille (accent) and hair caught in it
splat(c,560,392,22,RED,drops=22,dirang=math.radians(200),spread=1.2)
splat(c,630,404,10,RED,drops=8)
splat(c,470,380,8,RED,drops=6)
for x,L in ((540,70),(556,112),(575,88),(598,60),(622,96),(648,52),(507,46),(470,34)):
    drip(c,x,410,L,random.uniform(3,6),RED)
# hair: strands hooked on the slats, hanging
for k in range(48):
    x=random.uniform(505,660); y=random.choice((372,388,404,420))
    L=random.uniform(20,90); sway=random.uniform(-26,26)
    pts=[(x,y),(x+sway*.3,y+L*.35),(x-sway*.4,y+L*.7),(x+sway*.5,y+L)]
    c.curve(pts,2.2,PAPER,.75,8)
    c.curve(pts,.9,INK,1,8)
for k in range(10):  # wound around a slat
    x=random.uniform(520,640); y=random.choice((382,398))
    c.curve([(x,y-4),(x+12,y+6),(x+26,y-3),(x+40,y+7)],1.1,INK,1,6)
# ---------------- water carrying it to the drain
def stream(pts,w,col,op=1):
    poly,L,R=ribbon(spline(pts,10),w,w*.7)
    c.shape(P(rag(poly,1.2,5)),col,"none",0,fop=op)
stream([(548,520),(560,580),(585,640),(598,700)],16,RED)
stream([(600,520),(620,590),(606,650),(604,700)],9,RED)
stream([(500,524),(530,600),(570,660),(590,706)],6,RED)
stream([(660,520),(700,580),(650,660),(616,704)],5,RED)
# thin white sheen lines on the water
for k in range(14):
    x=random.uniform(520,680); y=random.uniform(540,690)
    c.line((x,y),(x+random.uniform(8,30),y+random.uniform(-2,2)),1.4,PAPER,.9)
# swirl into the drain
c.shape(f"M{DX-46},{DY-4}C{DX-30},{DY-20} {DX+30},{DY-18} {DX+40},{DY}C{DX+30},{DY+14} {DX-20},{DY+12} {DX-10},{DY+2}","none",RED,7)
c.shape(f"M{DX-58},{DY+6}C{DX-40},{DY+22} {DX+20},{DY+24} {DX+56},{DY+8}","none",RED,4)
# ---------------- the hose: comes in from the right (held offscreen), spraying the grille
hose=spline([(1080,250),(1010,290),(960,330),(935,372)],10)
poly,L,R=ribbon(hose,20,18)
c.shape(P(rag(poly,1,6)),INK,"none",0)
c.shape(P(L,False),"none",PAPER,2.2)
nz=[(925,360),(955,380),(930,398),(898,384)]
c.shape(P(nz),INK,PAPER,2.2)
# spray fan
for k in range(60):
    a=math.radians(random.uniform(160,205)); l=random.uniform(80,260)
    x0,y0=900,384; c.line((x0+math.cos(a)*20,y0+math.sin(a)*20),(x0+math.cos(a)*l,y0+math.sin(a)*l),random.uniform(.6,2.2),PAPER,random.uniform(.4,1))
for k in range(80):
    a=math.radians(random.uniform(150,215)); l=random.uniform(60,320)
    c.circ(900+math.cos(a)*l,384+math.sin(a)*l,random.uniform(.8,2.6),PAPER,"none",0)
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
rain(c,200,(230,90,W,250),ang=80,ln=(20,60),op=(.12,.5))
title(c,612,64,"CHAPTER 4: LILY AND THE WATER",38,PAPER,ls=3)
c.grain(500,PAPER)
print(c.save())

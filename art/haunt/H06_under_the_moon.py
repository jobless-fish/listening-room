# H06  Lily 04:08 "Rose went in. Then I went in. It was so cold it burned. Then it didn't."
# Under the lake, looking up. The moon is a broken white disc on the surface; its light falls in a cone.
# Rose hangs in that cone, far up, a black clothed silhouette, coat lifting, hair rising.
# Lily is near us: head and shoulders, tipped down toward the viewer, hair streaming up into the dark,
# open glassy eyes, blue lips (the one accent: cold blue). Weed rises at the edges.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from H05_H08_lib import *
R=random.Random(11)
BLUE=(86,134,198)
mx,my,mr=1150,30,104
# ---------------- water ----------------
ink=np.ones((H,W),bool)
dist=np.hypot(xx-mx,(yy-my)*1.15)
surf=62+anoise(1,W,90,1,3)[0]*10+10*np.sin(xx[0]/130)
cell=np.abs(anoise(H,W,9,5,4))<0.06+0.24*fl.smoothstep(800,60,dist)
ink&=~((yy<surf[None,:])&cell&(anoise(H,W,40,10,5)>-0.5))
dx=anoise(H,W,30,6,6)*12; dy=anoise(H,W,22,9,7)*5
moon=np.hypot(xx+dx-mx,(yy+dy-my)*1.3)<mr
cracks=(np.abs(anoise(H,W,30,5,8))<0.06)|(np.abs(anoise(H,W,14,40,9))<0.035)
ink&=~(moon&~cracks)
for k in range(24):
    sx=mx+R.gauss(0,170); sy=my+R.uniform(-25,55)+abs(sx-mx)*0.04; L=R.uniform(14,60)
    ink&=~((np.abs(xx-sx)/L+np.abs(yy-sy)/R.uniform(2,5)<1.0))
# the light cone under the moon: pen lines radiating down, dense near the top, thinning out
ang=np.degrees(np.arctan2(yy-my,xx-mx)); along=np.hypot(xx-mx,yy-my)
cone=fl.smoothstep(0,1,np.clip(1-np.abs(ang-98+anoise(H,W,50,50,18)*2)/32,0,1))**0.8
fade=fl.smoothstep(900,40,along)
bright=np.clip(cone*fade*1.6+anoise(H,W,60,60,17)*0.06,0,1)
ph=np.abs(((ang*1.5+anoise(H,W,80,80,13)*0.4)%1.0)-0.5)*2
cone_ink=(ph<(1-bright)*1.15)|(np.random.default_rng(4).random((H,W))<(1-bright)*0.10)
ink=np.where(bright>0.12,ink&cone_ink,ink)
core=(cone>0.5)&(along<230+anoise(H,W,30,30,15)*30)&(yy>surf[None,:]-10)
ink&=~(core&~(np.abs(anoise(H,W,30,3,16))<0.05))
ink&=~(np.random.default_rng(2).random((H,W))<0.0006*(1+4*fade))      # silt flecks
# ---------------- Rose: far up in the cone, a black silhouette (back to us) ----------------
rx,ry,S=1130,400,0.85
RA=math.radians(-32)
def t(p): return (rx+(p[0]*math.cos(RA)-p[1]*math.sin(RA))*S, ry+(p[0]*math.sin(RA)+p[1]*math.cos(RA))*S)
coat=pmask([t(p) for p in [(-30,-120),(0,-126),(30,-120),(40,-70),(44,-10),(62,40),(40,34),(18,44),(-4,36),(-28,48),(-60,40),(-44,-10),(-40,-70)]],smooth=True)
sl=strokes([([t(p) for p in curve((-30,-112),(-74,-132),(-104,-92),14)],22*S,15*S),([t(p) for p in curve((30,-112),(78,-128),(100,-84),14)],22*S,15*S),
            ([t(p) for p in curve((-14,30),(-26,106),(-12,176),14)],21*S,13*S),([t(p) for p in curve((14,30),(36,100),(46,168),14)],21*S,13*S)])
hand=pmask([t(p) for p in [(-112,-94),(-98,-92),(-96,-70),(-104,-56),(-112,-62),(-116,-78)]],smooth=True)+pmask([t(p) for p in [(94,-86),(108,-86),(112,-64),(104,-50),(96,-58),(92,-72)]],smooth=True)
shoes=pmask([t(p) for p in [(-20,170),(-4,170),(-2,186),(-22,190)]],smooth=True)+pmask([t(p) for p in [(38,162),(54,160),(58,176),(40,182)]],smooth=True)
head=pmask([t(p) for p in [(-16,-128),(-19,-150),(-12,-170),(4,-174),(17,-162),(18,-140),(10,-126)]],smooth=True)+pmask([t(p) for p in [(-8,-130),(8,-130),(8,-118),(-8,-118)]])
hs=[]
for k in range(70):         # a bob of hair lifting off the head toward the surface
    a=R.uniform(-1,1); x0=a*18; y0=-160+abs(a)*14
    bx,by=t((x0,y0)); hs.append((curve((bx,by),(bx+a*16+R.gauss(0,6),by-R.uniform(16,30)),(bx+a*R.uniform(16,40)+R.gauss(0,10),by-R.uniform(34,64)),12,0.4,R),R.uniform(2.5,4.5),0.6))
hair=strokes(hs)
coat=coat+shoes
rose=(coat>0.5)|(sl>0.5)|(hand>0.5)|(head>0.5)|(hair>0.45)
# ---------------- Lily: the face (facelib2 height field, lit from above by the moon) ----------------
E=[dict(x=232,y=312,w=34,up=12.5,lo=8,tilt=2,ir=13,gx=3,gy=4,lid=0.0,bag=0.0,irv=150,crease=0.8,lash=1.0,pu=0.22,hl=1.0),
   dict(x=334,y=309,w=33,up=12,lo=8,tilt=2,ir=13,gx=3,gy=4,lid=0.0,bag=0.0,irv=150,crease=0.8,lash=1.0,pu=0.22,hl=1.0)]
levels=[(126,54,58),(168,94,98),(244,108,112),(326,112,116),(400,104,108),(458,84,86),(505,56,56),(533,24,24),(546,8,8)]
F=fl.build_face(560,700,dict(levels=levels,top=126,chin=546,eyes=E,tilt=0,nose_y=404,nose_dx=-2,nose_w=18,nose_h=22,mouth_y=466,mw=32,mouth_dy=(4,4),
    age=0.0,jowl=0.15,fold=0.0,cheek=0.0,brow_y=(272,270),brow_amp=0.6,sock=1.3,neck=(48,0),neck_depth=40,chin_amp=0.7,lip=1.4,cheekbone=0.6,
    ears=None,skin=0.92,seed=51,underlip=1.2,depth=100,forehead=0.8))
ov=fl.eye(E[0],-1)+fl.eye(E[1],1)
ov+=fl.mouth(281,468,32,7,4,4,upl=1.0,vals=(150,190))
gface=face_grey(F,ov,(0.10,-0.62,0.70),"H06_face",hard=(0.12,0.30))
fs,frot,fcx,fcy,src=1.05,-14,560,500,(280,360)
G=place(gface,fs,frot,fcx,fcy,src,0.0)
Mf=place(F.m,fs,frot,fcx,fcy,src,0.0)
P=lambda p: place_pt(p,fs,frot,fcx,fcy,src)
face_ink=(G+grain(H,W,21,1.0)*0.04<0.42)
Yl=place(np.mgrid[0:700,0:560][0].astype(np.float32),fs,frot,fcx,fcy,src,999)
face_m=(Mf>0.5)&(Yl<556)
# lips: their own mask, for the blue
lipm=pmask([P(p) for p in [(249,469),(265,460),(281,463),(297,460),(313,469),(297,482),(281,485),(265,482)]],smooth=True)>0.5
# ---------------- Lily's hair: streaming up and left off the crown into the dark ----------------
crown=[P((280+math.cos(a)*120,300-math.sin(a)*176)) for a in np.linspace(0.05,math.pi-0.05,24)]
hk=[]; hl=[]
for c in range(11):
    bx,by=crown[int(c/10*23)]
    lean=R.uniform(-300,60)-(c-5)*30; hgt=R.uniform(280,440); wv=R.uniform(40,80); ph=R.uniform(0,6)
    for k in range(16):
        jx=R.gauss(0,9); pts=[]
        for i in range(30):
            u=i/29; pts.append((bx+jx+lean*u**1.6+wv*math.sin(u*4.5+ph+k*0.04)*u**0.7+0.5*wv*math.sin(u*9+ph*2)*u+jx*u*3.0, by-hgt*u+R.gauss(0,0.5)))
        hk.append((pts,R.uniform(5,9),0.6))
        if R.random()<0.22: hl.append((pts[3:],R.uniform(1.0,2.0),0.2))
hairI=strokes(hk)>0.45; hairH=strokes(hl)>0.5
# locks clinging down the sides of the face and a few across it
lk=[]
for sg,x0 in ((-1,166),(1,394)):
    for k in range(10):
        xs=x0+R.uniform(-14,14)
        lk.append(([P(p) for p in curve((xs,250),(xs+sg*R.uniform(-6,10),380),(xs+sg*R.uniform(-20,24),R.uniform(470,560)),16,0.5,R)],R.uniform(3,7),1.0))
for (x0,y0,x1,y1) in ((236,196,206,372),(300,190,330,300),(346,214,320,420)):
    lk.append(([P(p) for p in curve((x0,y0),((x0+x1)/2+8,(y0+y1)/2),(x1,y1),14,0.3,R)],2.4,1.0))
for k in range(26):      # wet fringe pasted over the top of the forehead, breaking the hairline
    x0=R.uniform(160,400); y0=R.uniform(118,150)
    lk.append(([P(p) for p in curve((x0,y0),(x0+R.gauss(0,8),y0+R.uniform(30,50)),(x0+R.gauss(0,14),y0+R.uniform(50,100)),12,0.4,R)],R.uniform(4,9),1.0))
locks=strokes(lk)>0.45
# moonlit rim along the upper edge of the hair mass
def rim(M,w=3,t=0.02):
    e=M&~erode(M,w); b=fl.blur(M.astype(np.float32),2.5); gy,gx=np.gradient(b)
    vx,vy=mx-xx,my-yy; n=np.hypot(vx,vy)+1e-6
    return e&((-(gx*vx+gy*vy)/n)>t)
# drowned marbling on the neck
vn=[]
for k in range(12):
    x0=R.uniform(244,318); vn.append(([P(p) for p in curve((x0,540),(x0+R.gauss(0,10),580),(x0+R.gauss(0,16),630),10,0.7,R)],1.6,0.6))
vnm=strokes(vn)>0.5
veins=vnm&face_m
veins_t=vnm
# dark coat shoulders and pale throat below the face
sh=pmask([P(p) for p in [(-60,760),(20,650),(150,600),(230,590),(330,590),(410,600),(540,650),(620,760),(640,980),(-80,980)]],smooth=True)>0.5
throat=pmask([P(p) for p in [(234,520),(330,520),(338,610),(300,640),(262,640),(226,610)]],smooth=True)>0.5
collar=strokes([([P(p) for p in curve((150,600),(230,640),(268,700),12)],10,4),([P(p) for p in curve((410,600),(340,640),(300,700),12)],10,4)])>0.5
# ---------------- weed ----------------
weed=[]
for k in range(24):
    side=R.random()
    x0=R.uniform(-40,300) if side<0.4 else (R.uniform(1340,1640) if side<0.8 else R.uniform(780,1340))
    h=R.uniform(240,620)*(0.45 if 780<x0<1340 else 1)
    sw=R.uniform(-110,110); ph=R.uniform(0,6)
    pts=[(x0+sw*(i/30)**2+16*math.sin(i/30*7+ph)*(i/30), H+10-h*(i/30)) for i in range(31)]
    weed.append((pts,R.uniform(12,24),2))
wm=strokes(weed)>0.5
wedge=rim(wm,2,0.004)&(anoise(H,W,3,3,60)>-0.8)
# ---------------- compose ----------------
out=ink.copy()
out=np.where(dilate(rose,3)&~rose&(bright>0.15),False,out)
out=np.where(rose,True,out)
out=np.where(hairI,~(hairH|rim(hairI,2,0.01)),out)
out=np.where(sh,~(rim(sh,3,0.01)|collar),out)
out=np.where(face_m,face_ink|veins,out)
out=np.where(locks,True,out)
out=np.where(wm,~wedge,out)
out=rough(out,0.7,0.06,12)
out=np.where(face_m&~locks,face_ink|veins,out)
finish(out,"H06_under_the_moon",[(lipm&~out|lipm&face_m&(G>0.25),BLUE)])

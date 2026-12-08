# H08  Glitch / nightmare: the producer has listened too long.
# His own face, close, reflected in the smoked glass of the deck's cassette door, with the cassette's reels
# showing through. Tape noise shears the reflection into bands; the mouth is dragged down into a mask scream;
# shreds of tape crawl out of it like roaches. Pen hatching + stipple. Accent: the red REC lamp only.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from H05_H08_lib import *
from PIL import ImageFont
R=random.Random(8)
RED=(200,26,30)
# ---------------- the reflected face (facelib2 height field, lit from below by the deck) ----------------
E=[dict(x=222,y=306,w=36,up=12,lo=7,tilt=2,ir=15,lid=0.0,bag=0.9,irv=60,crease=1.4),dict(x=340,y=306,w=36,up=12,lo=7,tilt=2,ir=15,lid=0.0,bag=0.9,irv=60,crease=1.4)]
levels=[(118,60,64),(160,104,108),(240,124,128),(320,130,134),(400,126,130),(460,112,114),(505,86,88),(532,50,52),(548,16,16)]
F=fl.build_face(560,700,dict(levels=levels,top=118,chin=548,eyes=E,tilt=0,nose_y=396,nose_dx=0,nose_w=26,nose_h=30,mouth_y=452,mw=46,
   age=0.5,jowl=0.6,fold=0.8,cheek=0.6,brow_y=(250,250),brow_amp=1.4,sock=2.2,neck=(80,0),neck_depth=50,chin_amp=1.0,lip=0.8,
   ears=None,skin=0.88,seed=12,muscle=0.6,depth=110,temple=0.8))
# the scream: a deep pit, stretched tall
d=((F.xx-280)/52)**2+((F.yy-470)/70)**2
F.z=F.z-90*np.clip(1.25-d,0,1)**0.7
gf=face_grey(F,"",(0.0,0.45,0.89),"H08_face",hard=(0.05,0.55),amb=0.08)
# also a pit mask in local space
pit_local=(d<0.95).astype(np.float32)
fs,src,fcx,fcy=1.32,(280,330),800,372
G=place(gf,fs,0,fcx,fcy,src,0.0); Mf=place(F.m,fs,0,fcx,fcy,src,0.0); Pit=place(pit_local,fs,0,fcx,fcy,src,0.0)
# drag the lower face downward (mouth and jaw melt toward the deck), a little wider at the top
mouth_y=fcy+(470-330)*fs
pull=np.clip((yy-(fcy+30))/(mouth_y-fcy),0,None)
sy=yy-np.clip(pull,0,1.8)**1.6*120*np.exp(-((xx-fcx)/260)**2)
sx=xx+(xx-fcx)*0.10*np.exp(-((yy-fcy+60)/140)**2)*-1
def remap(a,X,Y):
    Xi=np.clip(X,0,W-1).astype(np.int32); Yi=np.clip(Y,0,H-1).astype(np.int32); return a[Yi,Xi]
G=remap(G,sx,sy); Mf=remap(Mf,sx,sy)
# the scream: a tall black mouth, wider at the top, dragged down with the jaw (drawn, not modelled)
mo=[(fcx-86,mouth_y-26),(fcx-40,mouth_y-44),(fcx,mouth_y-38),(fcx+42,mouth_y-46),(fcx+90,mouth_y-22),(fcx+80,mouth_y+90),(fcx+50,mouth_y+210),(fcx,mouth_y+250),(fcx-52,mouth_y+206),(fcx-82,mouth_y+86)]
Pit=pmask(mo,smooth=True)
lip=pmask([(x+(x-fcx)*0.14,(y-mouth_y)*1.1+mouth_y+ (14 if y>mouth_y else -10)) for x,y in mo],smooth=True)
Mf=np.maximum(Mf,fl.blur(lip,4))
G=np.where(lip>0.5,np.maximum(G,0.85-0.5*fl.smoothstep(mouth_y,mouth_y+200,yy)),G)
# tape noise: horizontal bands torn sideways; some rows smeared, some dropped out
band_dx=np.zeros(H,np.float32); y=0
while y<H:
    h=R.choice([3,5,8,14,22,40,60]); off=R.choice([0,0,0,R.gauss(0,8),R.gauss(0,30),R.gauss(0,70)])
    band_dx[y:y+h]=off+np.linspace(0,R.gauss(0,6),min(h,H-y)); y+=h
jit=anoise(H,1,1,3,70)[:,0]*2.5
SX=xx-(band_dx+jit)[:,None]
G=remap(G,SX,yy); Mf=remap(Mf,SX,yy); Pit=remap(Pit,SX,yy); Lip=remap(lip,SX,yy)
face_m=Mf>0.4
tone=np.clip(G,0,1)
dark=1-tone
# pen: three hatch layers by darkness + stipple in the half tones
hat=(hatch(dark*0.9,28,6,80,wob=2,lw=0.6)|hatch(np.clip(dark-0.35,0,1)*1.5,-38,6,81,wob=2,lw=0.6)
     |hatch(np.clip(dark-0.65,0,1)*2.5,82,5,82,wob=1.5,lw=0.6)|stipple(np.clip(dark*1.2-0.1,0,1)*0.9,83)|(dark>0.93))
face_ink=face_m&hat
pit=(Pit>0.5)&face_m
face_ink|=pit
Pit2=pit&~dilate(roach|legm if False else np.zeros((H,W),bool),0)
# eyes: hollow black sockets with pin glints
for ex in (222,340):
    X,Y=place_pt((ex,306),fs,0,fcx,fcy,src)
    sock=((xx-X)/(40))**2+((yy-Y)/(26))**2<1
    sock=remap(sock.astype(np.float32),SX,yy)>0.5
    face_ink|=sock&face_m
    gx_,gy_=X+band_dx[int(Y)],Y+2
    face_ink&=~(((xx-gx_)**2+(yy-gy_)**2)<4.5**2)
# ---------------- the deck: black body, glass door, cassette with two reels behind the glass ----------------
ink=np.ones((H,W),bool)
gl=(xx>110)&(xx<1490)&(yy>90)&(yy<820)
fr=pmask([(110,90),(1490,90),(1490,820),(110,820)])>0.5
ink&=~(fr&~erode(fr,3))
# cassette shell outline + label window + reels (pale line art seen through the smoked glass)
cas=np.zeros((H,W),bool)
def rect_line(x0,y0,x1,y1,w_=2):
    return ((np.abs(xx-x0)<w_)|(np.abs(xx-x1)<w_))&(yy>y0)&(yy<y1) | ((np.abs(yy-y0)<w_)|(np.abs(yy-y1)<w_))&(xx>x0)&(xx<x1)
cas|=rect_line(230,170,1370,760,2.2)
cas|=rect_line(420,380,1180,560,1.6)
reels=[(470,470),(1130,470)]
for (rx,ry_),pack in zip(reels,(190,120)):
    r=np.hypot(xx-rx,yy-ry_)
    cas|=(np.abs(r-pack)<2.5)|(np.abs(r-48)<2)
    for k in range(6):          # hub teeth
        a=k*math.pi/3+0.3; cas|=(np.abs((xx-rx)*math.sin(a)-(yy-ry_)*math.cos(a))<4)&(r<48)&(r>26)&(((xx-rx)*math.cos(a)+(yy-ry_)*math.sin(a))>0)
    # tape pack: fine concentric rings
    cas|=((np.abs((r%7)-3.5)<0.6)&(r>60)&(r<pack))&(anoise(H,W,8,8,90+rx)>-0.4)
# glass streaks: diagonal sheen
sheen=(np.abs(((xx*0.7+yy)%380)-60)<14)&(anoise(H,W,30,3,91)>0)
ink&=~((cas|sheen&False)&gl)
ink&=~(gl&(np.abs(((xx*0.7+yy)%380)-60)<1.6)&(anoise(H,W,40,3,92)>-0.3))
# ---------------- tape spilling from the mouth, breaking into roach-shreds that crawl out ----------------
X0,Y0=fcx+band_dx[int(mouth_y)],mouth_y+150
spill=[]
for k in range(5):
    pts=[(X0+R.gauss(0,22),Y0+60)]; a=math.radians(R.uniform(60,120)); x,y_=pts[0]
    for i in range(40):
        a+=R.gauss(0,0.35); x+=math.cos(a)*9; y_+=math.sin(a)*9+2; pts.append((x,y_))
    spill.append((pts,R.uniform(10,16),R.uniform(6,10)))
tape=strokes(spill)>0.5
tape_hi=strokes([([(x-3,y_-2) for x,y_ in p],1.6,1.0) for p,_,_ in spill])>0.5
roach=np.zeros((H,W),bool); roach_hi=np.zeros((H,W),bool); legs=[]; tails=[]
spots=[(-150,-90,-2.4),(170,-60,-0.5),(-230,60,2.9),(240,90,0.2),(-80,160,2.0),(110,190,1.1),(-320,-200,-2.6),(360,-170,-0.7),(-430,130,3.0),(470,40,0.1),(30,-260,-1.6),(-20,120,1.6)]
for (ox_,oy_,ang) in spots:
    cx_,cy_=X0+ox_,Y0-60+oy_
    L_=R.uniform(30,46); Wd=L_*0.46
    c_,s_=math.cos(ang),math.sin(ang)
    u=(xx-cx_)*c_+(yy-cy_)*s_; v=-(xx-cx_)*s_+(yy-cy_)*c_
    edge_n=anoise(H,W,3,3,200+int(cx_))*0.10
    body=(u/L_)**2+(v/Wd)**2<1+edge_n
    roach|=body
    roach_hi|=body&(np.abs(v+Wd*0.35)<2.2)&(u>-L_*0.6)&(u<L_*0.5)              # glossy highlight streak of the tape
    roach_hi|=body&(np.abs(u-L_*0.45)<1.2)&(v<Wd*0.3)                          # head crease
    # its tail: a strand of tape trailing back into the mouth
    tx,ty=cx_-c_*L_,cy_-s_*L_
    mxp,myp=X0+R.gauss(0,30),mouth_y+R.uniform(40,180)
    tails.append((curve((tx,ty),((tx+mxp)/2+R.gauss(0,60),(ty+myp)/2+R.gauss(0,50)),(mxp,myp),26,1.0,R),7,3))
    for sgn in (-1,1):
        for j in (-0.4,0.05,0.5):
            bx,by=cx_+c_*L_*j,cy_+s_*L_*j
            la=ang+sgn*(1.4+R.gauss(0,0.2))-j*0.9*sgn
            kx,ky=bx+math.cos(la)*Wd*1.7,by+math.sin(la)*Wd*1.7
            legs.append(([(bx,by),(kx,ky),(kx+math.cos(la+sgn*0.7)*Wd*1.1,ky+math.sin(la+sgn*0.7)*Wd*1.1)],2.6,1.0))
    hx_,hy_=cx_+c_*L_,cy_+s_*L_
    for sgn in (-1,1):
        legs.append((curve((hx_,hy_),(hx_+math.cos(ang+sgn*0.3)*L_*0.9,hy_+math.sin(ang+sgn*0.3)*L_*0.9),(hx_+math.cos(ang+sgn*0.9)*L_*1.6,hy_+math.sin(ang+sgn*0.9)*L_*1.6),10,0.6,R),2.0,0.6))
legm=strokes(legs)>0.5
tailm=strokes(tails)>0.5
tape|=tailm
crawl=roach|legm|tape
halo=dilate(crawl,3)&~crawl
# ---------------- compose ----------------
out=ink.copy()
out=np.where(face_m&gl,face_ink|(cas&(dark>0.6)&False),out)
out=np.where(halo&gl,False,out)
out=np.where(crawl,~(roach_hi|tape_hi&tape),out)
out=np.where(Pit2,True,out)
# dropout lines: white tape-noise streaks across the whole glass
for k in range(7):
    yk=R.uniform(120,800); x0=R.uniform(100,1100); L_=R.uniform(120,600)
    out&=~((np.abs(yy-yk)<R.uniform(0.8,2.2))&(xx>x0)&(xx<x0+L_)&(anoise(H,W,6,1,100+k)>-0.5))
out=rough(out,0.6,0.06,14)
# the REC lamp + label on the deck body (top-left, outside the glass)
lamp=((xx-70)**2+(yy-48)**2)<9**2
im=Image.new("L",(W,H),0); dr=ImageDraw.Draw(im)
try: fnt=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",22)
except Exception: fnt=None
dr.text((90,36),"REC",fill=255,font=fnt)
for i,lbl in enumerate(("PLAY","STOP","FF","REW")): dr.text((1180+i*80,846),lbl,fill=255,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",16) if fnt else None)
txt=np.asarray(im)>100
out&=~txt
out|=lamp
finish(out,"H08_face_in_the_glass",[(lamp,RED)])

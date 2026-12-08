# h01: drowned face tilted up through black water. facelib2 height field, top-front key, hard 2-tone threshold + grain.
from hlib import *
from PIL import ImageFilter
fw,fh=560,700; cx=280
# foreshortened up-tilted head: eyes high, short forehead, nostrils visible, slightly swollen (wide, low cheeks)
E=[dict(x=226,y=236,w=36,up=11,lo=7,ir=15,bag=0.0),dict(x=334,y=236,w=36,up=11,lo=7,ir=15,bag=0.0)]
levels=[(128,8,8),(140,50,50),(158,84,84),(185,106,106),(220,122,122),(260,130,130),(320,134,134),(390,132,132),(450,118,118),(500,90,90),(530,50,50),(545,12,12)]
F=fl.build_face(fw,fh,dict(levels=levels,top=128,chin=540,eyes=E,tilt=0,brow_y=(200,200),nose_y=330,nose_dx=0,nose_w=26,nose_h=34,
   mouth_y=405,mw=46,age=0.15,jowl=0.4,cheek=0.0,cheekbone=0.6,sock=1.1,brow_amp=0.5,lip=1.6,chin_amp=0.8,ears=None,depth=120,
   forehead=0.6,neck=(60,0),neck_depth=40,fold=0.2,seed=7))
# open mouth: deep pit
mo=fl.blur(((F.xx-cx)/40)**2+((F.yy-428)/44)**2<1,3).astype(np.float32) if False else None
d=((F.xx-cx)/42)**2+((F.yy-430)/46)**2
F.z=F.z-60*np.clip(1.2-d,0,1)
F.z=F.z+F.gb(cx,372,44,9,10)   # upper lip roll
tone,cs=fl.tone_image(F,L=(0.1,-0.75,0.65),amb=0.0,hard=(0.3,0.75),cast=1.0,ao=2.0,rim=0,fill=0.0)
tone2,_=fl.tone_image(F,L=(0.05,-0.35,0.95),amb=0.0,hard=(0.45,0.85),cast=0.6,ao=2.0,rim=0,fill=0.0)
wy=fl.smoothstep(330,400,F.yy); tone=tone*(1-wy)+np.maximum(tone,tone2)*wy
# lift to canvas
S=1.62; tw,th=int(fw*S),int(fh*S)
T=np.asarray(Image.fromarray(tone.astype(np.float32),'F').resize((tw,th),Image.BICUBIC))
M=np.asarray(Image.fromarray(F.m.astype(np.float32),'F').resize((tw,th),Image.BICUBIC))
ox,oy=W//2-int(cx*S),-10
tone_c=np.ones((H,W),np.float32); m_c=np.zeros((H,W),np.float32)
tone_c[oy+10:oy+th,ox:ox+tw]=T[10:]; m_c[oy+10:oy+th,ox:ox+tw]=M[10:]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def C(x,y): return (ox+x*S, oy+y*S)
g=grain(H,W,11,0.6)*0.2+grain(H,W,12,4)*0.06
for sx_ in (-1,1):   # lit cheeks either side of the nose: narrows the nose shadow, softens the face
    X_,Y_=C(cx+sx_*72,340); tone_c=tone_c+0.45*np.exp(-(((xx-X_)/(40*S))**2+((yy-Y_)/(48*S))**2))
X_,Y_=C(cx,300); tone_c=tone_c+0.25*np.exp(-(((xx-X_)/(14*S))**2+((yy-Y_)/(40*S))**2))   # nose bridge
ink=((tone_c+g)<0.45)&(m_c>0.4)
egg=((xx-W/2)/(208))**2+((yy-C(0,330)[1])/(np.where(yy<C(0,330)[1],300,330)))**2
m_c=m_c*(egg<1+g*0.03)
ink&=m_c>0.4
# ragged head silhouette rim of ink (wet hair slicked back, dark crown)
edge=fl.blur((m_c>0.5).astype(np.float32),10)
ink|=(m_c>0.5)&((edge+g*0.5)<0.62)
# wet hair plastered to the skull: dark crown + temple masses with a ragged, stringy hairline
hx=(xx-W/2)/222.0
hl_y=C(0,160)[1]+ 90*np.clip(np.abs(hx)-0.5,0,1)**0.8*2.0
hair=(yy<hl_y+anoise(H,W,5,20,41)*6+np.abs(hx)**3*400*0)&(m_c>0.3)
side=(np.abs(hx)>0.80-0.25*fl.smoothstep(C(0,230)[1],C(0,460)[1],yy))&(m_c>0.3)&(yy<C(0,470)[1])
ink|=hair|side
# a few plastered strands across the forehead
for sx,ex_ in ((-0.25,-0.55),(0.1,0.35),(0.32,0.6)):
    tt=(yy-C(0,150)[1])/(C(0,210)[1]-C(0,150)[1])
    lx=W/2+222*(sx+(ex_-sx)*np.clip(tt,0,1))+6*np.sin(tt*5)
    ink|=(np.abs(xx-lx)<3.5+2*np.clip(1-tt,0,1))&(tt>0)&(tt<1.15)&(m_c>0.3)
# redraw the nose: clean the facelib nose shadow, then a narrow up-tilted nose underside with two nostrils
def lpp(pts): return poly([C(x,y) for x,y in pts],smooth=True)>0.5
clean=lpp([(cx-62,280),(cx+62,280),(cx+66,366),(cx-66,366)])
ink[clean&(g<0.6)]=False
nx_,ny_=C(cx,330)
for sx_ in (-1,1):
    X_,Y_=C(cx+sx_*15,334)
    uu=(xx-X_)/(13*S); vv=(yy-Y_)/(7.5*S); r_=uu*math.cos(sx_*0.5)+vv*math.sin(sx_*0.5); q_=-uu*math.sin(sx_*0.5)+vv*math.cos(sx_*0.5)
    ink|=(r_**2+q_**2+g*0.5)<1                                                  # nostril
    pass
# soft grainy shade under the tip and along the shadow side of the bridge
tip=np.exp(-(((xx-nx_)/(40*S))**2+((yy-C(0,346)[1])/(8*S))**2))
br=np.exp(-(((xx-C(cx-18,0)[0])/(5*S))**2))*fl.smoothstep(C(0,240)[1],C(0,300)[1],yy)*(yy<C(0,322)[1])
ink|=(tip*0.9+br*0.8+g*0.9)>0.75
# lit upper lip under the nose shadow (keeps it from reading as a moustache)
ulx,uly=C(cx,368)
ub=(((xx-ulx)/(46*S))**2+((yy-uly)/(13*S))**2+g*0.6)<1
ink[ub]=False
# open mouth: black hole, wide and tall, ragged rim
mx,my=C(cx,430)
md=((xx-mx)/(54*S))**2+((yy-my)/(46*S))**2
ang=np.arctan2(yy-my,xx-mx)
md=md*(1+0.10*np.cos(2*ang+0.3)+0.06*np.sin(3*ang))   # irregular slack jaw, not a perfect O
mouth_c=(md+g*0.12)<1
ring=(md+g*0.3>1)&(md<1.45)&(yy<my+10*S)
ink[ring]=False
ink|=mouth_c
# glassy open eyes looking up
for k,s in ((0,-1),(1,1)):
    e=E[k]; X,Y=C(e['x'],e['y']+4); w=30*S; h=12*S
    u=(xx-X)/w; v=(yy-Y)/h; alm=(u**2+v**2)<1
    ink[alm]=False
    rim=(np.abs(u**2+v**2-1)<0.10+0.12*(v<0))&alm|((np.abs(u**2+v**2-1)<0.16)&(v<0))
    iris=((xx-X-1*S)**2+(yy-Y+7*S)**2)<(11*S)**2
    ink[iris&alm]=True; ink[rim]=True
    hl=((xx-X+4*S)**2+(yy-Y+4*S)**2)<(2.6*S)**2
    ink[hl]=False
    # swollen lower lid: grainy shadow crescent under the eye
    cres=((u**2+((yy-Y-10*S)/h)**2)<1.2)&~alm&(yy>Y)
for k,s_ in ((0,-1),(1,1)):
    e=E[k]; X,Y=C(e['x'],e['y']-40)
    u=(xx-X)/(42*S); arc=Y-6*S+ (u**2)*16*S + s_*u*5*S
    th_=(3.6-2*np.clip(u*s_,0,1))*S*(1-0.5*np.clip(np.abs(u)-0.6,0,1))
    ink|=(np.abs(u)<1.05)&(np.abs(yy-arc)<th_+g*6)
# ---- water: broken horizontal ink shapes
wl=C(0,478)[1]
n1=anoise(H,W,70,5,3); n2=anoise(H,W,22,2.5,4); n3=anoise(H,W,9,1.5,5)
rx=np.abs(xx-W/2)/(W*0.47); ry=(yy-wl)/(H*0.36)
env=np.clip(1-(rx**2+ry**2*1.1),0,1)
near=np.exp(-((yy-wl-35)/70)**2)*np.exp(-((xx-W/2)/300)**2)
wat=(0.55*n1+0.35*n2+0.12*n3+2.6*env+2.2*near-2.1)>0
wat&=(yy>wl-26)
# chop line: water surface clips the face with small waves around the jaw
surf=wl+8*anoise(1,W,30,1,9)[0]+6*np.sin(xx[0]/23)
below=yy>surf[None,:]
ink=np.where(below,wat,ink)
# small white glints in the dense black near face
gl=(n3>1.8)&(n2>0.3)&below&(near>0.25)
ink[gl]=False
# droplets/splashes beside head
ink|=(anoise(H,W,4,1.5,21)>3.1)&(np.abs(yy-wl)<60)&(rx<0.9)
# ---- lake weed: strands from the mouth over lower lip into the water
im=Image.new("L",(W*2,H*2),0); dr=ImageDraw.Draw(im)
import random; R=random.Random(4)
for j,(dx0,ex,ey,amp) in enumerate([(-20,-150,95,10),(-6,-95,110,7),(10,40,105,6),(22,135,92,9),(-14,-40,115,5)]):
    x0=mx+dx0*S*0.8; y0=my-38*S; x1=mx+ex; y1=my+ey+surf.mean()-my-ey+6 if False else surf[int(np.clip(mx+ex,0,W-1))]+8
    pts=[]
    for t in np.linspace(0,1,60):
        # hangs: straight down through mouth, then out over the lip and down the face
        bx=x0+(x1-x0)*t**1.6; by=y0+(y1-y0)*t**0.8
        bx+=math.sin(t*9+j*2)*amp*t
        pts.append((bx*2,by*2))
    for (p0,p1),t in zip(zip(pts,pts[1:]),np.linspace(0,1,59)):
        dr.line([p0,p1],fill=255,width=max(2,int(2*(4.2-1.8*t))))
    for t in np.linspace(0.25,0.95,7):
        x,y=pts[int(t*59)]; L_=R.uniform(14,26)*2; a_=math.pi/2+R.uniform(-1.2,1.2)
        dr.polygon([(x,y),(x+math.cos(a_-0.25)*L_*0.6,y+math.sin(a_-0.25)*L_*0.6),(x+math.cos(a_)*L_,y+math.sin(a_)*L_),(x+math.cos(a_+0.25)*L_*0.6,y+math.sin(a_+0.25)*L_*0.6)],fill=255)
weed=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255>0.5
# weed reads as paper line inside the black mouth, ink over the paper lip/water gaps
mouth_c=((xx-mx)/(42*S))**2+((yy-my)/(46*S))**2<1
halo=fl.blur(weed.astype(np.float32),2.2)>0.12
ink=np.where(weed&mouth_c,False,np.where(weed,True,np.where(halo&~mouth_c,False,ink)))
# grain edge bite on everything
ink=fl.blur(ink.astype(np.float32),0.9)+grain(H,W,31,0.6)*0.18>0.5
rgb=to_rgb(ink)
# accent: cold blue lips (drowned), grainy crescents hugging the hole
up=(md>1.0)&(((xx-mx)/(52*S))**2+((yy-my+9*S)/(52*S))**2<1.0)==False
def lp(pts): return poly([(mx+x*S,my+y*S) for x,y in pts],smooth=True)>0.5
ul=np.zeros((H,W),bool)
ll=lp([(-62,4),(-36,50),(0,66),(36,50),(62,4),(34,34),(0,42),(-34,34)])&~mouth_c
lipm=(ul|ll)&(g>-0.02)&(yy<surf[None,:])
rgb[(ul|ll)&~lipm&(yy<surf[None,:])&~weed]=PAPER
# upper teeth: a pale ragged band just inside the top of the hole
th=lp([(-28,-42),(28,-42),(26,-33),(13,-31),(0,-33),(-13,-31),(-26,-33)])&mouth_c&(g>-0.25)
for gxp in (-15,0,15): th&=~(np.abs(xx-(mx+gxp*S))<1.6)
rgb[th&~weed]=PAPER
rgb[lipm]=np.array([120,156,196],np.float32)
save(rgb,"h01_water_face")

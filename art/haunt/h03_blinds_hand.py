# h03: a hand parting venetian blinds, described only by stripe light bending over its 3D form.
from hlib import *
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# ---- hand/forearm height field: union of tapered capsules (x,y,z,r) -> z = zc + sqrt(r^2-d^2)
Z=np.full((H,W),-1e3,np.float32)
def cap(a,b,zs=1.0):
    global Z
    (x0,y0,z0,r0),(x1,y1,z1,r1)=a,b
    vx,vy=x1-x0,y1-y0; L2=vx*vx+vy*vy
    t=np.clip(((xx-x0)*vx+(yy-y0)*vy)/L2,0,1)
    d=np.hypot(xx-(x0+vx*t),yy-(y0+vy*t)); r=r0+(r1-r0)*t; zc=z0+(z1-z0)*t
    h=np.where(d<r,zc+np.sqrt(np.clip(r*r-d*d,0,None))*zs,-1e3)
    # smooth max (soft union, k=10)
    k=10.0; m=np.maximum(Z,h); Z=m+k*np.log1p(np.exp(-np.abs(Z-h)/k))*(np.minimum(Z,h)>-500)
def chain(pts,zs=1.0):
    for a,b in zip(pts,pts[1:]): cap(a,b,zs)
chain([(-40,1420,40,112),(200,1060,70,92),(430,800,95,68)])            # forearm (sleeve-less, rolled cuff below)
chain([(430,800,95,66),(500,690,110,70)],0.55)                          # wrist into back of hand
chain([(500,690,110,72),(540,610,112,66)],0.45)
chain([(455,720,100,50),(452,628,104,46)],0.45)
chain([(540,720,100,50),(608,628,104,46)],0.45)
# fingers curled over a slat: proximal phalanx up, then folding away (short, foreshortened)
for (kx,ky,tx,ty,r) in ((440,622,428,560,21),(492,604,490,532,24),(548,598,556,526,25)):
    chain([(kx,ky,104,r+2),(tx,ty,96,r),(tx+2,ty-12,70,r*0.9)])
# index finger: straight up, hooking the slat down
chain([(606,610,104,25),(628,500,96,22),(640,400,90,20),(640,372,84,18)])
# thumb along the right side
chain([(560,720,96,30),(640,676,100,26),(690,628,96,22),(700,600,90,20)])
M=Z>-500
z=np.where(M,Z,0).astype(np.float32)
zb=fl.blur(z,2.0)
gy,gx=np.gradient(zb); n=np.dstack([-gx,-gy,np.ones_like(zb)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
l=np.array([0.25,-0.55,0.80],np.float32); l/=np.linalg.norm(l)
lam=np.clip(n@l,0,1)
# ---- blind shadow bands: world-y projected along the light onto the surface (bends over form)
P=46.0
u=(yy - z*(l[1]/l[2])*1.0 + 0.18*xx)/P
band=0.5+0.5*np.sin(2*math.pi*u)
g=grain(H,W,5,0.8)
lit=M&(band+0.02*g>1.05-0.85*lam)&(fl.blur(M.astype(np.float32),2)>0.75)
# ---- blinds: backlit slats are ink, the light between them is paper
import random; R=random.Random(3)
fx,fy=640,366                  # index fingertip hooked over a slat, pulling it down
bottom=790
ink=np.zeros((H,W),bool)
y0=24; k=0
nn=anoise(1,W,60,1,2)[0]
while y0<bottom-20:
    sh=R.uniform(30,38); gp=R.uniform(6,12)
    dxw=np.exp(-((xx[0]-fx)/150)**2); dxf=np.exp(-((xx[0]-500)/110)**2)
    if abs(y0-(fy-62))<(sh+gp)/2: off=(fy-12-y0)*dxw; pulled=True        # hooked slat
    elif y0<fy-62 and y0>fy-200: off=-46*dxw*(1-(fy-62-y0)/150)
    elif y0>fy-62 and y0<fy+120: off=(fy+40-y0)*dxw*0.0+34*dxw*(1-(y0-fy+62)/190)
    else: off=0
    if abs(y0-505)<(sh+gp)/2: off=off+(522-y0)*dxf          # slat the curled fingers hang on
    fan=(xx[0]-W/2)*0.02*(y0-400)/400       # slight perspective fan
    yt=y0+off+fan+nn*1.2; yb=yt+sh*(1-0.30*dxw*(abs(y0-fy+62)<110))+nn*0.8
    ink|=(yy>=yt[None,:])&(yy<yb[None,:])
    y0+=sh+gp; k+=1
# the lifted gap above the pulled slat stays open (light floods in)
for cxr in (96,944): ink|=(np.abs(xx-cxr)<2.0)&(yy<bottom)
ink|=yy>=bottom
ink[yy<10]=True
# ---- hand over blinds: hand is black except stripe-lit bands; thin ink keyline where it crosses paper
Mi=fl.blur(M.astype(np.float32),1)>0.5
ink=np.where(Mi,~lit,ink)
# thin paper rim on the light-facing edge, so the dark side of the hand still separates from the dark slats
er=Mi.copy()
for _ in range(3): er=er&np.roll(er,1,0)&np.roll(er,-1,0)&np.roll(er,1,1)&np.roll(er,-1,1)
edge=Mi&~er
gxm,gym=np.gradient(fl.blur(Mi.astype(np.float32),2))
rim=edge&((gxm*0.8+gym*0.6)>0.02)&(yy<bottom+40)
ink[rim]=False
ink=(fl.blur(ink.astype(np.float32),0.9)+grain(H,W,7,0.7)*0.07)>0.5
save(to_rgb(ink),"h03_blinds_hand")

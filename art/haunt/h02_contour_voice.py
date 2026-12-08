# h02: "the voice in the tape" - blank clothed figure carved from concentric contour lines (after Finlay).
from hlib import *
import random
cx=512
# simple clothed silhouette: head, neck, shoulders, coat/dress flaring to below the knee, arms hanging apart, legs, shoes
HY=270
head=[(cx+42*math.cos(t),HY+54*math.sin(t)) for t in np.linspace(0,2*math.pi,60,endpoint=False)]
# hair: chin-length bob, slightly wider than the head
hair=[(cx-50,HY-8),(cx-48,HY-44),(cx-26,HY-64),(cx,HY-68),(cx+26,HY-64),(cx+48,HY-44),(cx+50,HY-8),(cx+56,HY+34),(cx+50,HY+54),(cx+20,HY+50),(cx-20,HY+50),(cx-50,HY+54),(cx-56,HY+34)]
# coat/dress: long, belted waist, sleeves attached to body, hands just showing, calves, low shoes
body=[(cx-20,HY+58),(cx-22,HY+100),(cx-96,HY+122),(cx-118,HY+150),(cx-128,HY+260),(cx-136,HY+400),(cx-140,HY+470),(cx-150,HY+520),(cx-132,HY+548),
      (cx-112,HY+520),(cx-106,HY+460),(cx-96,HY+400),(cx-92,HY+430),(cx-120,HY+640),(cx-134,HY+780),(cx-60,HY+800),
      (cx-56,HY+900),(cx-50,HY+960),(cx-80,HY+985),(cx-14,HY+986),(cx-14,HY+800),
      (cx+14,HY+800),(cx+14,HY+986),(cx+80,HY+985),(cx+50,HY+960),(cx+56,HY+900),(cx+60,HY+800),
      (cx+134,HY+780),(cx+120,HY+640),(cx+92,HY+430),(cx+96,HY+400),(cx+106,HY+460),(cx+112,HY+520),(cx+132,HY+548),(cx+150,HY+520),
      (cx+140,HY+470),(cx+136,HY+400),(cx+128,HY+260),(cx+118,HY+150),(cx+96,HY+122),(cx+22,HY+100),(cx+20,HY+58)]
body=[(x,HY+(y-HY)*0.9) for x,y in body]
im=Image.new("L",(W*2,H*2),0); d_=ImageDraw.Draw(im)
d_.polygon([(x*2,y*2) for x,y in fl.catmull(head)],fill=255); d_.polygon([(x*2,y*2) for x,y in fl.catmull(hair)],fill=255); d_.polygon([(x*2,y*2) for x,y in body],fill=255)
sil=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
sil=fl.blur(sil,2.5)>0.5
# boundary points
e=sil&~(np.roll(sil,1,0)&np.roll(sil,-1,0)&np.roll(sil,1,1)&np.roll(sil,-1,1))
by,bx=np.nonzero(e); k=np.arange(len(bx))[::3]; bx=bx[k].astype(np.float32); by=by[k].astype(np.float32)
s=2; gy,gx=np.mgrid[0:H:s,0:W:s].astype(np.float32)
D=np.empty(gx.shape,np.float32)
for r in range(gx.shape[0]):
    D[r]=np.sqrt(((gx[r][:,None]-bx[None])**2+(gy[r][:,None]-by[None])**2).min(1))
D=np.array(Image.fromarray(D,"F").resize((W,H),Image.BICUBIC))
Db=fl.blur(D,14); D=D*(1-fl.smoothstep(10,140,D))+Db*fl.smoothstep(10,140,D); D[sil]=0
# secondary whorls in the empty field (Finlay's separate contour systems), joined by smooth-min
def smin(a,b,k):
    h=np.clip(0.5+0.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
yy0,xx0=np.mgrid[0:H,0:W].astype(np.float32)
for (sx,sy,off,ax,ay) in ((150,1080,150,1.0,0.7),(890,560,170,0.8,1.0),(170,330,190,1.0,0.8),(860,1180,160,1.0,0.75)):
    Ds=np.hypot((xx0-sx)*ax,(yy0-sy)*ay)+off
    D=np.where(sil,0,smin(D,Ds,40))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
n1=anoise(H,W,220,220,5); n2=anoise(H,W,90,90,6)
# warp: slow wobble grows with distance -> lines ripple outward like sound
n3=anoise(H,W,40,40,7)
Dw=D+ (14+0.12*D)*n1*1.3 + 9*n2 + 3*n3
P=21.0
ph=Dw/P
# even-weight anti-aliased bands
gm=np.hypot(*np.gradient(ph))+1e-4
f=np.abs((ph%1.0)-0.5)          # 0 at band centre of paper gap? (0.5 -> ink centre)
ink_a=np.clip((0.25-np.abs(((ph+0.5)%1.0)-0.5))/(gm*1.2)+0.5,0,1)   # ink band width = half period
# blank halo round the figure, varying width
margin=34+22*anoise(H,W,120,120,9)

# page border
bd=np.minimum.reduce([xx-46,W-46-xx,yy-46,H-110-yy])
ink_a*=fl.smoothstep(0,2,bd)
ink=(ink_a>0.5)&~sil&(D>9)
# slight engraving wobble on edges
ink=(fl.blur(ink.astype(np.float32),1.0)+grain(H,W,3,0.7)*0.08+anoise(H,W,3,3,4)*0.05)>0.5
# letterpress texture: tiny paper flecks in the ink, rare ink specks on paper
gg=grain(H,W,8,0.6)
ink=np.where(ink,gg<2.3,gg>3.4)
rgb=to_rgb(ink)
# two red dot eyes (rings like Finlay)
for ex in (cx-18,cx+18):
    d=np.hypot(xx-ex,yy-HY+4)
    rgb[d<7]=np.array([200,20,30],np.float32)
save(rgb,"h02_contour_voice")

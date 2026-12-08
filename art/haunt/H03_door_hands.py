# H03  Rose 01:52 "She said it through the door. *I'll take care of it.*"
# A closed bedroom door in a black room. Hallway light leaks round its edges and as a hard slit under it, broken by
# two shadow-feet: someone is standing right there. Pale hands reach out of the dark and press flat on the door,
# over the knob, the keyhole, the cracks: silencing it.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hlib import *
import random
random.seed(4)
SS=2; w,h=FW*SS,FH*SS
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/SS; Y=yy/SS
DX0,DX1,DY0,DY1=600,1000,64,792     # door leaf
FLOOR=DY1

def dil(m,r):   # dilate a bool mask by r output px
    return fl.blur(m.astype(np.float32),r*SS*0.6)>0.08

ink=np.ones((h,w),bool)
# ---------------- light leaking round the door ----------------
gap=hk_draw([('line',[(DX0-3,DY0-3),(DX1+3,DY0-3)],3.0,1),('line',[(DX1+4,DY0-3),(DX1+4,DY1)],4.2,1),('line',[(DX0-3,DY0-3),(DX0-3,DY1)],1.6,1),
   ('line',[(DX0-40,DY0-40),(DX1+40,DY0-40),(DX1+40,DY1+2)],1.2,1),('line',[(DX0-40,DY0-40),(DX0-40,DY1+2)],1.2,1)])>0.5
gap&=anoise(h,w,30,30,3)>-0.9
ink&=~gap
# slit under the door: hard white bar
slit=(X>DX0-2)&(X<DX1+2)&(Y>DY1)&(Y<DY1+14)
# the floor fan of light from the slit, fading toward us in grain
fy=np.clip((Y-DY1-14)/260,0,1)
fan=(Y>DY1+14)&(np.abs(X-(DX0+DX1)/2)<(DX1-DX0)/2+fy*260)
ftone=np.where(fan,np.clip(0.25+fy*0.95+np.abs(X-800)/700*0.4,0,1),1.0)
# two feet on the other side: dark gaps in the slit + long shadows fanning toward us
feet_x=[(752,800),(818,866)]
fsh=np.zeros((h,w),bool)
for a,b in feet_x:
    c=(a+b)/2
    # shadow wedge widens and diverges from the slit centre (point light in the hall far behind)
    t=np.clip((Y-DY1)/230,0,1)
    sx=c+(c-800)*t*1.6
    hw=(b-a)/2*(1+t*1.2)
    fsh|=(np.abs(X-sx)<hw)&(Y>=DY1)&(Y<DY1+230)
ink&=~(slit&~fsh)
fl_ink=hk_grain_dither(ftone,8,0.8,0.22)|fsh
ink=np.where(fan,fl_ink,ink)
# floorboard seams catching the fan (perspective lines toward the door)
for k in range(-7,8):
    x0=800+k*58; x1=800+k*58*3.2
    seam=hk_draw([('line',[(x0,DY1+12),(x1,FH+10)],1.2,1)])>0.5
    ink|=seam&fan

# ---------------- the door itself: a dark slab, panels drawn by faint light ----------------
door=(X>DX0)&(X<DX1)&(Y>DY0)&(Y<DY1)
dtone=np.where(door,0.70+0.16*fl.smoothstep(DY1-60,DY0+200,Y)-0.14*fl.smoothstep(DX1-70,DX1,X),1.0)
ink=np.where(door,hk_grain_dither(dtone,12,0.9,0.18),ink)
panels=[(DX0+44,DY0+44,DX1-44,DY0+300),(DX0+44,DY0+344,DX1-44,DY1-60)]
pl=[]
for x0,y0,x1,y1 in panels:
    pl.append(('line',[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],1.4,1))
pm=hk_draw(pl)>0.5
ink=np.where(pm&door,anoise(h,w,8,8,14)<0.3,ink)
ink&=~(pm&door&(X>DX1-90))           # the latch side panel edges catch more
# knob + keyhole plate
KX,KY=DX1-46,DY0+410
ink&=~(np.abs(np.hypot(X-KX,Y-KY)-17)<1.4)
ink&=~(np.abs(np.hypot(X-KX,Y-KY-48)-7)<1.2)
# keyhole: light from the hall shines through it
kh=hk_draw([('ell',(KX,KY+46,3.2,3.2),1),('poly',[(KX-2,KY+48),(KX+2,KY+48),(KX+3.5,KY+58),(KX-3.5,KY+58)],1,False)])>0.5
ink&=~kh

# ---------------- hands ----------------
def hand(cx,cy,ang,s=1.0,mirror=1,spread=1.0,arm=520,armw=(30,44),sleeve=None):
    """back of a hand pressed flat; local: fingers toward -y, wrist at +y. returns (mask, detail-ink mask, arm-fade field)"""
    T=hk_tf(cx,cy,ang,s)
    M=lambda x,y:T(x*mirror,y)
    ops=[]
    palm=[(-44,4),(-22,-5),(0,-7),(22,-5),(44,2),(46,40),(38,76),(26,92),(-26,92),(-40,72),(-46,40)]
    ops.append(('poly',[M(*p) for p in palm],1,True))
    fingers=[(-31,70,21,-0.28),(-10,82,22,-0.07),(12,75,21,0.13),(32,58,18,0.34)]
    tips=[]
    for fx,ln,wd,a in fingers:
        a*=spread; bx,by=fx,-2
        kx,ky=bx+math.sin(a)*ln*0.5,by-math.cos(a)*ln*0.5
        tx,ty=bx+math.sin(a)*ln,by-math.cos(a)*ln
        ux,uy=math.sin(a),-math.cos(a); px_,py_=-uy,ux
        w0,w1=wd/2,wd*0.40
        fp=[(bx+px_*w0,by+py_*w0),(kx+px_*w0*0.93,ky+py_*w0*0.93),(tx+px_*w1,ty+py_*w1),(tx-px_*w1,ty-py_*w1),(kx-px_*w0*0.93,ky-py_*w0*0.93),(bx-px_*w0,by-py_*w0)]
        ops.append(('poly',[M(*q) for q in fp],1,False))
        ex_,ey_=M(tx,ty); ops.append(('ell',(ex_,ey_,w1*s,w1*s),1))
        tips.append(((bx,by),(kx,ky),(tx,ty),wd,a))
    # thumb: splayed out from the side of the palm
    ta=-1.05*spread
    t0=(-38,58); t1=(t0[0]+math.sin(ta)*34,t0[1]-math.cos(ta)*34); t2=(t1[0]+math.sin(ta-0.3)*30,t1[1]-math.cos(ta-0.3)*30)
    ops.append(('line',[M(*t0),M(*t1)],26*s,1)); ops.append(('line',[M(*t1),M(*t2)],21*s,1))
    # forearm back into the dark
    ops.append(('poly',[M(-armw[0],86),M(armw[0],86),M(armw[1],arm),M(-armw[1],arm)],1,False))
    m=hk_draw(ops)>0.5
    # details: knuckle creases, nails, tendons, a few pen hatches on the shadow side
    det=[]
    for (bx,by),(kx,ky),(tx,ty),wd,a in tips:
        ux,uy=math.sin(a),-math.cos(a)
        for t_,ln_ in ((0.52,0.36),(0.78,0.28)):      # creases across the finger joints
            px,py=bx+(tx-bx)*t_,by+(ty-by)*t_
            det.append(('line',[M(px-uy*wd*ln_*-1-ux*0,py+ux*wd*ln_*-1),M(px+uy*wd*ln_*-1*-1,py-ux*wd*ln_)],1.1,1))
        nx,ny=tx-ux*7,ty-uy*7                          # nail
        det.append(('line',[M(nx-uy*-5-ux*-3,ny+ux*-5-uy*-3),M(nx+ux*2,ny+uy*2),M(nx+uy*-5-ux*-3,ny-ux*-5-uy*-3)],1.0,1))
    for k in range(4):                                  # tendons fanning from wrist
        fx=fingers[k][0]
        det.append(('line',[M(fx*0.25,84),M(fx*0.8,40),M(fx*0.95,8)],0.9,1))
    dm=hk_draw(det)>0.5
    dm&=anoise(h,w,4,4,random.randint(0,999))>-0.6   # broken pen line
    # distance along the arm (for fading into the dark)
    wx,wy=M(0,86); ex,ey=M(0,arm)
    L_=math.hypot(ex-wx,ey-wy); ax,ay=(ex-wx)/L_,(ey-wy)/L_
    along=((X-wx)*ax+(Y-wy)*ay)/L_
    # shadow-side hatching (lower/outer edge relative to the light from the door cracks)
    hat=(np.sin(((X*0.7+Y*0.7)/(3.2)))>0.55)
    return m,dm,along,hat
specs=[ # cx, cy, ang, scale, mirror, spread, arm
    (706,172,132,0.92,1,1.0,560),       # top-left panel, arm from the upper left
    (1006,212,-100,0.80,1,0.9,560),     # flat over the latch-side crack, from the right
    (812,318,198,1.22,-1,1.12,520),     # centre, from above right: the closest, biggest
    (970,420,-62,1.02,1,1.1,600),       # over the knob, from the right
    (650,452,76,1.0,-1,1.05,600),       # left, arm from the dark
    (604,676,100,0.80,-1,0.95,560),     # the hinge-side crack, low
    (918,622,-74,0.92,1,1.15,640),      # lower right, arm from the right
]
for i,(cx,cy,ang,s_,mir,sp,arm) in enumerate(specs):
    m,dm,along,hat=hand(cx,cy,ang,s_,mir,sp,arm)
    outline=dil(m,2.0)&~m
    # arm comes out of the dark: paper on the hand, grain-dithered to black up the forearm
    tone=np.clip((along-0.04)/0.42,0,1)**1.1
    # shadow side: a band along the edge facing away from the door's light (down-right), half-tone grain
    sh=m&~np.roll(np.roll(m,-9*SS,0),-7*SS,1)
    tone=np.maximum(tone,np.where(sh,0.46,0))
    paper=~hk_grain_dither(tone,30+i,0.8,0.2)
    ink|=outline&(along<0.3)
    ink=np.where(m,~paper,ink)
    ink|=dm&m&(along<0.3)
# ---------------- final: the slit and keyhole stay the brightest, nothing crosses them ----------------
ink&=~(slit&~fsh)
hk_finish(ink,"H03_door_hands",SS,seed=21,fleck=(3.0,3.8))

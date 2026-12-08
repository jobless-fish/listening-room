# H04  Rose 02:05 "A paper that said I was pregnant. Eight weeks."
# The forged clinic page under a desk lamp, seen from above. Its typed lines run downward like water. A man's big
# hand rests flat beside it, a black silhouette in the pool of light. Accent: red on "8 weeks".
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hlib import *
from PIL import ImageFont
import random
random.seed(12)
SS=2; w,h=FW*SS,FH*SS
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/SS; Y=yy/SS
RED=(200,20,30)
PCX,PCY,PANG=640,450,-5.0          # page centre / rotation
PW,PH=430,560

# ---------------- desk + lamp pool in pen hatching ----------------
LX,LY=760,400                      # pool centre
r=np.hypot((X-LX)/700,(Y-LY)/450)
lit=np.clip(1.15-r**1.6,0,1)       # 1 = full light
tone=1-lit                         # 1 = ink
# hatch: 1st layer at 32 deg, 2nd (cross) at -28 deg kicks in for the darker half; line width follows tone
def hatch(angle,period,tone_,jit_seed):
    a=math.radians(angle)
    u=(X*math.cos(a)+Y*math.sin(a))+anoise(h,w,40,40,jit_seed)*3.0+anoise(h,w,6,6,jit_seed+50)*0.6
    f=np.abs(((u/period)%1.0)-0.5)*2          # 0 at line centre .. 1 between lines
    return f<tone_
n=anoise(h,w,200,200,3)*0.06
ink=hatch(32,7.5,np.clip(tone*1.05+n,0,1),5)
ink|=hatch(-28,7.5,np.clip((tone-0.45)*1.6+n,0,1),6)
ink|=tone>0.93
# desk wood: a few long grain lines across the lit area
for k in range(0):
    y0=random.uniform(80,860); amp=random.uniform(4,12)
    pts=[(x,y0+amp*math.sin(x/random.uniform(90,160)+k)+0.08*(x-800)) for x in range(-20,1640,40)]
    ink|=hk_draw([('line',pts,1.4,1)])>0.5

# ---------------- the page ----------------
T=hk_tf(PCX,PCY,PANG)
page=hk_draw([('poly',[T(-PW/2,-PH/2),T(PW/2,-PH/2),T(PW/2,PH/2),T(-PW/2,PH/2)],1,False)])>0.5
shadow=hk_draw([('poly',[T(-PW/2+12,-PH/2+14),T(PW/2+12,-PH/2+14),T(PW/2+12,PH/2+14),T(-PW/2+12,PH/2+14)],1,False)])>0.5
ink|=shadow&~page
ink&=~page
# page outline (thin line-art edge) + a soft crease across the middle
ink|=hk_draw([('line',[T(-PW/2,-PH/2),T(PW/2,-PH/2),T(PW/2,PH/2),T(-PW/2,PH/2),T(-PW/2,-PH/2)],1.6,1)])>0.5
crease=hk_draw([('line',[T(-PW/2,-PH/2+186),T(PW/2,-PH/2+186)],1.0,1)])>0.5
ink|=crease&(anoise(h,w,12,12,8)>0.2)

# typed text, rendered upright on its own canvas and rotated onto the page
TW,TH=PW*SS,PH*SS
mono=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",int(17*SS))
monob=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",int(19*SS))
small=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",int(12*SS))
tim=Image.new("L",(TW,TH),0); td=ImageDraw.Draw(tim)
rim=Image.new("L",(TW,TH),0); rd=ImageDraw.Draw(rim)      # red layer
x0=34*SS; y=40*SS
td.text((x0,y),"RIDGEWAY WOMEN'S CLINIC",font=monob,fill=255); y+=24*SS
td.text((x0,y),"412 Lake Shore Rd.  Ridgeway",font=small,fill=255); y+=18*SS
td.line((x0,y,TW-x0,y),fill=255,width=2*SS); y+=30*SS
rows=[("Patient:","Rose A. Marlow"),("Date:","October 9, 1991"),("Test:","hCG (serum)"),("Findings:","positive.")]
for a,b in rows:
    td.text((x0,y),a,font=mono,fill=255); td.text((x0+130*SS,y),b,font=mono,fill=255); y+=34*SS
td.text((x0,y),"Estimated",font=mono,fill=255)
bx=x0+130*SS
rd.text((bx,y-5*SS),"8 weeks.",font=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",int(26*SS)),fill=255)
y+=58*SS
td.text((x0,y),"Physician:",font=mono,fill=255); td.text((x0+130*SS,y),"R. Alden, M.D.",font=mono,fill=255); y+=46*SS
# signature scrawl
sig=[(x0+150*SS+k*6*SS,y+8*SS*math.sin(k*1.3)+k*0.6*SS) for k in range(22)]
td.line(sig,fill=255,width=int(1.6*SS))
txt=np.asarray(tim,np.float32)/255; red=np.asarray(rim,np.float32)/255

def run_down(m,seed,depth):
    """ink runs downward like water: each column drags its ink down with a per-column decay; lower = longer runs"""
    rng=np.random.default_rng(seed)
    H_,W_=m.shape
    col=anoise(H_,W_,1.2,400,seed)[0]                   # per-column wetness
    col=fl.smoothstep(0.2,1.4,col)                       # only some columns are wet
    yrel=np.linspace(0,1,H_)[:,None]
    decay=np.clip(0.90+0.092*col[None,:]*(0.35+yrel*depth),0,0.994)
    out=m.copy(); cur=m.copy()
    for k in range(int(260*SS/2)):
        cur=np.vstack([np.zeros((2,W_),np.float32),cur[:-2]])*decay
        out=np.maximum(out,cur)
    # streaks thin as they run: threshold against noise so runs break into drips
    nz=anoise(H_,W_,1.5,30,seed+1)*0.10
    runs=(out+nz)>0.55
    return runs|(m>0.5)
txt_r=run_down(txt,31,1.6); red_r=run_down(red,32,1.6)
# drips gather into beads at the ends of the longest runs (tiny dots)
def place(arr):
    im=Image.fromarray((arr*255).astype(np.uint8)).rotate(-PANG,resample=Image.BICUBIC,expand=True)
    out=Image.new("L",(w,h),0); cx,cy=int(PCX*SS),int(PCY*SS)
    out.paste(im,(cx-im.width//2,cy-im.height//2)); return np.asarray(out)>127
Tm=place(txt_r.astype(np.float32)); Rm=place(red_r.astype(np.float32))
ink|=Tm&page
# where the runs reach the bottom edge they spill off the page onto the desk: a few long wet trails
spill=[]
for k in range(7):
    u=random.uniform(-PW/2+40,PW/2-60)
    L_=random.uniform(30,110)
    p0=T(u,PH/2); p1=T(u+random.uniform(-3,3),PH/2+L_)
    spill.append(('line',[p0,p1],random.uniform(1.5,3.5),1)); spill.append(('ell',(p1[0],p1[1],3.2,3.6),1))
spm=hk_draw(spill)>0.5
ink|=spm
# ---------------- the man's hand: flat on the desk, silhouette ----------------
def hand_ops(cx,cy,ang,s,mirror=1,spread=0.55):
    Th=hk_tf(cx,cy,ang,s); M=lambda x,y:Th(x*mirror,y)
    ops=[('poly',[M(*p) for p in [(-46,4),(-22,-6),(0,-8),(22,-6),(46,2),(48,40),(42,76),(30,96),(-30,96),(-44,72),(-48,40)]],1,True)]
    fingers=[(-31,70,21,-0.20),(-10,82,22,-0.05),(11,76,21,0.08),(31,58,18,0.24)]
    for fx,ln,wd,a in fingers:
        a*=spread; bx,by=fx,-2
        ux,uy=math.sin(a),-math.cos(a); px_,py_=-uy,ux
        kx,ky=bx+ux*ln*0.5,by+uy*ln*0.5; tx,ty=bx+ux*ln,by+uy*ln
        w0,w1=wd/2,wd*0.42
        ops.append(('poly',[M(bx+px_*w0,by+py_*w0),M(kx+px_*w0*1.02,ky+py_*w0*1.02),M(tx+px_*w1,ty+py_*w1),M(tx-px_*w1,ty-py_*w1),M(kx-px_*w0*1.02,ky-py_*w0*1.02),M(bx-px_*w0,by-py_*w0)],1,False))
        ex_,ey_=M(tx,ty); ops.append(('ell',(ex_,ey_,w1*s,w1*s),1))
    ta=-0.62
    t0=(-42,70); t1=(t0[0]+math.sin(ta)*44,t0[1]-math.cos(ta)*44); t2=(t1[0]+math.sin(ta+0.25)*36,t1[1]-math.cos(ta+0.25)*36)
    ops.append(('line',[M(*t0),M(*t1)],30*s,1)); ops.append(('line',[M(*t1),M(*t2)],23*s,1))
    ops.append(('poly',[M(-46,40),M(*t0),M(t1[0]+6,t1[1]+8),M(-30,30)],1,False))   # thenar web
    # wrist + sleeve to the frame edge
    ops.append(('poly',[M(-40,90),M(40,90),M(46,150),M(-46,150)],1,False))
    ops.append(('poly',[M(-50,158),M(50,158),M(70,600),M(-70,600)],1,False))
    return ops,M
HX,HY,HANG,HS=1090,500,-80,1.95
hops,M=hand_ops(HX,HY,HANG,HS,mirror=-1)
hm=hk_draw(hops)>0.5
# contact shadow: a thin dark rim offset down-right (lamp is up-left)
hsh=np.roll(np.roll(hm,8*SS,0),6*SS,1)
ink|=hm|hsh
# rim light along the top (lamp-side) edge of the fingers and knuckles: a thin broken paper line
up=hm&~np.roll(np.roll(hm,3*SS,0),2*SS,1)
rimm=up&(lit>0.35)&(anoise(h,w,10,10,41)>-0.4)
ink&=~rimm
# shirt cuff: a hard white band between hand and jacket sleeve
cuff=hk_draw([('poly',[M(-44,150),M(44,150),M(46,160),M(-46,160)],1,False)])>0.5
# wedding ring: one hard paper band on the ring finger
ra=0.08*0.55; rx,ry=12+math.sin(ra)*20,-2-math.cos(ra)*20
p_,q_=M(rx-12,ry),M(rx+12,ry)
ink&=~(hk_draw([('line',[p_,q_],4.2,1)])>0.5)

accent=[(Rm&page|(fl.blur((Rm&page).astype(np.float32),0.6)>0.5),RED)]
ink&=~(Rm&page)
hk_finish(ink,"H04_clinic_page",SS,seed=31,accent=[(a.astype(np.float32),c) for a,c in accent],fleck=(3.0,3.8))

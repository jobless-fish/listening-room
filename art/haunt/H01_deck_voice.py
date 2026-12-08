# H01  Rose 01:15 "Is this on? ...It's on."
# The portable deck in the dark: only reels + VU needle lit; sound-contour bands pour out of the speaker grille
# and fill the room (circles on the wall, foreshortened ellipses on the tabletop); a breath-fog smear crosses the glass.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hlib import *
SS=2; w,h=FW*SS,FH*SS
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/SS; Y=yy/SS
RED=(196,22,30)
TAB=642                         # back edge of the table (horizon of the tabletop)
T=hk_tf(1010,560,-3.5,1.0)      # deck local frame
def L(pts): return [T(x,y) for x,y in pts]
BW,BH=330,150                   # half sizes of the deck body
GX,GY=175,22; GR=112            # speaker grille (local)
gcx,gcy=T(GX,GY)

# ---------------- sound field ----------------
dx=X-gcx; dy=Y-gcy
wall=Y<TAB
# tabletop: plane foreshortened (y stretched 3.2x below the edge); wall: circles. continuous at the edge.
dy_t=np.where(wall,dy,(TAB-gcy)+(Y-TAB)*3.2)
D=np.hypot(dx*np.where(wall,1.0,0.85),dy_t)
th=np.arctan2(dy_t,dx)
n1=anoise(h,w,260,260,11); n2=anoise(h,w,70,70,12); n3=anoise(h,w,18,18,13)
far=np.clip((D-GR)/900,0,1)
# the voice: a slow travelling ripple on the rings + noise that grows with distance (sound spreading, breaking up)
Dw=D+ (5+34*far)*n1 + (2+7*far)*n2 + 2.0*n3 + (2+10*far)*np.sin(th*7+D/55)
P=24.0+14*far                   # rings widen as they travel
ph=Dw/P
lw=0.30-0.16*far               # paper-line share of each period: fat near the speaker, thin far away
band=np.abs(((ph)%1.0)-0.5)<lw/2*1.0
band&=D>GR+14
# pulse groups: every ~5th ring heavier (syllables)
heavy=(np.floor(ph)%5==0)&(np.abs(((ph)%1.0)-0.5)<(lw*0.85))
band|=heavy&(D>GR+14)
# fade out the farthest rings into dark (room corners) with grain
edge=np.minimum.reduce([X,FW-X,Y,FH-Y])
fade=np.clip((D-1250)/500,0,1)+np.clip((60-edge)/60,0,1)*0.6
band&=~hk_grain_dither(fade,21,0.9,0.25)

# ---------------- the deck ----------------
body=[(-BW,-BH+18),(-BW+18,-BH),(BW-18,-BH),(BW,-BH+18),(BW,BH-14),(BW-14,BH),(-BW+14,BH),(-BW,BH-14)]
handle=[(-230,-BH),(-214,-BH-62),(214,-BH-62),(230,-BH),(200,-BH),(188,-BH-38),(-188,-BH-38),(-200,-BH)]
keys=[[(-300+k*58,-BH-24),(-300+k*58+50,-BH-24),(-300+k*58+50,-BH),(-300+k*58,-BH)] for k in range(6)]
feet=[[(-BW+30,BH),(-BW+80,BH),(-BW+76,BH+10),(-BW+34,BH+10)],[(BW-80,BH),(BW-30,BH),(BW-34,BH+10),(BW-76,BH+10)]]
deck=hk_draw([('poly',L(body),1),('poly',L(handle),1)]+[('poly',L(k),1) for k in keys]+[('poly',L(f),1) for f in feet])>0.5
# a halo of dark around the deck so the rings read as stopping at the object
dk=fl.blur(deck.astype(np.float32),3*SS)>0.1
ink=~band
ink|=dk
# right round the speaker the first rings spill over the deck face itself
near=(D>GR+10)&(D<GR+62)&band
ink&=~(near&deck&~(np.abs(D-GR-36)>26))
# rim light on the deck edges (broken, dry-brush): the rings light its outline
rim=hk_draw([('line',L(body+[body[0]]),2.2,1),('line',L(handle[:4]),2.0,1)])>0.5
rim&=anoise(h,w,14,14,51)>-0.35
rim&=Y<np.max([p[1] for p in L(body)])-6
ink&=~rim
# ---- lit parts (paper) ----
lit=[]
# cassette window (dark glass) with the tape inside: only the two reels are lit
WX0,WX1,WY0,WY1=-300,-40,-118,30
lit_ops=[]
reels=[(-222,-46),(-118,-46)]
for rx,ry in reels:
    cx_,cy_=T(rx,ry)
    lit_ops.append(('ell',(cx_,cy_,40,40),1))        # tape pack catches the light
for k,(rx,ry) in enumerate(reels):
    cx_,cy_=T(rx,ry)
    rr=28 if k==0 else 36
    lit_ops.append(('ell',(cx_,cy_,rr+3,rr+3),0))      # dark ring between pack layers
    lit_ops.append(('ell',(cx_,cy_,rr,rr),1))
    lit_ops.append(('ell',(cx_,cy_,15,15),0))           # hub
    for j in range(6):                                  # hub teeth
        a=j/6*2*math.pi+k*0.4
        lit_ops.append(('line',[(cx_+math.cos(a)*7,cy_+math.sin(a)*7),(cx_+math.cos(a)*15,cy_+math.sin(a)*15)],3.2,1))
    lit_ops.append(('ell',(cx_,cy_,4,4),1))
# tape strand between reels across the window bottom (thin lit line)
lit_ops.append(('line',[T(-262,8),T(-200,14),T(-140,14),T(-78,8)],2,1))
# window frame: thin lit rim
win=[(WX0,WY0),(WX1,WY0),(WX1,WY1),(WX0,WY1),(WX0,WY0)]
lit_ops.append(('line',L(win),2.2,1))
# VU meter
VX0,VX1,VY0,VY1=-300,-150,56,128
lit_ops.append(('poly',L([(VX0,VY0),(VX1,VY0),(VX1,VY1),(VX0,VY1)]),1))
vc=((VX0+VX1)/2,VY1+40)
for j in range(11):
    a=math.radians(-130+j*8)
    p0=(vc[0]+math.cos(a)*96,vc[1]+math.sin(a)*96); p1=(vc[0]+math.cos(a)*(104 if j%2 else 112),vc[1]+math.sin(a)*(104 if j%2 else 112))
    lit_ops.append(('line',L([p0,p1]),2 if j<8 else 3.5,0))
arc=[(vc[0]+math.cos(math.radians(a))*96,vc[1]+math.sin(math.radians(a))*96) for a in np.linspace(-131,-49,30)]
lit_ops.append(('line',L(arc),1.6,0))
# needle pinned well into the red zone (it's on; the voice is loud)
na=math.radians(-62)
lit_ops.append(('line',L([vc,(vc[0]+math.cos(na)*120,vc[1]+math.sin(na)*120)]),2.6,0))
lit_ops.append(('poly',L([(VX0,VY1-8),(VX1,VY1-8),(VX1,VY1),(VX0,VY1)]),0))
# tape counter 0115 (white cut numerals by small boxes)
lit_ops.append(('line',L([(-128,70),(-40,70),(-40,104),(-128,104),(-128,70)]),1.6,1))
litm=hk_draw(lit_ops)>0.5
# grille: perforations catch a little light from the rings (paper dots fading to center)
gm=np.zeros((h,w),bool)
gr=np.hypot(X-gcx,Y-gcy)
for ring in range(1,7):
    r=ring*16; n=int(2*math.pi*r/14)
    for j in range(n):
        a=j/n*2*math.pi+ring*0.3
        px,py=gcx+math.cos(a)*r,gcy+math.sin(a)*r
        rad=2.6+0.25*ring
        gm|=((X-px)**2+(Y-py)**2)<rad**2
gm&=gr<GR-6
ring_lit=(np.abs(gr-GR)<2.0)
ink&=~(litm|gm|ring_lit)
# REC button + LED (accent)
rec_c=T(250,-BH+30)
ledm=((X-rec_c[0])**2+(Y-rec_c[1])**2)<7.5**2
ink&=~(np.abs(np.hypot(X-rec_c[0],Y-rec_c[1])-12)<1.3)
# glow of the LED as grain dots
led_glow=np.exp(-((X-rec_c[0])**2+(Y-rec_c[1])**2)/(2*22**2))*0.6
# tabletop edge: a cut line in the rings (paper) where the wall meets the table, broken by the deck
tab_line=(np.abs(Y-TAB)<1.6)&~dk
ink&=~tab_line

# ---------------- counter digits ----------------
from PIL import ImageFont
fnt=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",26*SS)
tim=Image.new("L",(w,h),0); td=ImageDraw.Draw(tim)
cx_,cy_=T(-84,87)
td.text((cx_*SS,cy_*SS),"0115",font=fnt,fill=255,anchor="mm")
tim=tim.rotate(0)
digits=np.asarray(tim,np.float32)>128
ink&=~digits

# ---------------- breath-fog smear across the glass ----------------
# a diagonal soft wipe: inside it the image is breathed on -> lines dissolve into grey stipple
u=(X-700)*math.cos(math.radians(-9))+(Y-505)*math.sin(math.radians(-9))
v=-(X-700)*math.sin(math.radians(-9))+(Y-505)*math.cos(math.radians(-9))
fog_n=anoise(h,w,120,40,31)
fogm=np.clip(1-(np.abs(v+14*fog_n)/(70+30*np.clip(1-np.abs(u)/420,0,1)))**2,0,1)*np.clip(1-(np.abs(u)/400)**2,0,1)
fogm=fl.smoothstep(0.0,0.8,fogm+0.25*anoise(h,w,30,12,32))
img=1-ink.astype(np.float32)            # 1 = paper
bl=fl.blur(img,7*SS)
mist=bl*0.8+0.10+0.06*anoise(h,w,50,20,33)   # fog lifts the black a little, softens the lines
tone_paper=img*(1-fogm)+mist*fogm
# streaks of the wipe (horizontal drags in the fog)
drag=anoise(h,w,400,3,34)
tone_paper+=fogm*0.22*drag
inkf=hk_grain_dither(1-tone_paper,41,0.75,0.28)
ink=np.where(fogm>0.04,inkf,ink)
# keep the reels and the needle readable through the fog: re-lay them on top a touch thinner
ink&=~(fl.blur(litm.astype(np.float32),1)>0.75)
accent=[(ledm.astype(np.float32),RED)]
hk_finish(ink,"H01_deck_voice",SS,seed=3,accent=accent,fleck=(3.0,3.8))

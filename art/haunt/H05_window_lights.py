# H05  Lily 03:52 "I was at the window... I saw the lights go down to the water."
# Lily's hand spreads two slats apart (index up, thumb down) into an eye-shaped gap. Through it: the far shore,
# the lake, and a car on the black slope, going down to the water: two red tail lights, its beams on the shore.
# The hand is drawn only by the stripe light that comes through the slats. Accent: the two tail lights.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from H05_H08_lib import *
R=random.Random(5)
RED=(196,28,30)
# ---------------- the night outside (seen through every gap; fully only through the eye) ----------------
ext=np.zeros((H,W),bool)
row=lambda s,sc: anoise(1,W,sc,1,s)[0]
# sky: paper at the horizon, pen-hatched darker upward
skyd=fl.smoothstep(400,40,yy)*0.95
ext|=hatch(skyd,92,6.5,11,wob=2.5,lw=0.62)
ext|=hatch(fl.smoothstep(330,200,yy)*0.8,62,9,12,wob=3,lw=0.5)
# far shore: low hills + ragged pines
hill=392+row(3,180)*10+ (xx[0]-800)*0.012
pines=np.zeros(W,np.float32)
for _ in range(260):
    px=R.uniform(0,W); ph=R.uniform(8,30); pw=ph*R.uniform(0.22,0.36)
    pines=np.maximum(pines,np.clip(ph*(1-np.abs(xx[0]-px)/pw),0,None))
tree_top=hill-pines+row(4,3)*1.2
shore_far=425+row(5,90)*2
ext|=(yy>=tree_top[None,:])&(yy<shore_far[None,:])
# lake: horizontal dashes, denser near the far shore reflection and toward us
near=486+row(6,140)*4+np.clip(1000-xx[0],0,None)*0.17          # near shoreline (slope meets water)
lake=(yy>=shore_far[None,:])&(yy<near[None,:])
refl=(yy<shore_far[None,:]+(shore_far[None,:]-tree_top[None,:])*0.8)&lake
lk=hatch(0.7+0.3*fl.smoothstep(440,500,yy),90,6,21,wob=1.2,lw=0.6)&(anoise(H,W,26,2,22)>-1.1)
ext|=lake&(lk|refl&(anoise(H,W,1,14,23)>-0.6))
# the car's beam glitter on the water: a column of broken white streaks
bx=905; beam_w=fl.smoothstep(95,10,np.abs(xx-bx-(yy-490)*-0.6))
glit=(anoise(H,W,14,1.3,24)>0.45-1.3*beam_w*fl.smoothstep(415,495,yy))&lake&(beam_w>0.05)
ext&=~glit
# slope: black ground running down to the water
slope=yy>=near[None,:]
ext|=slope
# headlight pool on the ground ahead of the car, and the two beams
cx,cy=700,550
pool=pmask([(cx+30,cy-14),(cx+70,cy-34),(830,near[830]+4),(900,near[900]-2),(985,near[985]-1),(1000,near[1000]+16),(cx+60,cy+6)],smooth=True)
poolfade=np.clip(1-np.hypot(xx-cx-40,(yy-cy)*1.6)/360,0,1)**0.6
lit_ground=(pool>0.5)&slope
grass=hatch(0.55-0.5*poolfade,2,5,31,wob=4,lw=0.7)|stipple(0.35-0.3*poolfade,32)
ext=np.where(lit_ground,grass|(poolfade<0.05),ext)
# beam haze lines (pen streaks fanning from the lamps)
haze=[]
for k in range(26):
    a=math.radians(R.uniform(-22,-4)); L=R.uniform(120,300)
    x0,y0=cx+R.uniform(10,30),cy-R.uniform(2,12)
    haze.append(([(x0,y0),(x0+math.cos(a)*L,y0+math.sin(a)*L*0.35)],1.4,0.2))
hz=strokes(haze)>0.4
# the car: a black rear silhouette against its own light, with two red tail lights
car=pmask([(cx+1.5*a,cy+1.5*b) for a,b in [(-34,22),(-36,6),(-28,-2),(-18,-15),(14,-17),(26,-3),(34,4),(34,22)]],smooth=False)>0.5
ext|=car
carrim=car&~erode(car,2)&(yy<cy-8)&~dilate(~car,0)
tails=((np.abs(xx-(cx-41))<6)|(np.abs(xx-(cx+41))<6))&(np.abs(yy-(cy+7))<4)
glow=(((xx-(cx-41))**2+(yy-(cy+7))**2<14**2)|((xx-(cx+41))**2+(yy-(cy+7))**2<14**2))&~car&(anoise(H,W,1,1,40)>0.3)
# ---------------- the blinds ----------------
x0,yc,hmax=1000,440,180
dx=(xx[0]-x0)
hx=hmax*np.clip(1-(dx/np.where(dx<0,560,300))**2,0,1)**0.75     # half-opening of the eye at each column
P,T=38.0,29.0
blind=np.zeros((H,W),bool); lip=np.zeros((H,W),bool); shade=np.zeros((H,W),bool)
D=70.0
y0=-20.0; k=0
wob=row(50,200)
while y0<H+20:
    mid=y0+T/2; d=mid-yc; sgn=1 if d>0 else -1
    push=hx*np.exp(-max(abs(d)-P*0.5,0)/D)
    top=y0+sgn*push+wob*1.5+(xx[0]-800)*0.004*((mid-450)/450)*8    # slight perspective fan
    th=T*(1+0.55*np.exp(-abs(d)/D)*hx/hmax)                              # tilted slats show more face near the gap
    if sgn<0: top=top-(th-T)                                              # upper slats tip their face down to us
    s=(yy>=top[None,:])&(yy<top[None,:]+th[None,:])
    blind|=s
    lip|=(yy>=top[None,:])&(yy<top[None,:]+1.6+0.6*np.exp(-abs(d)/D))&(row(60+k,8)[None,:]>-0.7)
    # curved slat: lower edge in shadow line; near the gap the slat face picks up a pale sheen strip
    sheen=(yy>=top[None,:]+th[None,:]*0.30)&(yy<top[None,:]+th[None,:]*0.30+2.2)&(hx[None,:]>20)&(np.exp(-abs(d)/D)>0.35)
    shade|=sheen&(row(80+k,5)[None,:]>-0.2)
    y0+=P; k+=1
# ladder cords
for lx in (300,1440):
    blind|=(np.abs(xx-lx-row(90,300)[None,:]*0)<1.4)
# ---------------- Lily's hand (height field) ----------------
segs=[]
def ch(pts,zs=1.0):
    for a,b in zip(pts,pts[1:]): segs.append((a,b,zs))
ch([(1720,640,60,96),(1480,592,80,80),(1330,548,96,62)])                 # forearm (under the sleeve)
ch([(1330,548,96,60),(1240,500,108,64)],0.55)                             # wrist into back of hand
ch([(1240,500,108,66),(1170,440,112,54)],0.45)                            # toward index knuckle
ch([(1250,520,104,56),(1190,492,108,46)],0.45)                            # toward ring/pinky knuckles
# curled middle/ring/pinky: knuckles then folded under (short)
for kx,ky,tx,ty,r in ((1168,458,1118,478,24),(1184,490,1134,510,22),(1200,520,1156,540,19)):
    ch([(kx,ky,108,r+3),(tx,ty,98,r),(tx+8,ty+16,76,r*0.85)])
ch([(1160,436,110,28),(1088,360,104,25),(1036,316,98,22),(1012,300,94,20)])   # index up, tip under the slat
ch([(1236,548,100,36),(1150,590,104,30),(1070,614,100,26),(1022,624,96,23)])  # thumb down, pressing the slat
Z=capsules(segs)
M=Z>-500
z=np.where(M,Z,0).astype(np.float32)
n=normals(z,2.0)
l=np.array([-0.35,-0.45,0.82],np.float32); l/=np.linalg.norm(l)
lam=np.clip(n@l,0,1)
u=(yy - z*(l[1]/l[2]) + 0.10*xx)/P
band=0.5+0.5*np.sin(2*math.pi*u+0.6)
g=grain(H,W,5,0.8)
Mi=fl.blur(M.astype(np.float32),1)>0.5
lit=Mi&(band+0.04*g>0.92-0.85*lam)&(fl.blur(M.astype(np.float32),2)>0.7)
# sleeve: a dark knit cuff over the forearm, ribbed, only a few stripes catch it
sleeve=Mi&((xx-1330)*0.94+(yy-548)*0.34>0)
segs2=[((1760,660,40,118),(1338,548,80,86),1.0)]
Zs=capsules(segs2); Ms=Zs>-500
rib=np.sin(((xx-1330)*0.34-(yy-548)*0.94)/4.0)>0.2
cuff_lit=Ms&(band>0.80)&(fl.blur(Ms.astype(np.float32),3)>0.6)&(np.abs(rib.astype(np.float32))>=0)
cuff_lit&=~(np.sin(((xx-1330)*0.94+(yy-548)*0.34)/5.0)>0.7)
# ---------------- compose ----------------
ink=np.where(blind,True,ext)
ink&=~lip
ink&=~(shade&blind)
bg_ink=ink.copy()
ink=np.where(Mi,~lit,ink)
ink=np.where(Ms,~cuff_lit,ink)
# paper rim on the light side of the hand so it separates from black slats
edge=Mi&~erode(Mi,3)
gxm,gym=np.gradient(fl.blur(Mi.astype(np.float32),2))
rim=edge&((-gxm*0.6-gym*0.8)>0.02)
ink[rim&~Ms]=False
outer=dilate(Mi,3)&~Mi&~dilate(Ms,1)
ink[outer&bg_ink]=False
ink[carrim]=False
ink=rough(ink,0.8,0.08,7)
# re-assert thin lines that roughening ate
acc=[(tails&~Mi,RED),(glow&~blind&~Mi,(150,40,36))]
finish(ink,"H05_window_lights",acc)

# H07  Lily 04:20-04:32 "Mom stood on the dock. She stood there so long... The moon was on her face. She didn't move."
# From the water, looking up at the end of the dock. Helen (50s, long coat, set hair) stands at the end, arms down.
# The low moon (off-frame left) throws the shadows of the dock rails across her coat as bending stripes.
# Her face is a blank lit mask: the one surface the stripes leave alone. Ink + paper, no accent.
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from H05_H08_lib import *
R=random.Random(7)
ink=np.ones((H,W),bool)
# ---------------- sky: black with a scatter of pen-dot stars and a thin band of far treeline ----------------
st=np.random.default_rng(5).random((H,W))<0.00025
ink&=~(st&(yy<420))
# moon-glow from the left, low: sparse horizontal paper lines thickening toward the horizon
glow=fl.smoothstep(250,640,yy)*0.55*fl.smoothstep(1500,0,xx)+fl.smoothstep(900,0,np.hypot(xx+100,(yy-560)*1.6))*0.45
sky_lines=hatch(np.clip(glow,0,1),90.5,7,61,wob=2,lw=0.5)
ink&=~(sky_lines&(yy<640))
# far shore: a low black treeline at our eye level
tl=600-np.clip(anoise(1,W,14,1,62)[0]*10+anoise(1,W,120,1,63)[0]*14+22,0,None)
pines=np.zeros(W,np.float32)
for _ in range(220):
    px=R.uniform(0,W); ph=R.uniform(6,26); pw=ph*R.uniform(0.25,0.4)
    pines=np.maximum(pines,np.clip(ph*(1-np.abs(xx[0]-px)/pw),0,None))
ink|=(yy>=(tl-pines)[None,:])
# ---------------- Helen: coat height field (rounded by blurring the silhouette) ----------------
hx=1010                       # her centre line
feet=598
coat_pts=[(hx-80,206),(hx-40,192),(hx+40,192),(hx+82,208),(hx+80,280),(hx+82,370),(hx+96,470),(hx+108,544),(hx+40,556),(hx-40,556),(hx-106,544),(hx-94,470),(hx-80,370),(hx-78,280)]
coat=pmask(coat_pts,smooth=True)
armL=strokes([([(hx-78,220),(hx-96,300),(hx-104,380),(hx-104,420)],38,30)])
armR=strokes([([(hx+80,220),(hx+98,300),(hx+106,380),(hx+106,420)],38,30)])
handL=pmask([(hx-114,420),(hx-94,420),(hx-92,446),(hx-100,470),(hx-108,468),(hx-112,446)],smooth=True)
handR=pmask([(hx+96,420),(hx+116,420),(hx+114,446),(hx+110,468),(hx+102,470),(hx+94,446)],smooth=True)
legs=strokes([([(hx-26,552),(hx-26,feet-6)],22,20),([(hx+26,552),(hx+28,feet-6)],22,20)])
shoes=pmask([(hx-46,feet-10),(hx-12,feet-12),(hx-10,feet),(hx-48,feet)],smooth=True)+pmask([(hx+12,feet-12),(hx+46,feet-10),(hx+48,feet),(hx+10,feet)],smooth=True)
body=np.clip(coat+armL*0+legs,0,1)
arms=np.maximum(armL,armR)
z=fl.blur(coat,26)*120+np.where(arms>0.4,fl.blur(arms,9)*70+40,0)+fl.blur(legs,5)*30+fl.blur(np.maximum(handL,handR),4)*60
fig=(coat>0.5)|(armL>0.5)|(armR>0.5)|(legs>0.5)|(handL>0.5)|(handR>0.5)
n=normals(z,3)
Ld=np.array([-0.55,-0.10,0.83],np.float32); Ld/=np.linalg.norm(Ld)
lam=np.clip(n@Ld,0,1)
# rail shadows: two rails + their posts, projected along the light; they bend over the rounded coat
P=34.0
u=(xx*0.96+yy*0.26 + z*0.9)/P
band=0.5+0.5*np.sin(2*math.pi*u)
g=grain(H,W,3,0.8)
lit=fig&(band+0.05*g>1.30-0.85*lam)
hands_m=(handL>0.5)|(handR>0.5)
lit|=hands_m&(xx<hx)
# the coat's lapels / belt / seams: thin ink lines that survive inside the lit stripes
seams=strokes([([(hx-34,194),(hx-8,266),(hx-2,330)],3,2),([(hx+34,194),(hx+10,266),(hx+2,330)],3,2),
               ([(hx,330),(hx+4,552)],2.4,2),([(hx-80,350),(hx+82,352)],6,6),
               ([(hx-50,380),(hx-58,540)],2,1.5),([(hx+52,380),(hx+62,540)],2,1.5)])>0.5
armedge=((arms>0.5)&~erode(arms>0.5,2))&(coat>0.5)
fig_ink=fig&~lit|seams&fig|armedge
# paper rim on the moon side (left) so the dark side still separates from the black sky
edge=fig&~erode(fig,3)
gy_,gx_=np.gradient(fl.blur(fig.astype(np.float32),2))
fig_ink&=~(edge&(gx_>0.02))
shoe_m=shoes>0.5
# ---------------- face + set hair: facelib2 Helen, re-lit by a low frontal moon ----------------
G=runpy.run_path(os.path.join(HERE,"..","portraits_v2","helen_1976_courier.py"),run_name="h07")
F=G["F"]
overlay=fl.eye(dict(G["E"][0],lid=0.7,irv=30,hl=0),-1)+fl.eye(dict(G["E"][1],lid=0.7,irv=30,hl=0),1)+fl.mouth(281,462,34,3,3,3,upl=0.4,vals=(120,170))
gf=face_grey(F,overlay,(-0.35,-0.15,0.92),"H07_face",hard=(0.30,0.42))
fs=0.30; src=(280,330); fcx,fcy=hx+2,128
Gf=place(gf,fs,0,fcx,fcy,src,0.0); Mf=place(F.m,fs,0,fcx,fcy,src,0.0)
Yl=place(np.mgrid[0:700,0:560][0].astype(np.float32),fs,0,fcx,fcy,src,999)
head_m=(Mf>0.5)&(Yl<566)
head_ink=Gf<0.40
# a neck and collar between face and coat
neck=pmask([(hx-14,150),(hx+16,150),(hx+18,192),(hx-16,192)])>0.5
collar=pmask([(hx-46,194),(hx-16,172),(hx,198),(hx+16,172),(hx+48,194),(hx+34,220),(hx,208),(hx-34,220)],smooth=True)>0.5
# ---------------- the dock: front beam lit by the moon, pilings into the water, rails & posts ----------------
deck_top=feet; deck_bot=feet+34
lft,rgt=640,1380
beam=(yy>=deck_top)&(yy<deck_bot)&(xx>lft)&(xx<rgt)
grain_w=hatch(np.full((H,W),0.35,np.float32),90.6,7,41,wob=2.5,lw=0.6)&(anoise(H,W,60,2,42)>-0.3)
beam_ink=beam&(grain_w|(yy>deck_bot-6)|(np.abs(xx-lft-30)<3)|(np.abs(xx-rgt+30)<3))
# boards seen edge-on (planks ends) along the top of the beam
for k in range(int((rgt-lft)/46)):
    bx=lft+k*46+R.uniform(-3,3); beam_ink|=(np.abs(xx-bx)<1.3)&(yy>=deck_top)&(yy<deck_top+12)
# pilings (black, moon rim on the left), standing in the water
pil=np.zeros((H,W),bool); pil_rim=np.zeros((H,W),bool)
for px,pw in ((lft+40,30),(lft+300,26),(rgt-300,26),(rgt-40,30)):
    m=(np.abs(xx-px)<pw/2)&(yy>=deck_bot)&(yy<760)
    pil|=m; pil_rim|=m&(xx<px-pw/2+4)&(anoise(H,W,40,2,int(px))>-0.7)
# corner posts + rails receding toward a vanishing point behind her (low horizon: we are at the water)
vx,vy=1040,640
posts=[(lft+12,deck_top),(rgt-12,deck_top)]
rail=np.zeros((H,W),bool)
items=[]
for (px,py) in posts:
    items.append(([(px,py),(px+R.uniform(-2,2),py-105),(px,py-214)],22,20))
    for hgt in (210,110):
        x0,y0=px,py-hgt; t_=0.62
        items.append(([(x0+(vx-x0)*t_*k/6+R.gauss(0,1),y0+(vy-y0)*t_*k/6) for k in range(7)],17,7))
    # pickets between the rails, in perspective
    for k in range(1,12):
        t_=0.62*k/12; fx_,fy_=px+(vx-px)*t_,py+(vy-py)*t_
        items.append(([(fx_,fy_-110*(1-t_)*0.95+R.gauss(0,1)),(fx_+R.gauss(0,0.6),fy_-210*(1-t_)*0.99)],9*(1-t_)+2,9*(1-t_)+2))
    # far posts along the rail
    for t_ in (0.25,0.45):
        fx_,fy_=px+(vx-px)*t_,py+(vy-py)*t_
        items.append(([(fx_,fy_),(fx_,fy_-214*(1-t_))],22*(1-t_),22*(1-t_)))
railm=strokes(items)>0.5
rail_rim=railm&~erode(railm,3)&(np.gradient(fl.blur(railm.astype(np.float32),2))[1]>0.02)
rail_top=railm&~erode(railm,3)&(np.gradient(fl.blur(railm.astype(np.float32),2))[0]>0.03)
# far deck surface between the rails: pale boards in perspective (moonlit), cut by her
deck=pmask([(lft,deck_top),(rgt,deck_top),(vx+(rgt-vx)*0.38,deck_top-(deck_top-vy)*0.0-26),(vx-(vx-lft)*0.38,deck_top-26)])>0.5
deck_lines=np.zeros((H,W),bool)
for k in range(1,9):
    y=deck_top-26*(1-(1-k/9)**1.6)
    deck_lines|=(np.abs(yy-y)<0.9+k*0.05)
deck_ink=deck&deck_lines
# ---------------- water: from our eye level, ripples tightening toward the horizon ----------------
wat=yy>=deck_bot
wv=np.zeros((H,W),bool)
yrel=np.clip((yy-deck_bot)/(H-deck_bot),0,1)
rip=np.abs(np.sin((yrel**0.55)*90+anoise(H,W,40,3,50)*1.4))
wv=rip<0.75
# her reflection: stripes broken into dashes, the white face smeared in the water
refl_m=np.zeros((H,W),bool)
ry0=deck_bot+4
mirror=np.flipud(np.roll((fig_ink==False)&fig|head_m&~head_ink,0,0))
shift=H-2*ry0+deck_top-feet
ref=np.zeros((H,W),bool)
src_rows=np.clip(2*ry0-np.arange(H)-(deck_bot-deck_top)-4,0,H-1).astype(int)
lit_shape=(fig&~fig_ink)|(head_m&~head_ink)
ref=lit_shape[src_rows,:]
wob=(anoise(H,W,30,1.5,51)*10).astype(int)
ref=np.take_along_axis(ref,np.clip(np.arange(W)[None,:]+wob,0,W-1),axis=1)
ref&=(anoise(H,W,24,1.2,52)>-0.1)&wat
for px,pw in ((lft+40,30),(lft+300,26),(rgt-300,26),(rgt-40,30)):
    pass
water_ink=wat&~(ref|(~wv&(np.random.default_rng(6).random((H,W))<0.25*fl.smoothstep(H,deck_bot,yy))*0))
water_ink&=~((rip<0.06)&(anoise(H,W,30,2,53)>0.6))
# ---------------- compose ----------------
out=ink.copy()
out=np.where(deck,~(deck_ink|False),out)
out=np.where(railm,~(rail_rim|rail_top),out)
out=np.where(wat,water_ink,out)
out=np.where(pil,~pil_rim,out)
out=np.where(beam,beam_ink,out)
out=np.where(fig,fig_ink,out)
out=np.where(shoe_m,True,out)
out=np.where(hands_m&(xx<hx),hands_m&~erode(hands_m,1)&(xx>hx-100),out)
out=np.where(collar,True,out)
out=np.where(neck,hatch(np.full((H,W),0.6,np.float32),30,4,60,lw=0.6),out)
out=np.where(head_m,head_ink,out)
out=rough(out,0.7,0.07,8)
out=np.where(head_m,head_ink,out)
finish(out,"H07_helen_on_the_dock")

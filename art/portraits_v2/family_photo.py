import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=1024,768
def kid_head(name,levels,top,chin,E,hair,**kw):
    HW,HH=560,700; cx=280
    F=build_face(HW,HH,dict(levels=levels,top=top,chin=chin,eyes=E,cx=cx,**kw))
    for pts,h,bl,alb in hair: add_poly(F,pts,h,bl,alb,'max')
    for r in kw.get('_r',[]): pass
    return F
def head_image(name,F,overlay):
    tone,cs=tone_image(F,L=(-0.78,-0.4,0.5),fill=0.22,cast=0.55,amb=0.2)
    b64=png_b64(head_png(F,tone))
    inner=f'<image x="0" y="0" width="560" height="700" xlink:href="data:image/png;base64,{b64}"/>'+overlay
    return render_rgba(inner,560,700,name)
def sqeye(x,y,w,s): return eye(dict(x=x,y=y,w=w,up=5,lo=4,tilt=2,ir=11,gx=0,gy=1,lid=0.95,bag=0.1,crease=1.0,lash=1.2,pu=0.5,irv=70,hl=0),s)
# --- girl A (13): oval, long dark hair, squinting, mouth tight
EA=[dict(x=233,y=310,w=30,up=7,lo=5,tilt=2),dict(x=332,y=308,w=29,up=7,lo=5,tilt=2)]
lvA=[(130,54,58),(170,92,96),(246,104,108),(326,108,112),(398,98,102),(452,78,80),(498,52,52),(526,24,24),(540,8,8)]
hairA=[([(150,330),(134,240),(146,160),(200,108),(280,94),(360,108),(414,160),(426,240),(420,330),(436,470),(430,600),(330,630),(230,630),(130,600),(124,470)],64,10,0.16),
       ([(170,330),(150,250),(160,190),(200,140),(250,116),(272,120),(250,170),(220,230),(204,330),(196,470),(190,590),(140,590),(144,470)],12,6,0.20)]
FA=kid_head("ga",lvA,130,540,EA,hairA,nose_y=402,nose_w=18,nose_h=22,mouth_y=460,mw=34,mouth_dy=(1,-2),age=0,brow_y=(272,270),brow_amp=0.7,sock=0.8,lip=1.0,neck=(46,0),neck_depth=40,ears=None,skin=0.86,seed=71,tilt=-5)
oA=eye(EA[0],-1)+eye(EA[1],1)+brow(262,270,196,262,3,10,1,40,50)+brow(304,268,372,260,3,10,2,40,50)+mouth(282,460,34,8,1,-2,vals=(60,120))
oA=oA.replace('hl=0','')
oA+=strands([(250,120),(214,190),(190,300)],[(200,100),(150,260),(132,480)],70,200,20,seed=3,bend=6,w=(.7,1.8),lightx=240)+strands([(312,120),(350,200),(370,320)],[(360,100),(410,260),(430,480)],50,200,20,seed=4,bend=6,w=(.7,1.8),lightx=240)
oA+='<path d="M200,300 Q260,282 320,296" stroke="#000" stroke-width="3" fill="none" opacity=".35" filter="url(#b3)"/>'
IA=head_image("ga",FA,oA)
# --- girl B (10): rounder, bangs, pigtail on one side, squinting, gap grin
EB=[dict(x=226,y=316,w=32,up=7,lo=5,tilt=1),dict(x=334,y=312,w=30,up=7,lo=5,tilt=1)]
lvB=[(150,60,64),(188,100,104),(256,112,116),(332,116,120),(402,108,112),(452,88,90),(494,56,56),(518,26,26),(530,8,8)]
hairB=[([(150,320),(132,250),(142,180),(196,126),(280,110),(364,126),(418,180),(428,250),(412,330),(404,380),(396,330),(310,230),(250,232),(160,330)],56,8,0.14),
       ([(156,250),(160,200),(200,150),(280,128),(360,144),(402,196),(412,250),(380,226),(330,210),(280,222),(220,222),(180,250)],14,5,0.22),
       ([(404,340),(430,380),(444,470),(430,540),(408,500),(396,420)],40,5,0.16)]
FB=kid_head("gb",lvB,150,530,EB,hairB,nose_y=408,nose_w=19,nose_h=20,mouth_y=462,mw=36,mouth_dy=(-5,-2),age=0,brow_y=(278,276),brow_amp=0.7,sock=0.7,lip=1.1,cheek=0.0,cheekbone=1.3,neck=(44,0),neck_depth=38,ears=dict(y=350,h=54,w=15,out=2,l=1,r=1,dy=(0,3)),skin=0.88,seed=72,tilt=3)
oB=eye(EB[0],-1)+eye(EB[1],1)+brow(252,278,190,272,3,9,3,40,44)+brow(306,276,370,270,3,9,4,40,44)
oB+=mouth(284,462,36,8,-5,-2,teeth=dict(open=0.7,gap=-0.2,tone=210),vals=(60,120))
oB+=strands([(160,250),(210,150),(290,126)],[(140,300),(170,150),(280,100)],40,200,20,seed=5,bend=6,w=(.7,1.6),lightx=230)+strands([(404,340),(430,380),(444,470)],[(400,380),(452,440),(450,540)],24,190,20,seed=6,bend=3,w=(.7,1.5),lightx=230)
IB=head_image("gb",FB,oB)
def b64i(a): return png_b64(a)
# ---------------- scene ----------------
sc=[]
sc.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4a4a"/><stop offset=".7" stop-color="#a8a8a8"/><stop offset="1" stop-color="#d4d4d4"/></linearGradient>'
 '<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b4b4b4"/><stop offset=".3" stop-color="#6e6e6e"/><stop offset="1" stop-color="#303030"/></linearGradient>'
 '<radialGradient id="sun"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
 '<linearGradient id="pl" x1="0" x2="1"><stop offset="0" stop-color="#8a8a8a"/><stop offset="1" stop-color="#2c2c2c"/></linearGradient></defs>')
sc.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
HZ=372
# far shore tree line (dark, ragged) with mist
rnd=random.Random(12); tp=[(0,HZ)]
x=0
while x<W:
    h=rnd.uniform(22,70)*(0.6+0.5*math.sin(x/130)**2); tp.append((x,HZ-h)); tp.append((x+rnd.uniform(5,16),HZ-h*rnd.uniform(.5,1))); x+=rnd.uniform(8,26)
tp.append((W,HZ))
sc.append('<path d="M'+" L".join(f"{a:.0f},{b:.0f}" for a,b in tp)+' Z" fill="#3a3a3a" filter="url(#b1)"/>')
sc.append(f'<rect x="0" y="{HZ-40}" width="{W}" height="60" fill="#e8e8e8" opacity=".28" filter="url(#b6)"/>')
sc.append(f'<path d="M0,{HZ-6} L{W},{HZ-2} L{W},{H} L0,{H}Z" fill="url(#wat)"/>')
# ripples & sun glitter
rr=random.Random(3)
for i in range(240):
    yy=HZ+6+(rr.random()**1.6)*320; xx=rr.uniform(0,W); ln=6+(yy-HZ)*0.16*rr.random()
    sc.append(f'<path d="M{xx:.0f},{yy:.0f} l{ln:.0f},{rr.uniform(-0.6,0.6):.1f}" stroke="#ddd" stroke-width="{1+(yy-HZ)/160:.1f}" opacity="{rr.uniform(.15,.5):.2f}" stroke-linecap="round"/>')
for i in range(150):
    yy=HZ+6+rr.random()*260; xx=190+rr.gauss(0,34+(yy-HZ)*0.25)
    sc.append(f'<path d="M{xx:.0f},{yy:.0f} l{rr.uniform(8,30):.0f},0" stroke="#fff" stroke-width="{rr.uniform(1.5,3.5):.1f}" opacity="{rr.uniform(.5,1):.2f}" stroke-linecap="round"/>')
# dock: planks, far end right, perspective; shoreline at bottom
sc.append(f'<path d="M330,{HZ+190} L{W+40},{HZ+170} L{W+40},{H+10} L-40,{H+10} L-40,{HZ+260}Z" fill="url(#pl)"/>')
for i in range(22):
    y0=HZ+196+i*i*0.9+i*10; sc.append(f'<path d="M-40,{y0+60:.0f} L{W+40},{y0:.0f}" stroke="#101010" stroke-width="{2+i*0.22:.1f}" opacity=".75"/>')
for i in range(22):
    y0=HZ+198+i*i*0.9+i*10; sc.append(f'<path d="M-40,{y0+62:.0f} L{W+40},{y0+2:.0f}" stroke="#ccc" stroke-width="{1+i*0.1:.1f}" opacity=".4"/>')
# plank end grain gaps vertical-ish
for i in range(30):
    xx=40+i*38+rr.uniform(-8,8); yy=HZ+330+rr.uniform(0,200); sc.append(f'<path d="M{xx:.0f},{yy:.0f} l4,{rr.uniform(14,40):.0f}" stroke="#111" stroke-width="2.4" opacity=".5"/>')
# posts, rope
for px_,py_,ph in ((120,HZ+90,120),(660,HZ+84,104)):
    sc.append(f'<rect x="{px_}" y="{py_}" width="22" height="{ph}" fill="#2a2a2a"/><rect x="{px_}" y="{py_}" width="8" height="{ph}" fill="#777"/>')
def limb(x1,y1,x2,y2,w,c="#222"): return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
def place(IM,x,y,sc_,rot):
    # head image: chin approx at (280,540) in head space -> place chin at (x,y)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sc_}) translate(-280,-545)"><clipPath id="hc{int(x)}"><rect x="0" y="0" width="560" height="595"/></clipPath><image clip-path="url(#hc{int(x)})" x="0" y="0" width="560" height="700" xlink:href="data:image/png;base64,{b64i(IM)}"/></g>'
iB=len(sc)
# girl B (10) left, mid-depth: striped tee, shorts, bare legs, rod to upper left
bx,by=338,672
sc.append(f'<ellipse cx="{bx+28}" cy="{by+10}" rx="70" ry="9" fill="#000" opacity=".45" filter="url(#b3)"/>')
sc.append(limb(bx-12,by-150,bx-30,by-82,18,"#bdbdbd")+limb(bx-30,by-82,bx-12,by-10,16,"#bdbdbd")+limb(bx+14,by-150,bx+20,by-6,18,"#a8a8a8"))
sc.append(f'<ellipse cx="{bx-18}" cy="{by-2}" rx="17" ry="8" fill="#151515"/><ellipse cx="{bx+20}" cy="{by}" rx="17" ry="8" fill="#151515"/>')
sc.append(f'<path d="M{bx-34},{by-262} L{bx+36},{by-262} L{bx+42},{by-146} L{bx-38},{by-146}Z" fill="#303030"/>')   # shorts/torso placeholder (shorts)
sc.append(f'<path d="M{bx-36},{by-252} Q{bx},{by-262} {bx+38},{by-252} L{bx+40},{by-160} L{bx-40},{by-160}Z" fill="#d0d0d0"/>')
for i in range(6): sc.append(f'<path d="M{bx-38},{by-244+i*15} L{bx+40},{by-244+i*15}" stroke="#2a2a2a" stroke-width="5" opacity=".8"/>')
sc.append(f'<path d="M{bx+14},{by-250} L{bx+44},{by-250} L{bx+44},{by-160} L{bx+24},{by-160}Z" fill="#000" opacity=".3"/>')
sc.append(limb(bx-34,by-248,bx-44,by-190,13,"#bdbdbd")+limb(bx+36,by-248,bx+30,by-200,13,"#a8a8a8")+limb(bx+30,by-200,bx-4,by-206,12,"#a8a8a8"))
sc.append(f'<rect x="{bx-12}" y="{by-292}" width="26" height="30" fill="#999"/>'); sc.append(place(IB,bx,by-262,0.17,5))
# rod B: up-left, line to water
sc.append(f'<path d="M{bx-6},{by-206} L{bx-210},{by-520}" stroke="#222" stroke-width="2.8"/><path d="M{bx-210},{by-520} Q{bx-232},{by-400} {bx-240},{HZ+110}" stroke="#eee" stroke-width="1.2" fill="none" opacity=".9"/>')
sc[iB:]=['<g transform="rotate(-3.5 338 672)">'+''.join(sc[iB:])+'</g>']
iA=len(sc)
# girl A (13) right of centre, nearer
ax,ay=600,734
sc.append(f'<ellipse cx="{ax+30}" cy="{ay+8}" rx="90" ry="10" fill="#000" opacity=".5" filter="url(#b3)"/>')
sc.append(limb(ax-14,ay-212,ax-18,ay-10,24,"#42424a")+limb(ax+16,ay-212,ax+20,ay-10,24,"#2c2c30"))
sc.append(f'<ellipse cx="{ax-20}" cy="{ay-3}" rx="22" ry="9" fill="#151515"/><ellipse cx="{ax+24}" cy="{ay-3}" rx="22" ry="9" fill="#151515"/>')
sc.append(f'<path d="M{ax-44},{ay-352} Q{ax},{ay-366} {ax+48},{ay-352} L{ax+44},{ay-196} L{ax-42},{ay-196}Z" fill="#c4c4c4"/>')
sc.append(f'<path d="M{ax+6},{ay-356} L{ax+48},{ay-352} L{ax+44},{ay-196} L{ax+10},{ay-196}Z" fill="#000" opacity=".33"/>')
sc.append(f'<path d="M{ax-44},{ay-336} Q{ax},{ay-346} {ax+48},{ay-336}" stroke="#fff" stroke-width="3" opacity=".5" fill="none"/>')
sc.append(limb(ax-46,ay-344,ax-60,ay-262,15,"#c4c4c4")+limb(ax-60,ay-262,ax-28,ay-238,13,"#c4c4c4")+limb(ax+46,ay-344,ax+66,ay-284,15,"#8e8e8e")+limb(ax+66,ay-284,ax+22,ay-254,13,"#8e8e8e"))
sc.append(f'<circle cx="{ax-28}" cy="{ay-238}" r="9" fill="#d8d8d8"/><circle cx="{ax+22}" cy="{ay-254}" r="9" fill="#bbb"/>')
sc.append(f'<rect x="{ax-14}" y="{ay-372}" width="30" height="30" fill="#9a9a9a"/>')
sc.append(place(IA,ax,ay-362,0.2,-6))
sc.append(f'<path d="M{ax-26},{ay-246} L{ax+250},{ay-620}" stroke="#222" stroke-width="3.2"/><path d="M{ax+250},{ay-620} Q{ax+300},{ay-380} {ax+306},{HZ+130}" stroke="#f4f4f4" stroke-width="1.2" fill="none" opacity=".9"/><circle cx="{ax+306}" cy="{HZ+132}" r="4" fill="#fff"/>')
sc[iA:]=['<g transform="rotate(3 600 734)">'+''.join(sc[iA:])+'</g>']
iY=len(sc)
# boy (11) far right, further back, turned away (back/3-quarter back), standing apart; face unreadable
yx,yy=900,650
sc.append(f'<ellipse cx="{yx+20}" cy="{yy+8}" rx="60" ry="8" fill="#000" opacity=".5" filter="url(#b3)"/>')
sc.append(limb(yx-10,yy-120,yx-12,yy-6,17,"#3a3a3a")+limb(yx+14,yy-120,yx+18,yy-6,17,"#222"))
sc.append(f'<ellipse cx="{yx-12}" cy="{yy-2}" rx="17" ry="7" fill="#111"/><ellipse cx="{yx+20}" cy="{yy}" rx="17" ry="7" fill="#111"/>')
sc.append(f'<path d="M{yx-40},{yy-236} Q{yx},{yy-250} {yx+40},{yy-236} L{yx+42},{yy-112} L{yx-40},{yy-112}Z" fill="#3c3c3c"/>')
sc.append(f'<path d="M{yx+6},{yy-240} L{yx+42},{yy-236} L{yx+42},{yy-112} L{yx+10},{yy-112}Z" fill="#000" opacity=".35"/>')
for i in range(7): sc.append(f'<path d="M{yx-40},{yy-226+i*16} Q{yx},{yy-222+i*16} {yx+42},{yy-228+i*16}" stroke="#222" stroke-width="3.5" opacity=".55" fill="none"/>')
sc.append(limb(yx-42,yy-228,yx-48,yy-150,14,"#6a6a6a")+limb(yx+42,yy-228,yx+46,yy-150,14,"#555"))
sc.append(f'<circle cx="{yx-48}" cy="{yy-142}" r="8" fill="#aaa"/><circle cx="{yx+46}" cy="{yy-142}" r="8" fill="#888"/>')
# neck + head from behind, turned toward the sun (left), ear showing, hair as strands
sc.append(f'<rect x="{yx-12}" y="{yy-270}" width="26" height="40" fill="#8a8a8a"/><rect x="{yx+2}" y="{yy-270}" width="12" height="40" fill="#000" opacity=".35"/>')
sc.append(f'<ellipse cx="{yx-4}" cy="{yy-304}" rx="36" ry="42" fill="#1a1a1a"/><ellipse cx="{yx-30}" cy="{yy-300}" rx="9" ry="14" fill="#7a7a7a" transform="rotate(-8 {yx-30} {yy-300})"/><ellipse cx="{yx-30}" cy="{yy-300}" rx="4" ry="8" fill="#222"/>')
sc.append(strands([(yx-34,yy-310),(yx-20,yy-340),(yx+10,yy-346),(yx+32,yy-320)],[(yx-36,yy-286),(yx-28,yy-336),(yx+12,yy-350),(yx+36,yy-300)],60,170,30,seed=9,bend=4,w=(.8,1.6),lightx=yx-30))
sc.append(f'<ellipse cx="{yx-26}" cy="{yy-324}" rx="14" ry="30" fill="#fff" opacity=".18" filter="url(#b2)"/>')
sc.append(f'<path d="M{yx-5},{yy-262} l8,-26" stroke="#000" stroke-width="2.4" opacity=".4"/>')
sc[iY:]=['<g transform="rotate(-5 900 650)">'+''.join(sc[iY:])+'</g>']
sc.append(f'<path d="M{yx-52},{yy-232} L{yx-44},{yy-120}" stroke="#fff" stroke-width="3" opacity=".6"/>')
# sun + flare (upper left)
sx,sy=170,64
sc.append(f'<circle cx="{sx}" cy="{sy}" r="330" fill="url(#sun)" opacity=".95"/><circle cx="{sx}" cy="{sy}" r="44" fill="#fff"/><circle cx="{sx}" cy="{sy}" r="120" fill="#fff" opacity=".6" filter="url(#b6)"/>')
for k,(t,r,op) in enumerate(((0.28,30,.25),(0.42,56,.18),(0.6,22,.3),(0.8,70,.14),(1.0,38,.22))):
    fx=sx+(W*0.9-sx)*t; fy=sy+(H*0.8-sy)*t
    sc.append(f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{r}" fill="#fff" opacity="{op}" filter="url(#b2)"/><circle cx="{fx:.0f}" cy="{fy:.0f}" r="{r}" fill="none" stroke="#fff" stroke-width="3" opacity="{op*1.2:.2f}"/>')
sc.append(f'<path d="M-20,{sy+18} L{W+20},{sy+170}" stroke="#fff" stroke-width="10" opacity=".35" filter="url(#b4)"/>')
a=render_svg(''.join(sc),W,H,"family_photo")
# photo faults: wobble horizon rotation, vignette, edge blur, creases, flare bloom, grain, dust
yy_,xx_=np.mgrid[0:H,0:W]
a=a+0.35*np.exp(-((xx_-sx)**2+(yy_-sy)**2)/(2*170**2))
a=photo_faults(a,seed=5,vig=0.62,edge_blur=3.0,crease=(960,768,1024,380),grain=0.04)
rng=np.random.default_rng(8)
for _ in range(60):
    x0,y0=rng.integers(0,W),rng.integers(0,H); a[max(0,y0-1):y0+2,max(0,x0-1):x0+2]+=rng.uniform(-0.4,0.4)
a=np.clip(a,0,1)
# second faint crease
d=((xx_-0)*(560-0)-(yy_-560)*(W-0))/math.hypot(W,-0)
if __name__=="__main__":
    Image.fromarray((a*255).astype(np.uint8)).save(f"{TMP}/family_gray.png")
    fs_dither(a,os.path.join(HERE,"family_photo.png"),gain=1.25,bias=0.5)

# Generates scn_hall as layered SVG: pencil + felt-pen look, procedural hatching.
import random, math
random.seed(7)
W,H=1056,792
VP=(530,350)
INK="#15110f"
def f(v): return f"{v:.1f}"
def pts(p): return " ".join(f"{f(x)},{f(y)}" for x,y in p)
def wy(x1,y1,x2):
    """y at x2 on a wall line through (x1,y1) converging to VP"""
    return VP[1]+(y1-VP[1])*(VP[0]-x2)/(VP[0]-x1)
def wq(x1,x2,yt,yb):
    return [(x1,yt),(x2,wy(x1,yt,x2)),(x2,wy(x1,yb,x2)),(x1,yb)]
clip_n=[0]
defs=[]
def clip(poly):
    clip_n[0]+=1; cid=f"c{clip_n[0]}"
    defs.append(f'<clipPath id="{cid}"><polygon points="{pts(poly)}"/></clipPath>')
    return cid
def bbox(poly):
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
    return min(xs),min(ys),max(xs),max(ys)
def hatch_ang(poly,ang,gap,op=0.5,w=0.9,mask=None,jit=1.2,brk=0.25):
    x0,y0,x1,y1=bbox(poly); cid=clip(poly)
    L=[]; d=math.hypot(x1-x0,y1-y0)
    cx,cy=(x0+x1)/2,(y0+y1)/2
    a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx
    t=-d/2
    while t<d/2:
        px,py=cx+nx*t,cy+ny*t
        s=-d/2
        while s<d/2:
            ln=random.uniform(18,70)
            if random.random()>brk:
                ax=px+dx*s+random.uniform(-jit,jit); ay=py+dy*s+random.uniform(-jit,jit)
                bx=px+dx*(s+ln); by=py+dy*(s+ln)
                L.append(f'M{f(ax)},{f(ay)}L{f(bx)},{f(by)}')
            s+=ln+random.uniform(-4,10)
        t+=gap*random.uniform(0.7,1.3)
    m=f' mask="url(#{mask})"' if mask else ''
    return f'<g clip-path="url(#{cid})"{m}><path d="{"".join(L)}" stroke="{INK}" stroke-opacity="{op}" stroke-width="{w}" fill="none" stroke-linecap="round"/></g>'
def hatch_rad(poly,n,op=0.5,w=0.9,mask=None,seglen=(30,140)):
    x0,y0,x1,y1=bbox(poly); cid=clip(poly); L=[]
    for _ in range(n):
        ang=random.uniform(0,2*math.pi)
        r0=random.uniform(30,900); ln=random.uniform(*seglen)
        ax=VP[0]+math.cos(ang)*r0; ay=VP[1]+math.sin(ang)*r0
        bx=VP[0]+math.cos(ang)*(r0+ln); by=VP[1]+math.sin(ang)*(r0+ln)
        if max(ax,bx)<x0 or min(ax,bx)>x1 or max(ay,by)<y0 or min(ay,by)>y1: continue
        L.append(f'M{f(ax)},{f(ay)}L{f(bx)},{f(by)}')
    m=f' mask="url(#{mask})"' if mask else ''
    return f'<g clip-path="url(#{cid})"{m}><path d="{"".join(L)}" stroke="{INK}" stroke-opacity="{op}" stroke-width="{w}" fill="none" stroke-linecap="round"/></g>'
def wash(poly,col,op): return f'<polygon points="{pts(poly)}" fill="{col}" fill-opacity="{op}"/>'
def line(poly,w=2.2,close=True,col=INK,op=0.95):
    p=pts(poly); tag="polygon" if close else "polyline"
    a=f'<{tag} points="{p}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" filter="url(#rough)"/>'
    b=f'<{tag} points="{p}" fill="none" stroke="{col}" stroke-opacity="{op*0.5}" stroke-width="{max(0.6,w*0.4)}" stroke-linejoin="round" stroke-linecap="round" filter="url(#rough2)"/>'
    return a+b
def fillline(poly,fill,fop,w=2.2): 
    return f'<polygon points="{pts(poly)}" fill="{fill}" fill-opacity="{fop}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" filter="url(#rough)"/>'+f'<polygon points="{pts(poly)}" fill="none" stroke="{INK}" stroke-opacity=".45" stroke-width="{max(.6,w*.4)}" filter="url(#rough2)"/>'

# ---------- structure
back=[(420,230),(640,230),(640,470),(420,470)]
Lw=[(0,0),(420,230),(420,470),(0,792)]
Rw=[(W,0),(640,230),(640,470),(W,792)]
ceil=[(0,0),(W,0),(640,230),(420,230)]
flr=[(0,792),(W,792),(640,470),(420,470)]

bg=[];mid=[];props=[];fg=[]
# paper + washes
bg.append(f'<rect width="{W}" height="{H}" fill="#cbc3ad"/>')
bg.append(wash(Lw,"#2e3a3c",0.8)); bg.append(wash(Rw,"#2a3436",0.82))
bg.append(wash(ceil,"#1c2224",0.85)); bg.append(wash(flr,"#2c231b",0.85))
bg.append(wash(back,"#2a3234",0.7))
# stair landing void with cold light
bg.append('<rect x="448" y="236" width="164" height="70" fill="url(#coldlight)"/>')
# radial hatching on surfaces, heavier at edges (mask)
for poly,n,op in ((Lw,3200,.6),(Rw,3200,.6),(ceil,2200,.65),(flr,2800,.6),(back,900,.6)):
    bg.append(hatch_rad(poly,n,op,0.9,mask="edgedark"))
bg.append(hatch_ang(Lw,64,9,.18,0.8,mask="edgedark"))
bg.append(hatch_ang(Rw,-64,9,.18,0.8,mask="edgedark"))
# floorboards
for i in range(-14,16):
    x=530+i*85
    bg.append(line([(530+(x-530)*0.26,470),(x,792)],1.1,False,op=0.5))
bg.append(line([(0,0),(420,230)],2.2,False))
bg.append(line([(W,0),(640,230)],2.2,False))
bg.append(line(back,2.6))
bg.append(line([(0,792),(420,470)],2.2,False)); bg.append(line([(W,792),(640,470)],2.2,False))
# wainscot (chair rail) both walls at 60% height
for x1,x2,xv in ((0,420,420),(W,640,640)):
    y1=wy(xv,350,x1)+80  # rough rail height, converge
    bg.append(line([(x1,wy(xv,400,x1)),(x2,400)],1.6,False,op=0.8))
# ceiling beams
for i in range(-6,7):
    x=530+i*95; bg.append(line([(530+(x-530)*0.2,230),(x,0)],1.1,False,op=0.5))

bg.append('<polygon points="470,470 590,470 700,792 380,792" fill="url(#spill)"/>')
# stairs on back wall
stairs=[]
for i in range(7):
    yt=470-i*30; hw=88-i*3.2; yb=yt+30
    riser=[(530-hw,yt),(530+hw,yt),(530+hw*1.03,yb),(530-hw*1.03,yb)]
    stairs.append(fillline(riser,"#33302b",0.55,1.8))
    stairs.append(hatch_ang(riser,0,3.6,.4,0.8))
    tread=[(530-hw,yt),(530+hw,yt),(530+(hw+2),yt-4),(530-(hw+2),yt-4)]
    stairs.append(wash(tread,"#d9d2c2",0.5))
mid.append("".join(stairs))
# banister + newel post right side of stairs
mid.append(line([(618,470),(606,300),(600,262)],3,False)); mid.append(line([(626,470),(612,300),(606,258)],3,False))
for i in range(8):
    x=618-i*2; mid.append(line([(x-8*i*0.2,470-i*26),(x-8*i*0.2-3,470-i*26-52)],1.2,False,op=.8))
# left banister
mid.append(line([(442,470),(454,300),(458,262)],3,False))
# ceiling bulb dark
mid.append(line([(530,0),(530,90)],1.4,False)); 
mid.append(f'<ellipse cx="530" cy="102" rx="9" ry="12" fill="#e9dca8" fill-opacity=".7" stroke="{INK}" stroke-width="1.6" filter="url(#rough)"/>')

# ---------- left wall: console table + frames
legs=[]
top=[(60,546),(300,451),(325,462),(120,575)]
legs_poly=[[(60,546),(66,546),(74,742),(68,744)],[(300,451),(305,452),(308,560),(303,560)],
           [(120,575),(128,576),(136,712),(130,712)],[(320,462),(326,463),(329,552),(324,552)]]
for lp in legs_poly: props.append(fillline(lp,"#3a2f26",0.8,1.6))
props.append(fillline(top,"#5a4636",0.85,2.4)); props.append(hatch_ang(top,12,4,.5,0.8))
apron=[(120,575),(325,462),(325,474),(120,590)]
props.append(fillline(apron,"#43362b",0.9,2)); props.append(hatch_ang(apron,8,3,.55,.8))
# drawer on the console front (the console drawer, hotspot console_drawer)
dr=[(138,577),(310,482),(310,495),(138,597)]
# drawer knob
props.append(f'<circle cx="224" cy="545" r="4" fill="#b8a15c" stroke="{INK}" stroke-width="1.4" filter="url(#rough)"/>')
# answering machine on table
am_top=[(150,512),(225,486),(238,490),(163,518)]
am_front=[(163,518),(238,490),(238,506),(163,536)]
props.append(fillline(am_front,"#cfc1a0",0.9,2)); props.append(fillline(am_top,"#e0d4b4",0.9,2))
props.append(hatch_ang(am_front,10,3,.35,.7))
props.append(f'<circle cx="214" cy="504" r="3.2" fill="#c0301f" fill-opacity="0" stroke="{INK}" stroke-width="1" filter="url(#rough)"/>')  # LED (off)
# cord coil
props.append(f'<path d="M176,534 c-20,6 -34,16 -22,24 c14,8 40,0 34,-12 c-4,-9 -30,-4 -26,6" fill="none" stroke="{INK}" stroke-width="1.8" filter="url(#rough)"/>')
# label tag on base
props.append(f'<polygon points="168,526 196,516 196,522 168,532" fill="#f0e8cf" stroke="{INK}" stroke-width="1" filter="url(#rough)"/>')
# frames
fr1=wq(92,188,326,408); fr2=wq(214,278,330,400)
for fr in (fr1,fr2):
    props.append(fillline(fr,"#2d2620",0.9,3))
    inner=[(fr[0][0]+8,fr[0][1]+9),(fr[1][0]-6,fr[1][1]+7),(fr[2][0]-6,fr[2][1]-7),(fr[3][0]+8,fr[3][1]-9)]
    props.append(fillline(inner,"#bdb59f",0.95,1.4))
    props.append(hatch_ang(inner,70,5,.35,.7))
# silhouettes in photo (two girls + boy apart)
def blob(cx,cy,sx,sy,col="#1b1815",op=.85):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{sx}" ry="{sy}" fill="{col}" fill-opacity="{op}" filter="url(#rough)"/>'
props.append(blob(118,370,7,18)); props.append(blob(134,373,6,16)); props.append(blob(164,366,5,14,op=.6))
# paler boy apart facing away, tilted frame crack
props.append(f'<path d="M96,333 L116,360 L104,380" fill="none" stroke="#e8e1cf" stroke-width="1.2" stroke-opacity=".7"/>')
# ---------- right wall: coat hooks
rail=wq(1010,820,300,316)
props.append(fillline(rail,"#3a2f26",0.9,2.2))
hook_x=[985,925,865]
cols=[("#c9a227",0.85),("#4a4a48",0.85),None]
for hx,c in zip(hook_x,cols):
    ytop=wy(1010,308,hx)
    props.append(f'<circle cx="{hx}" cy="{ytop+6:.0f}" r="4" fill="#b8a15c" stroke="{INK}" stroke-width="1.2" filter="url(#rough)"/>')
# coats
rc=wq(1000,945,316,720)  # raincoat near
rc=[(1000,316),(962,wy(1000,316,962)),(954,wy(1000,730,954)+0),(1008,740)]
props.append(fillline(rc,"#c9a227",0.82,2.4)); props.append(hatch_ang(rc,80,4,.55,.9))
props.append(f'<path d="M{rc[0][0]-4},{rc[0][1]+30} q12,20 -2,50 M{rc[0][0]-10},{rc[0][1]+120} q16,30 -2,80" stroke="{INK}" stroke-width="1.4" fill="none" stroke-opacity=".7" filter="url(#rough)"/>')
oc=[(930,wy(1000,316,930)),(895,wy(1000,316,895)),(888,wy(1000,712,888)+30),(926,wy(1000,730,926)+34)]
props.append(fillline(oc,"#5b5b57",0.9,2.4)); props.append(hatch_ang(oc,75,3.4,.6,.9)); props.append(wash(oc,"#bdb59f",.08))
# dust on overcoat shoulders
props.append(f'<path d="M{oc[0][0]},{oc[0][1]+2} L{oc[1][0]},{oc[1][1]+2}" stroke="#e8e1cf" stroke-width="3" stroke-opacity=".5"/>')
# empty hook + clean circle on wall
cx,cy=858,wy(1000,420,858)
props.append(f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="38" fill="#7d8788" fill-opacity=".55" stroke="none"/>')
props.append(f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="38" fill="none" stroke="#e8e1cf" stroke-opacity=".5" stroke-width="1.4" filter="url(#rough)"/>')
props.append(f'<circle cx="{cx}" cy="{wy(1000,316,cx)+6:.0f}" r="3.5" fill="#b8a15c" stroke="{INK}" stroke-width="1.2" filter="url(#rough)"/>')
# ---------- foreground
fg.append(fillline([(0,0),(70,0),(36,792),(0,792)],"#12100e",0.96,3))
fg.append(hatch_ang([(0,0),(70,0),(36,792),(0,792)],88,4,.5,.8))
fg.append(fillline([(W,0),(W-46,0),(W-18,792),(W,792)],"#12100e",0.96,3))
# floor shadow of coat
fg.append(f'<ellipse cx="930" cy="760" rx="120" ry="14" fill="{INK}" fill-opacity=".35" filter="url(#soft)"/>')
fg.append('<rect width="%d" height="%d" fill="url(#vig)"/>'%(W,H))
fg.append('<rect width="%d" height="%d" fill="#fff" filter="url(#grain)" opacity=".7"/>'%(W,H))
# cold strip of light from top of stairs onto steps (preview)
fg.append('<polygon points="470,300 590,300 640,470 420,470" fill="url(#coldfall)" opacity=".5"/>')

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.2"/></filter>
<filter id="rough2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4.5"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 0.1  0 0 0 0 0.08  0 0 0 0 0.06  0 0 0 -1.6 1.15"/></filter>
<radialGradient id="vig" cx="50%" cy="44%" r="68%"><stop offset="0.28" stop-color="#0b0908" stop-opacity="0"/><stop offset="0.7" stop-color="#0b0908" stop-opacity=".55"/><stop offset="1" stop-color="#0b0908" stop-opacity=".95"/></radialGradient>
<radialGradient id="spill" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#dfe8e6" stop-opacity=".75"/><stop offset="1" stop-color="#dfe8e6" stop-opacity="0"/></radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
<radialGradient id="edgeg" cx="50%" cy="46%" r="62%"><stop offset="0.25" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient>
<mask id="edgedark"><rect width="{W}" height="{H}" fill="url(#edgeg)"/></mask>
<linearGradient id="coldlight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0e4" stop-opacity=".85"/><stop offset="1" stop-color="#cfe0e4" stop-opacity="0"/></linearGradient>
<linearGradient id="coldfall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dde9ea" stop-opacity=".55"/><stop offset="1" stop-color="#dde9ea" stop-opacity="0"/></linearGradient>
{"".join(defs)}
</defs>
<g id="g-bg">{"".join(bg)}</g>
<g id="g-mid">{"".join(mid)}</g>
<g id="g-props">{"".join(props)}</g>
<g id="g-fg">{"".join(fg)}</g>
</svg>'''
open("/home/user/janghwa-project/art/test/scn_hall.svg","w").write(svg)
print(len(svg))

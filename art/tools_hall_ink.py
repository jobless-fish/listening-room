# Hall, high-contrast ink style: spot blacks, white grid lines, halftone, one accent colour.
import random, math
random.seed(11)
W,H=1056,792; VP=(530,350)
INK="#0d0c0b"; PAPER="#efe9d8"; ACC="#e0bf2a"
f=lambda v:f"{v:.1f}"
pts=lambda p:" ".join(f"{f(x)},{f(y)}" for x,y in p)
def wy(x1,y1,x2): return VP[1]+(y1-VP[1])*(VP[0]-x2)/(VP[0]-x1)
def wq(x1,x2,yt,yb): return [(x1,yt),(x2,wy(x1,yt,x2)),(x2,wy(x1,yb,x2)),(x1,yb)]
defs=[]; n=[0]
def clip(poly):
    n[0]+=1; c=f"c{n[0]}"; defs.append(f'<clipPath id="{c}"><polygon points="{pts(poly)}"/></clipPath>'); return c
def P(poly,fill,sw=0,stroke=INK,op=1,filt="ink"):
    s=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
    return f'<polygon points="{pts(poly)}" fill="{fill}" fill-opacity="{op}"{s} filter="url(#{filt})"/>'
def L(a,b,w=2,col=INK,op=1,filt="ink"):
    return f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" filter="url(#{filt})"/>'
def rad_lines(poly,cnt,col,w=1.2,op=.9,r0=(40,900),ln=(40,220)):
    c=clip(poly); out=[]
    for _ in range(cnt):
        a=random.uniform(0,6.283); r=random.uniform(*r0); l=random.uniform(*ln)
        p=(VP[0]+math.cos(a)*r,VP[1]+math.sin(a)*r); q=(VP[0]+math.cos(a)*(r+l),VP[1]+math.sin(a)*(r+l))
        out.append(f'M{f(p[0])},{f(p[1])}L{f(q[0])},{f(q[1])}')
    return f'<g clip-path="url(#{c})"><path d="{"".join(out)}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" fill="none" stroke-linecap="round"/></g>'
def ang_lines(poly,ang,gap,col,w=1.2,op=.9,brk=.15):
    c=clip(poly); xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
    cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2; d=math.hypot(max(xs)-min(xs),max(ys)-min(ys))
    a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx; out=[]; t=-d/2
    while t<d/2:
        s=-d/2
        while s<d/2:
            ln=random.uniform(20,80)
            if random.random()>brk:
                out.append(f'M{f(cx+nx*t+dx*s)},{f(cy+ny*t+dy*s)}L{f(cx+nx*t+dx*(s+ln))},{f(cy+ny*t+dy*(s+ln))}')
            s+=ln+random.uniform(0,8)
        t+=gap*random.uniform(.7,1.4)
    return f'<g clip-path="url(#{c})"><path d="{"".join(out)}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" fill="none" stroke-linecap="round"/></g>'
bg=[];mid=[];props=[];fg=[]
back=[(420,230),(640,230),(640,470),(420,470)]
Lw=[(0,0),(420,230),(420,470),(0,792)]; Rw=[(W,0),(640,230),(640,470),(W,792)]
ceil=[(0,0),(W,0),(640,230),(420,230)]; flr=[(0,792),(W,792),(640,470),(420,470)]
bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
# LEFT WALL: paper with ink hatching, black band below rail
bg.append(P(Lw,INK))
bg.append(rad_lines(Lw,260,PAPER,1.4,.8,ln=(50,200)))
# hard-edged white light wedge thrown from the landing onto the left wall
wedge=[(250,300),(420,262),(420,470),(250,430)]
bg.append(P(wedge,PAPER,0))
for k in range(5):
    x=268+k*32; bg.append(P([(x,300-k*3),(x+12,297-k*3),(x+12,440-k*2),(x,444-k*2)],INK,0))
lb=[(0,wy(420,400,0)),(420,400),(420,470),(0,792)]
bg.append(P(lb,INK)); 
for i in range(12): 
    x=40+i*34; bg.append(L((x,wy(420,400,x)+14),(x+random.uniform(-3,3),wy(420,470,x)+(792-470)*(420-x)/420*0+ (792-wy(420,470,x))*0.0),0.0,PAPER)) if False else None
bg.append(rad_lines(lb,120,PAPER,1.6,.8,ln=(40,160)))
bg.append(L((0,wy(420,400,0)),(420,400),4,INK)); bg.append(L((0,wy(420,400,0)+8),(420,408),1.6,PAPER))
# RIGHT WALL: spot black, white board lines
bg.append(P(Rw,INK)); bg.append(rad_lines(Rw,420,PAPER,1.1,.6,ln=(50,220)))
bg.append(L((W,wy(640,400,W)),(640,400),3,PAPER,.9))
# CEILING: black, white beams
bg.append(P(ceil,INK)); bg.append(rad_lines(ceil,170,PAPER,1.2,.75,ln=(60,200)))
# FLOOR: black with white plank lines
bg.append(P(flr,INK))
for i in range(-16,18):
    x=530+i*78; bg.append(L((530+(x-530)*.26,470),(x,792),1.6,PAPER,.8,"ink"))
for y in (500,540,590,655,740):  # cross seams
    t=(y-470)/322; xl=420+(0-420)*t; xr=640+(W-640)*t
    a=random.uniform(.0,.2); bg.append(L((xl+30,y),(xr-30,y),1.2,PAPER,.45))
# light spill on floor (white with black plank lines) + bar shadows
spill=[(470,470),(590,470),(760,792),(300,792)]
bg.append(P(spill,PAPER,0,filt="ink"))
for i in range(-9,10):
    x=530+i*40; bg.append(L((530+(x-530)*.22,470),(530+(x-530)*1.7,792),1.2,INK,.8))
for y in (520,580,660,760): 
    t=(y-470)/322; bg.append(L((470-170*t,y),(590+170*t,y),1.1,INK,.5))
# banister shadows on spill
for i in range(7):
    x=490+i*17; t0=0; bg.append(P([(x,470),(x+9,470),(x+9+i*5+30,792),(x+i*5+30,792)],INK,0,op=.9))
# BACK WALL + landing light
bg.append(P(back,INK)); 
land=[(450,236),(612,236),(612,300),(450,300)]
bg.append(P(land,PAPER))
bg.append('<rect x="450" y="236" width="162" height="64" fill="url(#halfmask)" />')
# STAIRS (far steps first)
for i in range(6,-1,-1):
    yt=470-i*30; hw=88-i*3.2; yb=yt+30
    mid.append(P([(530-hw,yt),(530+hw,yt),(530+hw*1.03,yb),(530-hw*1.03,yb)],INK))
    mid.append(P([(530-hw-3,yt-13),(530+hw+3,yt-13),(530+hw,yt),(530-hw,yt)],PAPER,1.8))
    mid.append(L((530-hw+8,yt+12),(530+hw-14,yt+12),1,PAPER,.45))
# banister
for sx in (-1,1):
    x0=530+sx*92; mid.append(L((x0,470),(x0-sx*14,262),5,INK)); mid.append(L((x0,470),(x0-sx*14,262),1.6,PAPER,.9))
for i in range(9):
    x=438+i*0; 
for i in range(8): 
    y=470-i*26; mid.append(L((530+92-i*2,y),(530+92-i*2-1,y-48),1.4,PAPER,.7))
# bulb
mid.append(L((530,0),(530,92),2.2,PAPER)); mid.append(f'<ellipse cx="530" cy="104" rx="10" ry="13" fill="{PAPER}" stroke="{INK}" stroke-width="2" filter="url(#ink)"/>')
mid.append(f'<ellipse cx="530" cy="104" rx="46" ry="46" fill="url(#bulbglow)"/>')
# CONSOLE TABLE (black silhouette, white edge lines)
top=[(60,546),(300,451),(325,462),(120,575)]
for lp in ([(60,546),(68,546),(76,744),(68,746)],[(300,451),(306,452),(309,560),(303,560)],[(120,575),(130,576),(138,712),(130,712)],[(320,462),(327,463),(330,552),(324,552)]):
    props.append(P(lp,INK,2,PAPER))
props.append(P(top,INK,3.4,PAPER)); 
props.append(P([(120,575),(325,462),(325,476),(120,592)],INK,2.5,PAPER))
props.append(L((138,579),(310,486),1.4,PAPER,.8)); props.append(f'<circle cx="224" cy="545" r="5" fill="{ACC}" stroke="{PAPER}" stroke-width="1.6" filter="url(#ink)"/>')
# answering machine (white, hatched), cord
am_top=[(150,512),(225,486),(238,490),(163,518)]; am_f=[(163,518),(238,490),(238,508),(163,538)]
props.append(P(am_f,PAPER,2.6)); props.append(P(am_top,PAPER,2.6)); props.append(ang_lines(am_f,10,4,INK,.9,.8))
props.append(f'<circle cx="214" cy="503" r="3.4" fill="{INK}" filter="url(#ink)"/>')
props.append(f'<path d="M176,538 c-22,8 -38,18 -24,28 c16,9 44,-1 38,-13 c-5,-10 -34,-5 -29,7" fill="none" stroke="{PAPER}" stroke-width="3" filter="url(#ink)"/>')
# FRAMES on left wall (white mats, dotted photo)
for fr,sh in ((wq(92,188,326,408),True),(wq(214,278,330,400),False)):
    props.append(P(fr,PAPER,3.2)); inner=[(fr[0][0]+7,fr[0][1]+8),(fr[1][0]-5,fr[1][1]+6),(fr[2][0]-5,fr[2][1]-6),(fr[3][0]+7,fr[3][1]-8)]
    props.append(P(inner,PAPER,2))
    if sh:
        for (cx,cy,rx,ry) in ((118,372,7,19),(134,375,6,17),(166,368,5,15)): props.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{INK}" filter="url(#ink)"/>')
# HOOK RAIL + COATS (right wall)
rail=wq(1010,820,296,316); props.append(P(rail,PAPER,2.4))
for hx in (985,925,865):
    props.append(f'<circle cx="{hx}" cy="{wy(1010,308,hx)+6:.0f}" r="4.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.5" filter="url(#ink)"/>')
rc=f'M1004,318 Q976,322 962,{wy(1000,316,962)+4:.0f} Q950,430 958,560 Q960,650 954,736 L1012,748 Q1008,640 1010,540 Q1004,420 1004,318 Z'
props.append(f'<path d="{rc}" fill="{ACC}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" filter="url(#ink)"/>')
props.append(f'<path d="M1004,350 Q985,400 990,470 M1002,520 Q982,590 990,690 M975,360 Q968,440 972,520" stroke="{INK}" stroke-width="2" fill="none" filter="url(#ink)"/>')
props.append(ang_lines([(954,330),(1012,330),(1012,748),(954,748)],78,6,INK,1.1,.55)) 
oc=f'M934,{wy(1000,316,934)+2:.0f} Q906,330 892,{wy(1000,316,892)+4:.0f} Q880,470 886,600 Q888,690 886,{wy(1000,730,886)+30:.0f} L930,{wy(1000,730,930)+40:.0f} Q934,600 934,480 Z'
props.append(f'<path d="{oc}" fill="{INK}" stroke="{PAPER}" stroke-width="2.4" filter="url(#ink)"/>')
props.append(f'<path d="M916,380 Q906,470 912,560 M900,420 Q896,520 902,640" stroke="{PAPER}" stroke-width="1.6" fill="none" stroke-opacity=".8" filter="url(#ink)"/>')
# clean circle on wall where a coat once hung: dotted ring, white
cx,cy=858,wy(1000,420,858)
props.append(f'<ellipse cx="{cx}" cy="{cy}" rx="27" ry="40" fill="url(#dots)" stroke="{PAPER}" stroke-width="2.2" filter="url(#ink)"/>')
props.append(f'<circle cx="{cx}" cy="{wy(1000,316,cx)+6:.0f}" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.4" filter="url(#ink)"/>')
# FG: heavy frame, brush streaks, dust
fg.append(P([(0,0),(80,0),(40,792),(0,792)],INK,0)); fg.append(P([(W,0),(W-60,0),(W-20,792),(W,792)],INK,0))
fg.append(L((40,40),(26,780),2,PAPER,.5)); fg.append(L((W-30,30),(W-14,780),2,PAPER,.4))
for _ in range(60):
    x=random.uniform(380,700); y=random.uniform(250,780); fg.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{random.uniform(.7,1.8):.1f}" fill="{PAPER}" fill-opacity="{random.uniform(.3,.8):.2f}"/>')
fg.append('<rect width="%d" height="%d" fill="#fff" filter="url(#grain)" opacity=".3"/>'%(W,H))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 0.05  0 0 0 0 0.04  0 0 0 0 0.03  0 0 0 -2.2 1.2"/></filter>
<pattern id="dotp" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="3.5" cy="3.5" r="1.6" fill="{INK}"/></pattern>
<pattern id="dots" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.1" fill="{PAPER}" fill-opacity=".7"/></pattern>
<linearGradient id="hm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="hmask"><rect x="450" y="236" width="162" height="64" fill="url(#hm)"/></mask>
<radialGradient id="bulbglow"><stop offset="0" stop-color="{PAPER}" stop-opacity=".5"/><stop offset="1" stop-color="{PAPER}" stop-opacity="0"/></radialGradient>
{"".join(defs)}
</defs>
<g id="g-bg">{"".join(bg)}<rect x="450" y="236" width="162" height="64" fill="url(#dotp)" mask="url(#hmask)"/></g>
<g id="g-mid">{"".join(mid)}</g><g id="g-props">{"".join(props)}</g><g id="g-fg">{"".join(fg)}</g></svg>'''
svg=svg.replace('<rect x="450" y="236" width="162" height="64" fill="url(#halfmask)" />','')
open("test/scn_hall_ink.svg","w").write(svg); print(len(svg))

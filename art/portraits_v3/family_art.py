# Family photo, summer 1984, as a noir ink drawing (not a filtered render).
# Low sun behind the three children: they are black cut-outs against the glare, edged in light.
# No eyes, no colour: the backlit children stay pure silhouettes.
import os,sys,math,random,subprocess
import numpy as np; from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); TMP="/tmp/claude-0/s/598756041726/scratchpad"; os.makedirs(TMP,exist_ok=True)
W,H=1024,768; HZ=540; SUN=(640,528)
INK=np.array([13,12,11],np.float32); PAPER=np.array([239,233,216],np.float32)
def render(inner,name):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter></defs>{inner}</svg>'
    p=f"{TMP}/{name}.svg"; o=f"{TMP}/{name}.png"; open(p,"w").write(svg)
    subprocess.run(["node",os.path.join(HERE,"..","render_clip.js"),p,o,str(W),str(H)],check=True,cwd=os.path.join(HERE,".."))
    return np.asarray(Image.open(o).convert("L"),np.float32)/255
def P(pts): return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+" Z"
def Q(pts):  # smooth closed path through points (quadratic midpoints)
    n=len(pts); s=f"M{(pts[0][0]+pts[1][0])/2:.1f},{(pts[0][1]+pts[1][1])/2:.1f}"
    for i in range(1,n+1):
        a=pts[i%n]; b=pts[(i+1)%n]; s+=f" Q{a[0]:.1f},{a[1]:.1f} {(a[0]+b[0])/2:.1f},{(a[1]+b[1])/2:.1f}"
    return s+" Z"
def limb(a,b,w1,w2):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)+1e-6; nx,ny=-dy/L,dx/L
    return P([(a[0]+nx*w1,a[1]+ny*w1),(b[0]+nx*w2,b[1]+ny*w2),(b[0]-nx*w2,b[1]-ny*w2),(a[0]-nx*w1,a[1]-ny*w1)])
rnd=random.Random(7)
# ---------------- background (black/white only) ----------------
bg=[f'<rect width="{W}" height="{H}" fill="#fff"/>']
# brush clouds: three irregular masses, thick at the top edge, thinning and breaking toward the sun
for k,(y,th) in enumerate(((10,70),(120,34),(190,18))):
    top=[];x=-40
    while x<W+40:
        top.append((x,y+rnd.uniform(-10,10)+12*math.sin(x/90+k))); x+=rnd.uniform(25,60)
    bot=[]
    for p in reversed(top):
        near=math.exp(-((p[0]-SUN[0])/240)**2)
        bot.append((p[0],p[1]+max(3,th*(1-0.9*near)*rnd.uniform(.5,1.6))))
    s_=Q(top+bot); bg.append(f'<path d="{s_}" fill="#000" filter="url(#ink)"/>')
    for i in range(int(th*1.5)):   # dry-brush tails dragged off the mass
        x0=rnd.uniform(0,W); y0=y+rnd.uniform(0,th); ln=rnd.uniform(30,140)
        bg.append(f'<path d="M{x0:.0f},{y0:.0f} l{ln:.0f},{rnd.uniform(-4,4):.0f}" stroke="#000" stroke-width="{rnd.uniform(1,4):.1f}" stroke-linecap="round" filter="url(#ink)"/>')
# sun: white disc ringed by short black scratch rays (light so strong it burns the paper)
for i in range(110):
    a=rnd.uniform(math.pi*1.02,math.pi*1.98); r0=rnd.uniform(70,95); r1=r0+rnd.uniform(20,120)
    w=rnd.uniform(0.8,2.6)
    bg.append(f'<path d="M{SUN[0]+math.cos(a)*r0:.1f},{SUN[1]+math.sin(a)*r0:.1f} L{SUN[0]+math.cos(a)*r1:.1f},{SUN[1]+math.sin(a)*r1:.1f}" stroke="#000" stroke-width="{w:.1f}" stroke-linecap="round"/>')
# far shore: black treeline, ragged, broken by the sun
tp=[(-10,HZ+2)]; x=-10
while x<W+10:
    hh=rnd.uniform(14,46)*(0.5+0.6*math.sin(x/150+1)**2)*(1-0.85*math.exp(-((x-SUN[0])/70)**2))
    tp+= [(x,HZ-hh),(x+rnd.uniform(4,12),HZ-hh*rnd.uniform(.3,.9))]; x+=rnd.uniform(7,22)
tp.append((W+10,HZ+2)); bg.append(f'<path d="{P(tp)}" fill="#000" filter="url(#ink)"/>')
# water: black, with a column of white glitter under the sun widening toward us
bg.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="#000"/>')
for i in range(700):
    t=rnd.random()**1.4; y=HZ+3+t*(H-HZ); spread=30+t*330
    x=SUN[0]+rnd.gauss(0,spread*0.45); ln=rnd.uniform(4,14)+t*38
    if abs(x-SUN[0])>spread*1.3: continue
    bg.append(f'<path d="M{x:.0f},{y:.0f} l{ln:.0f},{rnd.uniform(-.8,.8):.1f}" stroke="#fff" stroke-width="{1+t*3.2:.1f}" stroke-linecap="round"/>')
for i in range(160):   # faint ripples elsewhere
    t=rnd.random(); y=HZ+10+t*(H-HZ); x=rnd.uniform(0,W)
    bg.append(f'<path d="M{x:.0f},{y:.0f} l{8+t*30:.0f},0" stroke="#fff" stroke-width="{0.8+t*1.4:.1f}" opacity=".9"/>')
# dock: the near end of a jetty across the bottom, seen from low; plank seams run toward the sun
DY=690
bg.append(f'<path d="M-20,{DY} L{W+20},{DY-14} L{W+20},{H+10} L-20,{H+10}Z" fill="#000"/>')
bg.append(f'<path d="M-20,{DY} L{W+20},{DY-14}" stroke="#fff" stroke-width="3" filter="url(#ink)"/>')
for i in range(-10,24):
    x=SUN[0]+i*70; bg.append(f'<path d="M{SUN[0]+(x-SUN[0])*0.33:.0f},{DY-7} L{x:.0f},{H+10}" stroke="#fff" stroke-width="{1.2+abs(i)*0.12:.1f}" opacity=".55" filter="url(#ink)"/>')
for px in (60,960):
    bg.append(f'<rect x="{px}" y="{DY-90}" width="22" height="120" fill="#000" filter="url(#ink)"/><rect x="{px+18}" y="{DY-90}" width="3" height="88" fill="#fff"/>')
# foreground reeds, black, lower right corner, a few blades crossing the glare
for i in range(46):
    x0=rnd.uniform(-30,180); h=rnd.uniform(80,260); lean=rnd.uniform(-70,25)
    bg.append(f'<path d="M{x0:.0f},{H+5} Q{x0+lean*0.3:.0f},{H-h*0.6:.0f} {x0+lean:.0f},{H-h:.0f}" stroke="#000" stroke-width="{rnd.uniform(2,6):.1f}" fill="none" stroke-linecap="round"/>')
BG=render(''.join(bg),"fam_bg")
# ---------------- figures (silhouettes) ----------------
fg=[]
def girl_big(x,y):   # Rose, 13. y = feet. Long hair lifted by wind toward the left. Rod held at the hip.
    s=[]
    o=[(-6,-217),(-15,-210),(-25,-203),(-30,-193),(-32,-176),(-32,-160),(-30,-148),(-25,-136),(-15,-126),(-21,-112),(-22,-98),(-22,-86),
       (-19,-70),(-16,-50),(-18,-32),(-12,-9),(-21,-2),(-5,0),(-6,-11),(-6,-32),(-4,-50),(0,-84),(6,-52),(8,-30),(9,-10),(6,0),(24,-2),(17,-10),
       (20,-32),(18,-50),(21,-72),(23,-88),(22,-104),(18,-118),(26,-132),(30,-148),(31,-166),(29,-186),(25,-200),(15,-209),(6,-217)]
    s.append(f'<path d="{Q([(x+px,y+py) for px,py in o])}"/>')                     # one continuous body contour: sloped shoulders, elbows, hands meeting at the hip, shorts, knees
    s.append(f'<path d="M{x-16},{y-126} Q{x-20},{y-118} {x-21},{y-110}" stroke="#fff" stroke-width="1.6" fill="none"/>')   # hint of the gap under the left forearm
    s.append(f'<path d="{Q([(x-5,y-232),(x+7,y-232),(x+7,y-212),(x-6,y-212)])}"/>')                          # neck
    s.append(f'<path d="{Q([(x+1,y-260),(x+15,y-254),(x+18,y-238),(x+13,y-222),(x+2,y-215),(x-10,y-221),(x-16,y-236),(x-13,y-253)])}"/>')                                                        # head
    s.append(f'<path d="{Q([(x+16,y-246),(x+6,y-260),(x-12,y-258),(x-20,y-240),(x-22,y-214),(x-14,y-210),(x-6,y-230)])}"/>')
    hr=random.Random(21)
    for i in range(34):   # long hair lifted by the wind, drawn as tapering strands off the back of the head
        r0=(x-14+hr.uniform(-4,6),y-250+hr.uniform(0,40)); ln=hr.uniform(40,95); ang=math.radians(hr.uniform(160,200))
        e=(r0[0]+math.cos(ang)*ln,r0[1]+math.sin(ang)*ln*0.5+hr.uniform(0,22)); c=((r0[0]+e[0])/2,(r0[1]+e[1])/2-hr.uniform(4,14))
        s.append(f'<path d="M{r0[0]:.1f},{r0[1]:.1f} Q{c[0]:.1f},{c[1]:.1f} {e[0]:.1f},{e[1]:.1f}" stroke="#000" stroke-width="{hr.uniform(1.2,3.4):.1f}" fill="none" stroke-linecap="round"/>')
    return s
def girl_small(x,y): # Lily, 10. Pigtails, A-line dress, one hand shading her eyes, rod in the other.
    s=[]
    o=[(-5,-176),(-13,-170),(-20,-164),(-25,-178),(-24,-192),(-16,-202),(-8,-206),(-6,-200),(-14,-194),(-16,-184),(-14,-168),(-19,-150),(-24,-118),
       (-34,-78),(-12,-76),(-10,-48),(-11,-10),(-18,-2),(-3,0),(-3,-12),(-1,-48),(1,-76),(5,-48),(6,-12),(5,0),(21,-2),(13,-10),(12,-48),(13,-76),
       (34,-78),(25,-112),(30,-122),(34,-132),(26,-136),(21,-130),(19,-152),(14,-170),(5,-176)]
    s.append(f'<path d="{Q([(x+px,y+py) for px,py in o])}"/>')
    s.append(f'<path d="{Q([(x-4,y-186),(x+6,y-186),(x+6,y-172),(x-4,y-172)])}"/>')
    s.append(f'<path d="{Q([(x+1,y-212),(x+13,y-207),(x+15,y-193),(x+10,y-182),(x+1,y-178),(x-9,y-183),(x-13,y-196),(x-10,y-208)])}"/>')
    s.append(f'<path d="{Q([(x-11,y-200),(x-22,y-196),(x-26,y-184),(x-18,y-184)])}"/><path d="{Q([(x+13,y-200),(x+24,y-196),(x+28,y-184),(x+20,y-184)])}"/>')
    return s
def boy(x,y):        # Jace, 11. Apart, back to us, hands deep in pockets, shoulders hunched up, head turned away right.
    s=[]
    o=[(-6,-186),(-14,-182),(-24,-176),(-31,-168),(-34,-154),(-35,-136),(-36,-118),(-33,-104),(-26,-98),(-24,-90),(-20,-72),(-17,-50),(-18,-30),
       (-13,-9),(-22,-2),(-5,0),(-5,-12),(-4,-34),(-2,-56),(1,-84),(5,-56),(7,-34),(8,-12),(6,0),(24,-2),(17,-10),(19,-32),(19,-52),(22,-74),
       (25,-92),(28,-98),(35,-104),(37,-120),(35,-140),(33,-158),(28,-170),(18,-180),(8,-186)]
    s.append(f'<path d="{Q([(x+px,y+py) for px,py in o])}"/>')
    s.append(f'<path d="M{x-25},{y-102} Q{x-28},{y-128} {x-27},{y-150}" stroke="#fff" stroke-width="1.4" fill="none"/>')   # inner edge of the arm against the jacket
    s.append(f'<path d="M{x+27},{y-102} Q{x+29},{y-128} {x+27},{y-150}" stroke="#fff" stroke-width="1.2" fill="none" opacity=".8"/>')
    s.append(f'<path d="{Q([(x-4,y-200),(x+8,y-200),(x+8,y-182),(x-5,y-182)])}"/>')
    s.append(f'<path d="{Q([(x+4,y-226),(x+17,y-221),(x+22,y-208),(x+18,y-194),(x+6,y-188),(x-8,y-192),(x-13,y-206),(x-9,y-220)])}"/>')
    hr=random.Random(5)
    for i in range(14):   # short messy hair at the crown
        r0=(x+hr.uniform(-8,12),y-222+hr.uniform(-2,6)); ang=math.radians(hr.uniform(-160,-20))
        s.append(f'<path d="M{r0[0]:.1f},{r0[1]:.1f} l{math.cos(ang)*hr.uniform(5,11):.1f},{math.sin(ang)*hr.uniform(5,11):.1f}" stroke="#000" stroke-width="{hr.uniform(1.4,2.6):.1f}" stroke-linecap="round"/>')
    return s
R=(592,700); Lp=(452,704); J=(808,696)
def sc(parts,p,k): return [f'<g transform="translate({p[0]} {p[1]}) scale({k}) translate({-p[0]} {-p[1]})">'+''.join(x if x.startswith('<') else f'<path d="{x}"/>' for x in parts)+'</g>']
fig=sc(girl_big(*R),R,1.45)+sc(girl_small(*Lp),Lp,1.45)+sc(boy(*J),J,1.40)
rods=(f'<path d="M{R[0]+4},{R[1]-176} L{R[0]+220},{R[1]-560}" stroke="#000" stroke-width="3.6"/>'
      f'<path d="M{R[0]+220},{R[1]-560} Q{R[0]+250},{R[1]-330} {R[0]+262},{HZ+60}" stroke="#000" stroke-width="1" fill="none"/>'
      f'<path d="M{Lp[0]+44},{Lp[1]-190} L{Lp[0]-200},{Lp[1]-470}" stroke="#000" stroke-width="2.6"/>'
      f'<path d="M{Lp[0]-200},{Lp[1]-470} Q{Lp[0]-236},{Lp[1]-300} {Lp[0]-246},{HZ+60}" stroke="#000" stroke-width="1" fill="none"/>')
shadows=''.join(f'<path d="M{x-20},{y} L{x+24},{y} L{x+30+(x-SUN[0])*0.5},{y+80} L{x-50+(x-SUN[0])*0.5},{y+80}Z"/>' for x,y in (R,Lp,J))  # long shadows toward us
FM=render(f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="#000" filter="url(#ink)">{"".join(fig)}{rods}</g>',"fam_fig")
SH=render(f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="#000" filter="url(#ink)">{shadows}</g>',"fam_sh")
# ---------------- compose ----------------
ink=BG<0.5
m=FM<0.5; ink|=m
# rim light: figure pixels whose neighbour toward the sun is outside the figure
yy,xx=np.mgrid[0:H,0:W]
def shift(a,dx,dy): return np.roll(np.roll(a,dy,0),dx,1)
rim=np.zeros_like(m)
for d in (2,3):
    for (dx,dy) in ((-d,0),(d,0),(0,d),(d,d),(-d,d)):
        pass
vx,vy=SUN[0]-xx,SUN[1]-yy; ln=np.hypot(vx,vy)+1e-6; ux,uy=np.round(vx/ln*3).astype(int),np.round(vy/ln*3).astype(int)
nb=m[np.clip(yy+uy,0,H-1),np.clip(xx+ux,0,W-1)]
rim=m&~nb
rim&=np.random.default_rng(3).random((H,W))>0.06
ink[rim]=False
# figures over the glitter/sky: keep solid; long shadows darken the dock (already black) but cut the glitter
ink|=(SH<0.5)
# grain: speckle both ways, denser in black (old print), plus a crease
rng=np.random.default_rng(5)
g=rng.random((H,W)); ink[(g<0.004)&ink]=False
cre=np.abs((yy-60)-(xx-860)*-2.6)<2.2; 
out=np.where(ink[...,None],INK,PAPER)
# eyes: the girls look back at the camera; tiny coloured glints in the black faces. Jace: none.
for (ex,ey),col in (((R[0]-9,R[1]-348),(200,32,42)),((R[0]+12,R[1]-348),(200,32,42)),((Lp[0]-7,Lp[1]-286),(96,150,214)),((Lp[0]+12,Lp[1]-286),(96,150,214))):
    pass   # eyes removed: backlit, the children stay pure silhouettes (dots read as clip-art)
# print border + handwritten caption
img=Image.fromarray(out.astype(np.uint8)); B=28
canvas=Image.new("RGB",(W,H),tuple(int(c) for c in PAPER)); canvas.paste(img.resize((W-2*B,H-2*B-34),Image.LANCZOS),(B,B))
d=ImageDraw.Draw(canvas)
try: f=ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeSansOblique.ttf",22)
except Exception: f=ImageFont.load_default()
d.text((B+6,H-B-28),"the lake - Aug. '84",fill=tuple(int(c) for c in INK),font=f)
canvas.save(os.path.join(HERE,"family_photo.png")); print("ok")

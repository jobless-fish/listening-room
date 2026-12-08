import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
MINT="#74d6a4"
c=Card("ending_voices","ink",acc=MINT,seed=99)
CX=528
# faint hatch of rain/dust behind
c.hatch(P([(0,0),(W,0),(W,H),(0,H)]),(0,0,W,H),84,12,.6,PAPER,dens=rad(CX,420,320,640,0,.14),seglen=(20,60))
COAT="#1d1c1a"
# hook + hanger
c.curve([(CX,76),(CX,84),(CX+20,96),(CX+14,110),(CX-4,116)],3.4,PAPER,1,8)
c.shape(f"M{CX-210},{176}Q{CX-100},{126} {CX},{118}Q{CX+100},{126} {CX+210},{176}",stroke=PAPER,sw=4)
# sleeves
def sleeve(sgn):
    top=(CX+sgn*190,168); pts=[top,(CX+sgn*250,300),(CX+sgn*268,470),(CX+sgn*262,640)]
    poly,L,R=ribbon(spline(pts,12),110,92)
    d=P(poly); c.shape(d,COAT,PAPER,2.6)
    bb=bbox(poly)
    c.hatch(d,bb,70*sgn+90,6,.8,PAPER,dens=ramp(CX+sgn*170,0,CX+sgn*300,0,0,.55),seglen=(14,40))
    c.dots(d,bb,9,2.2,30,dens=ramp(CX+sgn*170,0,CX+sgn*300,0,.9,0),col=PAPER)
    # cuff
    c.curve([(CX+sgn*262-52,628),(CX+sgn*262,644),(CX+sgn*262+52,628)],2.6,PAPER,1,6)
sleeve(-1); sleeve(1)
# body
body=[(CX-195,172),(CX-170,330),(CX-200,560),(CX-232,730),(CX,752),(CX+232,730),(CX+200,560),(CX+170,330),(CX+195,172),(CX+100,134),(CX,126),(CX-100,134)]
bd=P(spline(body,8)); c.shape(bd,COAT,PAPER,2.8)
bb=bbox(body)
c.hatch(bd,bb,80,7,.8,PAPER,dens=ramp(CX-200,0,CX+200,0,0,.5),seglen=(20,70))
c.dots(bd,bb,9,2.4,35,dens=lambda x,y: max(0,min(1,(abs(x-CX)/200)**2*.9+(y-400)/700)),col=PAPER)
# lapels and buttons
c.shape(P([(CX-70,126),(CX-6,330),(CX-60,420),(CX-120,230)]),COAT,PAPER,2.4)
c.shape(P([(CX+70,126),(CX+6,330),(CX+60,420),(CX+120,230)]),COAT,PAPER,2.4)
c.line((CX,330),(CX,752),2.4,PAPER)
for k in range(3): c.circ(CX+16,470+k*80,9,COAT,PAPER,2); c.circ(CX+16,470+k*80,2.2,PAPER,PAPER,0)
# pockets
for sgn in (-1,1):
    c.shape(P([(CX+sgn*60,560),(CX+sgn*170,540),(CX+sgn*176,600),(CX+sgn*64,620)]),"none",PAPER,2.2)
    # tape strand escaping a pocket
# tape strands: ribbons (accent) from the pockets looping to the floor
for sgn,ph in ((-1,0),(1,2)):
    pts=[(CX+sgn*130,570),(CX+sgn*150,640),(CX+sgn*60+sgn*ph*8,700),(CX+sgn*200,740),(CX+sgn*330,700),(CX+sgn*380,760),(CX+sgn*470,792)]
    st=spline(pts,12); poly,L,R=ribbon(st,16,16)
    c.shape(P(poly),MINT,INK,1.4,fop=.85)
    for i in range(0,len(L),3): c.line(L[i],R[i],.8,INK,.55)
# photo scraps
def eye_scrap(cx,cy,w,rot):
    h=w*.74
    c.add(f'<g transform="rotate({rot} {f(cx)} {f(cy)})">')
    c.shape(P([(cx-w/2,cy-h/2),(cx+w/2,cy-h/2),(cx+w/2,cy+h/2),(cx-w/2,cy+h/2)]),PAPER,INK,2)
    ins=P([(cx-w/2+6,cy-h/2+6),(cx+w/2-6,cy-h/2+6),(cx+w/2-6,cy+h/2-6),(cx-w/2+6,cy+h/2-6)])
    c.dots(ins,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),5,1.9,20,dens=lambda x,y:.8)
    return h
def scrap_eye(cx,cy,w,rot,look=(0,0)):
    eye_scrap(cx,cy,w,rot); h=w*.74
    c.circ(cx,cy,w*.4,PAPER,"none",0,fop=.0)
    c.eye(cx,cy+2,w*.74,h*.28,MINT,look=look,lashes=True,sw=1.3)
    pin(cx,cy,w,h); c.add('</g>')
def scrap_mouth(cx,cy,w,rot):
    eye_scrap(cx,cy,w,rot); h=w*.74
    u=w*.3
    up=f"M{cx-u},{cy}C{cx-u*.6},{cy-u*.5} {cx-u*.2},{cy-u*.45} {cx},{cy-u*.2}C{cx+u*.2},{cy-u*.45} {cx+u*.6},{cy-u*.5} {cx+u},{cy}"
    lo=f"C{cx+u*.6},{cy+u*.62} {cx-u*.6},{cy+u*.62} {cx-u},{cy}Z"
    c.shape(up+lo,MINT,INK,1.8); c.shape(f"M{cx-u},{cy}C{cx-u*.3},{cy+u*.12} {cx+u*.3},{cy+u*.12} {cx+u},{cy}",stroke=INK,sw=2)
    for k in range(6): c.line((cx-u*.6+k*u*.24,cy+u*.12+k%2*2),(cx-u*.55+k*u*.24,cy+u*.4),.9,INK,.8)
    pin(cx,cy,w,h); c.add('</g>')
def scrap_ear(cx,cy,w,rot):
    eye_scrap(cx,cy,w,rot); h=w*.74
    s=w*.0045
    pts=[(cx-8*w*.01*3.5,cy+20*s*w*.01*40)]
    e=[(0,26),(10,16),(12,0),(6,-14),(-6,-20),(-16,-10),(-14,8),(-8,20)]
    pe=[(cx+x*w*.012,cy+y*w*.012) for x,y in e]
    c.curve(pe+pe[:2],1.8,INK,1,6); c.curve([(cx+x*w*.007,cy+y*w*.007) for x,y in e[1:6]],1.2,INK,1,6)
    c.circ(cx+w*.01,cy+w*.015,w*.035,INK,INK,0)
    pin(cx,cy,w,h); c.add('</g>')
def pin(cx,cy,w,h):
    px,py=cx+w*.3,cy-h/2+6
    c.circ(px+1.5,py+2,5,INK,INK,0); c.circ(px,py,5,MINT,INK,1.4); c.circ(px-1.5,py-1.5,1.4,PAPER,PAPER,0)
scrap_eye(CX-95,285,150,-9,look=(6,0))
scrap_mouth(CX+105,300,130,8)
scrap_eye(CX-150,440,92,12,look=(-4,2))
scrap_ear(CX+132,455,88,-11)
scrap_eye(CX-55,630,86,-6,look=(4,-2))
scrap_eye(CX+100,640,98,10,look=(-6,0))
scrap_mouth(CX-262,500,70,-14)
scrap_eye(CX+262,420,74,7,look=(0,3))
scrap_eye(CX-262,330,66,10)
scrap_ear(CX+266,540,64,-8)
# a letter pinned (lawyer's letter) with unreadable lines
lx,ly,lw,lh=CX+40,640,0,0
c.shape("M"+f"{CX-30},{176}",stroke="none",sw=0)
c.shape(P([(CX+8,150),(CX+90,146),(CX+94,222),(CX+10,226)]),PAPER,INK,1.8)
for k in range(6): c.line((CX+18,164+k*10),(CX+82,162+k*10),1.2,INK,.75)
c.circ(CX+48,150,5,MINT,INK,1.4)
c.text(W/2,60,"ENDING: THE VOICES",40,ls=4,col=PAPER)
c.grain(700,PAPER)
print(c.save())

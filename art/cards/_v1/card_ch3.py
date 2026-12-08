import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
PINK="#e0506e"
c=Card("card_ch3","paper",acc=PINK,seed=33)
# ---- paper in the machine
px0,px1,py0,py1=300,760,70,345
paper=f"M{px0},{py1}L{px0+8},{py0}L{px1-6},{py0-6}L{px1},{py1}Z"
c.shape(paper,PAPER,INK,2.4)
c.hatch(paper,(px0,py0-6,px1,py1),80,6,.6,INK,dens=ramp(px0,0,px1,0,.5,0),seglen=(8,24))
lines=["RIDGEWAY WOMEN'S CLINIC","Patient: Rose A. Marlow","Date: October 9, 1991","Findings: positive.","Estimated 8 weeks.","Physician: R. Alden, M.D."]   # matches DOC d_forged (script/03)
CW=13.2+1.2; y=118
for k,t in enumerate(lines):
    x=px0+34
    if t: 
        c.txt.append(f'<text x="{x}" y="{y}" font-family="FreeMono" font-size="22" font-weight="{"bold" if k==0 else "normal"}" fill="{INK}" letter-spacing="1.2">{t.replace("&","&amp;")}</text>')
        for i,ch in enumerate(t):
            if ch=="e" :
                ex=x+i*CW+6.6
                c.circ(ex,y-19,3,PINK,PINK,0)
                if t.startswith("Findings") and i==t.index("e"): c.circ(ex,y-7,13,"none",PINK,2.2)
    y+=36
c.line((px0+34,y+6),(px0+300,y+6),1,INK,.7)
# photocopy border ghost (gray rectangle) = "copy_border"
c.shape(f"M{px0+16},{py0+20}L{px1-24},{py0+14}L{px1-22},{py1-40}L{px0+14},{py1-36}Z",stroke=INK,sw=1,op=.5,dash="6 5")
# ---- platen roller
rx0,rx1,ry0,ry1=250,810,335,395
roll=f"M{rx0},{ry0}L{rx1},{ry0}L{rx1},{ry1}L{rx0},{ry1}Z"
c.shape(roll,PAPER,INK,2.4)
c.hatch(roll,(rx0,ry0,rx1,ry1),0,3.2,.8,INK,dens=ramp(0,ry0,0,ry1,.1,1))
c.dots(roll,(rx0,ry0,rx1,ry1),8,2,0,dens=ramp(0,ry0,0,ry1,.8,.0))
for kx,sgn in ((rx0,-1),(rx1,1)):
    c.shape(f"M{kx},{ry0+8}L{kx+sgn*34},{ry0+8}L{kx+sgn*34},{ry1-8}L{kx},{ry1-8}Z",PAPER,INK,2)
    c.eye(kx+sgn*88,(ry0+ry1)/2,96,26,PINK,sw=1.6,look=(-sgn*6,2))
    c.line((kx+sgn*34,(ry0+ry1)/2),(kx+sgn*40,(ry0+ry1)/2),3)
# ---- gums
gtop=[(0,452)]
for k in range(1,34): gtop.append((k*W/33, 452+ (k%2)*-18 + random.uniform(-6,6) + 40*math.sin(k/33*3.14)))
gum=P(gtop+[(W,H),(0,H)])
c.shape(gum,PINK,INK,2.4,fop=.55)
c.hatch(gum,(0,430,W,H),50,5,.9,INK,dens=ramp(0,440,0,H,.15,.95))
c.dots(gum,(0,430,W,H),9,2.2,20,dens=ramp(0,440,0,H,.9,0),col=INK)
# ---- teeth
letters=["QWERTYUIO","ASDFGHJKL","ZXCVBNM,."]
rowy=[500,590,680]; spread=[560,620,660]
def tooth(cx,cy,r,ch,worn=False,tilt=0,crack=False):
    rr=lambda a=.1: random.uniform(1-a,1+a)
    U=[(-1,.6),(-1.05,-.2),(-.8,-.8),(-.45,-.95),(-.2,-.68),(0,-.85),(.2,-.68),(.45,-.95),(.8,-.8),(1.05,-.2),(1,.6),(.5,.88),(-.5,.88)]
    ca,sa=math.cos(tilt),math.sin(tilt)
    pts=[(cx+(u*ca-v*sa)*r*rr(.04),cy+(u*sa+v*ca)*r*.95*rr(.04)) for u,v in U]
    d=P(spline(pts+pts[:3],4)[2:-8])
    # drop shadow hatch into gum
    c.shape(f"M{cx-r*1.0},{cy+r*.75}Q{cx},{cy+r*1.45} {cx+r*1.05},{cy+r*.75}Z",INK,INK,0,fop=.85)
    c.shape(d,PAPER,INK,2.6)
    bb=bbox(pts)
    c.hatch(d,bb,60,3.4,.8,INK,dens=ramp(cx-r,cy-r,cx+r,cy+r,0,.9))
    c.dots(d,bb,6.5,1.5,40,dens=ramp(cx-r*.2,cy-r,cx+r,cy+r*.6,0,.9))
    # fissure
    c.curve([(cx-r*.6,cy-r*.2),(cx-r*.1,cy-r*.05),(cx+r*.2,cy+r*.15),(cx+r*.6,cy+r*.1)],1.1,INK,.9,4)
    c.curve([(cx-r*.1,cy-r*.6),(cx,cy-r*.2),(cx+r*.05,cy+r*.4)],1.0,INK,.8,4)
    # engraved letter on a paper-cleared disk
    c.circ(cx,cy-2,r*.5,PAPER,INK,1.4)
    c.txt.append(f'<text x="{f(cx)}" y="{f(cy+r*.17)}" font-family="FreeMono" font-weight="bold" font-size="{r*.78:.0f}" text-anchor="middle" fill="{INK}">{ch}</text>')
    if worn:
        c.circ(cx,cy-2,r*.62,"none",PINK,2.6)
        c.curve([(cx+r*.55,cy-r*.9),(cx+r*.2,cy-r*.55),(cx+r*.35,cy-r*.3)],1.6,INK,1,4)  # chip
        c.shape(f"M{f(cx+r*.5)},{f(cy-r*.8)}l{f(r*.35)},{f(-r*.1)}l{f(-r*.1)},{f(r*.4)}Z",PINK,INK,1.2)
    # gum collar
    c.shape(f"M{f(cx-r*1.0)},{f(cy+r*.62)}Q{f(cx)},{f(cy+r*1.12)} {f(cx+r*1.0)},{f(cy+r*.62)}",stroke=INK,sw=1.6)
for ri,(row,y) in enumerate(zip(letters,rowy)):
    n=len(row); sp=spread[ri]/ (n-1) *1.0; r=33+ri*3
    for i,chh in enumerate(row):
        x=W/2+(i-(n-1)/2)*(sp*1.28)
        # a few irregular: missing / worn
        tooth(x,y+random.uniform(-5,5),r*random.uniform(.92,1.06),chh,worn=(chh=="E"),tilt=random.uniform(-.2,.2))
# eyes in gum between rows? one small
c.eye(150,768,120,28,PINK,sw=1.5,look=(6,0))
c.eye(906,768,120,28,PINK,sw=1.5,look=(-8,0))
c.text(W/2,40,"CHAPTER 3: THE FRAME",44,ls=4)
c.grain(500)
print(c.save())

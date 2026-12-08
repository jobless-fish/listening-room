import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import *
VI="#8a5fd6"
c=Card("card_ch5","paper",acc=VI,seed=55)
RX0,RY0,RX1,RY1=96,150,960,700
cab=f"M{RX0+40},{RY0}L{RX1-40},{RY0}Q{RX1},{RY0} {RX1},{RY0+40}L{RX1},{RY1-30}Q{RX1},{RY1} {RX1-30},{RY1}L{RX0+30},{RY1}Q{RX0},{RY1} {RX0},{RY1-30}L{RX0},{RY0+40}Q{RX0},{RY0} {RX0+40},{RY0}Z"
# shadow
c.hatch(P([(RX0+20,RY1),(RX1+60,RY1),(RX1+60,RY1+50),(RX0-10,RY1+50)]),(RX0,RY1,RX1+60,RY1+50),-35,4,1,INK,dens=lambda x,y:.9)
c.shape(cab,PAPER,INK,3.4)
bb=(RX0,RY0,RX1,RY1)
# wood grain
c.hatch(cab,bb,88,6,.8,INK,dens=ramp(RX0,0,RX1,0,.0,.32),seglen=(30,120),jit=.6)
c.cross(cab,bb,9,.6,angs=(-60,),dens=ramp(0,RY0,0,RY1,0,.5))
# inner panel frame
c.shape(f"M{RX0+22},{RY0+22}L{RX1-22},{RY0+22}L{RX1-22},{RY1-22}L{RX0+22},{RY1-22}Z",stroke=INK,sw=1.6)
# --- speaker (left)
sx,sy,sr=290,430,170
sp=f"M{sx-sr},{sy}a{sr},{sr} 0 1,0 {2*sr},0a{sr},{sr} 0 1,0 {-2*sr},0Z"
c.shape(sp,PAPER,INK,3)
sb=(sx-sr,sy-sr,sx+sr,sy+sr)
c.dots(sp,sb,8,2.6,45,dens=rad(sx,sy,0,sr,.75,1.0))
c.hatch(sp,sb,90,9,1.1,INK,dens=lambda x,y:1,seglen=(60,200),jit=.1)
c.hatch(sp,sb,0,9,1.1,INK,dens=lambda x,y:1,seglen=(60,200),jit=.1)
c.circ(sx,sy,sr,"none",INK,5)
c.circ(sx,sy,sr-14,"none",INK,1.5)
# eye in the grille
c.eye(sx,sy,200,56,VI,sw=2.4,look=(0,0))
# --- dial window (right)
dx0,dy0,dx1,dy1=520,230,920,470
win=f"M{dx0},{dy0}L{dx1},{dy0}L{dx1},{dy1}L{dx0},{dy1}Z"
c.shape(win,INK,INK,3)
c.shape(win,"none",PAPER,0)
c.shape(f"M{dx0+8},{dy0+8}L{dx1-8},{dy0+8}L{dx1-8},{dy1-8}L{dx0+8},{dy1-8}Z",PAPER,INK,2)
c.shape(f"M{dx0+8},{dy0+8}L{dx1-8},{dy0+8}L{dx1-8},{dy1-8}L{dx0+8},{dy1-8}Z",VI,"none",0,fop=.22)
# scale arc
cx_,cy_=720,520
for k in range(0,41):
    a=math.radians(-150+k*(120/40)); r0=262; r1=r0-(16 if k%5==0 else 8)
    c.line((cx_+math.cos(a)*r0,cy_+math.sin(a)*r0),(cx_+math.cos(a)*r1,cy_+math.sin(a)*r1),1.4 if k%5==0 else .9)
    
pts=[(cx_+math.cos(math.radians(-150+k*3))*262,cy_+math.sin(math.radians(-150+k*3))*262) for k in range(41)]
c.curve([p for p in pts if dx0+10<p[0]<dx1-10 and p[1]>dy0+10],1.4)
for k,t in enumerate(("88","92","96","100","104","108")):
    a=math.radians(-150+ (k*8+3)*3); r=228
    x,y=cx_+math.cos(a)*r,cy_+math.sin(a)*r
    if dx0+14<x<dx1-14 and dy0+14<y<dy1-14: c.txt.append(f'<text x="{f(x)}" y="{f(y)}" font-family="FreeMono" font-weight="bold" font-size="17" text-anchor="middle" fill="{INK}">{t}</text>')
# eye in the dial
c.eye(720,382,230,60,VI,sw=2.2,look=(8,0))
# needle crossing the pupil
c.line((690,dy0+12),(748,dy1-12),3,INK)
c.line((690,dy0+12),(748,dy1-12),1,PAPER,.7)
# dial glass hatch & reflections
c.hatch(win,(dx0,dy0,dx1,dy1),-30,14,.7,INK,dens=ramp(dx0,0,dx1,0,.0,.35),op=.0)
# --- knobs
for kx,ky,kr in ((600,570,52),(840,570,52),(720,615,34)):
    c.circ(kx+6,ky+6,kr,INK,INK,0,fop=.8)
    c.circ(kx,ky,kr,PAPER,INK,3)
    d=f"M{kx-kr},{ky}a{kr},{kr} 0 1,0 {2*kr},0a{kr},{kr} 0 1,0 {-2*kr},0Z"
    c.hatch(d,(kx-kr,ky-kr,kx+kr,ky+kr),55,3.3,.9,INK,dens=ramp(kx-kr,ky-kr,kx+kr,ky+kr,0,1))
    for k in range(18):
        a=k/18*6.283; c.line((kx+math.cos(a)*kr*.82,ky+math.sin(a)*kr*.82),(kx+math.cos(a)*kr*.97,ky+math.sin(a)*kr*.97),1.2)
    c.line((kx,ky),(kx+kr*.7*math.cos(-1),ky+kr*.7*math.sin(-1)),3)
# antenna wire coming out the top, ending in a small loop
c.line((820,RY0),(930,92),2.4); c.line((860,RY0),(930,92),1.4); c.circ(930,92,7,VI,INK,1.8)
# fingers turning the right knob from below
finger(c,[(900,H+30),(880,700),(860,640),(848,602)],70,40,nail=True,shade_side=-1)
finger(c,[(970,H+30),(944,690),(900,630),(876,598)],64,36,nail=False,shade_side=-1)
c.text(W/2,48,"CHAPTER 5: THE HEARING",42,ls=4)
c.grain(500)
print(c.save())

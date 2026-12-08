import sys; sys.path.insert(0,"art/scenes")
from roomkit import *
ACC="#9cc06a"
s=Scene("garage",accent=ACC,vp=(560,400),seed=9)
back=[(270,215),(850,215),(850,520),(270,520)]
Lw=[(0,0),(270,215),(270,520),(0,792)]; Rw=[(W,0),(850,215),(850,520),(W,792)]
ceil=[(0,0),(W,0),(850,215),(270,215)]; flr=[(0,792),(W,792),(850,520),(270,520)]
B,M,Pr,Fg=s.bg,s.mid,s.props,s.fg
B.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
# back wall: concrete block, paper w/ halftone
B.append(s.P(back,PAPER,3)); B.append(s.dots(back,8,1.9,INK,op=.3))
for y in range(240,520,28): B.append(sL(s,(270,y),(850,y),1.3,INK,.55))
for r,y in enumerate(range(215,520,28)):
    for x in range(270+(r%2)*40,850,80): B.append(sL(s,(x,y),(x+.6,y+28),1.2,INK,.5))
hatch(s,B,back,70,12,INK,1,.25,.4)
stains(s,B,(280,230,840,500),10,INK,.2,40); crack(s,B,330,218,140,INK,1.6,.8,85); crack(s,B,790,300,90,INK,1.3,.7,95)
# roll-up door (closed) in back wall left
door=[(300,250),(560,250),(560,520),(300,520)]
M.append(s.P(door,"#cfc8b4",3.2))
for y in range(262,520,20): M.append(sL(s,(300,y),(560,y),2.2,INK,.8))
M.append(s.dots(door,7,1.4,INK,op=.3)); M.append(s.P([(300,512),(560,512),(560,522),(300,522)],PAPER,0,op=.9))
M.append(s.P(rect(296,244,268,10),INK,2.6,PAPER)); 
for x in (300,560): M.append(s.P(rect(x-8,250,12,270),INK,2.4,PAPER))
M.append(s.P(rect(430,498,40,10),INK,0)); 
# side walls black with rays
for w_,n,op in ((Lw,260,.7),(Rw,300,.65),(ceil,170,.7)):
    B.append(s.P(w_,INK)); B.append(s.rad_lines(w_,n,PAPER,1.2,op,ln=(40,200)))
# ceiling beam
for x in (330,560,790): B.append(s.P([(x-6,215),(x+6,215),(x+30*(x-560)/100+6 if False else x+(x-560)*.5+14,0),(x+(x-560)*.5-14,0)],INK,2,PAPER))
# floor: concrete slabs
B.append(s.P(flr,INK)); B.append(s.dots(flr,10,1.7,PAPER,op=.35))
floor_lines(s,B,flr,0,PAPER,1.6,.75,y0=520,step=95)
for y in (560,620,700): B.append(sL(s,(560-(560-270)*(y-400)/120,y),(560+(850-560)*(y-400)/120,y),1.6,PAPER,.5))
crack(s,B,640,580,200,PAPER,1.5,.7,100); crack(s,B,380,640,120,PAPER,1.3,.6,60)
# oil stain (props)
os_=[s.P(blob(560,640,70,12,.3),INK,0),s.P(blob(560,640,70,12,.25),"none",1.6,PAPER,.7),s.P(blob(545,636,36,10,.3),INK,0)]
os_.append(s.path("M520,634Q560,622 600,636","none",2.2,ACC,.9)); os_.append(s.path("M530,646Q560,654 592,644","none",1.6,ACC,.7))
os_.append(s.ell(660,690,6,3,INK,0)); os_.append(s.ell(300,700,5,3,INK,0))
Pr.append(hs("oil_stain",*os_))
# tool rack (right wall pegboard, props)
pq=s.wq(880,1010,300,520)
tr=[s.P(pq,"#cfc8b4",3),s.dots(pq,6,1.5,INK,op=.35)]
for r in range(6):
    for c in range(4):
        x=890+c*30; y=312+r*34; q=s.wq(x,x+3,y,y+3); tr.append(s.P(q,INK,0))
# tools as silhouettes in wall space: hammer, saw, wrench, pliers
def tool(x1,x2,yt,yb,col=INK): return s.P(s.wq(x1,x2,yt,yb),col,1.6,INK)
tr+= [tool(895,903,330,420),tool(888,912,320,340), tool(918,924,326,450),tool(930,936,330,420),tool(926,942,418,436),
      s.P(s.wq(950,992,336,350),INK,1.6,INK),s.P(s.wq(954,976,350,420),INK,1.6,INK),tool(998,1004,330,440,ACC)]
tr.append(s.P(s.wq(890,1004,452,460),INK,2,PAPER))
tr.append(s.L((930,300),(1002,330),0.01,INK,0)) if False else None
tr=[x for x in tr if x]
Pr.append(hs("tool_rack",*tr))
# key hook + ring (left wall)
kq=s.wq(120,190,360,430)
kh=[s.P(s.wq(80,230,320,470),"#cfc8b4",2.6),s.dots(s.wq(80,230,320,470),6,1.5,INK,op=.3)]
kh.append(s.ell(156,392,9,13,"none",2.4,INK)); kh.append(sL(s,(156,378),(156,356),2.4,INK))
kh.append(s.P([(150,350),(164,350),(164,358),(150,358)],INK,2))
for (dx,dy,a) in ((-14,18,.3),(2,24,0),(16,16,-.3),(8,6,.9)):
    x,y=156+dx,402+dy; kh.append(s.ell(x,y,5.5,5.5,"none",2,INK)); kh.append(s.P([(x-2,y+5),(x+2,y+5),(x+3,y+26),(x-3,y+26)],INK,1.6)); kh.append(s.P(rect(x-4,y+18,8,3),PAPER,0))
kh.append(txt(156,452,"SPARE",9,INK))
kh.append(s.P(s.wq(135,175,340,350),ACC,0,op=.9)) if False else None
kh=[x for x in kh if x]
Pr.append('<g id="hs_key_ring" transform="translate(-93 -237) scale(1.6)">'+"".join(kh)+"</g>")
# workbench bits / shadows
M.append(s.P([(270,520),(850,520),(850,540),(270,540)],INK,0,op=.6))
Fg.append(s.P([(0,0),(34,0),(54,792),(0,792)],INK,0)); Fg.append(s.P([(W,0),(W-40,0),(W-30,792),(W,792)],INK,0))
# cold light bar under the door
M.append(s.P([(300,520),(560,520),(620,600),(240,600)],ACC,0,op=.0))
Fg.append(s.dots([(300,522),(560,522),(640,610),(230,610)],7,1.6,ACC,op=.5))
Fg.append(s.P([(300,522),(560,522),(640,610),(230,610)],ACC,0,op=.22))
finish(s,"art/scenes/s09_garage",40,(300,220,850,780))

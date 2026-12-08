import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx'];c=p['chin_y']
    return f'<path d="M{cx-210},{H} L{cx-180},{c+50} Q{cx-100},{c+16} {cx-46},{c+10} L{cx},{c+54} L{cx+46},{c+10} Q{cx+100},{c+16} {cx+180},{c+50} L{cx+210},{H}Z" fill="#4a4a4a"/><path d="M{cx-46},{c+10} L{cx},{c+56} L{cx+46},{c+10} L{cx+18},{c+12} L{cx},{c+30} L{cx-18},{c+12}Z" fill="#e8e8e8"/><path d="M{cx-9},{c+34} L{cx+9},{c+34} L{cx+13},{H} L{cx-13},{H}Z" fill="#1c1c1c"/>'
p=P(id="p",cx=210,top=92,eye_y=240,nose_y=314,mouth_y=358,chin_y=426,hw=98,jw=94,cw=50,crown_w=64,skin=218,
    ew=27,eoh=9.5,espace=46,iris=11,etilt=0,lid=0.5,bags=0.55,brow_y=-31,brow_arch=6,brow_t=9,brow_v=110,brow_ang=-2,brow_len=1.0,
    nw=27,nostril=1.1,nbridge=0.35,mw=38,lt=6,smile=-1,mouth_v=60,cheek=0.6,jawshade=0.6,age=0.8,neck=50,hair="thin",hair_v=70,
    hair_extra=dict(part=-30),clothes=clothes,glasses=dict(shape='rr',pad=16,h=30,t=4.5,c=28,r=10),mustache=95,tilt=-1.2,gy=1,skin_dark=0.55)
svg=build_svg(face_svg(p,W,H),W,H,bg="#e2e2e2")
gp=render(svg,"pete",W,H)
dither(gp,"/home/user/janghwa-project/art/portraits/pete_lund_byline.png")

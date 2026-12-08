import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx'];c=p['chin_y']
    return f'<path d="M{cx-210},{H} L{cx-170},{c+50} Q{cx-90},{c+22} {cx-34},{c+14} Q{cx},{c+36} {cx+34},{c+14} Q{cx+90},{c+22} {cx+170},{c+50} L{cx+210},{H}Z" fill="#1e1e1e"/><path d="M{cx-34},{c+14} Q{cx},{c+38} {cx+34},{c+14}" stroke="#aaa" stroke-width="3" fill="none"/>'
p=P(id="d",cx=210,top=100,eye_y=246,nose_y=318,mouth_y=364,chin_y=428,hw=88,jw=64,cw=22,crown_w=58,skin=206,
    ew=31,eoh=12.5,espace=49,iris=14,etilt=6,lid=0.1,bags=0.15,brow_y=-34,brow_arch=14,brow_t=8,brow_v=40,brow_ang=-2,brow_r=-3,
    nw=24,nostril=1.1,nbridge=0.4,mw=38,lt=7.5,smile=3,smirk=1,lip_up=1.0,mouth_v=75,cheek=0.5,jawshade=0.5,age=0.15,neck=38,hair="curly",hair_v=22,
    hair_extra={},clothes=clothes,tilt=-1.5,skin_dark=0.55)
svg=build_svg(face_svg(p,W,H),W,H,bg="#c4c4c4")
gp=render(svg,"dana",W,H)
dither(gp,"/home/user/janghwa-project/art/portraits/dana_ortiz_id.png")

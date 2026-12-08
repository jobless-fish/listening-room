import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx'];c=p['chin_y']
    return f'<path d="M{cx-200},{H} L{cx-165},{c+70} Q{cx-80},{c+30} {cx-40},{c+22} Q{cx},{c+52} {cx+40},{c+22} Q{cx+80},{c+30} {cx+165},{c+70} L{cx+200},{H}Z" fill="#8a8a8a"/><path d="M{cx-40},{c+22} Q{cx},{c+56} {cx+40},{c+22}" stroke="#333" stroke-width="2" fill="none"/>'
p=P(id="l",cx=210,top=90,eye_y=240,nose_y=312,mouth_y=358,chin_y=424,hw=88,jw=62,cw=28,crown_w=60,skin=236,
    ew=33,eoh=14,espace=47,iris=15,etilt=3,lid=0.8,bags=0.05,gy=10,gx=-2,squint=0.2,lash=0.9,brow_y=-37,brow_arch=8,brow_t=5,brow_v=45,brow_ang=3,
    nw=18,nostril=0.8,nbridge=0.25,mw=30,lt=7,smile=1,mouth_v=105,cheek=0.25,jawshade=0.3,neck=34,hair="long",hair_v=36,
    hair_extra=dict(part=0),clothes=clothes,tilt=2.5,skin_dark=0.4)
svg=build_svg(face_svg(p,W,H),W,H,bg="#bdbdbd")
gp=render(svg,"lily",W,H)
dither(gp,"/home/user/janghwa-project/art/portraits/lily_school_photo.png")

import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx']
    return f'<path d="M{cx-190},{H} L{cx-170},{p["chin_y"]+60} Q{cx-100},{p["chin_y"]+22} {cx-44},{p["chin_y"]+14} L{cx},{p["chin_y"]+60} L{cx+44},{p["chin_y"]+14} Q{cx+100},{p["chin_y"]+22} {cx+170},{p["chin_y"]+60} L{cx+190},{H}Z" fill="#555"/><path d="M{cx-44},{p["chin_y"]+14} L{cx},{p["chin_y"]+64} L{cx+44},{p["chin_y"]+14}" stroke="#222" stroke-width="3" fill="none"/>'
p=P(id="r",cx=210,top=82,eye_y=240,nose_y=318,mouth_y=366,chin_y=436,hw=92,jw=66,cw=30,crown_w=62,skin=226,
    ew=33,eoh=12,espace=50,iris=13,etilt=6,lid=0.35,bags=0.2,brow_ang=-5,brow_y=-30,brow_arch=14,brow_t=6,
    nw=21,mw=40,lt=7,smile=-1,smirk=3,brow_r=-9,lip_up=1.0,mouth_v=95,cheek=0.4,neck=42,hair="bob",hair_v=18,hair_extra=dict(fringe=40,part=-28,drop=-8),clothes=clothes,gx=3,gy=-1,tilt=-1.5)
svg=build_svg(face_svg(p,W,H),W,H,bg="#cfcfcf")
gp=render(svg,"rose",W,H)
dither(gp,"/home/user/janghwa-project/art/portraits/rose_press_pass.png")

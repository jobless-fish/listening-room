import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx'];c=p['chin_y']
    return f'<path d="M{cx-210},{H} L{cx-170},{c+54} Q{cx-100},{c+24} {cx-44},{c+16} L{cx},{c+50} L{cx+44},{c+16} Q{cx+100},{c+24} {cx+170},{c+54} L{cx+210},{H}Z" fill="#303030"/><path d="M{cx-44},{c+16} L{cx},{c+52} L{cx+44},{c+16} L{cx+16},{c+14} L{cx},{c+28} L{cx-16},{c+14}Z" fill="#d8d8d8"/><path d="M{cx-8},{c+30} L{cx+8},{c+30} L{cx+10},{H} L{cx-10},{H}Z" fill="#777"/>'
p=P(id="m",cx=210,top=88,eye_y=246,nose_y=326,mouth_y=380,chin_y=452,hw=88,jw=70,cw=34,crown_w=60,skin=210,
    ew=30,eoh=9,espace=47,iris=12,etilt=-3,lid=0.65,bags=0.9,brow_y=-30,brow_arch=5,brow_t=7,brow_v=105,brow_ang=-6,
    nw=24,nbridge=0.55,mw=36,lt=5,smile=-5,lip_up=0.9,mouth_v=70,cheek=0.9,jawshade=0.55,age=0.95,neck=40,hair="thin",hair_v=95,
    hair_extra=dict(part=-34),clothes=clothes,glasses=dict(shape='round',pad=10,h=32,t=3.2,c=40),tilt=2.2,wscale=1.12,gy=5,gx=-3,skin_dark=0.62)
svg=build_svg(face_svg(p,W,H),W,H,bg="#b8b8b8")
gp=render(svg,"richard",W,H)
dither(gp,"/home/user/janghwa-project/art/portraits/richard_marlow.png")

import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx'];c=p['chin_y']
    return f'<path d="M{cx-210},{H} L{cx-176},{c+46} Q{cx-100},{c+18} {cx-40},{c+10} L{cx},{c+40} L{cx+40},{c+10} Q{cx+100},{c+18} {cx+176},{c+46} L{cx+210},{H}Z" fill="#6a6a6a"/><path d="M{cx-40},{c+10} L{cx-12},{c+60} L{cx-4},{c+36}Z M{cx+40},{c+10} L{cx+12},{c+60} L{cx+4},{c+36}Z" fill="#8c8c8c" stroke="#333" stroke-width="2"/><rect x="{cx+62}" y="{c+72}" width="46" height="30" fill="#8a8a8a" stroke="#222" stroke-width="2"/>'
p=P(id="w",cx=210,top=96,eye_y=244,nose_y=318,mouth_y=366,chin_y=432,hw=94,jw=82,cw=46,crown_w=66,skin=224,
    ew=29,eoh=11,espace=48,iris=12,etilt=-1,lid=0.25,squint=0.15,bags=0.45,brow_y=-30,brow_arch=8,brow_t=8,brow_v=100,brow_ang=-4,
    nw=25,nostril=0.95,nbridge=0.3,mw=40,lt=8,smile=5,lip_up=0.8,mouth_v=85,cheek=0.55,jawshade=0.4,age=0.75,neck=48,hair="short_man",hair_v=62,
    hair_extra=dict(part=-10),clothes=clothes,tilt=0.8,wscale=1.36,gx=2,skin_dark=0.45)
svg=build_svg(face_svg(p,W,H),W,H,bg="#cacaca")
gp=render(svg,"walter",W,H)
dither(gp,"/home/user/janghwa-project/art/portraits/walter_kemp_obit.png")

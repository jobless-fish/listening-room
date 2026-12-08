import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=420,520
def clothes(p):
    cx=p['cx'];c=p['chin_y']
    return f'<path d="M{cx-200},{H} L{cx-160},{c+62} Q{cx-80},{c+30} {cx-30},{c+22} L{cx},{c+80} L{cx+30},{c+22} Q{cx+80},{c+30} {cx+160},{c+62} L{cx+200},{H}Z" fill="#222"/><path d="M{cx-30},{c+22} L{cx-62},{c+66} L{cx-6},{c+70}Z M{cx+30},{c+22} L{cx+62},{c+66} L{cx+6},{c+70}Z" fill="#cfcfcf"/>'
p=P(id="h",cx=210,top=92,eye_y=240,nose_y=316,mouth_y=366,chin_y=436,hw=86,jw=62,cw=28,crown_w=58,skin=240,
    ew=32,eoh=11,espace=47,iris=13,etilt=5,lid=0.3,bags=0.15,brow_y=-32,brow_arch=14,brow_t=6,brow_v=30,
    nw=19,nbridge=0.45,mw=34,lt=5.5,smile=0,lip_up=0.9,mouth_v=70,cheek=0.65,jawshade=0.45,age=0.35,neck=36,hair="wave70",hair_v=45,
    hair_extra=dict(part=-52),clothes=clothes,tilt=-1,skin_dark=0.5,gx=-2)
svg=build_svg(face_svg(p,W,H),W,H,bg="#ececec")
gp=render(svg,"helen",W,H)
from PIL import ImageEnhance
im=Image.open(gp).convert('L'); im=Image.fromarray((255*(np.asarray(im)/255.0)**0.62).astype('uint8')); im.save(gp)
halftone(gp,"/home/user/janghwa-project/art/portraits/helen_1976_courier.png",cell=7,ang=45,scale=3)

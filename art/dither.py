import sys, numpy as np
from PIL import Image
src,out,accent=sys.argv[1],sys.argv[2],sys.argv[3]
lips=None
im=np.asarray(Image.open(src).convert("L"),dtype=np.float32)/255.0
h,w=im.shape
rng=np.random.default_rng(3)
im=np.clip((im-0.5)*1.25+0.52+rng.normal(0,0.03,im.shape),0,1)
a=im.copy()
for y in range(h):
    for x in range(w):
        o=a[y,x]; n=1.0 if o>0.5 else 0.0; a[y,x]=n; e=o-n
        if x+1<w: a[y,x+1]+=e*7/16
        if y+1<h:
            if x>0: a[y+1,x-1]+=e*3/16
            a[y+1,x]+=e*5/16
            if x+1<w: a[y+1,x+1]+=e*1/16
INK=np.array([13,12,11]);PAPER=np.array([239,233,216])
rgb=np.where(a[...,None]>0.5,PAPER,INK).astype(np.uint8)
# accent lips: light pixels within lip box -> accent
if accent!="none":
    c=np.array([int(accent[i:i+2],16) for i in (1,3,5)])
    ys,xs=np.mgrid[0:h,0:w]
    m=((xs-300)/66.0)**2+((ys-574)/30.0)**2<1
    light=a>0.5
    rgb[m&light]=c
Image.fromarray(rgb).save(out)

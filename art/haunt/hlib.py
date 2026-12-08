# Family H (haunt) helpers: 2-tone ink/paper, grain threshold, anisotropic noise.
import sys,os,math
import numpy as np
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","portraits_v2"))
import facelib2 as fl
INK=np.array([13,12,11],np.float32); PAPER=np.array([239,233,216],np.float32)
W,H=1024,1365
def anoise(h,w,sx,sy,seed):
    r=np.random.default_rng(seed).standard_normal((h,w))
    A=np.fft.fft2(r); fy=np.fft.fftfreq(h)[:,None]; fx=np.fft.fftfreq(w)[None,:]
    k=np.exp(-2*(math.pi**2)*((sx*fx)**2+(sy*fy)**2))
    n=np.real(np.fft.ifft2(A*k)); return (n/(n.std()+1e-9)).astype(np.float32)
def grain(h,w,seed,s=0.8):
    n=fl.blur(np.random.default_rng(seed).standard_normal((h,w)).astype(np.float32),s); return n/(n.std()+1e-9)
def to_rgb(ink):
    return np.where(ink[...,None],INK,PAPER)
def save(rgb,name):
    Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).save(os.path.join(HERE,name+".png")); print("saved",name)
def poly(pts,w=W,h=H,ss=2,smooth=False):
    q=fl.catmull(pts) if smooth else pts
    im=Image.new("L",(w*ss,h*ss),0); ImageDraw.Draw(im).polygon([(x*ss,y*ss) for x,y in q],fill=255)
    return np.asarray(im.resize((w,h),Image.LANCZOS),np.float32)/255
# ---- hk_*: 16:9 frame kit (added for H01-H04; existing helpers above unchanged) ----
FW,FH=1600,900
def hk_tf(cx,cy,ang=0.0,s=1.0):
    """local->global transform: rotate by ang (deg), scale s, translate to (cx,cy)"""
    a=math.radians(ang); c,sn=math.cos(a),math.sin(a)
    return lambda x,y:(cx+s*(x*c-y*sn), cy+s*(x*sn+y*c))
def hk_draw(ops,w=FW,h=FH,ss=2):
    """ops: list of ('poly',pts,val,smooth) | ('line',pts,width,val) | ('ell',(x,y,rx,ry),val) in output coords.
    Painted in order on an ss-scaled L canvas; returns float mask (h*ss,w*ss) in 0..1"""
    im=Image.new("L",(w*ss,h*ss),0); d=ImageDraw.Draw(im)
    for op in ops:
        k=op[0]
        if k=='poly':
            pts=fl.catmull(op[1]) if (len(op)>3 and op[3]) else op[1]
            d.polygon([(x*ss,y*ss) for x,y in pts],fill=int(op[2]*255))
        elif k=='line':
            pts=[(x*ss,y*ss) for x,y in op[1]]; wd=max(1,int(round(op[2]*ss)))
            d.line(pts,fill=int(op[3]*255),width=wd,joint="curve")
            r=wd/2
            for x,y in (pts[0],pts[-1]): d.ellipse((x-r,y-r,x+r,y+r),fill=int(op[3]*255))
        elif k=='ell':
            x,y,rx,ry=op[1]; d.ellipse(((x-rx)*ss,(y-ry)*ss,(x+rx)*ss,(y+ry)*ss),fill=int(op[2]*255))
    return np.asarray(im,np.float32)/255
def hk_grain_dither(tone,seed,s=0.9,amp=0.22):
    """tone 0..1 (1=ink) -> bool ink via threshold against clumpy grain (photo-threshold look)"""
    h,w=tone.shape
    g=grain(h,w,seed,s)*amp+grain(h,w,seed+1,s*4)*amp*0.4
    return (tone+g)>0.5
def hk_finish(ink,name,ss=2,seed=1,accent=None,fleck=(2.4,3.5)):
    """ink: bool/float (h*ss,w*ss), 1=ink. accent: list of (mask_hiRes, rgb). Adds letterpress flecks, AA downsample, saves."""
    h,w=ink.shape
    gg=grain(h,w,seed+77,0.6)
    b=np.where(ink>0.5,gg<fleck[0],gg>fleck[1]).astype(np.float32)
    cov=np.asarray(Image.fromarray(b*255).convert("L").resize((w//ss,h//ss),Image.LANCZOS),np.float32)/255
    rgb=PAPER+(INK-PAPER)*cov[...,None]
    if accent:
        for m,col in accent:
            mc=np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).resize((w//ss,h//ss),Image.LANCZOS),np.float32)/255
            rgb=rgb*(1-mc[...,None])+np.array(col,np.float32)*mc[...,None]
    save(rgb,name); return rgb

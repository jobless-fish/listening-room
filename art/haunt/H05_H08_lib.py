# Shared helpers for H05-H08 (16:9 haunt flashes). Builds on hlib (grain, anoise, height-field via facelib2).
import sys,os,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np
from PIL import Image, ImageDraw
from hlib import anoise, grain, INK, PAPER, fl
W,H=1600,900
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)

def pmask(pts,smooth=False,ss=2):
    """filled polygon -> float mask (antialiased)"""
    q=fl.catmull(pts) if smooth else pts
    im=Image.new("L",(W*ss,H*ss),0); ImageDraw.Draw(im).polygon([(x*ss,y*ss) for x,y in q],fill=255)
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255

def strokes(items,ss=2):
    """items: list of (pts, w0, w1) tapered polyline strokes -> float mask"""
    im=Image.new("L",(W*ss,H*ss),0); d=ImageDraw.Draw(im)
    for pts,w0,w1 in items:
        n=len(pts)
        for i in range(n-1):
            t=i/max(1,n-2); w=(w0+(w1-w0)*t)*ss
            (x0,y0),(x1,y1)=pts[i],pts[i+1]
            d.line([(x0*ss,y0*ss),(x1*ss,y1*ss)],fill=255,width=max(1,int(round(w))))
            r=w/2; d.ellipse([x1*ss-r,y1*ss-r,x1*ss+r,y1*ss+r],fill=255)
    return np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255

def curve(p0,p1,p2,n=24,wob=0.0,rnd=None):
    """quadratic bezier with optional wobble"""
    rnd=rnd or random
    out=[]
    for k in range(n+1):
        t=k/n; x=(1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0]; y=(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]
        out.append((x+rnd.gauss(0,wob),y+rnd.gauss(0,wob)))
    return out

def capsules(segs,base=-1e3,k=10.0):
    """soft union of tapered capsules [(x,y,z,r),(x,y,z,r),zs] -> height field Z (base where empty)"""
    Z=np.full((H,W),base,np.float32)
    for a,b,zs in segs:
        (x0,y0,z0,r0),(x1,y1,z1,r1)=a,b
        vx,vy=x1-x0,y1-y0; L2=vx*vx+vy*vy+1e-6
        bx0,bx1=int(max(0,min(x0,x1)-max(r0,r1)-2)),int(min(W,max(x0,x1)+max(r0,r1)+2))
        by0,by1=int(max(0,min(y0,y1)-max(r0,r1)-2)),int(min(H,max(y0,y1)+max(r0,r1)+2))
        if bx1<=bx0 or by1<=by0: continue
        X=xx[by0:by1,bx0:bx1]; Y=yy[by0:by1,bx0:bx1]
        t=np.clip(((X-x0)*vx+(Y-y0)*vy)/L2,0,1)
        d=np.hypot(X-(x0+vx*t),Y-(y0+vy*t)); r=r0+(r1-r0)*t; zc=z0+(z1-z0)*t
        h=np.where(d<r,zc+np.sqrt(np.clip(r*r-d*d,0,None))*zs,base)
        Zs=Z[by0:by1,bx0:bx1]; m=np.maximum(Zs,h)
        Z[by0:by1,bx0:bx1]=m+k*np.log1p(np.exp(-np.abs(Zs-h)/k))*(np.minimum(Zs,h)>base/2)
    return Z

def normals(z,s=2.0):
    zb=fl.blur(z,s); gy,gx=np.gradient(zb)
    n=np.dstack([-gx,-gy,np.ones_like(zb)]); return n/np.linalg.norm(n,axis=2,keepdims=True)

def hatch(dark,ang,per,seed,wob=3.0,lw=0.5):
    """pen hatching: ink where the local line profile is thinner than the darkness asks. dark in [0,1]."""
    a=math.radians(ang); u=(xx*math.cos(a)+yy*math.sin(a))
    u=u+anoise(H,W,40,40,seed)*wob+anoise(H,W,3,3,seed+1)*0.35
    ph=np.abs(((u/per)%1.0)-0.5)*2          # 0 at line centre, 1 between lines
    brk=anoise(H,W,30,4,seed+2)              # pen lifts
    return (ph<np.clip(dark*lw*2,0,1)*(brk>-1.6))

def stipple(dark,seed,size=1.0):
    r=np.random.default_rng(seed).random((H,W)).astype(np.float32)
    d=r<np.clip(dark,0,1)**1.5*0.35
    if size>1.0: d=fl.blur(d.astype(np.float32),size*0.5)>0.18
    return d

def rough(ink,s=1.0,amp=0.10,seed=1):
    """ragged printed edge: blur + noise + rethreshold"""
    return (fl.blur(ink.astype(np.float32),s)+grain(H,W,seed,0.7)*amp)>0.5

def finish(ink,name,accent=None,paper_tex=True,seed=9):
    """ink bool + optional accent [(mask,rgb)] -> PNG with faint paper tooth and ink density wobble"""
    rgb=np.where(ink[...,None],INK,PAPER).astype(np.float32)
    if paper_tex:
        t=anoise(H,W,1.2,1.2,seed)*3.0+anoise(H,W,60,8,seed+1)*2.5
        rgb=rgb+np.where(ink[...,None],t[...,None]*0.4,t[...,None])
    for m,c in (accent or []):
        rgb=np.where(m[...,None],np.array(c,np.float32)+(anoise(H,W,2,2,seed+3)*4)[...,None],rgb)
    Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).save(os.path.join(HERE,name+".png")); print("saved",name)

def erode(m,k):
    o=m.copy()
    for _ in range(k): o=o&np.roll(o,1,0)&np.roll(o,-1,0)&np.roll(o,1,1)&np.roll(o,-1,1)
    return o
def dilate(m,k):
    o=m.copy()
    for _ in range(k): o=o|np.roll(o,1,0)|np.roll(o,-1,0)|np.roll(o,1,1)|np.roll(o,-1,1)
    return o

# ---- faces: facelib2 height field, re-lit with one hard key, rendered grey via SVG, then pasted ----
def face_grey(F,overlay,L,name,hard=(0.16,0.30),amb=0.0):
    tone,cs=fl.tone_image(F,L=L,amb=amb,hard=hard,cast=1.0,ao=2.0,rim=0.0,fill=0.0)
    b64=fl.png_b64(fl.head_png(F,tone)); p=F.p; piv=p['pivot'] or (p['cx'],p['chin']+70)
    rot=f'rotate({-p["tilt"]} {piv[0]} {piv[1]})'
    inner=(f'<rect width="{F.W}" height="{F.H}" fill="#000"/>'
           f'<image x="0" y="0" width="{F.W}" height="{F.H}" xlink:href="data:image/png;base64,{b64}"/><g transform="{rot}">{overlay}</g>')
    return fl.render_svg(inner,F.W,F.H,name)
def place(arr,scale,rot,cx,cy,src_c,fill=0.0):
    """affine-place a small float image into the canvas: src point src_c lands on (cx,cy), scaled & rotated (deg)"""
    im=Image.fromarray(arr.astype(np.float32),'F')
    a=math.radians(rot); c,s=math.cos(a),math.sin(a)
    # inverse map: canvas (X,Y) -> src (x,y)
    A=c/scale; B=s/scale; D=-s/scale; E_=c/scale
    C=src_c[0]-(A*cx+B*cy); F_=src_c[1]-(D*cx+E_*cy)
    out=im.transform((W,H),Image.AFFINE,(A,B,C,D,E_,F_),resample=Image.BICUBIC,fillcolor=fill)
    return np.asarray(out,np.float32)
def place_pt(p,scale,rot,cx,cy,src_c):
    a=math.radians(rot); c,s=math.cos(a),math.sin(a); dx,dy=(p[0]-src_c[0])*scale,(p[1]-src_c[1])*scale
    return (cx+dx*c-dy*s, cy+dx*s+dy*c)

def make_contact_H(cols=4,tw=480,pad=16,lab=30):
    """art/haunt/contact_H.png: every H0x_*.png present (H01-H08), labelled, in a grid."""
    import glob
    from PIL import ImageFont
    fs=sorted(f for f in glob.glob(os.path.join(HERE,"H0[1-8]_*.png")))
    th=int(tw*9/16); rows=(len(fs)+cols-1)//cols
    c=Image.new("RGB",(pad+cols*(tw+pad),pad+rows*(th+lab+pad)),(150,148,142)); d=ImageDraw.Draw(c)
    try: fnt=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",17)
    except Exception: fnt=None
    for i,f in enumerate(fs):
        x=pad+(i%cols)*(tw+pad); y=pad+(i//cols)*(th+lab+pad)
        c.paste(Image.open(f).convert("RGB").resize((tw,th),Image.LANCZOS),(x,y+lab))
        d.text((x,y+5),os.path.basename(f)[:-4],fill=(13,12,11),font=fnt)
    c.save(os.path.join(HERE,"contact_H.png")); print("contact_H",len(fs))

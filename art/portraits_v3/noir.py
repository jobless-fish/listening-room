# Family N (noir mask): reuses the v2 height-field faces, re-lit with one hard key light,
# cut to pure ink/paper, white rim on the shadow side, and colour ONLY in the irises.
import sys,os,runpy,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); V2=os.path.join(HERE,"..","portraits_v2")
sys.path.insert(0,V2)
import numpy as np
from PIL import Image
import facelib2 as fl
INK=np.array([13,12,11],np.float32); PAPER=np.array([239,233,216],np.float32)
ACCENT={"rose_press_pass":(200,32,42),"lily_school_photo":(96,150,214),"helen_1976_courier":(222,190,40),
        "pete_lund_byline":(70,160,90),"walter_kemp_obit":(90,130,210),"richard_marlow":(150,170,190),"dana_ortiz_id":(232,110,30)}
CFG={}  # per-portrait overrides: thr, key light
def noise(H,W,seed,s,amp):
    r=np.random.default_rng(seed).standard_normal((H,W)).astype(np.float32)
    n=fl.blur(r,s); return n/ (n.std()+1e-6)*amp
def erode(m,k):
    o=m.copy()
    for _ in range(k):
        o=np.minimum.reduce([o,np.roll(o,1,0),np.roll(o,-1,0),np.roll(o,1,1),np.roll(o,-1,1)])
    return o
def noir_finish(name,F,overlay,W,H,bg=None,bg_extra="",tone_kw=None,fault=None,gain=None,bias=None,out_dir=HERE,under="",after=""):
    c=CFG.get(name,{}); kw=dict(tone_kw or {})
    L=c.get("L",kw.get("L",(-0.78,-0.42,0.55)))   # v1 look (chosen): each portrait keeps its own key light
    tone,cs=fl.tone_image(F,L=L,amb=0.0,hard=c.get("hard",(0.16,0.30)),cast=1.0,ao=2.0,rim=0.0,fill=0.0)
    b64=fl.png_b64(fl.head_png(F,tone)); p=F.p; piv=p['pivot'] or (p['cx'],p['chin']+70)
    rot=f'rotate({-p["tilt"]} {piv[0]} {piv[1]})'
    inner=(f'<rect width="{W}" height="{H}" fill="#000"/><g transform="{rot}">{under}</g>'
           f'<image x="0" y="0" width="{W}" height="{H}" xlink:href="data:image/png;base64,{b64}"/><g transform="{rot}">{overlay}</g>{after}')
    a=fl.render_svg(inner,W,H,name+"_noir")
    import zlib; h=zlib.crc32(name.encode())%997
    a=a+noise(H,W,h,1.2,0.05)+noise(H,W,h+1,6,0.06)          # ragged brush edges
    ink=(a<c.get("thr",0.47)).astype(np.float32)
    below=(np.mgrid[0:H,0:W][0]>p['chin']+c.get("body_dy",18))
    ink=np.where(below,(a<c.get("thr_body",0.80)).astype(np.float32),ink)   # clothes: mostly black, only hot highlights
    ink=fl.blur(ink,1.3)>0.5                                              # melt speckle into brush shapes
    # rim light: thin paper line on the shadow-side edge of head/body mask
    m=(F.m>0.35).astype(np.float32); edge=m-erode(m,3)
    gx=np.gradient(fl.blur(m,2))[1]
    rim=(edge>0.5)&(gx<-0.01)&(np.random.default_rng(h).random((H,W))>0.08)
    ink[rim]=False
    out=np.where(ink[...,None],INK,PAPER)
    # colour only in the irises
    col=np.array(ACCENT.get(name,(200,40,40)),np.float32)
    yy,xx=np.mgrid[0:H,0:W]
    for e in p['eyes']:
        D=dict(gx=0,gy=0,up=11,ir=14,pu=0.5); D.update(e)
        ex,ey=fl.rotpts([(D['x']+D['gx'],D['y']+D['gy']-D['up']*0.1)],p['tilt'],piv)[0]
        d=np.hypot(xx-ex,yy-ey); ring=(d<D['ir']*0.98)&(d>D['ir']*D['pu']*1.05)&ink&(a>0.12)
        out[ring]=col
    Image.fromarray(out.astype(np.uint8)).save(f"{out_dir}/{name}.png"); print("saved",name)
def slashes(ink,m,p,H,W,seed):
    """white tapered fold strokes cut into black clothing; denser toward the key light (left)"""
    from PIL import ImageDraw
    rnd=random.Random(seed); im=Image.new("L",(W*2,H*2),0); d=ImageDraw.Draw(im)
    y0=p['chin']+30; cx=p['cx']
    for _ in range(170):
        x=rnd.uniform(0,W); y=rnd.uniform(y0,H)
        if not m[int(min(H-1,y)),int(min(W-1,x))]>0.5: continue
        lit=1/(1+math.exp((x-cx+40)/55))
        if rnd.random()>0.15+0.85*lit: continue
        ang=math.radians(rnd.gauss(100 if x<cx else 70,14)); ln=rnd.uniform(25,95); w0=rnd.uniform(2,7)
        pts=[]
        for k in range(9):
            t=k/8; bx=x+math.cos(ang)*ln*t+math.sin(t*3)*rnd.uniform(-4,4); by=y+math.sin(ang)*ln*t
            pts.append((bx,by,w0*(1-t)**0.8*math.sin(min(1,t*4+0.2)*math.pi/2)))
        for (a_,b_) in zip(pts,pts[1:]):
            d.line([(a_[0]*2,a_[1]*2),(b_[0]*2,b_[1]*2)],fill=255,width=max(1,int(a_[2]*2)))
    sl=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255>0.5
    return ink&~sl
fl.finish=noir_finish
if __name__=="__main__":
    names=sys.argv[1:] or list(ACCENT)
    for n in names:
        sys.modules.pop("facelib2",None); sys.modules["facelib2"]=fl
        runpy.run_path(os.path.join(V2,n+".py"),run_name="__main__")

# Family photo in the noir-mask look: hard-lit heads, ink/paper threshold, iris colour for the two girls only.
# The boy (Jace) is turned away: no eyes, no colour.
import sys,os,runpy,math,zlib
HERE=os.path.dirname(os.path.abspath(__file__)); V2=os.path.join(HERE,"..","portraits_v2"); sys.path.insert(0,V2)
import numpy as np; from PIL import Image
import facelib2 as fl
_tone=fl.tone_image
fl.tone_image=lambda F,**kw: _tone(F,L=(-0.78,-0.40,0.50),amb=0.0,hard=(0.16,0.30),cast=1.0,ao=2.0,rim=0.0,fill=0.0)
sys.modules["facelib2"]=fl
G=runpy.run_path(os.path.join(V2,"family_photo.py"),run_name="family_noir_build")
W,H=G["W"],G["H"]
svg=''.join(G["sc"]).replace('fill="url(#sky)"','fill="#f2f2f2"').replace('fill="url(#wat)"','fill="#080808"').replace('fill="url(#pl)"','fill="#121212"')
svg=svg.replace('fill="#3a3a3a" filter="url(#b1)"','fill="#050505" filter="url(#b1)"')
a=fl.render_svg(svg,W,H,"family_noir")
yy,xx=np.mgrid[0:H,0:W]; sx,sy=170,64
a=a+0.30*np.exp(-((xx-sx)**2+(yy-sy)**2)/(2*170**2))
def noise(s,amp,seed):
    r=np.random.default_rng(seed).standard_normal((H,W)).astype(np.float32); n=fl.blur(r,s); return n/(n.std()+1e-6)*amp
a=a+noise(1.2,0.04,11)+noise(6,0.03,12)
ink=fl.blur((a<0.50).astype(np.float32),1.3)>0.5
INK=np.array([13,12,11]);PAPER=np.array([239,233,216])
out=np.where(ink[...,None],INK,PAPER).astype(np.float32)
def T(pt,x,y,s,rot,grot,gc):
    px,py=(pt[0]-280)*s,(pt[1]-545)*s; r=math.radians(rot)
    px,py=px*math.cos(r)-py*math.sin(r)+x, px*math.sin(r)+py*math.cos(r)+y
    r=math.radians(grot); dx,dy=px-gc[0],py-gc[1]
    return dx*math.cos(r)-dy*math.sin(r)+gc[0], dx*math.sin(r)+dy*math.cos(r)+gc[1]
for E,(x,y,s,rot,grot,gc),col in ((G["EA"],(600,734-362,0.2,-6,3,(600,734)),(200,32,42)),
                                  (G["EB"],(338,672-262,0.17,5,-3.5,(338,672)),(96,150,214))):
    for e in E:
        cx,cy=T((e['x'],e['y']+1),x,y,s,rot,grot,gc)
        d=np.hypot(xx-cx,yy-cy); out[(d<2.6)]=col
Image.fromarray(out.astype(np.uint8)).save(os.path.join(HERE,"family_photo.png")); print("ok")

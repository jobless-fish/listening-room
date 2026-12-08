# Family P: photocopied 1-bit object studies (props, inventory, evidence).
# Objects are modelled as signed-distance solids, ray-marched, lit with one key light + a studio
# environment (chrome = hard black/white reflection bands), then cut to ink/paper with ragged edges.
import numpy as np, math, os, sys
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
INK=np.array([13,12,11],np.float32); PAPER=np.array([239,233,216],np.float32)
def rot(ax,ay,az):
    ax,ay,az=map(math.radians,(ax,ay,az))
    X=np.array([[1,0,0],[0,math.cos(ax),-math.sin(ax)],[0,math.sin(ax),math.cos(ax)]])
    Y=np.array([[math.cos(ay),0,math.sin(ay)],[0,1,0],[-math.sin(ay),0,math.cos(ay)]])
    Z=np.array([[math.cos(az),-math.sin(az),0],[math.sin(az),math.cos(az),0],[0,0,1]])
    return Z@Y@X
# --- SDF primitives (p: (...,3)) ---
def cyl(p,r,h):   # axis y
    d=np.stack([np.hypot(p[...,0],p[...,2])-r,np.abs(p[...,1])-h],-1)
    return np.minimum(np.maximum(d[...,0],d[...,1]),0)+np.linalg.norm(np.maximum(d,0),axis=-1)
def rbox(p,b,r):
    q=np.abs(p)-(np.array(b)-r); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def ell(p,r):
    r=np.array(r); k0=np.linalg.norm(p/r,axis=-1); k1=np.linalg.norm(p/(r*r),axis=-1); return k0*(k0-1)/(k1+1e-9)
def torus(p,R,r): q=np.stack([np.hypot(p[...,0],p[...,2])-R,p[...,1]],-1); return np.linalg.norm(q,axis=-1)-r
def smin(a,b,k): h=np.clip(0.5+0.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def tr(p,M,t): return (p-np.array(t))@M   # world -> local (M rotation local->world)
class Obj:
    def __init__(s,sdf,mat): s.sdf=sdf; s.mat=mat   # mat(p_local)->(kind, albedo)
def render(objs,W=900,H=700,cam_z=9.0,fov=0.9,seed=1,key=(-0.6,0.75,0.55),thr=0.52):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    u=(xx-W/2)/H*fov*2; v=-(yy-H/2)/H*fov*2
    ro=np.array([0,0,cam_z],np.float32); rd=np.stack([u,v,-np.full_like(u,3.0)],-1); rd/=np.linalg.norm(rd,axis=-1,keepdims=True)
    def scene(p):
        best=np.full(p.shape[:-1],1e9); idx=np.full(p.shape[:-1],-1)
        for i,o in enumerate(objs):
            d=o.sdf(p); m=d<best; best=np.where(m,d,best); idx=np.where(m,i,idx)
        return best,idx
    t=np.zeros((H,W),np.float32); hit=np.zeros((H,W),bool)
    for _ in range(140):
        p=ro+rd*t[...,None]; d,_=scene(p)
        hit|=d<0.002; t=np.where(hit,t,t+d*0.9); 
        if (t>40).all(): break
    hit&=t<30
    p=ro+rd*t[...,None]; _,idx=scene(p)
    e=0.004; n=np.zeros_like(p)
    for k in range(3):
        dv=np.zeros(3); dv[k]=e; n[...,k]=scene(p+dv)[0]-scene(p-dv)[0]
    n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    L=np.array(key,np.float32); L/=np.linalg.norm(L)
    dif=np.clip(n@L,0,1)
    r=rd-2*(rd*n).sum(-1,keepdims=True)*n
    env=0.5+0.5*np.tanh(np.sin(r[...,1]*5.5+1.2*r[...,0]+0.6)*6)        # studio strip lights -> hard bands
    env=np.where(r[...,1]>0.55,1.0,env)                               # big softbox overhead
    spec=np.clip((r*L).sum(-1),0,1)**28
    val=np.full((H,W),1.0,np.float32)
    # shadow on the paper: march toward the light from a ground plane behind the objects is skipped; use contact shade instead
    for i,o in enumerate(objs):
        m=hit&(idx==i)
        if not m.any(): continue
        kind,alb=o.mat(p[m],n[m])
        if kind=="chrome": c=0.12+0.88*env[m]*0.9+spec[m]
        elif kind=="plastic": c=alb*(0.08+0.92*dif[m])+0.9*spec[m]+0.25*env[m]*(1-np.abs(n[m][...,2]))*0
        else: c=alb*(0.05+0.95*dif[m]**0.8)+0.6*spec[m]
        val[m]=c
    rng=np.random.default_rng(seed)
    def blur(a,s):
        H_,W_=a.shape; A=np.fft.rfft2(a); fy=np.fft.fftfreq(H_)[:,None]; fx=np.fft.rfftfreq(W_)[None,:]
        return np.fft.irfft2(A*np.exp(-2*(math.pi*s)**2*(fx**2+fy**2)),(H_,W_))
    noise=blur(rng.standard_normal((H,W)),1.0)*0.10+blur(rng.standard_normal((H,W)),5)*0.12
    ink=(val+noise<thr)&hit
    ink|=hit&(blur(hit.astype(float),1.2)<0.5)    # dark silhouette edge where it meets paper
    ink=blur(ink.astype(float),0.8)>0.5
    speck=rng.random((H,W)); ink[(speck<0.010)&ink]=False; ink[(speck>0.9993)]=True   # copier toner dust
    return np.where(ink[...,None],INK,PAPER).astype(np.uint8)
# ---------------- objects ----------------
def cartridge(pos,rx,ry,rz,stamp=True):
    M=rot(rx,ry,rz)
    def sdf(P):
        p=tr(P,M,pos)
        case=cyl(p-np.array([0,-0.35,0]),0.62,1.05)
        groove=torus(p-np.array([0,-1.18,0]),0.64,0.09)
        rim=cyl(p-np.array([0,-1.38,0]),0.64,0.08)
        tip=ell(p-np.array([0,0.7,0]),(0.6,1.05,0.6)); tip=np.maximum(tip,-(p[...,1]-0.65))
        return np.minimum(np.maximum(np.minimum(case,tip),-groove),rim)
    return Obj(sdf,lambda p,n:("chrome",1.0))
def lighter(pos,rx,ry,rz):
    M=rot(rx,ry,rz)
    def sdf(P):
        p=tr(P,M,pos)
        body=rbox(p-np.array([0,-0.5,0]),(0.62,1.9,0.32),0.28)
        hood=rbox(p-np.array([0.05,1.62,0]),(0.6,0.38,0.33),0.12)
        wheel=cyl((p-np.array([-0.15,2.15,0]))[...,[1,0,2]]*np.array([1,1,1]),0.24,0.2)
        wheel=np.maximum(cyl(np.stack([p[...,0]+0.15,p[...,2],p[...,1]-2.15],-1),0.26,0.22), -0.02+0.02*np.sin(np.arctan2(p[...,1]-2.15,p[...,0]+0.15)*28))
        return np.minimum(np.minimum(body,hood),wheel)
    def mat(p,n):
        q=(p-np.array(pos))@M
        top=q[...,1]>1.2
        return ("plastic",np.where(top,0.95,0.55))
    def mat2(p,n):
        q=(p-np.array(pos))@M
        return ("chrome",1.0) if False else ("plastic",np.where(q[...,1]>1.22,1.0,0.55))
    o=Obj(sdf,None)
    def m(p,n):
        q=(p-np.array(pos))@M; top=q[...,1]>1.22
        c=np.where(top,1.0,0.6)
        return ("plastic",c)
    o.mat=m; return o
def pill_bottle(pos,rx,ry,rz):
    M=rot(rx,ry,rz)
    def sdf(P):
        p=tr(P,M,pos)
        body=cyl(p,0.9,1.25)-0.06
        cap=cyl(p-np.array([0,1.5,0]),1.0,0.32)-0.04+0.015*np.sin(np.arctan2(p[...,2],p[...,0])*60)*(np.abs(p[...,1]-1.5)<0.3)
        return smin(body,cap,0.05)
    def m(p,n):
        q=(p-np.array(pos))@M; ang=np.arctan2(q[...,2],q[...,0])
        label=(q[...,1]>-0.75)&(q[...,1]<0.75)&(np.abs(ang-1.3)<1.25)
        lines=label&(((q[...,1]*7)%1)<0.28)&(((ang*9)%1)<0.85)&(q[...,1]<0.45)
        c=np.where(label,1.0,0.42); c=np.where(lines,0.05,c)
        c=np.where(q[...,1]>1.15,0.95,c)
        return ("plastic",c)
    return Obj(sdf,m)
def push_pin(pos,rx,ry,rz):
    M=rot(rx,ry,rz)
    def sdf(P):
        p=tr(P,M,pos)
        head=cyl(p-np.array([0,1.15,0]),0.75,0.12)-0.06
        r=0.30+0.18*np.clip((p[...,1]-0.2)/0.9,0,1)**2
        body=np.maximum(np.hypot(p[...,0],p[...,2])-r,np.abs(p[...,1]-0.62)-0.45)
        flange=cyl(p-np.array([0,0.12,0]),0.58,0.1)-0.05
        needle=np.maximum(np.hypot(p[...,0],p[...,2])-0.07*np.clip((p[...,1]+1.6)/1.6,0.05,1),np.abs(p[...,1]+0.75)-0.85)
        return np.minimum(np.minimum(smin(head,body,0.08),flange),needle)
    return Obj(sdf,lambda p,n:("chrome",1.0))
if __name__=="__main__":
    sets={"prop_cartridges":[cartridge((-1.0,0.6,0),18,-25,62),cartridge((1.0,-0.9,0.5),-12,30,-118)],
          "prop_lighter":[lighter((0,0,0),12,-28,-28)],
          "prop_pill_bottle":[pill_bottle((0,-0.2,0),18,-20,-16)],
          "prop_push_pin":[push_pin((0,0,0),8,20,-62)]}
    for name,objs in sets.items():
        Image.fromarray(render(objs,seed=len(name))).save(f"{HERE}/{name}.png"); print(name)
    ims=[Image.open(f"{HERE}/{n}.png").resize((450,350)) for n in sets]
    C=Image.new("RGB",(900,700)); [C.paste(im,((i%2)*450,(i//2)*350)) for i,im in enumerate(ims)]; C.save(f"{HERE}/contact.png")

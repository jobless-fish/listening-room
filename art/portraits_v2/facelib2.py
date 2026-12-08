# Volumetric stipple portrait lib (family B). Height field -> normals -> directional light + AO + cast shadow,
# SVG overlay for eyes/hair strands/etc, 1-bit Floyd-Steinberg finish with photo faults.
import numpy as np, subprocess, os, random, math, base64, io
from PIL import Image, ImageDraw, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__))
TMP="/tmp/claude-0/s/598756041726/scratchpad"; os.makedirs(TMP,exist_ok=True)
INK=np.array([13,12,11]);PAPER=np.array([239,233,216])
def g(v): v=int(max(0,min(255,v))); return "#%02x%02x%02x"%(v,v,v)
def blur(a,s):
    if s<=0.3: return a
    h,w=a.shape; ph,pw=h+int(6*s),w+int(6*s)
    A=np.fft.rfft2(a,(ph,pw)); fy=np.fft.fftfreq(ph)[:,None]; fx=np.fft.rfftfreq(pw)[None,:]
    k=np.exp(-2*(math.pi*s)**2*(fx**2+fy**2))
    r=np.fft.irfft2(A*k,(ph,pw)); return r[:h,:w].astype(np.float32)
def smoothstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def catmull(pts,n=14,closed=True):
    P=list(pts); m=len(P); out=[]
    rng=range(m) if closed else range(m-1)
    for i in rng:
        p0=P[(i-1)%m] if closed or i>0 else P[i]; p1=P[i]; p2=P[(i+1)%m]; p3=P[(i+2)%m] if closed or i+2<m else P[(i+1)%m]
        for k in range(n):
            t=k/n; t2=t*t; t3=t2*t
            out.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    return out
def spath(pts,closed=True):
    q=catmull(pts,closed=closed); return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in q)+(" Z" if closed else "")
class Field:
    def __init__(s,W,H):
        s.W,s.H=W,H; s.yy,s.xx=np.mgrid[0:H,0:W].astype(np.float32)
        s.z=np.zeros((H,W),np.float32); s.alb=np.ones((H,W),np.float32); s.m=np.zeros((H,W),np.float32)  # m=skin mask
    def gb(s,cx,cy,rx,ry,amp,rot=0):
        c,sn=math.cos(math.radians(rot)),math.sin(math.radians(rot)); r=max(rx,ry)*3.6
        x0,x1=int(max(0,cx-r)),int(min(s.W,cx+r+1)); y0,y1=int(max(0,cy-r)),int(min(s.H,cy+r+1))
        out=np.zeros((s.H,s.W),np.float32)
        if x1<=x0 or y1<=y0: return out
        x=s.xx[y0:y1,x0:x1]-cx; y=s.yy[y0:y1,x0:x1]-cy; u=(x*c+y*sn)/rx; v=(-x*sn+y*c)/ry
        out[y0:y1,x0:x1]=amp*np.exp(-(u*u+v*v)); return out
    def poly_mask(s,pts,smooth=True,aa=1.0):
        q=catmull(pts) if smooth else pts
        im=Image.new("L",(s.W*2,s.H*2),0); ImageDraw.Draw(im).polygon([(x*2,y*2) for x,y in q],fill=255)
        im=im.resize((s.W,s.H),Image.LANCZOS); return np.asarray(im,np.float32)/255
def head_profile(F,levels,top,chin,cx,cap_t=0.16,cap_c=0.09,sm=7):
    ys=np.arange(F.H); L=[l[0] for l in levels]
    wl=np.interp(ys,L,[l[1] for l in levels]); wr=np.interp(ys,L,[l[2] for l in levels]); dx=np.interp(ys,L,[l[3] if len(l)>3 else 0 for l in levels])
    hh=chin-top
    for w in (wl,wr):
        pass
    t=np.clip((ys-top)/(cap_t*hh),0,1); capt=np.sqrt(1-(1-t)**2)
    c=np.clip((chin-ys)/(cap_c*hh),0,1); capc=np.sqrt(1-(1-c)**2)
    f=np.where((ys<top)|(ys>chin),0,capt*capc)
    wl=blur(np.tile((wl*f)[:,None],(1,3)),sm)[:,0] if False else np.convolve(np.pad(wl*f,30,mode='edge'),np.ones(15)/15,'same')[30:-30]
    wr=np.convolve(np.pad(wr*f,30,mode='edge'),np.ones(15)/15,'same')[30:-30]
    dx=np.convolve(np.pad(dx,30,mode='edge'),np.ones(15)/15,'same')[30:-30]
    return wl,wr,dx
def dome(F,wl,wr,dx,cx,top,chin,depth,vpow=0.5):
    X=F.xx-cx-dx[:,None]
    u=np.where(X<0,X/np.maximum(wl[:,None],1),X/np.maximum(wr[:,None],1))
    inside=(np.abs(u)<1)&((wl[:,None]+wr[:,None])>2)
    z=np.sqrt(np.clip(1-u*u,0,1))
    ys=np.arange(F.H)[:,None]; hh=chin-top
    vt=np.clip((ys-top)/(0.5*hh),0,1)**0.35; vc=np.clip((chin-ys)/(0.22*hh),0,1)**0.4
    z=z*depth*np.minimum(1,np.maximum(vt,0.0)*1.0)*np.minimum(1,vc*1.25)
    # inside mask with soft edge
    edge=np.clip((1-np.abs(u))*np.minimum(wl[:,None],wr[:,None]) if False else (1-np.abs(u))*np.where(X<0,wl[:,None],wr[:,None]),0,1.5)/1.5
    m=np.where(inside,np.clip(edge*1.5,0,1),0).astype(np.float32)
    m=np.where((ys<top)|(ys>chin),0,m)
    return z.astype(np.float32),m
def cast_shadow(z,L,steps=70,ss=2.0):
    lx,ly,lz=L; n2=math.hypot(lx,ly); dx,dy,rise=lx/n2,ly/n2,lz/n2
    H,W=z.shape; yy,xx=np.mgrid[0:H,0:W]; sh=np.zeros_like(z)
    for k in range(1,steps):
        d=k*ss; xs=np.clip((xx+dx*d).astype(int),0,W-1); ys=np.clip((yy+dy*d).astype(int),0,H-1)
        sh=np.maximum(sh,z[ys,xs]-(z+rise*d))
    return np.clip(sh/5.0,0,1)
def shade(F,L=(-0.78,-0.42,0.55),amb=0.17,hard=(-0.08,0.85),cast=0.62,ao=1.3,rim=0.10,fill=0.20):
    z=F.z; zb=blur(z,1.7)
    gy,gx=np.gradient(zb); n=np.dstack([-gx,-gy,np.ones_like(zb)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    l=np.array(L,np.float32); l/=np.linalg.norm(l)
    dif=np.clip(n@l,0,1)
    lit=smoothstep(hard[0],hard[1],dif)
    cs=cast_shadow(zb,L)
    aoo=np.clip((blur(zb,9)-zb)*0.10*ao,0,0.9)+np.clip((blur(zb,3)-zb)*0.12*ao,0,0.6)
    # fill from the right (weak), rim from right-back
    r=np.clip(n@np.array([0.9,-0.1,0.35],np.float32),0,1)
    t=amb+(1-amb)*lit
    t=t*(1-cast*cs)*(1-np.clip(aoo,0,0.9))+fill*r*(1-cs*0.5)+rim*np.clip(r**3,0,1)
    return np.clip(t,0,1),cs
def png_b64(arr_rgba):
    b=io.BytesIO(); Image.fromarray(arr_rgba).save(b,"PNG"); return base64.b64encode(b.getvalue()).decode()
# ---- SVG helpers ----
def strands(rootpts,tippts,n,hi,lo,seed=1,w=(0.8,2.2),bend=14,lightx=None,op=(0.35,0.9),jit=5,flt=None):
    rnd=random.Random(seed); R=catmull(rootpts,6,closed=False); T=catmull(tippts,6,closed=False); o=[]
    def at(P,t): 
        k=min(len(P)-1,max(0,t*(len(P)-1))); i=int(k); j=min(len(P)-1,i+1); f=k-i; return (P[i][0]*(1-f)+P[j][0]*f,P[i][1]*(1-f)+P[j][1]*f)
    for _ in range(n):
        t=rnd.random(); a=at(R,t); b=at(T,min(1,max(0,t+rnd.uniform(-0.05,0.05))))
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; dx,dy=b[0]-a[0],b[1]-a[1]; ln=math.hypot(dx,dy)+1e-6; nx,ny=-dy/ln,dx/ln
        bd=rnd.uniform(-bend,bend); cx_,cy_=mx+nx*bd+rnd.uniform(-jit,jit),my+ny*bd+rnd.uniform(-jit,jit)
        px,py=(mx,my)
        bright=rnd.random()<0.42
        if lightx is not None:
            pl=1/(1+math.exp((px-lightx)/40)); bright=rnd.random()<0.12+0.65*pl
        col=hi if bright else lo
        o.append(f'<path d="M{a[0]+rnd.uniform(-jit,jit):.1f},{a[1]:.1f} Q{cx_:.1f},{cy_:.1f} {b[0]+rnd.uniform(-jit,jit):.1f},{b[1]:.1f}" stroke="{g(col+rnd.uniform(-14,14))}" stroke-width="{rnd.uniform(*w):.2f}" opacity="{rnd.uniform(*op):.2f}"/>')
    return f'<g fill="none" stroke-linecap="round"'+(f' filter="url(#{flt})"' if flt else '')+'>'+''.join(o)+'</g>'
def lines(items,col=0,flt="b2"):
    # items: (pts, width, opacity) open smooth curves
    return f'<g fill="none" stroke-linecap="round" stroke="{g(col)}" filter="url(#{flt})">'+''.join(f'<path d="{spath(p,False)}" stroke-width="{w}" opacity="{op}"/>' for p,w,op in items)+'</g>'
def eye(e,s,light=-1):
    """e: x,y,w,up,lo,tilt,ir,gx,gy,lid,bag,crease,lash,sq ; s=-1 viewer-left eye (outer corner left), +1 right"""
    D=dict(x=0,y=0,w=34,up=11,lo=6,tilt=3,ir=14,gx=0,gy=0,lid=0.2,bag=0.3,crease=1,lash=1.0,pu=0.5,tone=214,irv=96,hl=1.0)
    D.update(e); x,y,w=D['x'],D['y'],D['w']; up=D['up']*(1-0.35*D['lid']); lo=D['lo']; t=D['tilt']
    ox,oy=x+s*w,y-t; ix,iy=x-s*w,y+t*0.35
    top=f"M{ix:.1f},{iy:.1f} C{x-s*w*0.5:.1f},{y-up*1.7-t*0.2:.1f} {x+s*w*0.5:.1f},{y-up*1.6-t*0.6:.1f} {ox:.1f},{oy:.1f}"
    shape=top+f" C{x+s*w*0.4:.1f},{y+lo*1.5:.1f} {x-s*w*0.4:.1f},{y+lo*1.5:.1f} {ix:.1f},{iy:.1f}Z"
    uid=f"e{int(x)}{int(y)}"
    gx,gy=D['gx'],D['gy']; ir=D['ir']; ic=(x+gx,y+gy-up*0.1)
    o=[f'<clipPath id="{uid}"><path d="{shape}"/></clipPath>']
    o.append(f'<g clip-path="url(#{uid})"><rect x="{x-w-4}" y="{y-up*3}" width="{2*w+8}" height="{up*3+lo*3}" fill="{g(D["tone"])}"/>')
    o.append(f'<radialGradient id="{uid}g"><stop offset="0" stop-color="{g(D["irv"]*1.5)}"/><stop offset=".55" stop-color="{g(D["irv"])}"/><stop offset=".92" stop-color="{g(D["irv"]*0.35)}"/><stop offset="1" stop-color="#050505"/></radialGradient>')
    o.append(f'<circle cx="{ic[0]:.1f}" cy="{ic[1]:.1f}" r="{ir:.1f}" fill="url(#{uid}g)"/>')
    rnd=random.Random(int(x*7+y))
    for k in range(26):
        a=rnd.uniform(0,6.28); r0=ir*D['pu']*1.15; r1=ir*rnd.uniform(0.75,0.95)
        o.append(f'<path d="M{ic[0]+math.cos(a)*r0:.1f},{ic[1]+math.sin(a)*r0:.1f} L{ic[0]+math.cos(a)*r1:.1f},{ic[1]+math.sin(a)*r1:.1f}" stroke="{g(D["irv"]*(1.9 if k%2 else 0.4))}" stroke-width="0.8" opacity=".6"/>')
    o.append(f'<circle cx="{ic[0]:.1f}" cy="{ic[1]:.1f}" r="{ir*D["pu"]:.1f}" fill="#000"/>')
    if D['hl']:
        o.append(f'<ellipse cx="{ic[0]-light*0+ -ir*0.38:.1f}" cy="{ic[1]-ir*0.38:.1f}" rx="{ir*0.26:.1f}" ry="{ir*0.22:.1f}" fill="#fff" opacity=".95"/><circle cx="{ic[0]+ir*0.4:.1f}" cy="{ic[1]+ir*0.45:.1f}" r="{ir*0.1:.1f}" fill="#fff" opacity=".55"/>')
    # lid shadow over eyeball (upper lid casts dark band), corners dark
    o.append(f'<filter id="{uid}f"><feGaussianBlur stdDeviation="2.2"/></filter>')
    o.append(f'<g filter="url(#{uid}f)"><rect x="{x-w-6}" y="{y-up*3.2}" width="{2*w+12}" height="{up*1.55+D["lid"]*up*0.9:.1f}" fill="#000" opacity=".8"/><circle cx="{ix}" cy="{iy}" r="{w*0.28:.1f}" fill="#000" opacity=".45"/><circle cx="{ox}" cy="{oy}" r="{w*0.22:.1f}" fill="#000" opacity=".5"/></g></g>')
    o.append(f'<path d="{top}" stroke="#000" stroke-width="{4.2*D["lash"]:.1f}" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{x+s*w*0.1:.1f},{y-up*1.55-t*0.4:.1f} C{x+s*w*0.5:.1f},{y-up*1.5-t*0.7:.1f} {ox+s*3:.1f},{oy-1:.1f} {ox+s*8:.1f},{oy-3-D["lash"]*3:.1f}" stroke="#000" stroke-width="{3.4*D["lash"]:.1f}" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{ix:.1f},{iy:.1f} C{x-s*w*0.4:.1f},{y+lo*1.6:.1f} {x+s*w*0.4:.1f},{y+lo*1.6:.1f} {ox:.1f},{oy:.1f}" stroke="#000" stroke-width="1.8" fill="none" opacity=".62"/>')
    cr=D['crease']
    if cr: o.append(f'<path d="M{ix+s*-1:.1f},{iy-up*0.7:.1f} C{x-s*w*0.4:.1f},{y-up*2.9-D["lid"]*3:.1f} {x+s*w*0.5:.1f},{y-up*2.9-t*0.6:.1f} {ox+s*5:.1f},{oy-up*0.5:.1f}" stroke="#000" stroke-width="{2.2*cr:.1f}" fill="none" opacity="{0.55*min(cr,1.3):.2f}" stroke-linecap="round"/>')
    if D['bag']>0:
        b=D['bag']
        o.append(f'<path d="M{ix:.1f},{iy+lo*1.5+3:.1f} Q{x:.1f},{y+lo*1.5+9+b*8:.1f} {ox+s*3:.1f},{oy+lo+5:.1f}" stroke="#000" stroke-width="{1.5+b*1.5:.1f}" fill="none" opacity="{0.2+b*0.35:.2f}" filter="url(#b2)"/>')
        o.append(f'<path d="M{ix+s*-3:.1f},{iy+lo*2+14+b*5:.1f} Q{x:.1f},{y+lo*1.5+19+b*10:.1f} {ox:.1f},{oy+lo+14+b*4:.1f}" stroke="#000" stroke-width="1.4" fill="none" opacity="{0.12+b*0.28:.2f}" filter="url(#b2)"/>')
    return ''.join(o)
def brow(x0,y0,x1,y1,arch,thick,seed=1,col=30,n=70,tilt_in=0):
    """hair-stroke brow from inner (x0,y0) to outer (x1,y1)"""
    rnd=random.Random(seed); o=[]
    for _ in range(n):
        t=rnd.random(); bx=x0+(x1-x0)*t; by=y0+(y1-y0)*t-math.sin(t*math.pi*0.9)*arch
        th=thick*(1-0.55*t)*(0.75+0.5*math.sin(t*math.pi))*rnd.uniform(0.2,1)
        yy=by+rnd.uniform(-1,1)*thick*0.5*(1-0.3*t)
        dx=(x1-x0)*0.12; ang=(1 if x1>x0 else -1)
        o.append(f'<path d="M{bx:.1f},{yy+thick*0.3:.1f} q{dx*0.5:.1f},{-thick*0.35-(1-t)*tilt_in:.1f} {dx:.1f},{-thick*0.1-t*2:.1f}" stroke="{g(col+rnd.uniform(-10,30))}" stroke-width="{rnd.uniform(1.1,2.3):.1f}" opacity="{rnd.uniform(0.6,1):.2f}"/>')
    return '<g fill="none" stroke-linecap="round">'+''.join(o)+'</g>'
def mouth(cx,y,w,lt,yl,yr,upl=1.0,teeth=None,vals=(40,125),hlx=-1,seed=3):
    """cx center, y line, w half width, lt lip thickness; yl,yr corner y offsets (asym); teeth: None or dict(gap=pos)"""
    xl,xr=cx-w,cx+w; ml=y+(yl+yr)/4
    o=[]
    up=f"M{xl},{y+yl} Q{xl+w*0.45},{ml-lt*0.9*upl-1} {cx-w*0.14},{ml-lt*upl} Q{cx},{ml-lt*upl*0.55} {cx+w*0.14},{ml-lt*upl} Q{xr-w*0.45},{ml-lt*0.9*upl-1} {xr},{y+yr}"
    lo=f"M{xr},{y+yr} Q{cx+w*0.5},{ml+lt*2.1} {cx},{ml+lt*2.0} Q{cx-w*0.5},{ml+lt*2.1} {xl},{y+yl}"
    if teeth:
        o.append(f'<path d="{lo} Q{cx},{ml+lt*0.3} {xl},{y+yl}Z" fill="{g(vals[1]*0.9)}"/>')
        top=ml-lt*0.2
        o.append(f'<path d="{up} Q{cx},{ml+lt*(0.5+teeth.get("open",1)*1.6)} {xl},{y+yl}Z" fill="#050505"/>')
        o.append(f'<clipPath id="tc"><path d="{up} Q{cx},{ml+lt*(0.5+teeth.get("open",1)*1.6)} {xl},{y+yl}Z"/></clipPath><g clip-path="url(#tc)"><rect x="{xl+w*0.15}" y="{ml-lt*0.8}" width="{w*1.7}" height="{lt*2.6}" fill="{g(teeth.get("tone",206))}"/>')
        for k in range(-3,4):
            o.append(f'<path d="M{cx+k*w*0.2:.1f},{ml-lt*0.8} v{lt*2.6}" stroke="#000" stroke-width="1.4" opacity=".55"/>')
        gp=teeth.get('gap')
        if gp is not None: o.append(f'<rect x="{cx+gp*w-w*0.09:.1f}" y="{ml-lt*0.9}" width="{w*0.16:.1f}" height="{lt*2.0}" fill="#050505"/>')
        o.append('</g>')
    else:
        o.append(f'<path d="{up} L{xl},{y+yl}Z" fill="{g(vals[0])}"/>')
        o.append(f'<path d="{lo} Q{cx},{ml+lt*0.3} {xl},{y+yl}Z" fill="{g(vals[1])}"/>')
        o.append(f'<ellipse cx="{cx+hlx*w*0.25}" cy="{ml+lt*1.15}" rx="{w*0.32}" ry="{lt*0.28}" fill="#fff" opacity=".6" filter="url(#b2)"/>')
    o.append(f'<path d="M{xl},{y+yl} Q{cx-w*0.5},{ml+1} {cx},{ml+0.5} Q{cx+w*0.5},{ml+1.5} {xr},{y+yr}" stroke="#000" stroke-width="2.7" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{xl-3},{y+yl-2} q-5,-2 -6,-8 M{xr+3},{y+yr-2} q5,-2 6,-8" stroke="#000" stroke-width="2" fill="none" opacity=".45"/>')
    return '<g filter="url(#b1)">'+''.join(o)+'</g>'
def glasses(cxs,ys,rx,ry,t=5,shape='rr',r=14,col=24,bridge=18,arm=(0,0),glare=1.0,seed=2,tint=0.12):
    """cxs: (xl,xr), ys: (yl,yr) lens centres"""
    o=[]
    for k,(x,y) in enumerate(zip(cxs,ys)):
        geo=(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"' if shape=='round' else f'<rect x="{x-rx}" y="{y-ry}" width="{2*rx}" height="{2*ry}" rx="{r}"')
        o.append(f'{geo} fill="#fff" fill-opacity="{tint}" stroke="{g(col)}" stroke-width="{t}"/>')
        o.append(f'<path d="M{x-rx*0.78:.1f},{y-ry*0.62:.1f} L{x-rx*0.22:.1f},{y-ry*0.74:.1f} L{x-rx*0.55:.1f},{y+ry*0.55:.1f} L{x-rx*0.82:.1f},{y+ry*0.32:.1f}Z" fill="#fff" opacity="{0.55*glare:.2f}" filter="url(#b2)"/>')
        o.append(f'<ellipse cx="{x+rx*0.35:.1f}" cy="{y+ry*0.2:.1f}" rx="{rx*0.14:.1f}" ry="{ry*0.5:.1f}" fill="#fff" opacity="{0.35*glare:.2f}" transform="rotate(25 {x} {y})" filter="url(#b2)"/>')
        o.append(f'<ellipse cx="{x+3}" cy="{y+ry+t+5}" rx="{rx*0.9}" ry="5" fill="#000" opacity=".28" filter="url(#b4)"/>')
    o.append(f'<path d="M{cxs[0]+rx},{ys[0]-ry*0.3} Q{(cxs[0]+cxs[1])/2},{(ys[0]+ys[1])/2-ry*0.7-bridge*0.3} {cxs[1]-rx},{ys[1]-ry*0.3}" stroke="{g(col)}" stroke-width="{t*0.9}" fill="none"/>')
    o.append(f'<path d="M{cxs[0]-rx},{ys[0]-ry*0.2} l-{40+arm[0]},-2 M{cxs[1]+rx},{ys[1]-ry*0.2} l{40+arm[1]},-2" stroke="{g(col)}" stroke-width="{t*0.8}" fill="none"/>')
    return ''.join(o)
SVG_DEFS=''.join(f'<filter id="b{n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{s}"/></filter>' for n,s in (("1",0.7),("2",1.6),("3",3),("4",5),("6",9),("10",16)))
def render_svg(inner,W,H,name,bg_png=None):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{SVG_DEFS}</defs>{inner}</svg>'
    sp=f"{TMP}/{name}.svg"; gp=f"{TMP}/{name}_gray.png"; open(sp,"w").write(svg)
    subprocess.run(["node",os.path.join(HERE,"..","render_clip.js"),sp,gp,str(W),str(H)],check=True,cwd=os.path.join(HERE,".."))
    return np.asarray(Image.open(gp).convert("L"),np.float32)/255
def photo_faults(a,seed=1,vig=0.55,edge_blur=1.8,crease=None,grain=0.03,flash=None):
    H,W=a.shape; rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:H,0:W]; r=np.hypot((xx-W/2)/(W*0.62),(yy-H/2)/(H*0.62))
    bl=blur(a,edge_blur*2.2); wgt=np.clip((r-0.55)/0.5,0,1)[...]; a=a*(1-wgt)+bl*wgt
    a=a*(1-vig*np.clip((r-0.5)/0.7,0,1)**1.6)
    if crease:
        (x0,y0,x1,y1)=crease; d=((xx-x0)*(y1-y0)-(yy-y0)*(x1-x0))/math.hypot(x1-x0,y1-y0)
        a=a+0.5*np.exp(-((d-1.2)/0.8)**2)-0.45*np.exp(-((d+0.6)/1.0)**2)
        a=a*(1-0.07*smoothstep(-2,40,d)*(abs(d)<60))
    if flash:
        for (fx,fy,fr,fa) in flash:
            a=a+fa*np.exp(-(((xx-fx)**2+(yy-fy)**2)/(2*fr*fr)))
    a=a+rng.normal(0,grain,a.shape)
    return np.clip(a,0,1)
def fs_dither(a,out,gain=1.3,bias=0.5,seed=3):
    rng=np.random.default_rng(seed); im=np.clip((a-0.5)*gain+bias+rng.normal(0,0.012,a.shape),0,1).astype(np.float64)
    h,w=im.shape
    for y in range(h):
        row=im[y]; nxt=im[y+1] if y+1<h else None
        for x in range(w):
            o=row[x]; n=1.0 if o>0.5 else 0.0; row[x]=n; e=o-n
            if x+1<w: row[x+1]+=e*0.4375
            if nxt is not None:
                if x>0: nxt[x-1]+=e*0.1875
                nxt[x]+=e*0.3125
                if x+1<w: nxt[x+1]+=e*0.0625
    rgb=np.where(im[...,None]>0.5,PAPER,INK).astype(np.uint8); Image.fromarray(rgb).save(out); return rgb
# ---------------- face height field ----------------
FD=dict(cx=280,top=150,chin=480,depth=105,tilt=0,pivot=None,brow_y=(262,258),eye_y=300,nose_y=380,nose_dx=3,nose_w=22,nose_h=26,nose_len=1.0,
  mouth_y=425,mw=44,age=0.0,cheek=0.5,jowl=0.0,sock=1.0,brow_amp=1.0,cheekbone=1.0,lip=1.0,chin_amp=1.0,neck=(58,0),neck_depth=46,skin=0.90,
  ears=dict(y=330,h=64,w=17,out=8,l=1.0,r=0.9,dy=(0,5)),jaw_amp=0.0,fold=0.0,eyes=None,seed=1,forehead=1.0,temple=0.0,muscle=0.0,mouth_dy=(0,0),underlip=1.0,philt=1.0,adam=0.0)
def build_face(W,H,p):
    q=dict(FD); q.update(p); p=q; F=Field(W,H); cx=p['cx']; E=p['eyes']; rnd=random.Random(p['seed'])
    wl,wr,dx=head_profile(F,p['levels'],p['top'],p['chin'],cx)
    z,m=dome(F,wl,wr,dx,cx,p['top'],p['chin'],p['depth'])
    gb=F.gb; a=p['age']
    ey=[E[0]['y'],E[1]['y']]; ex=[E[0]['x'],E[1]['x']]
    add=np.zeros_like(z)
    # brow ridge, sockets, bags
    for k,s in enumerate((-1,1)):
        e=E[k]; by=p['brow_y'][k]
        add+=gb(e['x']+s*8,by,e['w']*1.55,13,13*p['brow_amp'],rot=s*(-8))
        add-=gb(e['x'],e['y']-2,e['w']*1.15,e['up']*1.9+7,15*p['sock'])
        add+=gb(e['x'],e['y']+e['lo']*2+20,e['w']*1.0,9,(5+10*e.get('bag',0.3))*0.6)   # bag puff
        add-=gb(e['x'],e['y']+e['lo']*2+9,e['w']*1.05,4.5,6+14*e.get('bag',0.3))        # groove under
        add+=gb(e['x']+s*e['w']*1.7,e['y']+55,40,26,10*p['cheekbone'],rot=-s*18)      # cheekbone
        add-=gb(e['x']+s*e['w']*1.3,e['y']+110,32,48,(4+16*p['cheek']*(0.3+a))*1.0)       # cheek hollow
        add-=gb(e['x']+s*e['w']*2.3,e['y']-20,20,50,10*p['temple'])                    # temple
    # forehead bulge
    add+=gb(cx,p['top']+(E[0]['y']-p['top'])*0.45,p['levels'][2][1]*0.8,(E[0]['y']-p['top'])*0.35,8*p['forehead'])
    # nose
    ny=p['nose_y']; nx=cx+p['nose_dx']; ey0=(ey[0]+ey[1])/2
    nl=p['nose_len']
    for t in np.linspace(0,1,9):
        yy=ey0+10+(ny-ey0-14)*t; xx=cx+(nx-cx)*t**1.5
        add+=gb(xx,yy,9+13*t*p['nose_w']/22,(ny-ey0)/8*1.3,(3+p['nose_h']*0.9*t**1.3))
    add+=gb(nx,ny-6,p['nose_w']*0.62,12,p['nose_h']*0.55)   # tip
    for s in(-1,1):
        add+=gb(nx+s*p['nose_w']*0.95,ny-1,p['nose_w']*0.55,11,p['nose_h']*0.38,rot=s*20)  # alae
        add-=gb(nx+s*p['nose_w']*0.45,ny+7,5.5,3.5,14)       # nostril
        add-=gb(nx+s*p['nose_w']*1.55,ny-6,5,16,5+8*a,rot=s*-14) # alar crease
    add-=gb(nx,ny+14,p['nose_w']*0.8,5,5)
    # philtrum + mouth
    my=p['mouth_y']; mw=p['mw']; ml,mr=p['mouth_dy']
    add+=gb(cx,ny+(my-ny)*0.5,15,(my-ny)*0.45,-4*p['philt'])
    for s in(-1,1): add+=gb(cx+s*8,ny+(my-ny)*0.45,3.5,(my-ny)*0.4,5*p['philt'])
    lip=p['lip']
    add+=gb(cx,my-8,mw*0.8,6,9*lip)+gb(cx,my+11,mw*0.7,9,13*lip)    # upper & lower lip
    add-=gb(cx,my+0.5,mw*0.95,2.2,12)                                   # mouth groove
    add-=gb(cx,my+30,mw*0.7,6,9*p['underlip'])                          # under lip groove
    add+=gb(cx,p['chin']-34,34*p['chin_amp']**0.5,26,13*p['chin_amp'])
    add-=gb(cx-mw,my+ml,5,5,10)-0; add-=gb(cx+mw,my+mr,5,5,10)
    for k,s in enumerate((-1,1)):
        yc=(ml,mr)[k]
        # nasolabial fold
        for t in np.linspace(0,1,6):
            xx=nx+s*(p['nose_w']*1.5+ (mw*1.2-p['nose_w']*1.5)*t**1.2); yy=ny-2+(my-ny+10)*t
            add-=gb(xx,yy,6+3*t,12,(3+9*(p['fold']+a*0.6))*(1-0.3*t))
        # jowl + marionette
        add+=gb(cx+s*(p['levels'][-3][1 if s<0 else 2]*0.78),p['chin']-52,34,32,22*p['jowl'])
        add-=gb(cx+s*(mw*1.05),my+36,5,22,(6+14*a)*(1+p['jowl']))
        add+=gb(cx+s*(mw*1.2),my+12+yc,17,17,6)                     # cheek roll by mouth corner
        # jaw line / masseter
        add+=gb(cx+s*(p['levels'][-4][1 if s<0 else 2]*0.8),my-4,26,38,12*p['muscle'])
    add+=gb(cx,p['chin']-8,60,10,-6*p['jaw_amp'])
    # forehead wrinkles (grooves)
    for i in range(int(a*5)):
        yy=p['top']+(E[0]['y']-p['top'])*(0.5+0.11*i)+rnd.uniform(-3,3)
        add-=gb(cx+rnd.uniform(-8,8),yy,p['levels'][2][1]*0.55,2.2,3.5*a)
    # crow's feet + eye corner lines
    for k,s in enumerate((-1,1)):
        e=E[k]
        for j in range(int(1+a*3)):
            add-=gb(e['x']+s*(e['w']+14+j*3),e['y']-4+j*9,15,2,3*a,rot=s*(25-j*20)*-1)
    z=z+add*np.minimum(1,m*3)
    # ears
    em=np.zeros_like(z); ez=np.zeros_like(z); ec=p['ears']
    if ec:
        for k,s in enumerate((-1,1)):
            hx=cx+dx[int(ec['y'])]+(-wl[int(ec['y'])] if s<0 else wr[int(ec['y'])])*0.98; ex_=hx+s*ec['out']; ey_=ec['y']+ec['dy'][k]
            sc=(ec['l'],ec['r'])[k]
            blob=gb(ex_,ey_,ec['w']*sc,ec['h']*0.5*sc,1,rot=s*-8); 
            body=np.clip(blob*3,0,1)
            ez=np.maximum(ez,body*(30*sc))+gb(ex_,ey_,ec['w']*0.75*sc,ec['h']*0.42*sc,0.0)
            ez=ez+body*(gb(ex_+s*3,ey_+4,ec['w']*0.5*sc,ec['h']*0.34*sc,-12,rot=s*-8)+gb(ex_-s*ec['w']*0.4*sc,ey_-4,3,ec['h']*0.28*sc,-6)) 
            ez=ez+body*gb(ex_,ey_+ec['h']*0.42*sc,ec['w']*0.5,8,10)  # lobe
            em=np.maximum(em,body)
    # neck
    nk=p['neck'][0]; nyt=p['chin']-70; ncx=cx+p['neck'][1]
    nu=(F.xx-ncx)/(nk*(1+0.12*np.clip((F.yy-nyt)/200,0,1))); nm=((np.abs(nu)<1)&(F.yy>nyt)).astype(np.float32)
    nz=np.sqrt(np.clip(1-nu**2,0,1))*p['neck_depth']
    # sterno muscles / throat groove & age cords
    nz+=gb(ncx,p['chin']+60,8,50,-6)+gb(ncx-nk*0.45,p['chin']+80,14,52,7*(0.3+a))+gb(ncx+nk*0.45,p['chin']+80,14,52,7*(0.3+a))
    nz+=gb(ncx,p['chin']+40,16,12,-6*(1)) + gb(ncx,p['chin']+30,7,10,p['adam']*10)
    nz*=nm
    Z=np.maximum(np.maximum(z,ez*em),nz); Mk=np.maximum(np.maximum(m,em),nm)
    # rotate (tilt) around pivot
    piv=p['pivot'] or (cx,p['chin']+70)
    if p['tilt']:
        def rot(a_): 
            im=Image.fromarray(a_.astype(np.float32),mode='F'); return np.asarray(im.rotate(p['tilt'],resample=Image.BICUBIC,center=piv),np.float32)
        Z=rot(Z); Mk=rot(Mk)
    F.z=Z; F.m=np.clip(Mk,0,1); F.alb=np.where(F.m>0.02,p['skin'],1.0).astype(np.float32)
    F.p=p; return F
def add_poly(F,pts,h,blur_s=6,alb=0.2,mode='max',smooth=True,albmask=True):
    mk=F.poly_mask(pts,smooth); bm=blur(mk,blur_s)
    zz=(np.sqrt(np.clip(bm*1.6,0,1)) if blur_s>2.5 else np.clip(bm*1.3,0,1))*h
    zz=zz*(mk>0.01)
    if mode=='max':
        win=(zz>F.z)&(mk>0.5); F.z=np.where(win,zz,F.z); w=win.astype(np.float32)
    elif mode=='add':
        F.z=F.z+zz*(mk>0.3); w=(mk>0.5).astype(np.float32)
    else:
        F.z=np.where(mk>0.5,zz,F.z); w=(mk>0.5).astype(np.float32)
    if albmask: F.alb=F.alb*(1-w)+alb*w
    F.m=np.maximum(F.m,mk*(w if mode=='max' else 1))
    return mk
def tone_image(F,**kw):
    t,cs=shade(F,**kw); tone=np.clip(t*F.alb*1.0,0,1)
    return tone,cs
def head_png(F,tone,bg_cast=None):
    a=(np.clip(F.m*1.0,0,1)*255).astype(np.uint8); L=(np.clip(tone,0,1)*255).astype(np.uint8)
    return np.dstack([L,L,L,a])
def rotpts(pts,tilt,piv):
    c,s=math.cos(math.radians(tilt)),math.sin(math.radians(tilt)); out=[]
    for x,y in pts:
        dx,dy=x-piv[0],y-piv[1]; out.append((piv[0]+dx*c+dy*s,piv[1]-dx*s+dy*c))
    return out
def finish(name,F,overlay,W,H,bg=(0.80,0.58),bg_extra="",tone_kw=None,fault=None,gain=1.3,bias=0.5,out_dir=HERE,under="",after=""):
    tone,cs=tone_image(F,**(tone_kw or {}))
    rgba=head_png(F,tone); b64=png_b64(rgba)
    p=F.p; piv=p['pivot'] or (p['cx'],p['chin']+70)
    inner=(f'<defs><linearGradient id="bgg" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="{g(bg[0]*255)}"/><stop offset="1" stop-color="{g(bg[1]*255)}"/></linearGradient></defs>'
           f'<rect width="{W}" height="{H}" fill="url(#bgg)"/>{bg_extra}'
           f'<g transform="rotate({-p["tilt"]} {piv[0]} {piv[1]})">{under}</g>'
           f'<image x="0" y="0" width="{W}" height="{H}" xlink:href="data:image/png;base64,{b64}"/>'
           f'<g transform="rotate({-p["tilt"]} {piv[0]} {piv[1]})">{overlay}</g>{after}')
    a=render_svg(inner,W,H,name)
    a=a*(1-0.30*blur(cs,5)*(1-np.clip(F.m*1.2,0,1)))
    f=dict(vig=0.5,edge_blur=1.6,crease=None,grain=0.025,flash=None,seed=hash(name)%97); f.update(fault or {})
    a=photo_faults(a,**f)
    Image.fromarray((a*255).astype(np.uint8)).save(f"{TMP}/{name}_final_gray.png")
    return fs_dither(a,f"{out_dir}/{name}.png",gain=gain,bias=bias)

def ridge(F,pts,rx,ry,amp,step=5,mode_add=True):
    """add elongated bumps along a smooth path (hair locks / folds), oriented along tangent"""
    q=catmull(pts,10,closed=False); acc=np.zeros_like(F.z); last=None
    for i in range(0,len(q)-1):
        x,y=q[i]; x2,y2=q[i+1]
        if last is not None and math.hypot(x-last[0],y-last[1])<step: continue
        last=(x,y); ang=math.degrees(math.atan2(y2-y,x2-x))
        acc+=F.gb(x,y,rx,ry,amp,rot=ang)
    return acc
def curls(F,region,n,r,amp,seed=1,zone=None):
    mk=F.poly_mask(region); ys,xs=np.nonzero(mk>0.5); rnd=random.Random(seed); acc=np.zeros_like(F.z)
    for _ in range(n):
        k=rnd.randrange(len(xs)); rr=r*rnd.uniform(0.7,1.3)
        acc+=F.gb(xs[k],ys[k],rr,rr,amp*rnd.uniform(0.6,1.2))
    return acc*(mk>0.3)

def render_rgba(inner,W,H,name):
    b=render_svg(f'<rect width="{W}" height="{H}" fill="#000"/>'+inner,W,H,name+"_k")
    w=render_svg(f'<rect width="{W}" height="{H}" fill="#fff"/>'+inner,W,H,name+"_w")
    al=np.clip(1-(w-b),0,1); col=np.where(al>0.02,b/np.maximum(al,0.02),0).clip(0,1)
    return np.dstack([(col*255).astype(np.uint8)]*3+[(al*255).astype(np.uint8)])

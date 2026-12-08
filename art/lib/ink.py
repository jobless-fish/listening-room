"""Shared helpers for the ink style (family A, spot-black graphic ink).
Usage:  from ink import *   (run with PYTHONPATH=art/lib)
  s = Scene("hall", accent="#e0bf2a")           # accent colour is chosen per scene
  s.bg.append(...); s.mid.append(...); s.props.append(...); s.fg.append(...)
  s.save("art/scenes/hall")                     # writes <dir>/scene.svg ; then run render_layers.js
Layers: bg (opaque), mid, props (clickable objects, one element group per hotspot id if you can), fg.
Canvas: 1056x792 viewBox (the game view is 960x720; art is rendered 2x by the renderer).
"""
import random, math, os
W,H=1056,792
INK="#0d0c0b"; PAPER="#efe9d8"
f=lambda v:f"{v:.1f}"
pts=lambda p:" ".join(f"{f(x)},{f(y)}" for x,y in p)
class Scene:
    def __init__(self,name,accent="#e0bf2a",vp=(530,350),seed=1):
        self.name=name; self.ACC=accent; self.VP=vp
        self.bg=[];self.mid=[];self.props=[];self.fg=[];self.defs=[];self.n=0
        random.seed(seed)
    # perspective: y at x2 on a wall line through (x1,y1) converging to the vanishing point
    def wy(self,x1,y1,x2): return self.VP[1]+(y1-self.VP[1])*(self.VP[0]-x2)/(self.VP[0]-x1)
    def wq(self,x1,x2,yt,yb): return [(x1,yt),(x2,self.wy(x1,yt,x2)),(x2,self.wy(x1,yb,x2)),(x1,yb)]
    def clip(self,poly):
        self.n+=1; c=f"c{self.n}"; self.defs.append(f'<clipPath id="{c}"><polygon points="{pts(poly)}"/></clipPath>'); return c
    def P(self,poly,fill,sw=0,stroke=INK,op=1,filt="ink"):
        s=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
        return f'<polygon points="{pts(poly)}" fill="{fill}" fill-opacity="{op}"{s} filter="url(#{filt})"/>'
    def L(self,a,b,w=2,col=INK,op=1,filt="ink"):
        return f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" filter="url(#{filt})"/>'
    def path(self,d,fill="none",sw=2,stroke=INK,op=1,filt="ink"):
        return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" filter="url(#{filt})"/>'
    def ell(self,cx,cy,rx,ry,fill,sw=0,stroke=INK,op=1,filt="ink"):
        s=f' stroke="{stroke}" stroke-width="{sw}"' if sw else ''
        return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" fill-opacity="{op}"{s} filter="url(#{filt})"/>'
    def rad_lines(self,poly,cnt,col,w=1.2,op=.9,r0=(40,900),ln=(40,220)):
        c=self.clip(poly); out=[]
        for _ in range(cnt):
            a=random.uniform(0,6.283); r=random.uniform(*r0); l=random.uniform(*ln)
            p=(self.VP[0]+math.cos(a)*r,self.VP[1]+math.sin(a)*r); q=(self.VP[0]+math.cos(a)*(r+l),self.VP[1]+math.sin(a)*(r+l))
            out.append(f'M{f(p[0])},{f(p[1])}L{f(q[0])},{f(q[1])}')
        return f'<g clip-path="url(#{c})"><path d="{"".join(out)}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" fill="none" stroke-linecap="round"/></g>'
    def ang_lines(self,poly,ang,gap,col,w=1.2,op=.9,brk=.15):
        c=self.clip(poly); xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
        cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2; d=math.hypot(max(xs)-min(xs),max(ys)-min(ys))
        a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx; out=[]; t=-d/2
        while t<d/2:
            s=-d/2
            while s<d/2:
                ln=random.uniform(20,80)
                if random.random()>brk: out.append(f'M{f(cx+nx*t+dx*s)},{f(cy+ny*t+dy*s)}L{f(cx+nx*t+dx*(s+ln))},{f(cy+ny*t+dy*(s+ln))}')
                s+=ln+random.uniform(0,8)
            t+=gap*random.uniform(.7,1.4)
        return f'<g clip-path="url(#{c})"><path d="{"".join(out)}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" fill="none" stroke-linecap="round"/></g>'
    def dots(self,poly,gap=7,r=1.5,col=INK,ang=30,op=1):
        """halftone dot field clipped to poly"""
        c=self.clip(poly); xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; out=[]
        y=min(ys); row=0
        while y<max(ys)+gap:
            x=min(xs)-(gap/2 if row%2 else 0)
            while x<max(xs)+gap: out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}"/>'); x+=gap
            y+=gap*0.87; row+=1
        return f'<g clip-path="url(#{c})" fill="{col}" fill-opacity="{op}">{"".join(out)}</g>'
    def dust(self,n=60,box=(380,250,700,780)):
        o=[]
        for _ in range(n):
            x=random.uniform(box[0],box[2]); y=random.uniform(box[1],box[3])
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{random.uniform(.7,1.8):.1f}" fill="{PAPER}" fill-opacity="{random.uniform(.3,.8):.2f}"/>')
        return "".join(o)
    def grain(self,op=.3): return f'<rect width="{W}" height="{H}" fill="#fff" filter="url(#grain)" opacity="{op}"/>'
    def svg(self):
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 0.05  0 0 0 0 0.04  0 0 0 0 0.03  0 0 0 -2.2 1.2"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
{"".join(self.defs)}
</defs>
<g id="g-bg">{"".join(self.bg)}</g><g id="g-mid">{"".join(self.mid)}</g><g id="g-props">{"".join(self.props)}</g><g id="g-fg">{"".join(self.fg)}</g></svg>'''
    def save(self,outdir):
        os.makedirs(outdir,exist_ok=True)
        open(os.path.join(outdir,"scene.svg"),"w").write(self.svg())

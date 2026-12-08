"""Helpers for STYLE C cards (fine-line horror-manga ink, code drawn). Not shared with art/lib/ink.py."""
import random, math, os, subprocess
W,H=1056,792
INK="#0d0c0b"; PAPER="#f3efe3"
f=lambda v:f"{v:.1f}"
HERE=os.path.dirname(os.path.abspath(__file__))

def P(pts,close=True):
    return "M"+"L".join(f"{f(x)},{f(y)}" for x,y in pts)+("Z" if close else "")
def spline(pts,n=14):
    """Catmull-Rom through pts -> dense list"""
    p=[pts[0]]+list(pts)+[pts[-1]]; out=[]
    for i in range(1,len(p)-2):
        p0,p1,p2,p3=p[i-1],p[i],p[i+1],p[i+2]
        for k in range(n):
            t=k/n; t2=t*t; t3=t2*t
            out.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(pts[-1]); return out
def ribbon(pts,w0,w1,wf=None):
    """polygon around centreline pts with width tapering w0->w1; returns (poly,left,right)"""
    L=[];R=[];n=len(pts)
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)];b=pts[min(i+1,n-1)]
        dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1; nx,ny=-dy/d,dx/d
        t=i/(n-1); w=(wf(t) if wf else w0+(w1-w0)*t)/2
        L.append((x+nx*w,y+ny*w)); R.append((x-nx*w,y-ny*w))
    return L+R[::-1],L,R
def bbox(pts):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; return (min(xs),min(ys),max(xs),max(ys))
def ramp(x0,y0,x1,y1,lo=0.0,hi=1.0):
    dx,dy=x1-x0,y1-y0; L=dx*dx+dy*dy
    def g(x,y):
        t=((x-x0)*dx+(y-y0)*dy)/L; t=max(0,min(1,t)); return lo+(hi-lo)*t
    return g
def rad(cx,cy,r0,r1,lo=1.0,hi=0.0):
    def g(x,y):
        t=(math.hypot(x-cx,y-cy)-r0)/(r1-r0); t=max(0,min(1,t)); return lo+(hi-lo)*t
    return g

class Card:
    def __init__(s,name,bg="paper",acc="#e0bf2a",seed=1):
        s.name=name; s.dark=(bg=="ink"); s.bgc=INK if s.dark else PAPER
        s.lc=PAPER if s.dark else INK; s.acc=acc; s.defs=[]; s.el=[]; s.txt=[]; s.n=0
        random.seed(seed)
    def add(s,x): s.el.append(x)
    def cid(s,d):
        s.n+=1; i=f"k{s.n}"; s.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>'); return i
    # ---------- primitives
    def shape(s,d,fill="none",stroke=INK,sw=1.6,op=1,fop=1,dash=None):
        da=f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<path d="{d}" fill="{fill}" fill-opacity="{fop}" stroke="{stroke if sw else "none"}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linejoin="round" stroke-linecap="round"{da}/>')
    def poly(s,pts,**k): s.shape(P(pts),**k)
    def line(s,a,b,w=1.4,col=INK,op=1):
        s.add(f'<path d="M{f(a[0])},{f(a[1])}L{f(b[0])},{f(b[1])}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" fill="none"/>')
    def circ(s,cx,cy,r,fill="none",stroke=INK,sw=1.6,fop=1):
        s.shape(f"M{f(cx-r)},{f(cy)}a{f(r)},{f(r)} 0 1,0 {f(2*r)},0a{f(r)},{f(r)} 0 1,0 {f(-2*r)},0Z",fill,stroke,sw,fop=fop)
    def curve(s,pts,w=1.5,col=INK,op=1,n=10):
        d=spline(pts,n); s.shape(P(d,False),stroke=col,sw=w,op=op)
    # ---------- tone
    def hatch(s,d,bb,ang,gap,w=1.0,col=None,dens=None,jit=.35,seglen=(14,40),op=1):
        col=col or s.lc; c=s.cid(d); x0,y0,x1,y1=bb
        cx,cy=(x0+x1)/2,(y0+y1)/2; R=math.hypot(x1-x0,y1-y0)/2+4
        a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx
        buckets={0:[],1:[],2:[]}; t=-R
        while t<R:
            u=-R
            while u<R:
                ln=random.uniform(*seglen); m=u+ln/2
                mx,my=cx+nx*t+dx*m,cy+ny*t+dy*m
                if x0-20<mx<x1+20 and y0-20<my<y1+20:
                    p=1 if dens is None else dens(mx,my)
                    if random.random()<p:
                        j=random.uniform(-.6,.6)
                        ax,ay=cx+nx*t+dx*u,cy+ny*t+dy*u; bx,by=cx+nx*(t+j)+dx*(u+ln),cy+ny*(t+j)+dy*(u+ln)
                        buckets[random.randint(0,2)].append(f"M{f(ax)},{f(ay)}L{f(bx)},{f(by)}")
                u+=ln+random.uniform(0,5)
            t+=gap*random.uniform(1-jit,1+jit)
        o="".join(f'<path d="{"".join(v)}" stroke="{col}" stroke-width="{w*k:.2f}" stroke-opacity="{op}" fill="none" stroke-linecap="round"/>' for v,k in zip(buckets.values(),(.7,1,1.3)) if v)
        s.add(f'<g clip-path="url(#{c})">{o}</g>')
    def cross(s,d,bb,gap,w=.9,angs=(40,-40),dens=None,col=None,**k):
        for i,a in enumerate(angs): s.hatch(d,bb,a,gap,w,col,dens if i==0 else (lambda x,y,_d=dens:(_d(x,y)**1.8) if _d else 1),**k)
    def dots(s,d,bb,gap=7,r=2.4,ang=30,dens=None,col=None):
        col=col or s.lc; c=s.cid(d); x0,y0,x1,y1=bb; cx,cy=(x0+x1)/2,(y0+y1)/2; R=math.hypot(x1-x0,y1-y0)/2+gap
        a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx; o=[]
        i=int(-R/gap)
        while i*gap<R:
            j=int(-R/gap)
            while j*gap<R:
                u=j*gap+(gap/2 if i%2 else 0); t=i*gap*.87
                x,y=cx+dx*u+nx*t,cy+dy*u+ny*t
                if x0-gap<x<x1+gap and y0-gap<y<y1+gap:
                    k=1 if dens is None else dens(x,y)
                    if k>.05: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r*k:.2f}"/>')
                j+=1
            i+=1
        s.add(f'<g clip-path="url(#{c})" fill="{col}">{"".join(o)}</g>')
    def grain(s,n=900,col=None):
        col=col or s.lc; o=[]
        for _ in range(n):
            o.append(f'<circle cx="{f(random.uniform(0,W))}" cy="{f(random.uniform(0,H))}" r="{random.uniform(.4,1.1):.1f}" fill="{col}" fill-opacity="{random.uniform(.08,.3):.2f}"/>')
        s.add("".join(o))
    # ---------- eye (wide, reflective)
    def eye(s,cx,cy,w,h,acc=None,look=(0,0),iris_fill=None,lashes=True,rot=0,sw=1.8):
        acc=acc or s.acc; st=(f'<g transform="rotate({rot} {f(cx)} {f(cy)})">') ; s.add(st)
        up=f"M{f(cx-w/2)},{f(cy)}C{f(cx-w*.28)},{f(cy-h*1.35)} {f(cx+w*.28)},{f(cy-h*1.35)} {f(cx+w/2)},{f(cy)}"
        lo=f"C{f(cx+w*.28)},{f(cy+h*.95)} {f(cx-w*.28)},{f(cy+h*.95)} {f(cx-w/2)},{f(cy)}Z"
        al=up+lo; c=s.cid(al)
        s.shape(al,PAPER,INK,0)
        ir=h*1.0; ix,iy=cx+look[0],cy+look[1]-h*.05
        s.add(f'<g clip-path="url(#{c})">')
        s.circ(ix,iy,ir,iris_fill or acc,INK,sw*.9)
        for k in range(46):
            a=k/46*6.283+random.uniform(-.05,.05); r0=ir*random.uniform(.38,.5); r1=ir*random.uniform(.8,.97)
            s.line((ix+math.cos(a)*r0,iy+math.sin(a)*r0),(ix+math.cos(a)*r1,iy+math.sin(a)*r1),.9,INK,.75)
        s.circ(ix,iy,ir*.93,"none",INK,2.4)
        s.circ(ix,iy,ir*.42,INK,INK,1)
        # lid shadow hatch on top of eye
        top=f"M{f(cx-w/2)},{f(cy-h*1.6)}L{f(cx+w/2)},{f(cy-h*1.6)}L{f(cx+w/2)},{f(cy-h*.15)}C{f(cx+w*.28)},{f(cy-h*.55)} {f(cx-w*.28)},{f(cy-h*.55)} {f(cx-w/2)},{f(cy-h*.15)}Z"
        s.hatch(top,(cx-w/2,cy-h*1.6,cx+w/2,cy),70,3.2,1.1,INK,dens=ramp(0,cy-h*1.3,0,cy-h*.2,.35,1))
        s.add('</g>')
        s.shape(f"M{f(ix-ir*.5)},{f(iy-ir*.55)}a{f(ir*.26)},{f(ir*.36)} -30 1,0 {f(ir*.4)},{f(-ir*.1)}a{f(ir*.26)},{f(ir*.36)} -30 1,0 {f(-ir*.4)},{f(ir*.1)}Z",PAPER,"none",0)
        s.circ(ix+ir*.38,iy+ir*.42,ir*.1,PAPER,"none",0)
        s.circ(ix+ir*.12,iy-ir*.62,ir*.06,PAPER,"none",0)
        s.shape(al,"none",INK,sw)
        s.shape(up,"none",INK,sw*2.6)
        # crease and lashes
        s.shape(f"M{f(cx-w*.42)},{f(cy-h*.5)}C{f(cx-w*.22)},{f(cy-h*1.75)} {f(cx+w*.22)},{f(cy-h*1.75)} {f(cx+w*.46)},{f(cy-h*.35)}",stroke=INK,sw=sw*.8)
        if lashes:
            for k in range(7):
                t=.55+k*.07; x=cx+(t-.5)*w; y=cy-h*1.08*math.sin(3.14*t)**.8+h*.05
                s.line((x,y),(x+w*.05+k*2.5,y-h*.38-k*1.5),sw*.9)
        s.line((cx-w*.35,cy+h*.62),(cx+w*.3,cy+h*.68),.9,INK,.7); s.line((cx-w*.2,cy+h*.8),(cx+w*.1,cy+h*.83),.7,INK,.6)
        s.add('</g>')
    # ---------- text
    def text(s,x,y,t,size=34,anchor="middle",col=None,ls=3,wt="bold",fam="'FreeMono','Courier 10 Pitch','Liberation Mono',monospace",rot=0,op=1,rc=None):
        col=col or s.lc; rc=rc or (x,y)
        s.txt.append(f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-size="{size}" font-weight="{wt}" text-anchor="{anchor}" fill="{col}" fill-opacity="{op}" letter-spacing="{ls}" transform="rotate({rot} {f(rc[0])} {f(rc[1])})">{t}</text>')
    def svg(s):
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<filter id="wob" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4"/></filter>
<filter id="ripple" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.09" numOctaves="2" seed="5" result="r"/><feDisplacementMap in="SourceGraphic" in2="r" scale="26" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wob2"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.0"/></filter>
{"".join(s.defs)}
</defs>
<rect width="{W}" height="{H}" fill="{s.bgc}"/>
<g filter="url(#wob)">{"".join(s.el)}</g>
<g filter="url(#wob2)">{"".join(s.txt)}</g>
</svg>'''
    def save(s):
        sv=os.path.join(HERE,s.name+".svg"); png=os.path.join(HERE,s.name+".png")
        open(sv,"w").write(s.svg())
        subprocess.run(["node",os.path.join(HERE,"..","render_clip.js"),sv,png,str(W),str(H)],check=True,cwd=os.path.join(HERE,"..",".."))
        os.remove(sv)
        return png

def cassette(c,cx,cy,w=360,rot=0,label="TAPE 0",eye_acc=None,eye_left=True):
    """cassette in local coords centred cx,cy; returns nothing, draws into c. Right reel shows tape spool; left reel hub is an eye."""
    h=w*.63; x0,y0=cx-w/2,cy-h/2
    c.add(f'<g transform="rotate({rot} {f(cx)} {f(cy)})">')
    body=f"M{x0+12},{y0}L{x0+w-12},{y0}Q{x0+w},{y0} {x0+w},{y0+12}L{x0+w},{y0+h-12}Q{x0+w},{y0+h} {x0+w-12},{y0+h}L{x0+12},{y0+h}Q{x0},{y0+h} {x0},{y0+h-12}L{x0},{y0+12}Q{x0},{y0} {x0+12},{y0}Z"
    c.shape(body,PAPER,INK,3)
    bb=(x0,y0,x0+w,y0+h)
    c.hatch(body,bb,60,5,.8,INK,dens=ramp(x0,y0,x0+w,y0+h,0,.5))
    c.dots(body,bb,8,2.3,45,dens=ramp(x0+w*.2,y0,x0+w*.2,y0+h,0,.8))
    # label
    lx0,ly0,lx1,ly1=x0+w*.07,y0+h*.07,x0+w*.93,y0+h*.4
    c.shape(f"M{lx0},{ly0}L{lx1},{ly0}L{lx1},{ly1}L{lx0},{ly1}Z",PAPER,INK,2)
    c.line((lx0+8,ly0+h*.17),(lx1-8,ly0+h*.17),1,INK,.7); c.line((lx0+8,ly0+h*.1),(lx1-8,ly0+h*.1),1,INK,.5)
    c.text(lx0+14,ly1-9,label,w*.07,"start",INK,1,wt="bold",rot=0) if False else None
    c.txt.append(f'<g transform="rotate({rot} {f(cx)} {f(cy)})"><text x="{f(lx0+16)}" y="{f(ly1-12)}" font-family="FreeMono" font-size="{w*.075:.0f}" font-weight="bold" fill="{INK}" letter-spacing="3">{label}</text></g>')
    # window
    wx0,wy0,wx1,wy1=x0+w*.18,y0+h*.46,x0+w*.82,y0+h*.84
    win=f"M{wx0+h*.1},{wy0}L{wx1-h*.1},{wy0}Q{wx1},{wy0} {wx1},{wy0+h*.1}L{wx1},{wy1-h*.1}Q{wx1},{wy1} {wx1-h*.1},{wy1}L{wx0+h*.1},{wy1}Q{wx0},{wy1} {wx0},{wy1-h*.1}L{wx0},{wy0+h*.1}Q{wx0},{wy0} {wx0+h*.1},{wy0}Z"
    c.shape(win,INK,INK,2.4)
    rl=(wx0+(wx1-wx0)*.27,(wy0+wy1)/2); rr=(wx0+(wx1-wx0)*.73,(wy0+wy1)/2); R=(wy1-wy0)*.46
    c.circ(*rr,R*.85,PAPER,PAPER,1.5); c.circ(*rr,R*.4,INK,PAPER,2)
    for k in range(6):
        a=k*1.047; c.line((rr[0]+math.cos(a)*R*.4,rr[1]+math.sin(a)*R*.4),(rr[0]+math.cos(a)*R*.85,rr[1]+math.sin(a)*R*.85),1.4,INK)
    c.circ(*rr,R*.85,"none",INK,2)
    # left tape pack (dark) with an eye in the hub
    c.circ(*rl,R*1.1,"#2b2926",PAPER,1.6)
    for k in range(5): c.circ(*rl,R*(.5+k*.09),"none",PAPER,.6)
    c.eye(rl[0],rl[1],R*2.5,R*1.0,eye_acc or c.acc,look=(R*.05,0),lashes=False,sw=1.6)
    # screws + bottom trapezoid
    for sx in (x0+14,x0+w-14): 
        c.circ(sx,y0+14,5,PAPER,INK,1.5); c.line((sx-3,y0+14),(sx+3,y0+14),1.2); 
        c.circ(sx,y0+h-14,5,PAPER,INK,1.5)
    tz=f"M{x0+w*.2},{y0+h}L{x0+w*.26},{y0+h*.88}L{x0+w*.74},{y0+h*.88}L{x0+w*.8},{y0+h}"
    c.shape(tz,"none",INK,2)
    for k in range(4): c.circ(x0+w*(.34+k*.1),y0+h*.94,3,INK,INK,0)
    c.add('</g>')

def finger(c,pts,w0,w1,nail=False,fill=PAPER,shade_side=1,gap=3.5):
    """finger along pts (centreline, base->tip), rounded tip; contour + hatch on one side + knuckle creases"""
    ctr=spline(pts,12); poly,L,R=ribbon(ctr,w0,w1)
    tip=ctr[-1]; pr=ctr[-2]; a=math.atan2(tip[1]-pr[1],tip[0]-pr[0]); rr=w1/2
    cap=[(tip[0]+math.cos(a+k/10*math.pi-math.pi/2)*rr,tip[1]+math.sin(a+k/10*math.pi-math.pi/2)*rr) for k in range(11)]
    outline=L+cap[::-1]+R[::-1]
    d=P(outline); c.shape(d,fill,INK,2.2)
    bb=bbox(outline)
    side=L if shade_side>0 else R
    # shade band along shaded side
    band=[]; n=len(ctr)
    for i in range(n):
        o=side[i]; m=ctr[i]; band.append((o[0]*.45+m[0]*.55,o[1]*.45+m[1]*.55))
    bd=P(side+band[::-1])
    c.hatch(bd,bbox(side+band),60,gap,.9,INK,dens=lambda x,y:.85)
    c.cross(d,bb,gap*2.4,.7,angs=(-30,),dens=lambda x,y:.18)
    # knuckle creases
    for t in (.35,.62):
        i=int(t*(n-1)); a_,b_=L[i],R[i]; mx=(a_[0]+b_[0])/2;my=(a_[1]+b_[1])/2
        c.curve([(a_[0]*.8+mx*.2,a_[1]*.8+my*.2),(mx+3,my+2),(b_[0]*.8+mx*.2,b_[1]*.8+my*.2)],1.0,INK,.8,4)
    if nail:
        n0=ctr[-4]; c.curve([(n0[0]+math.cos(a+1.5)*rr*.55,n0[1]+math.sin(a+1.5)*rr*.55),(tip[0]-math.cos(a)*rr*.3,tip[1]-math.sin(a)*rr*.3),(n0[0]-math.cos(a+1.5)*rr*.55,n0[1]-math.sin(a+1.5)*rr*.55)],1.3,INK,1,5)
    return d

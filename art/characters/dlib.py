"""Family D helpers: flat black silhouette on flat field, white almond eyes. Run with python3 -I (add dir to sys.path)."""
import math, os, subprocess, random
W,H=1056,792
INK="#0d0c0b"
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(os.path.dirname(HERE))
f=lambda v:f"{v:.1f}"
def smooth(pts,closed=True,t=0.5):
    """Catmull-Rom -> cubic bezier path"""
    n=len(pts); d=f"M{f(pts[0][0])},{f(pts[0][1])}"
    rng=range(n if closed else n-1)
    for i in rng:
        p0=pts[(i-1)%n] if closed or i>0 else pts[0]
        p1=pts[i]; p2=pts[(i+1)%n]
        p3=pts[(i+2)%n] if closed or i+2<n else pts[-1]
        c1=(p1[0]+(p2[0]-p0[0])*t/3*2*0.5*1.0,p1[1]+(p2[1]-p0[1])*t/3*2*0.5*1.0)
        c2=(p2[0]-(p3[0]-p1[0])*t/3*2*0.5*1.0,p2[1]-(p3[1]-p1[1])*t/3*2*0.5*1.0)
        d+=f"C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d+("Z" if closed else "")
def poly(pts): return "M"+"L".join(f"{f(x)},{f(y)}" for x,y in pts)+"Z"
def sil(d): return f'<path d="{d}" fill="{INK}"/>'
def mirror(pts,cx=528): return [(2*cx-x,y) for x,y in pts][::-1]
_n=[0]
def eye(cx,cy,w,h,rot=0,px=0.0,py=0.0,pr=0.46,lid=0.0,lidtilt=0,droop=0.0,small=False):
    """white almond; pupil offset (px,py) in -1..1 of free room; lid=fraction of almond covered from top; closed if h<=0"""
    _n[0]+=1; i=_n[0]
    top=cy-h*0.5*(1+droop*0); 
    al=f"M{f(-w/2)},0Q0,{f(-h)} {f(w/2)},0Q0,{f(h)} {f(-w/2)},0Z"
    r=h*pr*(0.55 if small else 1)
    pxx=px*(w/2-r*0.9); pyy=py*(h/4)
    ly=-h/2+lid*h  # lid line y (local)
    clip=f'<clipPath id="e{i}"><path d="{al}"/></clipPath><clipPath id="l{i}"><polygon points="{-w},{f(ly-lidtilt)} {w},{f(ly+lidtilt)} {w},{h*2} {-w},{h*2}"/></clipPath>'
    body=(f'<g clip-path="url(#l{i})"><path d="{al}" fill="#f6f2e8"/>'
          f'<g clip-path="url(#e{i})"><circle cx="{f(pxx)}" cy="{f(pyy)}" r="{f(r)}" fill="{INK}"/>'
          f'<circle cx="{f(pxx+r*0.38)}" cy="{f(pyy-r*0.4)}" r="{f(max(r*0.26,2))}" fill="#fff"/></g></g>')
    return f'<defs>{clip}</defs><g transform="translate({f(cx)},{f(cy)}) rotate({rot})">{body}</g>'
def closed_eye(cx,cy,w,sag=10,rot=0,col="#f6f2e8"):
    """closed eye: thin white curved sliver (a smile-shaped lid line)"""
    return (f'<g transform="translate({f(cx)},{f(cy)}) rotate({rot})"><path d="M{f(-w/2)},0Q0,{sag*1.6} {f(w/2)},0Q0,{sag*0.55} {f(-w/2)},0Z" fill="{col}"/></g>')
def halftone(field,dark,cx=528,cy=400,rmax=11,gap=22):
    out=[]; row=0; y=-4
    while y<H+gap:
        x=-(gap/2 if row%2 else 0)
        while x<W+gap:
            d=math.hypot((x-cx)/1.15,(y-cy))/560
            r=rmax*max(0,min(1,(d-0.45)*1.9))
            if r>0.8: out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}"/>')
            x+=gap
        y+=gap*0.87; row+=1
    return f'<g fill="{dark}">{"".join(out)}</g>'
def svg(field,dark,body,eyes,dots=True,cx=528,cy=400):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2"/></filter></defs>'
            f'<rect width="{W}" height="{H}" fill="{field}"/>'
            +(halftone(field,dark,cx,cy) if dots else "")+
            f'<g filter="url(#rough)">{body}</g>{eyes}</svg>')
def render(svgtext,name):
    p=os.path.join(HERE,name+".svg"); open(p,"w").write(svgtext)
    subprocess.check_call(["node",os.path.join(ROOT,"art","render_clip.js"),p,os.path.join(HERE,name+".png"),str(W),str(H)])
    os.remove(p)

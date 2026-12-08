# Shared face builder for STYLE B stippled portraits. Local face space ~ 480x600, light from viewer's left.
import subprocess, numpy as np, random, os, sys
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
TMP="/tmp/claude-0/s/598756041726/scratchpad"; os.makedirs(TMP,exist_ok=True)
def g(v): v=int(max(0,min(255,v))); return "#%02x%02x%02x"%(v,v,v)
def smooth(pts,closed=True):
    n=len(pts); d=f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    rng=range(n) if closed else range(n-1)
    for i in rng:
        p0=pts[(i-1)%n] if closed or i>0 else pts[i]; p1=pts[i]; p2=pts[(i+1)%n]; p3=pts[(i+2)%n] if closed or i+2<n else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d+(" Z" if closed else "")
D=dict(id="f",cx=240,top=110,eye_y=290,nose_y=372,mouth_y=422,chin_y=502,hw=112,jw=88,cw=40,crown_w=66,
  skin=222,skin_dark=0.55,light=-1,tilt=0,asym=0.0,
  ew=36,eoh=13,etilt=5,espace=58,iris=15,iris_v=70,lid=0.0,squint=0.0,gx=0,gy=0,bags=0.3,lash=1.0,eye_open_r=1.0,
  brow_y=-34,brow_t=7,brow_ang=0.0,brow_arch=10,brow_gap=12,brow_v=20,brow_len=1.0,smirk=0,brow_r=0,
  nw=26,nlen=0.7,nostril=1.0,nbridge=0.5,
  mw=44,lt=8,smile=2,mouth_v=70,lip_up=0.9,mline=1.0,
  age=0.0,cheek=0.5,jawshade=0.5,neck=52,neckh=0.0,ears=True,
  hair="bob",hair_v=14,hair_extra={},wscale=1.28,glasses=None,mustache=None,clothes=None,nose_shape=0.0,stubble=0)
def P(**k):
    d=dict(D); d.update(k); return d
def face_svg(p,W=480,H=600,defs_only=False):
    p=dict(p)
    if not p.get('_ws'):
        ws=p['wscale']; p['_ws']=1
        for k in ('hw','jw','cw','crown_w','espace','ew','nw','mw','neck'): p[k]*=ws
        for k in ('iris','eoh','lt'): p[k]*=ws**0.75
    i=p['id']; cx=p['cx']; top=p['top']; ey=p['eye_y']; ny=p['nose_y']; my=p['mouth_y']; cy=p['chin_y']
    hw=p['hw']; jw=p['jw']; cw=p['cw']; cr=p['crown_w']; L=p['light']; S=p['skin']; sd=p['skin_dark']
    a=p['asym']; dtop=ey-top
    R=[(hw*0.40,top+0.012*dtop),(hw*0.74,ey-0.9*dtop),(hw*0.93,ey-0.62*dtop),(hw*0.99,ey-0.25*dtop),(hw,ey+0.45*(ny-ey)),(hw*0.975,ny+0.3*(my-ny)),(hw*0.55+jw*0.45,my+0.05*(cy-my)),(jw,my+0.38*(cy-my)),(jw*0.4+cw*0.6,cy-0.2*(cy-my)),(cw*1.05,cy-0.07*(cy-my)),(cw*0.45,cy-0.005*(cy-my))]
    pts=[(cx,top-1)]+[(cx+x*(1+a),y) for x,y in R]+[(cx,cy+2)]+[(cx-x*(1-a),y) for x,y in reversed(R)]
    facep=smooth(pts)
    jawy=my+0.4*(cy-my)
    o=[]; A=o.append
    # defs
    A(f'<defs><clipPath id="{i}c"><path d="{facep}"/></clipPath>')
    for n,s in (("3",1.5),("6",4),("10",8),("16",14),("26",24)):
        A(f'<filter id="{i}b{n}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{s}"/></filter>')
    A(f'<radialGradient id="{i}ir"><stop offset="0" stop-color="{g(p["iris_v"]*0.45)}"/><stop offset=".55" stop-color="{g(p["iris_v"])}"/><stop offset="1" stop-color="{g(p["iris_v"]*0.45)}"/></radialGradient>')
    A(f'<linearGradient id="{i}side" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="{0.0 if L<0 else sd}"/><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{sd if L<0 else 0.0}"/></linearGradient></defs>')
    A(f'<g transform="rotate({p["tilt"]} {cx} {cy-20})">')
    hairb,hairf=hair(p,facep)
    A(hairb)
    # neck
    nk=p['neck']; 
    A(f'<path d="M{cx-nk},{jawy-30} L{cx-nk*1.05},{H} L{cx+nk*1.05},{H} L{cx+nk},{jawy-30}Z" fill="{g(S-28)}"/>')
    A(f'<g clip-path="url(#{i}nc)"><clipPath id="{i}nc"><path d="M{cx-nk},{jawy-30} L{cx-nk*1.05},{H} L{cx+nk*1.05},{H} L{cx+nk},{jawy-30}Z"/></clipPath>'
      f'<ellipse cx="{cx}" cy="{cy+12}" rx="{nk*1.5}" ry="38" fill="#000" opacity=".62" filter="url(#{i}b10)"/>'
      f'<rect x="{cx+(nk*0.3 if L<0 else -nk*1.1)}" y="{jawy}" width="{nk*0.9}" height="300" fill="#000" opacity=".28" filter="url(#{i}b10)"/></g>')
    if p['clothes']: A(p['clothes'](p))
    # ears
    if p['ears']:
        for s in (-1,1):
            ex=cx+s*(hw*0.99+(a*hw*s)); 
            A(f'<ellipse cx="{ex+s*4:.0f}" cy="{ey+0.55*(ny-ey)}" rx="12" ry="{0.46*(ny-ey)+10:.0f}" fill="{g(S-20)}"/><path d="M{ex+s*5:.0f},{ey+0.35*(ny-ey):.0f} q{s*5},14 {s*-1},{0.36*(ny-ey):.0f}" stroke="#000" stroke-opacity=".5" stroke-width="3" fill="none" filter="url(#{i}b3)"/>')
    A(f'<path d="{facep}" fill="{g(S)}"/>')
    # shading in clip
    A(f'<g clip-path="url(#{i}c)">')
    A(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#{i}side)" filter="url(#{i}b26)"/>')
    sh=[]  # (type,cx,cy,rx,ry,op,blur)
    ag=p['age']; bg=p['bags']
    A(f'<g fill="#000" filter="url(#{i}b16)">')
    for s in (-1,1):
        sdw=1.0 if s==-L else 0.62   # shadow side stronger (s==-L means opposite to light)
        sdw=1.0 if s*L>0 else 0.55
        x=cx+s*p['espace']
        A(f'<ellipse cx="{x}" cy="{ey-4}" rx="{p["ew"]*1.25}" ry="{p["eoh"]*2.3}" opacity="{0.32*sdw:.2f}"/>')            # socket
        A(f'<ellipse cx="{x}" cy="{ey+p["eoh"]*2.2}" rx="{p["ew"]*0.95}" ry="{9+bg*10}" opacity="{(0.22+bg*0.45)*sdw:.2f}"/>')  # under-eye
        A(f'<ellipse cx="{cx+s*(hw*0.78)}" cy="{ny+0.15*(my-ny)}" rx="{hw*0.2}" ry="{(my-ey)*0.4}" opacity="{p["cheek"]*0.55*sdw:.2f}"/>')  # cheek hollow
        A(f'<ellipse cx="{cx+s*(hw*0.98)}" cy="{ey+0.2*(my-ey)}" rx="22" ry="{(cy-ey)*0.55}" opacity="{0.35*sdw:.2f}"/>')  # side plane
        A(f'<ellipse cx="{cx+s*(jw*0.8)}" cy="{jawy+8}" rx="{jw*0.38}" ry="{(cy-my)*0.35}" opacity="{p["jawshade"]*0.55*sdw:.2f}"/>')  # jaw
        A(f'<path d="M{cx+s*(p["nw"]*0.55)},{ey+10} L{cx+s*(p["nw"]*0.5)},{ny-6} L{cx+s*(p["nw"]*1.6)},{ny-4}Z" opacity="{0.2*sdw+0.06:.2f}"/>')  # nose side plane
    A(f'<ellipse cx="{cx}" cy="{my+0.62*(cy-my)}" rx="{cw*0.9}" ry="9" opacity="{0.28+ag*0.1:.2f}"/>')  # under lip
    A(f'<ellipse cx="{cx}" cy="{ny+(my-ny)*0.35}" rx="{p["mw"]*0.5}" ry="8" opacity=".38"/>')  # under nose
    A(f'<ellipse cx="{cx}" cy="{top+dtop*0.18}" rx="{cr*1.1}" ry="{dtop*0.2}" opacity=".35"/>') # hairline shadow
    A(f'<ellipse cx="{cx+ (hw*0.3 if L<0 else -hw*0.3)}" cy="{ey-0.5*dtop}" rx="{hw*0.9}" ry="{dtop*0.18}" opacity=".18"/>') # brow ridge shade
    A('</g>')
    # highlights
    A(f'<g fill="#fff" filter="url(#{i}b10)">')
    lx=cx+L*hw*0.35
    A(f'<ellipse cx="{lx}" cy="{ey-0.52*dtop}" rx="{hw*0.38}" ry="{dtop*0.22}" opacity=".5"/>')
    A(f'<ellipse cx="{cx+L*p["nw"]*0.25}" cy="{ey+(ny-ey)*0.55}" rx="7" ry="{(ny-ey)*0.38}" opacity=".5"/>')
    A(f'<ellipse cx="{cx+L*hw*0.52}" cy="{ey+0.55*(ny-ey)}" rx="{hw*0.2}" ry="14" opacity="{0.35 if p["cheek"]<.7 else .15}"/>')
    A(f'<ellipse cx="{cx}" cy="{cy-0.04*(cy-my)-6}" rx="{cw*0.45}" ry="7" opacity=".28"/>')
    A('</g>')
    # wrinkles / age
    if ag>0:
        A(f'<g fill="none" stroke="#000" stroke-linecap="round" filter="url(#{i}b3)">')
        for k in range(int(1+ag*3)):
            yy=top+dtop*(0.28+0.1*k)
            A(f'<path d="M{cx-cr*(0.6-0.05*k)},{yy} Q{cx},{yy-4+k%2*3} {cx+cr*(0.6-0.05*k)},{yy+1}" stroke-width="2" opacity="{0.22*ag:.2f}"/>')
        for s in (-1,1):
            A(f'<path d="M{cx+s*(p["nw"]*1.35)},{ny-6} Q{cx+s*(p["mw"]*1.25)},{ny+(my-ny)*0.5} {cx+s*(p["mw"]*1.02)},{my+6}" stroke-width="{1.5+ag*1.5:.1f}" opacity="{0.2*ag+0.06:.2f}"/>')
            A(f'<path d="M{cx+s*(p["espace"]+p["ew"]+4)},{ey+2} l{s*14},-4 M{cx+s*(p["espace"]+p["ew"]+4)},{ey+8} l{s*15},4 M{cx+s*(p["espace"]+p["ew"]+2)},{ey+14} l{s*12},10" stroke-width="1.8" opacity="{0.3*ag:.2f}"/>')
            A(f'<path d="M{cx+s*(p["mw"]*0.9)},{my+8} Q{cx+s*(p["mw"]*1.1)},{my+(cy-my)*0.4} {cx+s*(p["mw"]*0.8)},{my+(cy-my)*0.7}" stroke-width="1.6" opacity="{0.16*ag:.2f}"/>')
        A('</g>')
    # nose
    nw=p['nw']; nl=ny
    A(f'<g filter="url(#{i}b3)" fill="none" stroke="#000" stroke-linecap="round">')
    sgn=-L  # shadow side of nose
    A(f'<path d="M{cx+sgn*nw*0.42},{ey+34} Q{cx+sgn*nw*0.62},{(ey+ny)/2} {cx+sgn*nw*0.78},{ny-8}" stroke-width="{2+p["nbridge"]*2}" opacity="{0.12+p["nbridge"]*0.25:.2f}"/>')
    A(f'<path d="M{cx-nw*1.05},{ny-3} Q{cx-nw*1.15},{ny+7} {cx-nw*0.55},{ny+10} M{cx+nw*1.05},{ny-3} Q{cx+nw*1.15},{ny+7} {cx+nw*0.55},{ny+10}" stroke-width="3" opacity=".55"/>')
    A('</g>')
    A(f'<g filter="url(#{i}b3)" fill="#000"><ellipse cx="{cx-nw*0.5}" cy="{ny+7}" rx="{nw*0.26*p["nostril"]}" ry="{4.5*p["nostril"]}" opacity=".85" transform="rotate(-12 {cx-nw*0.5} {ny+7})"/><ellipse cx="{cx+nw*0.5}" cy="{ny+7}" rx="{nw*0.26*p["nostril"]}" ry="{4.5*p["nostril"]}" opacity=".85" transform="rotate(12 {cx+nw*0.5} {ny+7})"/></g>')
    # mouth
    mw=p['mw']; lt=p['lt']; sm=p['smile']; mv=p['mouth_v']
    ul=lt*p['lip_up']
    A(f'<g filter="url(#{i}b3)">')
    sk=p['smirk']; yl=my-sm+sk; yr=my-sm-sk
    A(f'<path d="M{cx-mw},{yl} Q{cx-mw*0.5},{my-ul-2} {cx-mw*0.12},{my-ul-1} Q{cx},{my-ul+2} {cx+mw*0.12},{my-ul-1} Q{cx+mw*0.5},{my-ul-2} {cx+mw},{yr} Q{cx},{my+2} {cx-mw},{yl}Z" fill="{g(mv*0.62)}"/>')
    A(f'<path d="M{cx-mw*0.92},{yl+1} Q{cx},{my+4} {cx+mw*0.92},{yr+1} Q{cx+mw*0.6},{my+lt*1.8+3-sk*0.3} {cx},{my+lt*2+2} Q{cx-mw*0.6},{my+lt*1.8+3} {cx-mw*0.92},{yl+1}Z" fill="{g(mv*1.3)}"/>')
    A(f'<ellipse cx="{cx+L*mw*0.2}" cy="{my+lt*1.1+2}" rx="{mw*0.3}" ry="2.6" fill="#fff" opacity=".6"/>')
    A(f'<path d="M{cx-mw},{yl} Q{cx-mw*0.5},{my+1.5} {cx},{my+1} Q{cx+mw*0.5},{my+1.5} {cx+mw},{yr}" stroke="#000" stroke-width="{2.6*p["mline"]:.1f}" fill="none" stroke-linecap="round"/>')
    A(f'<path d="M{cx-mw-2},{yl-1} l-4,-3 M{cx+mw+2},{yr-1} l4,-3" stroke="#000" stroke-width="2.4" opacity=".5"/>')
    A('</g>')
    # eyes
    for s in (-1,1):
        ex=cx+s*p['espace']*(1+a*0.0); ew=p['ew']; oh=p['eoh']*(1-p['squint'])*p['eye_open_r']; tl=p['etilt']
        ix=ex-s*ew; ox=ex+s*ew; iy=ey+tl*0.3; oy=ey-tl
        lidr=p['lid']  # 0..1 how much upper lid droops over iris
        up=oh*(1.0-0.35*lidr); lo=oh*0.62
        # eye shape
        shape=f"M{ix},{iy} Q{ex-s*ew*0.15},{ey-up*2-tl*0.5} {ox},{oy} Q{ex+s*ew*0.1},{ey+lo*2+tl*0.3} {ix},{iy}Z"
        A(f'<clipPath id="{i}e{s}"><path d="{shape}"/></clipPath>')
        # lid crease and brow-bone shading above
        A(f'<path d="{shape}" fill="#000" opacity=".5" filter="url(#{i}b3)" transform="translate(0,-1)"/>')
        A(f'<g clip-path="url(#{i}e{s})"><rect x="{ex-ew-6}" y="{ey-oh*3}" width="{ew*2+12}" height="{oh*6}" fill="{g(215)}"/>')
        gxo=p['gx']; gyo=p['gy']; ir=p['iris']
        ic=(ex+gxo, ey+gyo-1)
        A(f'<circle cx="{ic[0]}" cy="{ic[1]}" r="{ir}" fill="url(#{i}ir)"/><circle cx="{ic[0]}" cy="{ic[1]}" r="{ir*0.5}" fill="#000"/>')
        A(f'<circle cx="{ic[0]}" cy="{ic[1]}" r="{ir}" fill="none" stroke="#000" stroke-width="2" opacity=".7"/>')
        A(f'<circle cx="{ic[0]+ir*0.35*(-L)*-1*-1:.1f}" cy="{ic[1]-ir*0.4:.1f}" r="{max(2,ir*0.24):.1f}" fill="#fff"/><circle cx="{ic[0]-ir*0.3*(-L)*-1*-1:.1f}" cy="{ic[1]+ir*0.45:.1f}" r="{max(1,ir*0.1):.1f}" fill="#fff" opacity=".6"/>')
        # sclera shading at corners and upper lid shadow
        A(f'<g filter="url(#{i}b6)"><rect x="{ex-ew-8}" y="{ey-oh*3}" width="{ew*2+16}" height="{oh*2.1+4*lidr+3}" fill="#000" opacity="{0.55+0.2*lidr:.2f}"/><ellipse cx="{ix}" cy="{iy}" rx="9" ry="9" fill="#000" opacity=".4"/><ellipse cx="{ox}" cy="{oy}" rx="9" ry="9" fill="#000" opacity=".4"/></g></g>')
        # upper lash line (thick, heavier toward outer corner), lower lid line
        A(f'<path d="M{ix},{iy} Q{ex-s*ew*0.15},{ey-up*2-tl*0.5} {ox},{oy}" stroke="#000" stroke-width="{3.8*p["lash"]:.1f}" fill="none" stroke-linecap="round"/>')
        A(f'<path d="M{ex-s*ew*0.2},{ey-up*1.85-tl*0.4} Q{ox-s*ew*0.2},{oy-4} {ox+s*5},{oy-4-p["lash"]*3}" stroke="#000" stroke-width="{3*p["lash"]:.1f}" fill="none" stroke-linecap="round"/>')
        A(f'<path d="M{ix+s*(-3)},{iy+1} Q{ex+s*ew*0.1},{ey+lo*2+tl*0.3+1} {ox-s*4},{oy+3}" stroke="#000" stroke-width="1.7" fill="none" opacity=".55"/>')
        A(f'<path d="M{ox-s*ew*0.9},{ey-up*2.7-tl*0.5-3} Q{ex},{ey-up*3.4-tl*0.5-5-lidr*2} {ix+s*ew*0.4},{iy-up*2.1}" stroke="#000" stroke-width="2" fill="none" opacity="{0.35+0.25*lidr:.2f}" stroke-linecap="round"/>')
        # brow
        bx0=ex-s*ew*1.0*p['brow_len']; bx1=ex+s*ew*1.25*p['brow_len']; by=ey+p['brow_y']+(p['brow_r'] if s==1 else 0)
        ang=p['brow_ang']  # + = inner end lower (angry / worried when negative)
        ya=by+ang*(1 if True else 0)  # inner
        yb=by-p['brow_arch']-ang*0
        yo=by+3
        t=p['brow_t']; bv=p['brow_v']
        bi=(bx0, by+ang*s*0+ang) ; bo=(bx1, yo+ (0))
        A(f'<path d="M{bx0},{by+ang+2} Q{(ex+bx0)/2},{by-p["brow_arch"]*0.6} {ex+s*ew*0.3},{by-p["brow_arch"]} Q{ex+s*ew*0.8},{by-p["brow_arch"]+3} {bx1},{yo+1} Q{ex+s*ew*0.8},{by-p["brow_arch"]+3+t*0.5} {ex+s*ew*0.3},{by-p["brow_arch"]+t} Q{(ex+bx0)/2},{by-p["brow_arch"]*0.6+t} {bx0},{by+ang+2+t*0.8}Z" fill="{g(bv)}" filter="url(#{i}b3)" opacity=".92"/>')
    A('</g>')
    if p['stubble']:
        rnd=random.Random(5)
        A(f'<g fill="#000" opacity="{0.2*p["stubble"]:.2f}">'+''.join(f'<circle cx="{cx+rnd.uniform(-jw,jw):.0f}" cy="{rnd.uniform(my-10,cy):.0f}" r="1.1"/>' for _ in range(500))+'</g>')
    A('</g>') # end clip (shading group)
    # mustache
    if p['mustache']:
        mc=p['mustache']; rnd=random.Random(2)
        A(f'<g filter="url(#{i}b3)"><path d="M{cx},{ny+14} Q{cx-mw*0.6},{ny+8} {cx-mw*1.25},{my+6} Q{cx-mw*0.9},{my-8} {cx-mw*0.3},{my-ul-5} Q{cx},{my-ul-8} {cx+mw*0.3},{my-ul-5} Q{cx+mw*0.9},{my-8} {cx+mw*1.25},{my+6} Q{cx+mw*0.6},{ny+8} {cx},{ny+14}Z" fill="{g(mc)}"/>'
          +''.join(f'<path d="M{cx+rnd.uniform(-mw,mw):.0f},{ny+16} l{rnd.uniform(-8,8):.0f},{rnd.uniform(8,14):.0f}" stroke="{g(mc+55)}" stroke-width="1.2" opacity=".6"/>' for _ in range(22))+'</g>')
    # outline softness on jaw edge + hair front
    A(hairf)
    if p['glasses']: A(glasses(p))
    A('</g>')
    return ''.join(o)
def glasses(p):
    i=p['id']; cx=p['cx']; ey=p['eye_y']; es=p['espace']; ew=p['ew']; gs=p['glasses']
    k=p['wscale']; fw=ew+gs.get('pad',16)*k; fh=gs.get('h',34)*k**0.75; th=gs.get('t',5)*k**0.5; sh=gs.get('shape','rr'); fc=gs.get('c',30)
    o=[]
    for s in (-1,1):
        x=cx+s*es
        if sh=='round': geo=f'<ellipse cx="{x}" cy="{ey+2}" rx="{fw}" ry="{fh}"'
        else: geo=f'<rect x="{x-fw}" y="{ey+2-fh}" width="{fw*2}" height="{fh*2}" rx="{gs.get("r",14)}"'
        o.append(f'{geo} fill="#fff" fill-opacity=".10" stroke="{g(fc)}" stroke-width="{th}"/>')
        o.append(f'<path d="M{x-fw*0.6},{ey+2-fh*0.7} L{x-fw*0.1},{ey+2-fh*0.7} L{x-fw*0.5},{ey+2+fh*0.6}Z" fill="#fff" opacity=".35" filter="url(#{i}b3)"/>')
        # shadow of frame on cheek
        o.append(f'<ellipse cx="{x+2}" cy="{ey+fh+6}" rx="{fw*0.9}" ry="5" fill="#000" opacity=".22" filter="url(#{i}b6)"/>')
        o.append(f'<path d="M{x+s*fw},{ey-2} L{x+s*(fw+ (p["hw"]-es-fw)+2)},{ey-3}" stroke="{g(fc)}" stroke-width="{th*0.8}"/>')
    o.append(f'<path d="M{cx-es+fw},{ey-6} Q{cx},{ey-14} {cx+es-fw},{ey-6}" stroke="{g(fc)}" stroke-width="{th*0.9}" fill="none"/>')
    return ''.join(o)
def cap(p,vol=18,hl_c=None,hl_s=None,part=0,ext=0):
    cx=p['cx'];top=p['top'];ey=p['eye_y'];hw=p['hw'];dt=ey-top
    hl_c=hl_c if hl_c is not None else top+dt*0.28
    hl_s=hl_s if hl_s is not None else top+dt*0.32
    tx=hw*0.97+ext
    import math
    ecy=ey-0.28*dt; rx=tx*1.02; ry=ecy-(top-vol)
    outer=[(cx-rx*math.cos(t),ecy-ry*math.sin(t)) for t in [0,0.3,0.62,0.95,1.27,1.57]]
    outer=outer+[(cx+rx*math.cos(t),ecy-ry*math.sin(t)) for t in [1.27,0.95,0.62,0.3,0]]
    inner=[(cx+tx*0.92,hl_s+0.15*dt),(cx+hw*0.6,hl_s),(cx+hw*0.3+part*0.3,(hl_c+hl_s)/2),(cx+part,hl_c),(cx-hw*0.3+part*0.3,(hl_c+hl_s)/2),(cx-hw*0.6,hl_s),(cx-tx*0.92,hl_s+0.15*dt)]
    return smooth(outer+inner)
def strands(p,n,box,col,seed=1,w=1.4,op=.5,curve=0.3,length=40):
    rnd=random.Random(seed); x0,y0,x1,y1=box; o=[]
    for _ in range(n):
        x=rnd.uniform(x0,x1); y=rnd.uniform(y0,y1); dx=rnd.uniform(-curve,curve)*length
        o.append(f'M{x:.0f},{y:.0f} q{dx:.0f},{length/2:.0f} {dx*1.6:.0f},{length*rnd.uniform(.6,1):.0f}')
    return f'<path d="{" ".join(o)}" stroke="{g(col)}" stroke-width="{w}" fill="none" opacity="{op}" filter="url(#{p["id"]}b3)"/>'
def hair(p,facep):
    i=p['id'];cx=p['cx'];top=p['top'];ey=p['eye_y'];ny=p['nose_y'];my=p['mouth_y'];cy=p['chin_y'];hw=p['hw'];hv=p['hair_v'];H=600
    st=p['hair']; x=p['hair_extra']; hi=hv+75; L=p['light']
    fill=g(hv); back='';front=''
    sheen=lambda cxx,cyy,rx,ry,op=.55: f'<ellipse cx="{cxx}" cy="{cyy}" rx="{rx}" ry="{ry}" fill="{g(hv+150)}" opacity="{op}" filter="url(#{i}b10)"/>'
    if st=='bob':
        bot=cy+x.get('drop',-10)
        back=f'<path d="M{cx-hw-36},{ey+20} Q{cx-hw-42},{top-26} {cx},{top-34} Q{cx+hw+42},{top-26} {cx+hw+36},{ey+20} Q{cx+hw+40},{bot-10} {cx+hw+8},{bot+8} L{cx-hw-8},{bot+8} Q{cx-hw-40},{bot-10} {cx-hw-36},{ey+20}Z" fill="{fill}"/>'
        d=cap(p,vol=24,hl_c=ey-x.get('fringe',44),hl_s=top+(ey-top)*0.2,part=x.get('part',-30))
        fr=ey-x.get('fringe',44)
        sides=''.join(f'<path d="M{cx+s*(hw*0.99)},{ey-60} Q{cx+s*(hw*1.05+8)},{ey+30} {cx+s*(hw*0.97+14)},{ny+30} Q{cx+s*(hw*0.8)},{ny+10} {cx+s*(hw*0.85)},{ey+10} Q{cx+s*(hw*0.88)},{ey-40} {cx+s*(hw*0.82)},{ey-62}Z" fill="{fill}"/>' for s in(-1,1))
        # fringe: falls diagonally from part
        fring=f'<path d="M{cx-hw*0.95},{ey-50} Q{cx-hw*0.5},{fr-5} {cx-30},{fr-12} Q{cx+10},{fr+6} {cx+hw*0.55},{fr+4} Q{cx+hw*0.9},{fr-4} {cx+hw*0.96},{ey-48} L{cx+hw*0.9},{top+6} Q{cx},{top-6} {cx-hw*0.9},{top+6}Z" fill="{fill}"/>'
        front=f'<path d="{d}" fill="{fill}"/>'+fring+sides+sheen(cx-hw*0.3,top+10,hw*0.5,12)+strands(p,26,(cx-hw*0.9,top-10,cx+hw*0.9,fr-10),hi,seed=3,length=44,op=.5)
    elif st=='long':
        back=f'<path d="M{cx-hw-30},{ey-20} Q{cx-hw-44},{top-30} {cx},{top-36} Q{cx+hw+44},{top-30} {cx+hw+30},{ey-20} Q{cx+hw+70},{cy+120} {cx+hw+80},{H} L{cx-hw-80},{H} Q{cx-hw-70},{cy+120} {cx-hw-30},{ey-20}Z" fill="{fill}"/>'
        d=cap(p,vol=20,hl_c=top+(ey-top)*0.2,hl_s=top+(ey-top)*0.4,part=x.get('part',0),ext=4)
        curt=''.join(f'<path d="M{cx+s*8*0},{top-8} Q{cx+s*hw*0.6},{top-12} {cx+s*hw*1.0},{ey-60} Q{cx+s*(hw*1.12)},{ny+20} {cx+s*(hw*1.18)},{cy+60} Q{cx+s*(hw*1.35)},{H-60} {cx+s*(hw*1.4)},{H} L{cx+s*(hw*0.82)},{H} Q{cx+s*(hw*0.9)},{cy+30} {cx+s*(hw*0.93)},{ny+10} Q{cx+s*(hw*0.96)},{ey-10} {cx+s*(hw*0.78)},{ey-66} Q{cx+s*hw*0.4},{top+(ey-top)*0.32} {cx+x.get("part",0)*0.2},{top+(ey-top)*0.18}Z" fill="{fill}"/>' for s in(-1,1))
        front=f'<path d="{d}" fill="{fill}"/>'+curt+sheen(cx-hw*0.4,top+6,hw*0.5,10,.6)+sheen(cx-hw*1.05,ey+90,12,70,.35)+strands(p,34,(cx-hw*1.3,ey-40,cx+hw*1.3,H-200),hi,seed=4,length=90,curve=.15,op=.45)
    elif st=='curly':
        rnd=random.Random(9); cs=[]
        for k in range(150):
            ang=rnd.uniform(math_pi(1.0,0),math_pi(0,1)) if False else rnd.uniform(-3.4,0.25)
            import math
            r=rnd.uniform(0.88,1.15); rx=(hw+24)*r; ry=(ey-top+36)*r
            px=cx+math.cos(ang)*rx; py=ey-20+math.sin(ang)*ry*0.98
            cs.append((px,py,rnd.uniform(14,24)))
        back=''.join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{r:.0f}" fill="{fill}"/>' for a,b,r in cs)+f'<ellipse cx="{cx}" cy="{top+10}" rx="{hw+10}" ry="{ey-top}" fill="{fill}"/>'
        # forehead curls
        fc=''.join(f'<circle cx="{cx+rnd.uniform(-hw*0.8,hw*0.8):.0f}" cy="{top+(ey-top)*0.08+rnd.uniform(-6,6):.0f}" r="{rnd.uniform(12,19):.0f}" fill="{fill}"/>' for _ in range(7))
        rings=''.join(f'<path d="M{a-r*0.8:.0f},{b+r*0.1:.0f} A{r*0.8:.0f},{r*0.8:.0f} 0 0 1 {a+r*0.1:.0f},{b-r*0.8:.0f}" stroke="{g(hv+115)}" stroke-width="3" fill="none" opacity=".7" filter="url(#{i}b3)"/>' for a,b,r in cs[::2] if b<ey-10 and a<cx+hw*0.5)
        dcap=cap(p,vol=16,hl_c=top+(ey-top)*0.3,hl_s=top+(ey-top)*0.4,part=-20)
        front=f'<path d="{dcap}" fill="{fill}"/>'+fc+rings+sheen(cx-hw*0.4,top-10,hw*0.5,14,.35)
    elif st=='short_man' or st=='thin':
        thin=(st=='thin'); gr=x.get('grey',hv)
        hlc=top+(ey-top)*(0.42 if thin else 0.3); hls=top+(ey-top)*(0.62 if thin else 0.34)
        d=cap(p,vol=(8 if thin else 12),hl_c=hlc,hl_s=hls,part=x.get('part',-20))
        back=''
        front=f'<g filter="url(#{i}b3)"><path d="{d}" fill="{fill}"/></g>'+f'<path d="{d}" fill="none" stroke="{g(hv+50)}" stroke-width="5" opacity=".35" stroke-dasharray="2 3" filter="url(#{i}b3)"/>'+sheen(cx-hw*0.3,top-2,hw*0.5,8,.45 if not thin else .25)+strands(p,30,(cx-hw*0.8,top-6,cx+hw*0.8,hlc),min(hi+30,230),seed=6,length=22,op=.55,w=1.2)
        # sideburn/temple hair
        front+=''.join(f'<path d="M{cx+s*hw*0.99},{ey-0.55*(ey-top)} L{cx+s*hw*0.98},{ey+4} L{cx+s*hw*0.9},{ey-6}Z" fill="{fill}"/>' for s in (-1,1))
    elif st=='wave70':
        # late-30s, 1970s: side-parted, mid-length set waves, flipped ends
        back=f'<path d="M{cx-hw-44},{ey+10} Q{cx-hw-46},{top-28} {cx},{top-34} Q{cx+hw+46},{top-28} {cx+hw+44},{ey+10} Q{cx+hw+70},{cy-20} {cx+hw+36},{cy+36} Q{cx+hw+10},{cy+6} {cx+hw-6},{cy-40} L{cx-hw+6},{cy-40} Q{cx-hw-10},{cy+6} {cx-hw-36},{cy+36} Q{cx-hw-70},{cy-20} {cx-hw-44},{ey+10}Z" fill="{fill}"/>'
        d=cap(p,vol=26,hl_c=top+(ey-top)*0.22,hl_s=top+(ey-top)*0.5,part=x.get('part',-52))
        waves=''.join(f'<path d="M{cx+s*hw*0.99},{ey-60} Q{cx+s*(hw*1.14)},{ey+20} {cx+s*(hw*1.12)},{ny+20} Q{cx+s*(hw*1.2)},{my+20} {cx+s*(hw*1.0+20)},{cy-6} Q{cx+s*(hw*0.95)},{my} {cx+s*(hw*0.9)},{ny+10} Q{cx+s*hw*0.96},{ey} {cx+s*hw*0.84},{ey-60}Z" fill="{fill}"/>' for s in(-1,1))
        sweep=f'<path d="M{cx-52},{top+(ey-top)*0.2} Q{cx+10},{top+(ey-top)*0.35} {cx+hw*0.75},{ey-62} L{cx+hw*0.99},{ey-62} L{cx+hw*0.99},{top-10} L{cx-60},{top-10}Z" fill="{fill}"/>'
        front=f'<path d="{d}" fill="{fill}"/>'+sweep+waves+sheen(cx-hw*0.2,top+2,hw*0.55,11,.5)+f'<path d="M{cx-hw*0.5},{top+8} Q{cx},{top-6} {cx+hw*0.6},{top+14} M{cx-hw*0.7},{top+30} Q{cx-hw*0.1},{top+10} {cx+hw*0.8},{top+38}" stroke="{g(hv+110)}" stroke-width="3" fill="none" opacity=".45" filter="url(#{i}b3)"/>'+strands(p,30,(cx-hw*1.1,top,cx+hw*1.1,ey+30),hi,seed=8,length=50,op=.4)
    return back,front
def math_pi(a,b): return 3.14
def build_svg(inner,W,H,bg="#fff",extra_defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{inner}</svg>'
def render(svgtxt,name,W,H):
    sp=f"{TMP}/{name}.svg"; gp=f"{TMP}/{name}_gray.png"
    open(sp,"w").write(svgtxt)
    subprocess.run(["node",os.path.join(HERE,"..","render_clip.js"),sp,gp,str(W),str(H)],check=True,cwd=os.path.join(HERE,".."))
    return gp
INK=np.array([13,12,11]);PAPER=np.array([239,233,216])
def dither(src,out,accent=None,mask=None,gain=1.25,bias=0.52,noise=0.03,scale=1,seed=3):
    im=np.asarray(Image.open(src).convert("L"),dtype=np.float32)/255.0
    rng=np.random.default_rng(seed)
    im=np.clip((im-0.5)*gain+bias+rng.normal(0,noise,im.shape),0,1)
    h,w=im.shape; a=im.copy()
    for y in range(h):
        row=a[y]; nxt=a[y+1] if y+1<h else None
        for x in range(w):
            o=row[x]; n=1.0 if o>0.5 else 0.0; row[x]=n; e=o-n
            if x+1<w: row[x+1]+=e*7/16
            if nxt is not None:
                if x>0: nxt[x-1]+=e*3/16
                nxt[x]+=e*5/16
                if x+1<w: nxt[x+1]+=e/16
    rgb=np.where(a[...,None]>0.5,PAPER,INK).astype(np.uint8)
    if accent and mask is not None:
        c=np.array([int(accent[k:k+2],16) for k in (1,3,5)]); rgb[(mask>0)&(a>0.5)]=c
    im=Image.fromarray(rgb)
    if scale!=1: im=im.resize((int(w*scale),int(h*scale)),Image.NEAREST)
    im.save(out)
    return rgb
def halftone(src,out,cell=8,ang=45,gamma=1.0,scale=3,spread=0.8,paper_noise=0.0):
    """Coarse newsprint dot screen. Draws round dots (size by darkness) on a rotated grid, 1-bit, with ink spread."""
    from PIL import ImageDraw, ImageFilter
    import math
    im=Image.open(src).convert("L"); w,h=im.size; a=np.asarray(im,dtype=np.float32)/255.0
    a=np.clip((a-0.5)*1.15+0.5,0,1)
    S=scale; canvas=Image.new("L",(w*S,h*S),255); dr=ImageDraw.Draw(canvas)
    th=math.radians(ang); c,s=math.cos(th),math.sin(th)
    R=int(math.hypot(w,h)/cell)+2
    for u in range(-R,R):
        for v in range(-R,R):
            x=(u*c-v*s)*cell+w/2; y=(u*s+v*c)*cell+h/2
            if x<-cell or y<-cell or x>w+cell or y>h+cell: continue
            xs=int(min(max(x,0),w-1)); ys=int(min(max(y,0),h-1))
            x0,x1=max(0,xs-cell//2),min(w,xs+cell//2+1); y0,y1=max(0,ys-cell//2),min(h,ys+cell//2+1)
            m=a[y0:y1,x0:x1].mean(); d=(1-m)**gamma
            r=cell*0.74*math.sqrt(d)*0.98*S/1.0*0.5*1.3
            if r<0.6: continue
            dr.ellipse([x*S-r,y*S-r,x*S+r,y*S+r],fill=0)
    canvas=canvas.filter(ImageFilter.GaussianBlur(spread*S*0.5))
    b=np.asarray(canvas,dtype=np.float32)/255.0
    if paper_noise: b=b+np.random.default_rng(4).normal(0,paper_noise,b.shape)
    bw=b>0.5
    rgb=np.where(bw[...,None],PAPER,INK).astype(np.uint8)
    Image.fromarray(rgb).save(out)

import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from facelib import *
W,H=900,640
def girl(i,x,y,sc,hair,hv,skin,shirt,dress,**k):
    def clothes(p):
        cx=p['cx'];c=p['chin_y']
        return f'<path d="M{cx-130},760 L{cx-120},{c+60} Q{cx-60},{c+22} {cx-26},{c+16} Q{cx},{c+36} {cx+26},{c+16} Q{cx+60},{c+22} {cx+120},{c+60} L{cx+130},760Z" fill="{g(shirt)}"/>'
    p=P(id=i,cx=240,top=100,eye_y=262,nose_y=334,mouth_y=382,chin_y=448,hw=88,jw=64,cw=30,skin=skin,ew=30,eoh=12,espace=48,iris=11,squint=0.62,lid=0.5,
        brow_y=-24,brow_arch=3,brow_t=7,brow_v=60,nw=18,mw=36,lt=7,smile=7,lip_up=0.8,mouth_v=95,cheek=0.1,neck=36,hair=hair,hair_v=hv,clothes=clothes,skin_dark=0.45,bags=0.0,wscale=1.18,**k)
    inner=face_svg(p,480,760)
    return f'<g transform="translate({x},{y}) scale({sc}) translate(-240,-300)">{inner}</g>'
def build():
    o=[]
    # sky, lake, far shore
    o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset="1" stop-color="#d0d0d0"/></linearGradient>'
      '<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9c9c9c"/><stop offset="1" stop-color="#cfcfcf"/></linearGradient>'
      '<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>'
      '<filter id="B4"><feGaussianBlur stdDeviation="4"/></filter><filter id="B2"><feGaussianBlur stdDeviation="1.6"/></filter><filter id="B10"><feGaussianBlur stdDeviation="9"/></filter>'
      '<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .9 -.35"/></filter></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    o.append(f'<rect y="300" width="{W}" height="{H-300}" fill="url(#lake)"/>')
    # far treeline blurred
    o.append('<g filter="url(#B4)" fill="#555">'+''.join(f'<ellipse cx="{x}" cy="{300-r*0.2}" rx="{r*1.3}" ry="{r}" opacity=".85"/>' for x,r in [(40,50),(140,70),(260,44),(380,62),(520,48),(650,72),(780,52),(880,66)])+'</g>')
    o.append(f'<rect y="296" width="{W}" height="12" fill="#e4e4e4" filter="url(#B2)" opacity=".7"/>')
    # water ripples
    rnd=random.Random(2)
    o.append('<g stroke="#eee" stroke-width="2" opacity=".5" filter="url(#B2)">'+''.join(f'<path d="M{rnd.uniform(0,W):.0f},{rnd.uniform(320,470):.0f} h{rnd.uniform(20,70):.0f}"/>' for _ in range(40))+'</g>')
    # boathouse far left on shore with boy
    o.append('<g><rect x="560" y="236" width="150" height="68" fill="#6a6a6a"/><path d="M548,240 L635,196 L722,240Z" fill="#3a3a3a"/><rect x="590" y="262" width="26" height="42" fill="#222"/></g>')
    o.append('<rect x="530" y="298" width="220" height="14" fill="#555"/>')
    # dock planks (foreground, perspective)
    o.append(f'<path d="M0,{H} L0,470 L{W},430 L{W},{H}Z" fill="#8c8c8c"/>')
    for k in range(0,18):
        y=470+k*18
        o.append(f'<path d="M0,{y} L{W},{y-40+k*0.0}" stroke="#2a2a2a" stroke-width="{2+k*0.25:.1f}" opacity=".8"/>')
    # dock extends into lake behind girls (narrow plank walkway to left)
    o.append('<path d="M0,470 L0,452 L520,418 L520,436Z" fill="#7a7a7a"/><path d="M0,452 L520,418" stroke="#222" stroke-width="3"/>')
    o.append('<g fill="#2e2e2e"><rect x="60" y="410" width="12" height="60"/><rect x="250" y="396" width="12" height="52"/><rect x="470" y="380" width="12" height="48"/></g>')
    # boy: behind on shore ramp at far right, apart, turned partly away
    bx,by=150,318
    o.append(f'''<g>
 <path d="M{bx-30},{by+20} L{bx-34},{by+150} L{bx+34},{by+150} L{bx+30},{by+20}Z" fill="#3a3a3a"/>
 <rect x="{bx-26}" y="{by+148}" width="20" height="60" fill="#262626"/><rect x="{bx+6}" y="{by+148}" width="20" height="60" fill="#262626"/>
 <rect x="{bx-8}" y="{by+4}" width="16" height="22" fill="#6a6a6a"/>
 <ellipse cx="{bx+2}" cy="{by-14}" rx="22" ry="26" fill="#757575"/>
 <path d="M{bx-24},{by-14} Q{bx-26},{by-44} {bx+6},{by-42} Q{bx+30},{by-38} {bx+22},{by-6} Q{bx+14},{by-24} {bx+4},{by-20} Q{bx-6},{by-6} {bx-12},{by+12} Q{bx-26},{by+10} {bx-24},{by-14}Z" fill="#1a1a1a"/>
 <ellipse cx="{bx+17}" cy="{by-8}" rx="3.5" ry="9" fill="#4a4a4a" filter="url(#B2)"/>
 <ellipse cx="{bx+4}" cy="{by+6}" rx="22" ry="18" fill="#000" opacity=".35" filter="url(#B4)"/>
</g>''')
    # girls bodies
    for gx,gy,s,leg,short in [(330,500,1.0,"#7a7a7a","#303030"),(530,470,1.12,"#8a8a8a","#444")]:
        pass
    def body(x,y,s,sh,legc,skinc):
        return (f'<g transform="translate({x},{y}) scale({s})">'
          f'<path d="M-60,-10 Q-64,140 -52,170 L52,170 Q64,140 60,-10Z" fill="{g(sh)}"/>'
          f'<path d="M-52,170 L52,170 L58,260 L-58,260Z" fill="{g(legc)}"/>'
          f'<rect x="-44" y="258" width="30" height="{150}" fill="{g(skinc-30)}"/><rect x="14" y="258" width="30" height="150" fill="{g(skinc-30)}"/>'
          f'</g>')
    # rods first (behind faces), girls: left girl 10 (smaller), right girl 13
    # younger: x=400 head at y 270 scale .27 ; older: x=560, scale .31
    def girlfull(x,ytop,sc,sh,legc,skinc):
        # shoulders at head bottom
        return (f'<g transform="translate({x},{ytop}) scale({sc})">'
         f'<path d="M-95,150 Q-110,260 -100,470 L100,470 Q110,260 95,150 Q40,120 0,130 Q-40,120 -95,150Z" fill="{g(sh)}"/>'
         f'<path d="M-70,470 L70,470 L90,640 L-90,640Z" fill="{g(legc)}"/>'
         f'<rect x="-66" y="630" width="48" height="330" fill="{g(skinc-18)}"/><rect x="18" y="630" width="48" height="330" fill="{g(skinc-18)}"/>'
         f'<path d="M-110,160 Q-170,330 -150,470 M110,160 Q170,330 150,470" stroke="{g(skinc-18)}" stroke-width="42" fill="none" stroke-linecap="round"/></g>')
    ys=0
    o.append('<g filter="url(#B10)" fill="#000" opacity=".45"><ellipse cx="390" cy="640" rx="90" ry="14"/><ellipse cx="590" cy="650" rx="100" ry="14"/><ellipse cx="150" cy="540" rx="40" ry="7"/></g>')
    o.append(girlfull(380,291,0.34,100,185,206))   # younger (stands lower)
    o.append(girlfull(580,273,0.38,185,50,216))
    # rods + lines
    o.append('<g stroke="#1c1c1c" fill="none" stroke-linecap="round"><path d="M329,451 L252,330 L190,205" stroke-width="3.5"/><path d="M637,452 L722,340 L792,236" stroke-width="4"/>'
             '<path d="M190,200 Q180,300 190,420" stroke-width="1.4" opacity=".7"/><path d="M790,240 Q810,330 800,430" stroke-width="1.4" opacity=".7"/></g>')
    o.append(girl("a",380,280,0.30,"bob",30,226,100,0,hair_extra=dict(fringe=34,part=-20,drop=-30)))   # ~10
    o.append(girl("b",580,262,0.34,"long",50,222,185,0,hair_extra=dict(part=0)))      # ~13
    # hands on rods
    o.append('<g fill="#bbb"><ellipse cx="330" cy="452" rx="13" ry="10"/><ellipse cx="636" cy="453" rx="14" ry="10"/></g>')
    # sun glare, vignette, grain, faded border
    o.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    o.append(f'<rect width="{W}" height="{H}" filter="url(#gr)" opacity=".5"/>')
    return ''.join(o)
svg=build_svg(build(),W,H)
gp=render(svg,"family",W,H)
# border: paper frame, slight curl highlight
im=Image.open(gp).convert("L"); fr=Image.new("L",(W+60,H+60),255); fr.paste(im,(30,30)); fr.save(gp)
dither(gp,"/home/user/janghwa-project/art/portraits/family_photo.png",gain=1.15,bias=0.5,noise=0.025)

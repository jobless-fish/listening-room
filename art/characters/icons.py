"""Task C: notebook claim icons C1-C7, family A ink + one accent, 256x256."""
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from dlib import HERE,ROOT
K="#0d0c0b"; PA="#efe9d8"; AC="#d9a521"
def wrap(body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><defs>
<filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3"/></filter></defs>
<rect width="256" height="256" fill="{PA}"/><rect x="10" y="10" width="236" height="236" fill="{K}" filter="url(#ink)"/><g filter="url(#ink)">{body}</g></svg>'''
I={}
# C1 phone: handset on cradle, cord, accent dial
I[1]=f'''<path d="M40,150 C30,120 50,92 92,88 L164,88 C206,92 226,120 216,150 L194,150 C196,132 184,118 160,116 L96,116 C72,118 60,132 62,150 Z" fill="{PA}"/>
<rect x="30" y="144" width="40" height="34" rx="8" fill="{PA}"/><rect x="186" y="144" width="40" height="34" rx="8" fill="{PA}"/>
<path d="M50,178 L206,178 L228,214 L28,214 Z" fill="{PA}"/><circle cx="128" cy="196" r="12" fill="{AC}"/><circle cx="128" cy="196" r="4" fill="{K}"/>
<path d="M128,116 C128,150 90,150 100,60 C104,36 130,34 140,40" fill="none" stroke="{PA}" stroke-width="5" stroke-linecap="round"/>'''
# C2 path to the lake
I[2]=f'''<rect x="10" y="10" width="236" height="104" fill="{K}"/><rect x="10" y="96" width="236" height="26" fill="{AC}"/>
<path d="M118,122 L138,122 L236,246 L20,246 Z" fill="{PA}"/>
<path d="M60,246 L116,150 L120,150 L88,246 Z M196,246 L142,150 L138,150 L168,246Z" fill="{K}" opacity=".0"/>
<path d="M30,246 L100,170 M226,246 L156,170" stroke="{K}" stroke-width="3"/>
<path d="M26,112 L38,52 L50,112 Z M52,112 L66,36 L80,112 Z M206,112 L218,56 L230,112 Z M178,112 L190,46 L202,112 Z" fill="{PA}"/>
<path d="M118,160 L138,160 M112,190 L146,190 M102,222 L158,222" stroke="{K}" stroke-width="5"/>'''
# C3 paper in front of a man
I[3]=f'''<circle cx="96" cy="86" r="34" fill="{PA}" opacity="0"/><path d="M30,246 C34,170 60,150 100,146 C140,150 166,170 170,246 Z" fill="{PA}" opacity="0"/>
<ellipse cx="98" cy="78" rx="34" ry="40" fill="{PA}" opacity=".0"/>
<path d="M40,246 C44,176 66,156 100,150 C134,156 156,176 160,246Z" fill="#2a2926"/><ellipse cx="100" cy="100" rx="30" ry="36" fill="#2a2926"/>
<ellipse cx="88" cy="100" rx="6" ry="3" fill="{PA}"/><ellipse cx="114" cy="100" rx="6" ry="3" fill="{PA}"/>
<g transform="rotate(-9 168 160)"><rect x="118" y="106" width="104" height="132" fill="{PA}"/><path d="M130,128 H208 M130,146 H208 M130,164 H196 M130,182 H208 M130,200 H180" stroke="{K}" stroke-width="5"/><circle cx="196" cy="214" r="17" fill="none" stroke="{AC}" stroke-width="7"/></g>'''
# C4 dock
I[4]=f'''<rect x="10" y="10" width="236" height="110" fill="{K}"/><circle cx="196" cy="62" r="20" fill="{AC}"/>
<path d="M10,120 H246 V246 H10 Z" fill="{K}"/><path d="M20,136 H70 M110,146 H190 M40,176 H100 M150,200 H226 M30,224 H80" stroke="{PA}" stroke-width="3" opacity=".6"/>
<path d="M104,246 L124,126 L136,126 L190,246 Z" fill="{PA}" opacity="0"/>
<path d="M92,246 L118,132 L138,132 L164,246 Z" fill="{PA}"/><path d="M100,214 H156 M106,184 H150 M110,158 H146" stroke="{K}" stroke-width="5"/>
<rect x="84" y="120" width="12" height="46" fill="{PA}"/><rect x="160" y="120" width="12" height="46" fill="{PA}"/>'''
# C5 clock at nine
import math
ticks="".join(f'<path d="M{128+84*math.sin(math.radians(a*30)):.1f},{128-84*math.cos(math.radians(a*30)):.1f} L{128+68*math.sin(math.radians(a*30)):.1f},{128-68*math.cos(math.radians(a*30)):.1f}" stroke="{K}" stroke-width="{6 if a%3==0 else 3}"/>' for a in range(12))
I[5]=f'''<circle cx="128" cy="128" r="102" fill="{PA}"/><circle cx="128" cy="128" r="92" fill="{PA}" stroke="{K}" stroke-width="5"/>{ticks}
<path d="M128,128 L56,128" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M128,128 L128,50" stroke="{AC}" stroke-width="8" stroke-linecap="round"/><circle cx="128" cy="128" r="10" fill="{K}"/>
<path d="M60,236 L196,236" stroke="{PA}" stroke-width="6" opacity="0"/>'''
# C6 moon on a face
I[6]=f'''<path d="M44,246 C50,190 80,170 128,168 C176,170 206,190 212,246Z" fill="#2a2926"/><ellipse cx="128" cy="116" rx="52" ry="62" fill="#2a2926"/>
<path d="M128,54 C160,54 180,86 178,124 C176,160 152,176 128,178 C150,150 150,90 128,54 Z" fill="{PA}" opacity=".9"/>
<ellipse cx="108" cy="110" rx="9" ry="5" fill="{PA}"/><ellipse cx="150" cy="110" rx="9" ry="5" fill="{PA}"/><circle cx="110" cy="111" r="3" fill="{K}"/><circle cx="152" cy="111" r="3" fill="{K}"/>
<path d="M196,40 A34,34 0 1 0 224,92 A28,28 0 1 1 196,40Z" fill="{AC}"/>'''
# C7 car on a road
I[7]=f'''<path d="M10,150 H246 V246 H10Z" fill="{K}"/><path d="M0,0" />
<path d="M10,170 L246,170 L246,246 L10,246Z" fill="#2a2926"/><path d="M20,206 H60 M100,206 H140 M180,206 H220" stroke="{PA}" stroke-width="6"/>
<path d="M44,170 L44,148 C44,138 54,132 66,130 L92,108 C98,102 106,100 116,100 H156 C166,100 172,104 178,110 L194,130 C212,132 220,142 220,152 V170 Z" fill="{PA}"/>
<path d="M98,126 L112,108 H134 V126Z M142,108 H156 L172,126 H142Z" fill="{K}"/>
<circle cx="80" cy="172" r="19" fill="{K}"/><circle cx="188" cy="172" r="19" fill="{K}"/><circle cx="80" cy="172" r="7" fill="{PA}"/><circle cx="188" cy="172" r="7" fill="{PA}"/>
<path d="M212,140 L246,128 L246,160 Z" fill="{AC}" opacity=".95"/><rect x="10" y="10" width="236" height="90" fill="{K}"/><circle cx="64" cy="48" r="3" fill="{PA}"/><circle cx="150" cy="30" r="2" fill="{PA}"/>'''
sheet=Image.new("RGB",(256*7+8*8,256+16),(13,12,11))
for n,b in I.items():
    p=os.path.join(HERE,f"_i{n}.svg"); open(p,"w").write(wrap(b))
    out=os.path.join(HERE,f"icon_c{n}.png"); subprocess.check_call(["node",os.path.join(ROOT,"art","render_clip.js"),p,out,"256","256"]); os.remove(p)
    sheet.paste(Image.open(out).convert("RGB"),(8+(n-1)*264,8))
sheet.save(os.path.join(HERE,"icons_sheet.png"))

# Rose close-up: soft-lit grayscale face -> 1-bit error-diffusion stipple, accent on the lips.
import subprocess, numpy as np, sys
from PIL import Image
W,H=600,720
def svg(lips_only=False):
    d=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<filter id="b8"><feGaussianBlur stdDeviation="8"/></filter><filter id="b14"><feGaussianBlur stdDeviation="14"/></filter><filter id="b3"><feGaussianBlur stdDeviation="2.2"/></filter><filter id="b30"><feGaussianBlur stdDeviation="30"/></filter>
<linearGradient id="side" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".0"/><stop offset=".55" stop-color="#000" stop-opacity=".0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="#fff"/>
<!-- neck + face -->
<path d="M240,590 L226,720 L374,720 L360,590 Z" fill="#bdbdbd"/>
<path d="M128,250 Q120,430 214,586 Q300,654 386,586 Q480,430 472,250 Q462,110 300,100 Q138,110 128,250 Z" fill="#e6e6e6"/>
<!-- shading -->
<g filter="url(#b30)"><path d="M128,250 Q120,430 214,586 Q300,654 386,586 Q480,430 472,250 L472,120 L128,120Z" fill="url(#side)"/></g>
<g filter="url(#b14)" fill="#000">
 <ellipse cx="200" cy="340" rx="78" ry="38" opacity=".55"/><ellipse cx="400" cy="340" rx="78" ry="38" opacity=".62"/>
 <ellipse cx="200" cy="392" rx="64" ry="14" opacity=".45"/><ellipse cx="400" cy="392" rx="64" ry="14" opacity=".5"/>
 <path d="M276,350 L270,470 L318,480 L330,350Z" opacity=".25"/>
 <ellipse cx="300" cy="500" rx="46" ry="14" opacity=".6"/>
 <ellipse cx="300" cy="610" rx="70" ry="18" opacity=".42"/>
 <ellipse cx="160" cy="470" rx="36" ry="70" opacity=".3"/><ellipse cx="450" cy="470" rx="36" ry="70" opacity=".5"/>
 <ellipse cx="300" cy="640" rx="130" ry="40" opacity=".5"/>
</g>
<!-- nostrils / nose line -->
<g filter="url(#b3)" fill="#000"><ellipse cx="276" cy="494" rx="13" ry="8" opacity=".95"/><ellipse cx="326" cy="494" rx="13" ry="8" opacity=".95"/>
<path d="M262,372 Q252,440 262,476" stroke="#000" stroke-width="5" fill="none" opacity=".7"/></g>
<!-- lips -->
<g id="lips"><path d="M236,560 Q270,538 300,548 Q330,538 366,560 Q330,566 300,568 Q270,566 236,560Z" fill="#2a2a2a"/>
<path d="M240,566 Q300,572 362,566 Q340,606 300,610 Q262,606 240,566Z" fill="#9a9a9a"/><ellipse cx="292" cy="590" rx="22" ry="5" fill="#f2f2f2" opacity=".9"/></g>
<path d="M236,561 Q300,572 366,561" stroke="#000" stroke-width="5" fill="none" stroke-linecap="round" filter="url(#b3)"/>
<!-- eyes -->
<g filter="url(#b3)">
 <ellipse cx="200" cy="336" rx="64" ry="31" fill="#fafafa"/><ellipse cx="400" cy="336" rx="64" ry="31" fill="#fafafa"/>
 <circle cx="196" cy="326" r="28" fill="#4a4a4a"/><circle cx="402" cy="326" r="28" fill="#4a4a4a"/>
 <circle cx="196" cy="326" r="14" fill="#000"/><circle cx="402" cy="326" r="14" fill="#000"/>
 <circle cx="206" cy="316" r="5.5" fill="#fff"/><circle cx="412" cy="316" r="5.5" fill="#fff"/>
 <path d="M140,336 Q200,296 262,332" stroke="#000" stroke-width="9" fill="none" stroke-linecap="round"/>
 <path d="M338,332 Q400,298 462,338" stroke="#000" stroke-width="9" fill="none" stroke-linecap="round"/>
 <path d="M146,342 Q200,366 258,340" stroke="#000" stroke-width="3" fill="none" opacity=".7"/>
 <path d="M342,340 Q402,366 456,344" stroke="#000" stroke-width="3" fill="none" opacity=".7"/>
 <path d="M150,298 Q204,262 262,292" stroke="#000" stroke-width="3" fill="none" opacity=".55"/>
 <path d="M338,292 Q398,262 452,300" stroke="#000" stroke-width="3" fill="none" opacity=".55"/>
 <!-- brows: left raised, right level -->
 <path d="M130,262 Q196,214 270,252 Q200,236 130,262Z" fill="#000"/>
 <path d="M340,262 Q408,246 474,274 Q410,266 340,262Z" fill="#000"/>
</g>
<!-- hair -->
<path d="M0,0 L600,0 L600,720 L520,720 Q520,520 484,330 Q476,220 440,176 Q380,238 330,214 Q304,262 268,208 Q226,250 180,200 Q140,236 120,300 Q96,520 96,720 L0,720Z" fill="#050505"/>
<path d="M110,180 Q130,150 160,140" stroke="#444" stroke-width="3" fill="none" filter="url(#b3)"/>
</svg>'''
    return d
open("test/face_rose.svg","w").write(svg())

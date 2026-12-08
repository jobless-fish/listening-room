import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dlib import *
FIELD="#c4271d"; DARK="#a31c14"
def build():
    cx=528
    face=smooth([(528,190),(600,210),(630,290),(620,370),(588,436),(528,464),(468,436),(436,370),(426,290),(456,210)])
    # bob: round crown, straight sides, blunt angled cut; left side longer, one flipped tip
    bob=("M398,310 C392,210 450,152 530,152 C612,152 668,206 662,310 L668,430 L676,452 L618,470 L604,392 L452,392 L438,476 L384,466 L394,420 Z")
    neck=poly([(488,430),(568,430),(578,520),(478,520)])
    sh=("M486,516 C436,524 362,540 302,566 C240,596 208,654 190,792 L866,792 C848,650 816,596 754,566 C694,540 620,524 570,516 Z")
    band="".join(f'<path d="M{a},{b} C{c},{d} {e},{g} {h},{k}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round"/>' for a,b,c,d,e,g,h,k in
        [(428,520,408,462,452,436,494,452),(628,520,648,462,604,436,562,452)])
    cups=''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="50" transform="rotate({r} {x} {y})" fill="{INK}"/>' for x,y,r in [(420,532,-18),(636,532,18)])
    body=f'<g transform="rotate(2.5 528 520)">{sil(face)+sil(bob)+sil(neck)}</g>'+sil(sh)+band+cups
    eyes=(f'<g transform="rotate(2.5 528 520)">'
          +eye(480,318,82,50,rot=-3,px=0.1,py=0,pr=0.52)       # wide
          +eye(580,328,68,38,rot=5,px=0.1,py=0,pr=0.5,lid=0.12)
          # raised brow over left (viewer's left) eye: white arc, slightly broken
          +f'<path d="M434,258 Q484,218 534,252" fill="none" stroke="#f6f2e8" stroke-width="7" stroke-linecap="round"/>'
          +f'<path d="M552,288 Q586,284 620,296" fill="none" stroke="#f6f2e8" stroke-width="6" stroke-linecap="round"/>'
          +'</g>')
    return svg(FIELD,DARK,body,eyes)
if __name__=="__main__": render(build(),"d_rose")

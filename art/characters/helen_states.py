"""Task B: Helen interview reaction portrait, 4-colour palette, Bayer 4x4 ordered dither, 480x360 -> x2 nearest."""
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from dlib import *
NAVY=(0x0f,0x1b,0x2d); GREEN=(0x3b,0x7a,0x4b); TAN=(0xcd,0xb2,0x7a); BLACK=(0x0d,0x0c,0x0b)
PAL=[BLACK,NAVY,GREEN,TAN]          # level 0..3
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0+1/32
LINES=["HELEN: I have nothing to add.","HELEN: ...Is that recording?","HELEN: I'd rather not go back there.","HELEN: Stop. Please. Not that part.","HELEN: Yes. It was me. It was always me."]
LINES=["HELEN: I have told this before.","HELEN: Is that... still recording?","HELEN: Must we go through it again?","HELEN: I can't. Not that night.","HELEN: Fine. Turn it off. I'm tired."]
# state: (head dx,dy,rot), eye kwargs
def head_parts():
    head=smooth([(528,176),(592,196),(618,266),(612,350),(588,420),(528,456),(468,420),(444,350),(438,266),(464,196)])
    bun=f'<ellipse cx="528" cy="150" rx="54" ry="46" fill="#000"/><ellipse cx="528" cy="172" rx="30" ry="14" fill="#000"/>'
    neck=poly([(488,420),(568,420),(572,520),(484,520)])
    return f'<path d="{head}" fill="#000"/>{bun}<path d="{neck}" fill="#000"/>'
def torso():
    collar=poly([(464,540),(452,440),(490,462),(528,470),(566,462),(604,440),(592,540)])
    sh=("M464,524 C410,534 340,548 286,568 L236,586 C204,606 196,700 192,792 L864,792 C860,700 852,606 820,586 L770,568 C716,548 646,534 592,524 Z")
    return f'<path d="{sh}" fill="#000"/><path d="{collar}" fill="#000"/>'
def E(cx,cy,w,h,**k): return eye(cx,cy,w,h,**k).replace("#f6f2e8","#fff").replace(INK,"#000")
STATES=[
 dict(head=(0,0,0),eyes=lambda:E(496,330,78,42,rot=2,px=0.15,py=0.0,pr=0.5,lid=0.3,lidtilt=-3)+E(588,330,74,40,rot=-2,px=0.15,py=0.0,pr=0.5,lid=0.3,lidtilt=-3)),
 dict(head=(0,6,0),eyes=lambda:E(496,338,78,42,rot=2,px=-0.25,py=1.0,pr=0.5,lid=0.32,lidtilt=-2)+E(588,338,74,40,rot=-2,px=-0.25,py=1.0,pr=0.5,lid=0.32,lidtilt=-2)),
 dict(head=(14,0,6),eyes=lambda:E(512,330,80,40,rot=3,px=0.95,py=0.1,pr=0.55,lid=0.34,lidtilt=-4)+E(602,332,72,37,rot=-1,px=0.95,py=0.1,pr=0.55,lid=0.34,lidtilt=-4)),
 dict(head=(0,-6,0),eyes=lambda:E(494,326,84,64,rot=2,px=0,py=0,pr=0.26)+E(590,326,80,62,rot=-2,px=0,py=0,pr=0.26)),
 dict(head=(-6,34,-5),eyes=lambda:closed_eye(498,336,70,sag=12,rot=-4,col="#fff")+closed_eye(588,336,66,sag=12,rot=-4,col="#fff")),
]
def bg_level(n):
    yy,xx=np.mgrid[0:360,0:480]
    d=np.hypot((xx-240)/1.25,(yy-120))/230.0
    return np.clip(2.0-d*1.15,1.0,2.0)        # green halo behind head fading to navy
def render_state(i):
    st=STATES[i]; dx,dy,rot=st['head']
    s=0.50; ox,oy=-24,-34
    body=(f'<g transform="translate({ox},{oy}) scale({s})"><g transform="translate({dx},{dy}) rotate({rot} 528 520)">{head_parts()}{st["eyes"]()}</g>{torso()}</g>')
    # eyes sit in head group but must stay white: draw as part of group; silhouette black, eyes white, bg grey
    svgt=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="480" height="360"><rect width="480" height="360" fill="#808080"/>{body}</svg>'
    p=os.path.join(HERE,f"_hs{i}.svg"); open(p,"w").write(svgt)
    subprocess.check_call(["node",os.path.join(ROOT,"art","render_clip.js"),p,p[:-4]+".png","480","360"]); os.remove(p)
    g=np.array(Image.open(p[:-4]+".png").convert("L")).astype(float); os.remove(p[:-4]+".png")
    lv=bg_level(360)
    lv=np.where(g<64,0.0,np.where(g>192,3.0,lv))
    # ordered dither: fractional levels only occur in the background halo
    fl=np.floor(lv); fr=lv-fl
    bay=np.tile(BAYER,(90,120))
    out=np.where(fr>bay,fl+1,fl).astype(int)
    img=Image.fromarray(np.array(PAL,dtype=np.uint8)[out])
    # text box strip (hard pixels, no dither)
    d=ImageDraw.Draw(img); d.fontmode="1"
    d.rectangle([0,270,479,359],fill=BLACK); d.rectangle([4,274,475,355],outline=TAN,width=2); d.rectangle([8,278,471,351],outline=GREEN,width=1)
    fnt=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",15)
    fb=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",13)
    name,line=LINES[i].split(": ",1)
    d.rectangle([14,268,14+len(name)*8+14,284],fill=GREEN); d.text((21,269),name,font=fb,fill=BLACK)
    d.text((20,296),line,font=fnt,fill=TAN)
    d.text((20,322),"[%d/4]"%i,font=fb,fill=GREEN); d.text((448,322),"▼",font=fb,fill=TAN)
    return img
if __name__=="__main__":
    ims=[]
    for i in range(5):
        im=render_state(i); big=im.resize((960,720),Image.NEAREST); big.save(os.path.join(HERE,f"helen_state_{i}.png")); ims.append(big)
    sheet=Image.new("RGB",(960*3//2+0,720),NAVY)
    sheet=Image.new("RGB",(480*5+16*6,360+32),NAVY)
    for i,b in enumerate(ims): sheet.paste(b.resize((480,360),Image.NEAREST),(16+i*(496),16))
    sheet=sheet.resize((sheet.width*2,sheet.height*2),Image.NEAREST); sheet.save(os.path.join(HERE,"helen_states.png"))

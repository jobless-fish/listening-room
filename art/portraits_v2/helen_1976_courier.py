import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=560,700; cx=280; TILT=-1.5
E=[dict(x=230,y=308,w=34,up=11,lo=6.5,tilt=3,ir=15,gx=-4,gy=1,lid=0.5,bag=0.12,irv=70,crease=1.3,lash=1.1,pu=0.45),
   dict(x=336,y=306,w=33,up=11,lo=6.5,tilt=3,ir=15,gx=-4,gy=1,lid=0.5,bag=0.1,irv=70,crease=1.3,lash=1.1,pu=0.45)]
levels=[(124,58,62),(166,100,104),(242,114,118),(322,118,122),(396,106,108),(456,86,88),(504,60,60),(534,30,30),(548,10,10)]
F=build_face(W,H,dict(levels=levels,top=124,chin=548,eyes=E,tilt=TILT,nose_y=402,nose_dx=2,nose_w=21,nose_h=28,mouth_y=462,mw=36,mouth_dy=(3,4),
    age=0.18,jowl=0.0,fold=0.35,cheek=0.25,brow_y=(268,266),brow_amp=1.0,sock=1.1,neck=(52,1),neck_depth=44,chin_amp=0.9,lip=0.45,cheekbone=1.5,
    ears=dict(y=345,h=64,w=16,out=4,l=0.9,r=1.0,dy=(0,3)),skin=0.90,seed=61,underlip=0.8,depth=102,temple=0.6,muscle=0.3))
piv=(cx,F.p['chin']+70); L=lambda pts: rotpts(pts,TILT,piv)
body=[(0,H),(0,620),(60,578),(150,552),(222,546),(280,570),(338,546),(410,552),(500,578),(560,620),(560,H)]
add_poly(F,body,55,10,0.18,smooth=False)
# 70s blouse: big pointed collars, pale
add_poly(F,[(222,546),(262,552),(284,620),(240,700),(160,690),(180,590)],10,1.5,0.74,'add',smooth=False)
add_poly(F,[(338,546),(298,552),(276,620),(320,700),(400,690),(380,590)],10,1.5,0.74,'add',smooth=False)
add_poly(F,[(300,620),(330,612),(338,644),(306,650)],14,3,0.9,'add')   # brooch
# 1970s set hair: back volume with flipped ends at jaw, side part (viewer-left)
back=L([(150,330),(138,240),(150,166),(200,116),(280,102),(360,116),(410,166),(422,240),(412,330),(428,420),(404,460),(376,430),(346,340),(330,230),(230,230),(214,340),(184,430),(156,460),(132,420)])
add_poly(F,back,44,8,0.34,'max')
top=L([(150,300),(142,230),(156,170),(206,120),(286,104),(360,118),(412,170),(424,236),(410,310),(396,300),(388,236),(350,184),(298,160),(250,182),(214,230),(196,300),(172,330)])
mk=add_poly(F,top,10,6,0.42,'add')
for pts in ([(210,160),(262,130),(330,130),(396,170)],[(190,210),(236,160),(300,146),(360,160)],[(160,300),(158,220),(190,156),(240,124)],[(412,310),(420,240),(404,180),(360,136)],[(150,380),(138,330),(150,260)],[(410,380),(424,330),(414,260)]):
    F.z+=ridge(F,L(pts),11,2.8,11)*(mk>0.3)
o=[]
o.append(lines([([(190,222),(280,215),(364,219)],1.6,.1),([(172,300),(158,294)],1.6,.25),([(398,298),(414,293)],1.6,.25),([(238,440),(232,462),(238,482)],2,.2),([(318,440),(326,462),(320,482)],2,.2)],0,"b2"))
o.append(eye(E[0],-1)); o.append(eye(E[1],1))
o.append(brow(258,272,190,262,7,8,seed=1,col=50,n=60,tilt_in=2)); o.append(brow(308,270,376,262,7,8,seed=2,col=50,n=60,tilt_in=2))
o.append(f'<ellipse cx="{284}" cy="{410}" rx="17" ry="4" fill="#000" opacity=".45" filter="url(#b2)"/>')
o.append(mouth(cx+1,462,36,6,2,4,upl=0.8,vals=(52,100)))
hi,lo=200,30
o.append(strands([(210,160),(262,130),(330,130),(396,170)],[(190,140),(262,100),(340,100),(412,160)],70,hi,lo,seed=3,bend=6,w=(.7,1.5),lightx=260))
o.append(strands([(160,300),(158,220),(190,156)],[(138,320),(134,220),(176,130)],40,hi,lo,seed=4,bend=5,w=(.7,1.4),lightx=200))
o.append(strands([(412,310),(420,240),(404,180)],[(430,330),(440,240),(416,160)],40,hi,lo,seed=5,bend=5,w=(.7,1.4),lightx=200))
o.append(strands([(150,380),(138,330)],[(136,440),(120,420)],20,hi,lo,seed=6,bend=6,w=(.7,1.4),lightx=200))
o.append(strands([(410,380),(424,330)],[(424,440),(440,420)],20,hi,lo,seed=7,bend=6,w=(.7,1.4),lightx=200))
fault=dict(crease=(430,0,560,120),flash=None,vig=0.35)
def halftone_fine(a,out,cell=4.2,ang=45,S=4):
    h,w=a.shape; a=np.clip((a-0.5)*1.05+0.5,0,1)**0.85
    A=blur(a,cell*0.45); th=math.radians(ang); c,s=math.cos(th),math.sin(th)
    big=Image.new("L",(w*S//2,h*S//2),255); dr=ImageDraw.Draw(big); k=S/2
    R=int(math.hypot(w,h)/cell)+2
    for u in range(-R,R):
        for v in range(-R,R):
            x=(u*c-v*s)*cell+w/2; y=(u*s+v*c)*cell+h/2
            if x<0 or y<0 or x>=w or y>=h: continue
            d=1-A[int(y),int(x)]
            if d<0.04: continue
            r=cell*math.sqrt(d/math.pi)*1.12*k
            dr.ellipse([x*k-r,y*k-r,x*k+r,y*k+r],fill=0)
    big=big.filter(ImageFilter.GaussianBlur(0.9*k*0.5))
    b=np.asarray(big,np.float32)/255; rng=np.random.default_rng(4); b=b+rng.normal(0,0.04,b.shape)
    rgb=np.where((b>0.5)[...,None],PAPER,INK).astype(np.uint8); Image.fromarray(rgb).save(out)
if __name__=="__main__":
    from PIL import ImageFilter
    finish("helen_1976_courier",F,''.join(o),W,H,fault=fault,bg=(0.82,0.62),tone_kw=dict(fill=0.34,hard=(-0.2,1.0),amb=0.24,L=(-0.55,-0.36,0.78),cast=0.5))
    a=np.asarray(Image.open(f"{TMP}/helen_1976_courier_final_gray.png"),np.float32)/255
    halftone_fine(a,os.path.join(HERE,"helen_1976_courier.png"))

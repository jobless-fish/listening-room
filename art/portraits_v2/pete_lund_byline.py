import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=560,700; cx=280; TILT=3
E=[dict(x=216,y=306,w=38,up=12,lo=7,tilt=2,ir=16,gx=10,gy=1,lid=0.45,bag=0.9,irv=92,crease=1.2,lash=0.8),
   dict(x=342,y=311,w=34,up=9,lo=6,tilt=3,ir=14,gx=9,gy=1,lid=0.65,bag=0.8,irv=92,crease=1.0,lash=0.8)]
levels=[(118,58,64),(160,106,112),(240,132,138),(320,142,150),(400,140,148),(450,128,134),(495,102,106),(525,66,68),(545,34,36)]
F=build_face(W,H,dict(levels=levels,top=118,chin=545,eyes=E,tilt=TILT,nose_y=392,nose_dx=6,nose_w=30,nose_h=32,mouth_y=448,mw=50,mouth_dy=(-14,2),
    age=0.6,jowl=1.3,fold=0.55,cheek=0.25,brow_y=(248,241),brow_amp=1.3,sock=0.8,neck=(104,-6),neck_depth=62,chin_amp=1.4,lip=0.7,
    ears=dict(y=335,h=78,w=20,out=6,l=1.0,r=0.85,dy=(0,6)),skin=0.84,seed=4,muscle=0.8,jaw_amp=0.5))
piv=(cx,F.p['chin']+70)
# body: shoulders, shirt collar, tie
sh=rotpts([(0,H),(0,640),(80,590),(170,566),(230,560)],0,piv)
body=[(0,H),(0,610),(60,580),(150,560),(205,552),(280,575),(355,552),(410,560),(500,580),(560,610),(560,H)]
add_poly(F,body,66,10,0.16,smooth=False)
col=[(200,550),(250,556),(280,615),(262,700),(206,700),(176,590)]; col2=[(360,550),(310,556),(280,615),(298,700),(354,700),(384,590)]
add_poly(F,col,9,1.5,0.82,'add',smooth=False); add_poly(F,col2,9,1.5,0.82,'add',smooth=False)
tie=[(264,585),(296,585),(302,625),(316,700),(244,700),(258,625)]
add_poly(F,tie,10,2,0.22,'add',smooth=False)
# hair: sparse grey sides/back + comb-over band (rotated by tilt for z/alb)
L=lambda pts: rotpts(pts,TILT,piv)
add_poly(F,L([(150,300),(142,230),(150,170),(190,140),(205,170),(185,230),(182,300),(168,318)]),20,3,0.42,'add')
add_poly(F,L([(410,300),(418,230),(410,170),(372,140),(358,170),(378,230),(376,300),(392,318)]),20,3,0.42,'add')
mk=add_poly(F,L([(160,190),(215,136),(300,120),(385,138),(395,158),(330,150),(250,168),(185,215)]),10,2,0.5,'add')
F.z+=ridge(F,L([(176,200),(230,150),(310,140),(390,150)]),7,2.2,5)*(mk>0.3)+ridge(F,L([(186,214),(240,164),(320,160),(386,168)]),7,2.2,5)*(mk>0.3)
# overlay
o=[]
# tie texture & shirt details
o.append('<g fill="none" stroke="#000" stroke-linecap="round" opacity=".55">'+''.join(f'<path d="M{260+i*7},{590+i*3} L{248+i*10},{690}" stroke-width="1.4"/>' for i in range(7))+'</g>')
o.append(f'<path d="M{cx-60},{552} Q{cx},{585} {cx+60},{552}" stroke="#000" stroke-width="3" fill="none" opacity=".6" filter="url(#b1)"/>')
o.append(f'<ellipse cx="{cx+4}" cy="620" rx="24" ry="12" fill="#000" opacity=".5" filter="url(#b2)"/>')   # knot shadow
# wrinkles
o.append(lines([([(160,238),(230,230),(290,236),(360,232),(410,238)],2,.18),([(166,254),(240,246),(300,250),(400,248)],1.6,.14),
  ([(176,206),(260,200),(340,204),(392,206)],1.5,.1),
  ([(168,296),(150,288)],2,.4),([(164,306),(144,306)],2,.35),([(166,318),(148,326)],2,.3),
  ([(402,300),(422,292)],2,.4),([(406,311),(426,311)],2,.35),([(404,322),(422,332)],2,.3),
  ([(240,480),(280,488),(320,482)],2.4,.22),([(250,500),(280,506),(312,500)],2,.16),
  ([(160,560),(280,586),(400,560)],2,.12)],0,"b2"))
# eyes + brows
o.append(eye(E[0],-1)); o.append(eye(E[1],1))
o.append(brow(250,254,172,238,10,13,seed=1,col=70,n=90))   # left (viewer) brow: inner->outer
o.append(brow(308,248,402,236,12,14,seed=2,col=62,n=90,tilt_in=3))
# nose shadows/nostril darkness
o.append(f'<ellipse cx="{286}" cy="{401}" rx="22" ry="5" fill="#000" opacity=".5" filter="url(#b2)"/>')
# mouth
o.append(mouth(cx+1,448,50,9,-14,2,upl=0.8,vals=(34,110)))
# moustache (grey-brown, hair strokes)
rnd=random.Random(8); ms=[]
for k in range(220):
    t=rnd.uniform(-1,1); sx=cx+4+t*50; sy=406+abs(t)*8+rnd.uniform(-2,3); ex=cx+4+t*74; ey_=432+abs(t)*8+rnd.uniform(-4,6)
    ms.append(f'<path d="M{sx:.1f},{sy:.1f} Q{(sx+ex)/2+t*6:.1f},{(sy+ey_)/2:.1f} {ex:.1f},{ey_:.1f}" stroke="{g(rnd.choice([55,70,120,150]))}" stroke-width="{rnd.uniform(1,2.2):.1f}" opacity="{rnd.uniform(.6,1):.2f}"/>')
o.append('<g fill="none" stroke-linecap="round">'+''.join(ms)+'</g>')
# stubble shadow on jowls
o.append('<g fill="#000" opacity=".28">'+''.join(f'<circle cx="{rnd.uniform(160,400):.0f}" cy="{rnd.uniform(430,540):.0f}" r="1.1"/>' for _ in range(500) if True)+'</g>')
# hair strands
hi,lo=175,50
o.append(strands([(150,310),(142,240),(150,176),(190,142)],[(138,300),(126,236),(136,168),(188,128)],70,hi,lo,seed=3,bend=6,w=(.7,1.6),lightx=160))
o.append(strands([(410,310),(418,240),(410,176),(372,142)],[(424,300),(434,236),(424,168),(374,126)],60,hi,lo,seed=4,bend=6,w=(.7,1.6),lightx=160))
o.append(strands([(176,200),(215,150),(290,126),(380,140)],[(168,160),(240,126),(330,114),(398,150)],50,hi,lo,seed=5,bend=4,w=(.8,1.8),lightx=300))
o.append(strands([(178,188),(240,148),(330,146),(392,156)],[(186,226),(250,172),(330,160),(386,184)],35,hi,lo,seed=6,bend=6,w=(.7,1.4),lightx=240,op=(.2,.6)))
# glasses
o.append(glasses((216,342),(310,314),50,40,t=7,shape='rr',r=10,col=20,arm=(0,0)))
fault=dict(crease=(-20,640,300,700),flash=[(190,290,26,0.5),(320,300,22,0.35)])
if __name__=="__main__":
    finish("pete_lund_byline",F,''.join(o),W,H,fault=fault,bg=(0.84,0.60))

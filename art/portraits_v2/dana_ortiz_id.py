import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=560,700; cx=280; TILT=1.5
E=[dict(x=222,y=306,w=36,up=13,lo=8,tilt=2,ir=17,gx=2,gy=0,lid=0.1,bag=0.25,irv=70,crease=1.1,lash=1.2,pu=0.38),
   dict(x=340,y=304,w=33,up=11.5,lo=7,tilt=3,ir=16,gx=2,gy=0,lid=0.15,bag=0.25,irv=70,crease=1.1,lash=1.1,pu=0.38)]
levels=[(120,66,70),(158,108,106),(240,122,120),(320,126,124),(395,122,118),(455,106,102),(505,76,72),(535,44,42),(552,22,22)]
F=build_face(W,H,dict(levels=levels,top=120,chin=552,eyes=E,tilt=TILT,nose_y=398,nose_dx=-3,nose_w=26,nose_h=27,mouth_y=455,mw=46,mouth_dy=(0,3),
    age=0.25,jowl=0.0,fold=0.35,cheek=0.6,brow_y=(262,260),brow_amp=1.0,sock=0.9,neck=(66,0),neck_depth=50,chin_amp=1.1,lip=1.3,cheekbone=1.1,
    ears=dict(y=345,h=64,w=17,out=4,l=1.0,r=0.9,dy=(0,4)),skin=0.70,seed=31,muscle=0.5,underlip=1.1))
piv=(cx,F.p['chin']+70); L=lambda pts: rotpts(pts,TILT,piv)
body=[(0,H),(0,620),(70,580),(170,562),(225,556),(280,584),(335,556),(390,562),(490,580),(560,620),(560,H)]
add_poly(F,body,60,10,0.13,smooth=False)
add_poly(F,[(222,556),(280,600),(338,556),(352,576),(280,640),(208,576)],6,1.2,0.34,'add',smooth=False)   # tee neckline
# lanyard strap (ID clip) diagonal
add_poly(F,[(396,562),(416,568),(318,700),(290,700)],5,1,0.72,'add',smooth=False)
# curly hair: z bumps
hair_region=L([(140,330),(128,250),(132,190),(160,140),(210,106),(290,92),(366,104),(414,140),(436,196),(436,250),(424,330),(410,300),(400,215),(380,170),(330,150),(250,148),(190,170),(168,220),(158,300)])
mk=add_poly(F,hair_region,40,8,0.34,'max')
F.z+=curls(F,hair_region,520,11,20,seed=2)*(mk>0.3)
F.z=np.where(mk>0.3,F.z+0,F.z)
o=[]
o.append(lines([([(210,208),(280,201),(350,205)],1.6,.1),([(163,300),(146,294)],1.8,.3),([(402,298),(420,293)],1.8,.3),([(240,562),(280,612),(320,562)],2,.3)],0,"b2"))
o.append(eye(E[0],-1)); o.append(eye(E[1],1))
o.append(brow(252,262,176,254,11,11,seed=1,col=42,n=90)); o.append(brow(308,260,400,252,11,11,seed=2,col=42,n=90))
o.append(f'<ellipse cx="{282}" cy="{407}" rx="20" ry="4.5" fill="#000" opacity=".5" filter="url(#b2)"/>')
o.append(mouth(cx+1,455,46,9,0,3,upl=1.0,vals=(46,118)))
# curl highlight rings
rnd=random.Random(9); cr=[]
for _ in range(230):
    px=rnd.uniform(140,430); py=rnd.uniform(96,300)
    pp=rotpts([(px,py)],-TILT,piv)[0]
    inside=((px-cx)/150)**2+((py-205)/118)**2<1.0 and py<235 or (abs(px-cx)>118 and py<330 and ((px-cx)/165)**2+((py-215)/130)**2<1.05)
    if not inside or (abs(px-cx)<95 and py>150 and py<260): continue
    r=rnd.uniform(5,10); lit=px<cx+30
    cr.append(f'<path d="M{px-r:.1f},{py:.1f} A{r:.1f},{r:.1f} 0 1 1 {px+r*0.3:.1f},{py+r*0.9:.1f}" stroke="{g(200 if lit else 90)}" stroke-width="{rnd.uniform(1.2,2.6):.1f}" opacity="{rnd.uniform(.35,.85):.2f}"/>')
o.append('<g fill="none" stroke-linecap="round">'+''.join(cr)+'</g>')
# ID clip card corner & flash on forehead
o.append('<rect x="372" y="640" width="64" height="48" rx="4" fill="#bbb" stroke="#111" stroke-width="3" transform="rotate(-18 400 660)"/><rect x="384" y="652" width="40" height="8" fill="#111" transform="rotate(-18 400 660)"/>')
fault=dict(crease=(0,160,300,0),flash=None)
if __name__=="__main__":
    finish("dana_ortiz_id",F,''.join(o),W,H,fault=fault,bg=(0.86,0.74),tone_kw=dict(fill=0.30,cast=0.5,L=(-0.62,-0.4,0.75)))

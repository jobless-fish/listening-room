import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=560,700; cx=280; TILT=-5
E=[dict(x=226,y=304,w=36,up=14,lo=8,tilt=3,ir=16,gx=5,gy=0,lid=0.3,bag=0.15,irv=80,crease=1.2,lash=1.15,pu=0.42),
   dict(x=336,y=300,w=31,up=10,lo=7,tilt=4,ir=14,gx=5,gy=1,lid=0.55,bag=0.2,irv=80,crease=0.9,lash=1.0,pu=0.42)]
levels=[(122,62,66),(162,104,108),(238,122,126),(320,126,130),(392,118,122),(448,102,104),(496,68,70),(522,34,34),(534,14,14)]
F=build_face(W,H,dict(levels=levels,top=122,chin=534,eyes=E,tilt=TILT,nose_y=392,nose_dx=4,nose_w=22,nose_h=26,mouth_y=450,mw=40,mouth_dy=(5,-9),
    age=0.0,jowl=0.0,fold=0.1,cheek=0.2,brow_y=(266,238),brow_amp=1.0,sock=0.9,neck=(54,0),neck_depth=44,chin_amp=0.8,lip=1.2,cheekbone=1.0,
    ears=dict(y=340,h=62,w=16,out=4,l=1.0,r=0.9,dy=(0,5)),skin=0.86,seed=41,underlip=1.0,depth=108))
piv=(cx,F.p['chin']+70); L=lambda pts: rotpts(pts,TILT,piv)
# jacket + tee
body=[(0,H),(0,630),(60,590),(150,560),(222,550),(280,572),(338,550),(410,560),(500,590),(560,630),(560,H)]
add_poly(F,body,60,10,0.34,smooth=False)
add_poly(F,[(222,550),(280,610),(338,550),(350,580),(280,680),(210,580)],5,1,0.80,'add',smooth=False)
add_poly(F,[(196,556),(236,548),(252,620),(190,700),(150,700),(150,610)],10,1.5,0.30,'add',smooth=False)
add_poly(F,[(364,556),(324,548),(308,620),(370,700),(410,700),(410,610)],10,1.5,0.30,'add',smooth=False)
# headphones around neck: band + cups
add_poly(F,[(160,556),(194,580),(232,620),(230,632),(190,606),(150,576)],12,2,0.12,'add',smooth=False)
add_poly(F,[(400,556),(366,580),(328,620),(330,632),(370,606),(410,576)],12,2,0.12,'add',smooth=False)
cup=F.poly_mask([(140,610),(214,625),(216,700),(130,700)]); F.z=np.maximum(F.z,blur(cup,4)*34); F.alb=F.alb*(1-cup)+0.10*cup; F.m=np.maximum(F.m,cup)
# bob hair: back mass (behind head), long right side (viewer right) falls forward, left tucked behind ear
back=L([(150,300),(134,230),(146,160),(200,108),(280,94),(360,108),(414,160),(428,236),(424,340),(414,430),(380,458),(344,444),(346,330),(330,260),(230,240),(196,260),(170,310)])
add_poly(F,back,64,8,0.11,'max')
fring=L([(156,262),(150,200),(170,150),(222,114),(292,104),(356,114),(404,156),(418,230),(416,300),(412,350),(396,388),(372,360),(370,300),(352,262),(312,244),(270,254),(236,252),(196,262),(176,290),(166,296)])
mk=add_poly(F,fring,22,5,0.14,'add')
F.z+=(ridge(F,L([(188,258),(210,200),(260,146),(330,120)]),9,2.4,7)+ridge(F,L([(176,260),(190,196),(230,140),(300,116)]),9,2.4,7)
  +ridge(F,L([(396,330),(404,260),(398,190),(360,140)]),10,2.4,8)+ridge(F,L([(386,344),(398,270),(386,196),(344,148)]),10,2.4,8)
  +ridge(F,L([(160,300),(152,230),(168,170),(214,128)]),9,2.4,7))*(mk>0.3)
o=[]
o.append('<g fill="none" stroke="#000" stroke-width="1.6" opacity=".4">'+''.join(f'<path d="M{190+i*14},{570+i*3} l{-16+i*3},{90}"/>' for i in range(5))+'</g>')
o.append(lines([([(212,226),(260,220),(320,222),(366,226)],1.6,.1),([(182,300),(168,296)],1.6,.22),([(398,296),(412,291)],1.6,.22)],0,"b2"))
o.append(eye(E[0],-1)); o.append(eye(E[1],1))
o.append(brow(254,262,186,264,9,9,seed=1,col=30,n=80)); o.append(brow(308,244,388,232,17,9,seed=2,col=30,n=80))   # right brow raised, arched
o.append(f'<ellipse cx="{286}" cy="{401}" rx="19" ry="4" fill="#000" opacity=".45" filter="url(#b2)"/>')
o.append(mouth(cx+2,450,40,8,5,-9,upl=1.0,vals=(46,112)))
hi,lo=215,18
o.append(strands([(190,260),(212,200),(262,150),(330,124)],[(150,300),(160,200),(220,114),(310,102)],85,hi,lo,seed=3,bend=7,w=(.6,1.6),lightx=240))
o.append(strands([(398,330),(404,260),(398,190),(360,140)],[(416,420),(424,300),(414,190),(374,126)],70,hi,lo,seed=4,bend=8,w=(.7,1.6),lightx=240))
o.append(strands([(160,300),(152,230),(168,170),(214,128)],[(148,340),(138,230),(158,150),(206,110)],40,hi,lo,seed=6,bend=5,w=(.6,1.3),lightx=240))
fault=dict(crease=(0,380,200,700),flash=[(240,170,36,0.3)])
if __name__=="__main__":
    finish("rose_press_pass",F,''.join(o),W,H,fault=fault,bg=(0.84,0.66))

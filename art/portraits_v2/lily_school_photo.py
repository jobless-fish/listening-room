import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=560,700; cx=280; TILT=4
E=[dict(x=232,y=312,w=34,up=11,lo=7,tilt=3,ir=15,gx=-2,gy=6,lid=0.75,bag=0.1,irv=75,crease=1.0,lash=1.4,pu=0.46),
   dict(x=334,y=309,w=33,up=10,lo=7,tilt=3,ir=15,gx=-2,gy=6,lid=0.7,bag=0.1,irv=75,crease=1.0,lash=1.4,pu=0.46)]
levels=[(126,54,58),(168,94,98),(244,108,112),(326,110,114),(400,100,104),(458,80,82),(505,54,54),(533,24,24),(546,8,8)]
F=build_face(W,H,dict(levels=levels,top=126,chin=546,eyes=E,tilt=TILT,nose_y=404,nose_dx=-2,nose_w=18,nose_h=22,mouth_y=462,mw=34,mouth_dy=(2,0),
    age=0.0,jowl=0.0,fold=0.0,cheek=0.1,brow_y=(272,270),brow_amp=0.6,sock=0.6,neck=(48,0),neck_depth=40,chin_amp=0.7,lip=1.2,cheekbone=0.8,
    ears=None,skin=0.88,seed=51,underlip=1.0,depth=100,forehead=0.8))
piv=(cx,F.p['chin']+70); L=lambda pts: rotpts(pts,TILT,piv)
body=[(0,H),(0,640),(60,600),(150,572),(222,564),(280,586),(338,564),(410,572),(500,600),(560,640),(560,H)]
add_poly(F,body,55,10,0.26,smooth=False)
add_poly(F,[(216,566),(280,640),(344,566),(360,590),(280,690),(200,590)],5,1,0.78,'add',smooth=False)
# long hair: back mass behind shoulders and in front down both sides (viewer-left side thicker), part at x~268
back=L([(160,320),(142,240),(150,160),(206,108),(280,96),(352,108),(408,160),(420,240),(414,320),(430,520),(440,700),(110,700),(122,520)])
add_poly(F,back,46,10,0.20,'max')
lfront=L([(174,320),(156,260),(158,200),(186,150),(240,116),(268,112),(262,150),(236,190),(214,240),(204,320),(198,420),(206,540),(210,700),(130,700),(138,540),(160,420)])
rfront=L([(396,320),(406,260),(402,200),(376,150),(330,118),(288,112),(284,150),(312,186),(344,230),(360,300),(366,420),(372,540),(380,700),(450,700),(418,540),(404,420)])
m1=add_poly(F,lfront,14,7,0.26,'add'); m2=add_poly(F,rfront,14,7,0.26,'add')
for pts,m in (([(250,126),(222,180),(196,260),(184,360),(178,470),(176,600)],m1),([(250,132),(218,200),(190,280),(176,380),(166,500),(160,620)],m1),([(236,122),(206,170),(180,250),(168,350)],m1),
      ([(298,126),(330,180),(360,270),(376,400),(388,540),(392,690)],m2),([(316,122),(350,170),(384,250),(396,350)],m2),([(306,132),(344,200),(366,300),(380,430),(398,580)],m2)):
    F.z+=ridge(F,L(pts),11,2.6,7)*(m>0.3)
o=[]
o.append('<g fill="none" stroke="#000" stroke-width="1.5" opacity=".3">'+''.join(f'<path d="M{200+i*22},{590+i*2} l-4,100"/>' for i in range(6))+'</g>')
o.append(lines([([(160,310)],1,0)],0,"b2"))
o.append(eye(E[0],-1)); o.append(eye(E[1],1))
o.append(brow(256,272,196,264,6,6,seed=1,col=50,n=55)); o.append(brow(306,270,368,262,6,6,seed=2,col=50,n=55))
o.append(f'<ellipse cx="{282}" cy="{413}" rx="15" ry="3.5" fill="#000" opacity=".4" filter="url(#b2)"/>')
o.append(mouth(cx+1,462,34,8,2,0,upl=1.0,vals=(70,128)))
hi,lo=205,16
o.append(strands([(250,126),(222,180),(196,260),(184,360)],[(210,112),(168,200),(140,330),(130,520)],100,hi,lo,seed=3,bend=6,w=(.6,1.5),lightx=230))
o.append(strands([(298,126),(330,180),(360,270),(376,400)],[(344,110),(398,200),(420,330),(428,520)],80,hi,lo,seed=4,bend=6,w=(.6,1.5),lightx=230))
o.append(strands([(190,420),(180,520),(176,640)],[(176,430),(158,540),(150,690)],40,hi,lo,seed=7,bend=5,w=(.6,1.3),lightx=230))
# soft mottled school backdrop
bgx=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.7}" fill="#fff" opacity=".10" filter="url(#b10)"/>' for x,y,r in ((120,160,110),(470,300,90),(90,520,100),(480,100,80)))
fault=dict(crease=(560,300,300,700),flash=[(150,140,60,0.12)])
if __name__=="__main__":
    finish("lily_school_photo",F,''.join(o),W,H,fault=fault,bg=(0.74,0.58),bg_extra=bgx,tone_kw=dict(hard=(-0.3,1.0),cast=0.4,fill=0.28,amb=0.2))

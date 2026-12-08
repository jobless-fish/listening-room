import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from facelib2 import *
W,H=560,700; cx=280; TILT=-2.5
E=[dict(x=218,y=314,w=35,up=10,lo=7,tilt=-1,ir=15,gx=-3,gy=-1,lid=0.5,bag=1.0,irv=105,crease=1.3,lash=0.55,pu=0.45),
   dict(x=342,y=309,w=33,up=11,lo=7,tilt=0,ir=15,gx=-3,gy=-1,lid=0.35,bag=0.9,irv=105,crease=1.1,lash=0.55,pu=0.45)]
levels=[(125,66,70),(165,112,116),(245,132,136),(330,140,140),(410,140,138),(470,134,130),(515,108,104),(548,66,64),(566,34,34)]
F=build_face(W,H,dict(levels=levels,top=125,chin=566,eyes=E,tilt=TILT,nose_y=404,nose_dx=-5,nose_w=31,nose_h=26,mouth_y=466,mw=58,mouth_dy=(-11,-14),
    age=0.95,jowl=0.7,fold=0.9,cheek=0.5,brow_y=(262,267),brow_amp=1.1,sock=1.1,neck=(86,5),neck_depth=54,chin_amp=1.1,lip=0.5,cheekbone=1.1,
    ears=dict(y=345,h=88,w=22,out=5,l=1.15,r=1.0,dy=(-3,4)),skin=0.76,seed=11,muscle=1.0,temple=0.8,adam=0.6))
piv=(cx,F.p['chin']+70); L=lambda pts: rotpts(pts,TILT,piv)
body=[(0,H),(0,610),(50,588),(140,572),(215,566),(280,590),(345,566),(420,572),(510,588),(560,610),(560,H)]
add_poly(F,body,66,10,0.30,smooth=False)
add_poly(F,[(205,566),(262,572),(282,640),(240,700),(190,700),(176,610)],9,1.5,0.62,'add',smooth=False)
add_poly(F,[(355,566),(298,572),(278,640),(320,700),(370,700),(384,610)],9,1.5,0.62,'add',smooth=False)
add_poly(F,[(320,640),(378,636),(380,690),(322,694)],6,1.2,0.5,'add',smooth=False)   # pocket
# sparse hair: sides and thin wisps over crown
add_poly(F,L([(152,330),(142,260),(150,200),(176,172),(188,200),(180,260),(184,320),(170,340)]),11,6,0.5,'add')
add_poly(F,L([(408,330),(418,260),(410,200),(384,172),(372,200),(380,260),(376,320),(390,340)]),11,6,0.5,'add')
o=[]
o.append(f'<path d="M{cx-60},{574} Q{cx},{606} {cx+60},{574}" stroke="#000" stroke-width="3" fill="none" opacity=".6" filter="url(#b1)"/>')
o.append('<path d="M326,646 l50,-3 M326,660 l50,-3" stroke="#000" stroke-width="1.5" opacity=".4"/><rect x="358" y="618" width="5" height="36" fill="#eee" opacity=".85"/><rect x="358" y="618" width="5" height="9" fill="#111"/>')
o.append('<g stroke="#000" stroke-width="1.6" opacity=".45" fill="none">'+''.join(f'<path d="M{60+i*95},{H} q10,-60 {-20+i*5},-110"/>' for i in range(6))+'</g>')
o.append(lines([([(166,218),(230,210),(300,214),(380,210),(404,218)],2.4,.2),([(172,238),(250,228),(310,233),(398,230)],2,.18),([(180,258),(260,250),(320,254),(390,254)],1.8,.12),
 ([(164,306),(144,296)],2.4,.5),([(162,318),(140,320)],2.4,.45),([(166,332),(146,344)],2.4,.4),([(158,346),(142,362)],2,.3),
 ([(404,300),(424,292)],2.4,.5),([(408,312),(430,314)],2.4,.45),([(406,326),(426,340)],2.4,.4),
 ([(230,350),(250,372),(290,382)],2,.2),([(330,342),(318,366)],2,.2),
 ([(206,270),(214,262)],1.5,.3),([(316,258),(326,264)],1.5,.3)],0,"b2"))
o.append(eye(E[0],-1)); o.append(eye(E[1],1))
o.append(brow(252,266,168,258,9,13,seed=1,col=95,n=80,tilt_in=4)); o.append(brow(308,266,408,262,8,13,seed=2,col=85,n=80,tilt_in=6))
o.append(f'<ellipse cx="{279}" cy="{412}" rx="22" ry="5" fill="#000" opacity=".5" filter="url(#b2)"/>')
o.append(mouth(cx-3,466,58,9,-11,-14,upl=1.0,teeth=dict(open=1.25,gap=0.3,tone=214)))
rnd=random.Random(5)
o.append('<g fill="#000" opacity=".3">'+''.join(f'<circle cx="{rnd.uniform(150,410):.0f}" cy="{rnd.uniform(440,550):.0f}" r="1.2"/>' for _ in range(700))+'</g>')
hi,lo=190,70
o.append(strands([(152,330),(142,260),(150,200),(176,172)],[(140,320),(128,256),(138,196),(174,160)],45,hi,lo,seed=3,bend=5,w=(.7,1.4),lightx=150))
o.append(strands([(408,330),(418,260),(410,200),(384,172)],[(422,320),(434,256),(424,196),(386,158)],40,hi,lo,seed=4,bend=5,w=(.7,1.4),lightx=150))
# thin wisps combed from left over the crown
o.append(strands([(182,190),(210,160),(260,140),(330,140)],[(190,166),(250,132),(320,128),(392,150)],26,hi,lo,seed=5,bend=9,w=(.6,1.2),lightx=260,op=(.3,.7)))
fault=dict(crease=(250,0,560,380),flash=[(150,230,40,0.18)])
if __name__=="__main__":
    finish("walter_kemp_obit",F,''.join(o),W,H,fault=fault,bg=(0.82,0.62))

import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ending: the tidy story. The rotary phone rings in the dark (Pete: "It's missing the road.").
# Its cord runs out and becomes County Road 9, lit white by headlights, with skid marks and a
# piece cut clean out of it. A bent bicycle wheel at the edge. Sick yellow: the centre line only.
c=Card("ending_tidy_story","ink",acc=YEL,seed=808)
CX=528
# ---------------- the road (lit by headlights) in perspective, from the phone down to the viewer
Y0,Y1=432,800
cxf=lambda y:CX+40+math.sin((y-Y0)/110)*34
hwf=lambda y:6+((y-Y0)/(Y1-Y0))**1.35*430
ys=[Y0+k*(Y1-Y0)/60 for k in range(61)]
L=[(cxf(y)-hwf(y),y) for y in ys]; R=[(cxf(y)+hwf(y),y) for y in ys]; ctr=[(cxf(y),y) for y in ys]; n=len(ys)
poly=L+R[::-1]
road=P(rag(poly,2,7)); c.shape(road,PAPER,"none",0)
c.hatch(road,bbox(poly),2,6,1.1,INK,dens=lambda x,y:max(0,(520-y)/90)+.06,seglen=(20,70))
for side in (L,R): c.shape(P(rag(side,1,6,closed=False),False),"none",INK,4)
gi0,gi1=int(n*.58),int(n*.74)
# skid marks
for off in (-.45,.38):
    pts=[(cxf(y)+hwf(y)*(off+math.sin((y-Y0)/40)*.12),y) for y in ys[int(n*.12):gi0+1]]
    pl,_,_=ribbon(pts,3,30)
    c.shape(P(rag(pl,1.5,5)),INK,"none",0,fop=.92)
# yellow centre dashes (the accent)
for i in range(1,n-1,3):
    if gi0-2<=i<=gi1+1: continue
    t=(ys[i]-Y0)/(Y1-Y0); w=2+t*16
    a_,b_=ctr[i],ctr[min(i+1,n-1)]
    c.shape(P(ribbon([a_,(b_[0],b_[1]+2)],w,w*1.1)[0]),YEL,"none",0)
# the cut: a section missing, black void, scissor-clean edges
gp=[(L[gi0][0]-6,L[gi0][1]),(L[gi1][0]-6,L[gi1][1]),(R[gi1][0]+6,R[gi1][1]),(R[gi0][0]+6,R[gi0][1])]
c.shape(P(gp),INK,"none",0)
for a_,b_ in ((L[gi0],R[gi0]),(L[gi1],R[gi1])):
    c.line(a_,b_,3,PAPER)
c.shape(P([(L[gi0][0],L[gi0][1]+14),(R[gi0][0],R[gi0][1]+14)],False),"none",PAPER,1.6,dash="12 9",op=.7)
# bent bicycle wheel in the ditch at the right shoulder, rim-lit
WX,WY=920,600
c.add(f'<g transform="translate({WX} {WY}) rotate(-28) scale(1 .62) translate({-WX} {-WY})">')
wh=[(WX+math.cos(t)*62,WY+math.sin(t)*58+math.sin(2*t)*30*math.cos(t)+ (18 if 1<t<2.4 else 0)) for t in [k/36*6.283 for k in range(36)]]
c.shape(P(rag(wh,.8,4)),"none",PAPER,7)
c.shape(P(rag(wh,.8,4)),"none",INK,3)
for k in range(16):
    t=k/16*6.283; ex,ey=wh[int(k/16*36)]
    c.line((WX+random.uniform(-3,3),WY),(ex+random.uniform(-6,6),ey+random.uniform(-6,6)),1.1,PAPER,.75)
c.circ(WX,WY,7,PAPER,"none",0)
c.add('</g>')
# ---------------- the telephone (bakelite: black mass, white bands)
PY=300
base=[(CX-200,PY+120),(CX-180,PY+20),(CX-130,PY-10),(CX+130,PY-10),(CX+180,PY+20),(CX+200,PY+120),(CX,PY+140)]
c.shape(P(rag(spline(base+base[:3],6)[6:-6],1.2,5)),INK,PAPER,2)
c.shape(P(rag([(CX-176,PY+28),(CX-126,PY+2),(CX-110,PY+10),(CX-162,PY+40)],1,5)),PAPER,"none",0)   # highlight
c.shape(P(rag([(CX+150,PY+20),(CX+178,PY+40),(CX+190,PY+110),(CX+176,PY+112)],1,5)),PAPER,"none",0,fop=.8)
# dial
DY=PY+66; DR=78
c.circ(CX,DY,DR,INK,PAPER,4)
for k in range(10):
    a=math.radians(-60+k*29); c.circ(CX+math.cos(a)*56,DY+math.sin(a)*56*.9,12,PAPER,INK,0)
c.circ(CX,DY,30,PAPER,INK,0)
for k in range(3): c.line((CX-18,DY-8+k*8),(CX+18,DY-8+k*8),1.2,INK)
c.line((CX+62,DY+30),(CX+82,DY+50),4,PAPER)   # finger stop
# handset on the cradle, ringing (doubled, shaking)
for dx,op in ((10,.35),(0,1)):
    hs=spline([(CX-230,PY+10),(CX-170,PY-60),(CX-60,PY-74),(CX+60,PY-74),(CX+170,PY-60),(CX+230,PY+10)],10)
    hs=[(x+dx,y-abs(dx)*.4) for x,y in hs]
    pl,Lh,Rh=ribbon(hs,44,44)
    c.shape(P(rag(pl,1,5)),INK,PAPER if op==1 else "none",2.4 if op==1 else 0,fop=op)
    if op==1:
        c.shape(P(Lh[8:-8],False),"none",PAPER,3)
        for px in (CX-232,CX+232):
            cup=[(px-46,PY+30),(px-40,PY-14),(px+40,PY-14),(px+46,PY+30),(px,PY+44)]
            c.shape(P(rag(spline(cup+cup[:3],5)[5:-5],1,4)),INK,PAPER,2.4)
# ringing: hard white cuts off both ends
for sgn in (-1,1):
    for k in range(7):
        a=math.radians((180 if sgn<0 else 0)+random.uniform(-50,50)); r0=random.uniform(70,90); r1=r0+random.uniform(30,70)
        x0,y0=CX+sgn*232,PY-6
        c.shape(P([(x0+math.cos(a)*r0,y0+math.sin(a)*r0-2),(x0+math.cos(a)*r1,y0+math.sin(a)*r1),(x0+math.cos(a)*r0,y0+math.sin(a)*r0+2)]),PAPER,"none",0)
# cord: coils from the base, then straightens into the road's centre line
coil=[]
for k in range(60):
    t=k/59; coil.append((CX+40+math.cos(t*30)*12, PY+136+t*(Y0-PY-136)+math.sin(t*30)*5))
c.shape(P(coil,False),"none",PAPER,5)
c.shape(P(coil,False),"none",INK,2.4)
title(c,W/2,70,"ENDING: THE TIDY STORY",38,PAPER,ls=4)
c.grain(600,PAPER)
print(c.save())

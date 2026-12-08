import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
OC="#e6b92e"
c=Card("card_title","ink",acc=OC,seed=66)
# hair strands (white lines) streaming from upper-left behind the ear
for k in range(70):
    x=random.uniform(60,470); y=random.uniform(-20,120)
    pts=[(x,y),(x+random.uniform(-20,10)+ (k%7)*3,y+120+random.uniform(0,60)),(x+random.uniform(0,50)+40,y+260+random.uniform(0,80)),(x+random.uniform(60,120)+60,y+380+random.uniform(0,80))]
    c.curve(pts,random.uniform(.6,1.4),PAPER,random.uniform(.25,.8),8)
# ear outline
E=[(520,572),(578,545),(602,478),(638,404),(660,312),(640,220),(584,160),(512,138),(450,166),(418,228),(424,302),(440,346),(452,404),(468,472),(488,540)]
ear=P(spline(E+E[:2],8)[:-8])
c.shape(ear,PAPER,INK,3.2)
eb=bbox(E)
c.hatch(ear,eb,65,3.0,.9,INK,dens=ramp(430,200,660,560,.25,.95),seglen=(14,36))
c.cross(ear,eb,6,.7,angs=(-20,),dens=ramp(520,200,660,560,.0,.8))
# hard key light from the left: the back of the ear drops into solid black
c.add(f'<g clip-path="url(#{c.cid(ear)})">')
c.shape(P(rag([(540,120),(700,120),(700,600),(520,600),(560,520),(585,430),(600,330),(580,220)],2,6)),INK,"none",0)
c.add('</g>')
# helix inner ridge
cx0,cy0=540,360
H_in=[(cx0+(x-cx0)*.8,cy0+(y-cy0)*.8) for x,y in E[2:12]]
c.curve(H_in,2.2,INK,1,12)
c.curve([(x+4,y+7) for x,y in H_in],1,INK,.6,12)
# antihelix Y
c.curve([(505,222),(500,290),(490,350),(500,420)],2.2,INK,1,10)
c.curve([(520,215),(560,235),(590,290),(585,340)],2.0,INK,1,10)
# concha cavity + canal -> tiny lit room
c.curve([(520,330),(580,320),(610,370),(585,430),(528,440),(508,390)],2.4,INK,1,10)
c.hatch(P(spline([(520,330),(580,320),(610,370),(585,430),(528,440),(508,390),(520,330)],6)),(500,320,615,445),40,3.5,.9,INK,dens=ramp(500,320,615,445,.1,.8))
CX,CY,CR=556,382,46
c.add(f'<g transform="translate({CX} {CY}) scale(1.4) translate({-CX} {-CY})">')
c.circ(CX,CY,CR+5,INK,INK,0)
c.circ(CX,CY,CR,INK,PAPER,2.2)
cd=f"M{CX-CR},{CY}a{CR},{CR} 0 1,0 {2*CR},0a{CR},{CR} 0 1,0 {-2*CR},0Z"
# lit room (perspective) inside
fl=P([(CX-CR,CY+8),(CX+CR,CY+8),(CX+CR,CY+CR),(CX-CR,CY+CR)])
c.shape(P([(CX-34,CY+8),(CX+34,CY+8),(CX+40,CY+32),(CX-40,CY+32)]),OC,"none",0,fop=.9)
c.shape(P([(CX-34,CY-26),(CX+34,CY-26),(CX+34,CY+8),(CX-34,CY+8)]),"none",OC,1.6)
c.line((CX-34,CY-26),(CX-CR,CY-CR),1.2,OC); c.line((CX+34,CY-26),(CX+CR,CY-CR),1.2,OC)
c.shape(P([(CX-8,CY-8),(CX+8,CY-8),(CX+8,CY+8),(CX-8,CY+8)]),INK,INK,1)   # chair silhouette hint
c.shape(P([(CX-5,CY-14),(CX+5,CY-14),(CX+5,CY-8),(CX-5,CY-8)]),INK,INK,1)
c.shape(P([(CX-20,CY+14),(CX+22,CY+14),(CX+24,CY+22),(CX-22,CY+22)]),PAPER,INK,1)  # desk edge
c.circ(CX-9,CY+11,4,INK,PAPER,1); c.circ(CX+9,CY+11,4,INK,PAPER,1)           # two reels on it
c.circ(CX,CY,CR,"none",PAPER,2.2)
c.add("</g>")
# tragus + lobe shading
c.shape(P(spline([(470,360),(498,380),(500,420),(470,430)],6),False),PAPER,INK,2.4)
# tape strand from canal winding down and out as the title underline
st=spline([(CX+10,CY+CR-4),(CX+40,500),(560,560),(520,610),(410,650),(240,622),(160,660),(300,704),(528,676),(760,704),(900,664),(1000,692)],12)
poly,L,R=ribbon(st,14,14)
c.shape(P(poly),OC,INK,1.6,fop=.8)
for i in range(0,len(L),3): c.line(L[i],R[i],.8,INK,.6)
# eyes watching from hair
def eyes(x,y,s,look=0,lid=0.0):
    for dx in (-s*1.6,s*1.6):
        al=[(x+dx-s,y),(x+dx,y-s*.42*(1-lid)),(x+dx+s,y),(x+dx,y+s*.36)]
        c.shape(P(spline(al+al[:3],5)[5:-5]),PAPER,"none",0)
        c.circ(x+dx+look*s*.35,y+1,s*.28,INK,"none",0)
eyes(170,300,20,.6)
eyes(250,520,15,-.3,lid=.5)
c.text(W/2,745,"THE LISTENING ROOM",62,ls=8,col=PAPER)
c.text(W/2,780,"What's written down. What isn't.",19,ls=3,col=PAPER,wt="normal",op=.8)
c.grain(700,PAPER)
print(c.save())

import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ending: the voices. Rose's jacket on its hook, a black mass rim-lit from the left, pinned all over with
# hard-contrast photo crops (eyes, an ear) like an evidence board; the lawyer's letter pinned at the collar.
# Cold blue accent: the tape spilling from the pockets (the voices). No figure.
c=Card("ending_voices","ink",acc=BLUE,seed=909)
CX=528
rain(c,220,(0,0,W,H),ang=82,ln=(20,60),op=(.08,.3))
# hook + hanger
c.curve([(CX,80),(CX,92),(CX+20,104),(CX+14,118),(CX-4,124)],4,PAPER,1,8)
c.shape(f"M{CX-210},{182}Q{CX-100},{132} {CX},{124}Q{CX+100},{132} {CX+210},{182}",stroke=PAPER,sw=4)
# sleeves + body: black mass, ragged rim light on the left side only, white fold cuts
def sleeve(sgn):
    pts=[(CX+sgn*190,174),(CX+sgn*250,306),(CX+sgn*268,476),(CX+sgn*262,646)]
    poly,L,R=ribbon(spline(pts,12),110,92)
    c.shape(P(rag(poly,1.5,6)),INK,"none",0)
    rim=L if sgn<0 else R
    c.shape(P(rag(rim,1.2,5,closed=False),False),"none",PAPER,3.2 if sgn<0 else 1.2,op=1 if sgn<0 else .5)
    for k in range(4):
        y=300+k*90; x=CX+sgn*(250+k*4)
        c.shape(P(rag([(x-30,y),(x+30,y+14),(x+28,y+18),(x-30,y+5)],1,5)),PAPER,"none",0,fop=.8 if sgn<0 else .3)
sleeve(-1); sleeve(1)
body=[(CX-195,178),(CX-170,336),(CX-200,566),(CX-232,736),(CX,758),(CX+232,736),(CX+200,566),(CX+170,336),(CX+195,178),(CX+100,140),(CX,132),(CX-100,140)]
bpts=spline(body+body[:3],8)[8:-8]
c.shape(P(rag(bpts,1.5,6)),INK,"none",0)
c.shape(P(rag(bpts[len(bpts)//2:],1.2,5,closed=False),False),"none",PAPER,1.6,op=.5)
c.shape(P(rag(bpts[:len(bpts)//2],1.2,5,closed=False),False),"none",PAPER,3.2)
# lapels, placket
c.shape(P(rag([(CX-70,132),(CX-6,336),(CX-60,426),(CX-120,236)],1,5)),INK,PAPER,2.4)
c.shape(P(rag([(CX+70,132),(CX+6,336),(CX+60,426),(CX+120,236)],1,5)),INK,PAPER,1)
c.line((CX,336),(CX,756),2,PAPER,.6)
# pocket flaps
for sgn in (-1,1):
    c.shape(P(rag([(CX+sgn*60,566),(CX+sgn*170,546),(CX+sgn*176,560),(CX+sgn*62,580)],1,5)),PAPER,"none",0,fop=.9 if sgn<0 else .5)
# tape spilling out of the pockets to the floor (accent)
def tape(pts,w):
    ctr=spline(pts,14); m=len(ctr)
    pl,L,R=ribbon(ctr,w,w,wf=lambda t:w*(.25+.75*abs(math.cos(t*m/8))))
    c.shape(P(pl),BLUE,"none",0); c.shape(P(L,False),"none",INK,1,op=.8)
for sgn,ph in ((-1,0),(1,1),(-1,2),(1,3)):
    pts=[(CX+sgn*(110+ph*8),574)]
    for j in range(1,8):
        t=j/7; pts.append((CX+sgn*(110+ph*8+t*(260+ph*30))+math.sin(t*8+ph)*40, 574+t*(230-ph*10)+math.cos(t*6+ph)*20))
    tape(pts,random.uniform(8,12))
# ---------------- pinned photo crops (hard-contrast: black field, the lit eye only)
def pin(px,py):
    c.circ(px+2,py+3,7,INK,"none",0)
    c.circ(px,py,7,INK,PAPER,1.6); c.shape(f"M{px-5},{py-2}a5,3 0 0,1 8,-2","none",PAPER,2)
    c.line((px,py+6),(px+3,py+16),1.6,PAPER,.7)
def scrap(cx,cy,w,rot,kind,look=0.0,lid=0.0):
    h=w*.72
    c.add(f'<g transform="rotate({rot} {f(cx)} {f(cy)})">')
    c.shape(P(rag([(cx-w/2,cy-h/2),(cx+w/2,cy-h/2),(cx+w/2,cy+h/2),(cx-w/2,cy+h/2)],.8,5)),PAPER,"none",0)
    c.shape(P([(cx-w/2+6,cy-h/2+6),(cx+w/2-6,cy-h/2+6),(cx+w/2-6,cy+h/2-6),(cx-w/2+6,cy+h/2-6)]),INK,"none",0)
    if kind=="eye":
        s=w*.32
        # brow ridge cut and lit lower lid; eye white, black iris, no colour
        c.shape(P(rag([(cx-s*1.1,cy-s*.55),(cx+s*1.1,cy-s*.75),(cx+s*1.1,cy-s*.62),(cx-s*1.1,cy-s*.44)],.6,4)),PAPER,"none",0,fop=.85)
        al=[(cx-s,cy),(cx-s*.2,cy-s*.42*(1-lid)),(cx+s,cy-s*.05),(cx+s*.1,cy+s*.3)]
        c.shape(P(spline(al+al[:3],6)[6:-6]),PAPER,"none",0)
        c.circ(cx+look*s*.4,cy-s*.03,s*.3,INK,"none",0)
        c.circ(cx+look*s*.4-s*.1,cy-s*.12,s*.07,PAPER,"none",0)
        c.shape(P([(cx-s,cy),(cx-s*.2,cy-s*.42*(1-lid)),(cx+s,cy-s*.05)],False),"none",INK,3)
    elif kind=="ear":
        s=w*.011
        e=[(0,26),(10,16),(12,0),(6,-14),(-6,-20),(-16,-10),(-14,8),(-8,20)]
        pe=[(cx+x*s*1.6,cy+y*s*1.6) for x,y in e]
        c.shape(P(spline(pe+pe[:3],5)[5:-5]),"none",PAPER,3)
        c.curve([(cx+x*s,cy+y*s) for x,y in e[1:6]],1.8,PAPER,1,6)
    c.add('</g>')
    pin(cx+math.cos(math.radians(rot))*w*.28,cy-h/2+8+math.sin(math.radians(rot))*w*.28)
scrap(CX-100,290,150,-9,"eye",look=.5)
scrap(CX+110,306,132,8,"eye",look=-.4,lid=.45)
scrap(CX-150,446,96,12,"eye",look=-.3,lid=.6)
scrap(CX+136,462,90,-11,"eye",look=.2)
scrap(CX-262,336,70,10,"eye",look=.8)
scrap(CX+266,420,76,7,"eye",look=-.8,lid=.35)
scrap(CX-262,520,68,-14,"eye",look=0)
scrap(CX+40,650,92,-6,"eye",look=.0,lid=.2)
# the lawyer's letter, pinned at the collar (legible letterhead)
c.add(f'<g transform="rotate(4 {CX+60} {190})">')
c.shape(P(rag([(CX-4,150),(CX+150,146),(CX+154,248),(CX-2,252)],1,5)),PAPER,"none",0)
for k in range(5): c.line((CX+8,196+k*11),(CX+140-(k%2)*30,195+k*11),1.6,INK,.8)
c.add('</g>')
c.txt.append(f'<text x="{CX+8}" y="{176}" font-family="FreeMono" font-weight="bold" font-size="13" fill="{INK}" letter-spacing=".5" transform="rotate(4 {CX+60} 190)">WHITCOMB &amp; PRYOR</text>')
c.txt.append(f'<text x="{CX+8}" y="{189}" font-family="FreeMono" font-size="10" fill="{INK}" letter-spacing=".5" transform="rotate(4 {CX+60} 190)">ATTORNEYS AT LAW</text>')
pin(CX+70,156)
title(c,W/2,58,"ENDING: THE VOICES",40,PAPER,ls=4)
c.grain(600,PAPER)
print(c.save())

import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noir import *
# Ch3: the forged record as a weapon. The page in Richard's typewriter, lit sick yellow;
# a revolver's shadow aimed at Rose's name; a cigarette burn; smoke.
c=Card("card_ch3","ink",acc=YEL,seed=303)
# ---------------- the page (accent), torn top edge
PG=[(222,96),(900,84),(912,486),(212,494)]
pg=P(rag(PG,2.2,7))
c.shape(pg,YEL,"none",0)
clip=c.cid(pg)
# nicotine falloff at the edges
c.hatch(pg,(210,80,920,500),80,4.6,1,INK,dens=lambda x,y:max(0,min(1,((x-262)/-30) if x<262 else 0)+(max(0,y-430)/60)**2+(max(0,x-880)/30)),seglen=(10,30))
# typed text (matches DOC d_forged, script/03)
lines=["RIDGEWAY WOMEN'S CLINIC","Patient: Rose A. Marlow","Date: October 9, 1991","Findings: positive.","Estimated 8 weeks.","Physician: R. Alden, M.D."]
y=150
for k,t in enumerate(lines):
    ink_text(c,256,y-(k*1.6),t.replace("&","&amp;").replace("'","&#39;"),22,INK,wt="bold" if k in (0,3) else "normal",ls=1.4)
    y+=42
# underline the lie
c.shape(P(rag([(256,292),(526,288),(526,293),(256,297)],1,6)),INK,"none",0)
# ---------------- revolver shadow cast across the page, muzzle at Rose's name
c.add(f'<g clip-path="url(#{clip})">')
# barrel, frame/cylinder, hammer, grip (shadow, slightly distorted by the paper)
sc=1.0
G=[(612,168),(790,160),(794,146),(808,146),(810,156),(830,154),(846,126),(874,128),(880,146),(870,154),(884,160),
   (892,214),(918,258),(960,360),(976,470),(910,486),(882,380),(856,300),(846,272),(820,270),(800,246),(792,212),(612,214)]
c.shape(P(rag(G,1.0,5)),INK,"none",0,fop=.95)
c.shape(f"M822,226C852,222 862,258 842,272C826,262 816,244 822,226Z",YEL,"none",0)   # trigger guard opening
c.shape(P([(616,178),(788,170),(788,176),(616,184)]),YEL,"none",0,fop=.4)        # barrel rim
c.shape(P([(612,168),(626,166),(626,214),(612,214)]),INK,"none",0)
for k in range(4): c.line((812,170+k*10),(878,168+k*10),1.6,YEL,.35)                 # cylinder flutes
c.add('</g>')
# ---------------- cigarette burn on the signature corner
BX,BY=300,452
burn=rag([(BX+math.cos(a/12*6.283)*26*random.uniform(.8,1.2),BY+math.sin(a/12*6.283)*20*random.uniform(.8,1.2)) for a in range(12)],1.6,4)
c.hatch(P([(BX-60,BY-50),(BX+60,BY-50),(BX+60,BY+50),(BX-60,BY+50)]),(BX-60,BY-50,BX+60,BY+50),30,2.6,1,INK,dens=rad(BX,BY,20,58,1,0))
c.shape(P(burn),INK,"none",0)
c.shape(P(rag([(BX+math.cos(a/12*6.283)*10,BY+math.sin(a/12*6.283)*8) for a in range(12)],1,3)),PAPER,"none",0,fop=.0)
# ---------------- typewriter: platen + black body with white cuts
c.shape(P(rag([(200,486),(860,476),(864,540),(196,548)],2,7)),INK,"none",0)
c.shape(P(rag([(206,494),(856,484),(856,494),(206,503)],1,6)),PAPER,"none",0)      # roller highlight
for kx,sg in ((178,-1),(882,1)):
    c.shape(P(rag([(kx-24,482),(kx+24,480),(kx+26,550),(kx-24,552)],1.5,6)),INK,PAPER,2)
    for k in range(5): c.line((kx-18,492+k*12),(kx+18,490+k*12),1.6,PAPER,.8)
# carriage return lever
c.shape(P(rag([(150,470),(60,420),(52,436),(140,488)],1,5)),INK,PAPER,1.8)
# body
mass(c,[(120,548),(940,540),(1056,792),(0,792)],INK,2.5)
c.shape(P(rag([(120,552),(940,544)],1,6),False),"none",PAPER,2.6)
# type-bar fan (thin white bars converging to the strike point)
for k in range(-16,17):
    c.line((530+k*20,612),(530+k*3,560),1.3,PAPER,.75)
c.shape(f"M300,614Q530,640 760,614","none",PAPER,2)
# key rows: white rims, letters in paper
rows=["QWERTYUIOP","ASDFGHJKL","ZXCVBNM"]
for ri,row in enumerate(rows):
    n=len(row); y=666+ri*44; sp=74+ri*2
    for i,ch in enumerate(row):
        x=W/2+(i-(n-1)/2)*sp+ri*14
        c.shape(f"M{x-22},{y}a22,16 0 1,0 44,0a22,16 0 1,0 -44,0Z",INK,PAPER,2)
        c.txt.append(f'<text x="{f(x)}" y="{f(y+7)}" font-family="FreeMono" font-weight="bold" font-size="20" text-anchor="middle" fill="{PAPER}">{ch}</text>')
# ---------------- cigarette on the body edge, smoke rising into the dark
c.shape(P([(868,560),(996,520),(1002,534),(874,574)]),PAPER,INK,1.5)
c.shape(P([(974,527),(996,520),(1002,534),(980,541)]),INK,"none",0)
c.circ(999,527,4,PAPER,"none",0)
smoke(c,1000,520,430,PAPER,drift=40,turns=1.6,w=9,op=.85)
smoke(c,996,520,300,PAPER,drift=-30,turns=1.1,w=5,op=.5,seed_off=2)
# two loose cartridges on the machine (1-bit photocopy: black brass, white reflection bands)
def cartridge(x,y,rot):
    c.add(f'<g transform="rotate({rot} {x} {y})">')
    c.shape(P(rag([(x-13,y),(x+13,y),(x+13,y-62),(x-13,y-62)],.6,4)),INK,PAPER,1.6)
    c.shape(P([(x-8,y-4),(x-3,y-4),(x-3,y-58),(x-8,y-58)]),PAPER,"none",0)
    c.shape(P([(x+5,y-6),(x+7,y-6),(x+7,y-56),(x+5,y-56)]),PAPER,"none",0,fop=.6)
    c.shape(P([(x-15,y),(x+15,y),(x+15,y+6),(x-15,y+6)]),INK,PAPER,1.6)
    c.shape(f"M{x-12},{y-62}C{x-12},{y-86} {x-4},{y-98} {x},{y-100}C{x+4},{y-98} {x+12},{y-86} {x+12},{y-62}Z",INK,PAPER,1.6)
    c.shape(f"M{x-7},{y-66}C{x-7},{y-80} {x-3},{y-90} {x-1},{y-92}L{x-3},{y-66}Z",PAPER,"none",0)
    c.add('</g>')
cartridge(96,640,-4)
c.add('<g transform="rotate(84 95 760)">'); cartridge(95,760,0); c.add('</g>')
title(c,W/2,58,"CHAPTER 3: THE FRAME",42,PAPER,ls=4)
c.grain(500,PAPER)
print(c.save())

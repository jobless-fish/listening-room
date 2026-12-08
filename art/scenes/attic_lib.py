import sys; sys.path.insert(0,"art/scenes"); sys.path.insert(0,"art/lib")
from hlp import *
ACC="#6cc48f"
def build(tin_open,outdir):
    s=Scene("attic",accent=ACC,vp=(528,330),seed=63)
    bg,mid,props,fg=s.bg,s.mid,s.props,s.fg
    VP=(528,330)
    def pt(p,t): return (VP[0]+(p[0]-VP[0])*t, VP[1]+(p[1]-VP[1])*t)
    LF,PK,RF=(20,720),(528,60),(1036,720)
    def slope(a,b,u0,u1,su0,su1):  # param on plane between edge a->b
        pass
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    TT=(1.35,.28)
    slopeL=[pt(LF,TT[0]),pt(PK,TT[0]),pt(PK,TT[1]),pt(LF,TT[1])]
    slopeR=[pt(RF,TT[0]),pt(PK,TT[0]),pt(PK,TT[1]),pt(RF,TT[1])]
    floor=[pt(LF,TT[1]),pt(RF,TT[1]),(1300,H+60),(-250,H+60)]
    gable=[pt(LF,TT[1]),pt(PK,TT[1]),pt(RF,TT[1])]
    bg.append(s.P(slopeL,INK)); bg.append(s.rad_lines(slopeL,520,PAPER,1.0,.55,r0=(100,900),ln=(30,260)))
    bg.append(s.P(slopeR,INK)); bg.append(s.rad_lines(slopeR,520,PAPER,1.0,.5,r0=(100,900),ln=(30,260)))
    bg.append(s.P(floor,INK))
    # gable wall: boards, vertical
    bg.append(s.P(gable,INK)); bg.append(s.ang_lines(gable,90,9,PAPER,1,.45,.3))
    # floor boards: rays to VP
    for i in range(-18,22):
        x=528+i*60+random.uniform(-14,14); y0=439; 
        k=0.0
        while k<.98:
            ln=random.uniform(.08,.3); 
            if random.random()>.18:
                a=(528+(x-528)*(.2+.8*k)*1.0, 439+(H+20-439)*k); b=(528+(x-528)*(.2+.8*min(k+ln,1)), 439+(H+20-439)*min(k+ln,1))
                bg.append(s.L(a,b,random.uniform(.9,2.2),PAPER,random.uniform(.4,.85)))
            k+=ln+random.uniform(0,.03)
    # roof purlins (lines along depth) on slopes
    for sfr in (.3,.55,.8):
        for sign,(F) in ((0,LF),(1,RF)):
            a=pt((F[0]+(PK[0]-F[0])*sfr,F[1]+(PK[1]-F[1])*sfr),TT[0]); b=pt((F[0]+(PK[0]-F[0])*sfr,F[1]+(PK[1]-F[1])*sfr),TT[1])
            bg.append(s.L(a,b,3.2,PAPER,.8)); 
    # rafter frames, far to near
    for t in (.31,.37,.45,.55,.67,.82,1.0,1.25):
        th=9*t
        fL=pt(LF,t); fP=pt(PK,t); fR=pt(RF,t)
        bg.append(s.P([(fL[0]-th,fL[1]),(fL[0]+th,fL[1]),(fP[0]+th*.4,fP[1]+th*1.3),(fP[0]-th*.4,fP[1]+th*1.3)],INK,2.4*t+.8,PAPER))
        bg.append(s.P([(fR[0]-th,fR[1]),(fR[0]+th,fR[1]),(fP[0]+th*.4,fP[1]+th*1.3),(fP[0]-th*.4,fP[1]+th*1.3)],INK,2.4*t+.8,PAPER))
        # collar tie
        sfr=.74; a=(fL[0]+(fP[0]-fL[0])*sfr,fL[1]+(fP[1]-fL[1])*sfr); b=(fR[0]+(fP[0]-fR[0])*sfr,a[1])
        bg.append(s.P([(a[0],a[1]-th*.5),(b[0],b[1]-th*.5),(b[0],b[1]+th*.5),(a[0],a[1]+th*.5)],INK,2*t+.6,PAPER))
        bg.append(s.L((a[0]+30*t,a[1]),(b[0]-30*t,b[1]),.9,PAPER,.5))
        # floor joist line
        if t<1.2: bg.append(s.L((fL[0]+th,fL[1]),(fR[0]-th,fR[1]),1.2,PAPER,.5))
    # ridge board
    bg.append(s.L(pt(PK,1.25),pt(PK,.28),5,PAPER,.9))
    # stains & cracks
    bg.append(stain(s,420,160,60,30,gap=7,op=.5)); bg.append(stain(s,740,200,50,25,gap=7,op=.4)); bg.append(crack(s,560,258,95,60))
    # ------- DORMER on left slope -------
    def LP(u,sfr): 
        base=(LF[0]+(PK[0]-LF[0])*sfr, LF[1]+(PK[1]-LF[1])*sfr); return pt(base,u)
    dw=[LP(.40,.30),LP(.68,.30),LP(.68,.66),LP(.40,.66)]
    # dormer cheeks (dark boxes pushing out of the slope) and frame
    outer=[LP(.37,.25),LP(.72,.25),LP(.72,.71),LP(.37,.71)]
    bg.append(s.P(outer,INK,3,PAPER)); bg.append(s.P(dw,PAPER,2.4))
    # mullions as shapes (perspective)
    def lerp(a,b,k): return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
    for k in (.5,):
        a=lerp(dw[0],dw[1],k); b=lerp(dw[3],dw[2],k); bg.append(s.P([(a[0]-2.5,a[1]),(a[0]+2.5,a[1]),(b[0]+2.5,b[1]),(b[0]-2.5,b[1])],INK,0))
        a=lerp(dw[0],dw[3],.5); b=lerp(dw[1],dw[2],.5); bg.append(s.P([(a[0],a[1]-2.5),(b[0],b[1]-2.5),(b[0],b[1]+2.5),(a[0],a[1]+2.5)],INK,0))
    bg.append(s.dots(dw,5,1.1,INK,op=.18))
    # light shaft from the dormer to the floor pool
    pool=[(380,600),(600,590),(760,730),(470,750)]
    shaft=[dw[1],dw[2],(760,730),(470,750),(380,600)]
    bg.append(s.P([dw[0],dw[1],dw[2],dw[3],(470,750),(380,600)],PAPER,0,op=.10))
    bg.append(s.P([dw[1],dw[2],(600,590),(380,600)],PAPER,0,op=.10))
    bg.append(s.ang_lines([dw[1],dw[2],(600,590),(380,600)],70,7,PAPER,1,.25,.5))
    bg.append(s.P(pool,PAPER,0,op=.92))
    # window shadow bars in pool
    for k in (-1.2,0.0,1.2):
        cx=520+k*50; bg.append(s.P([(cx-5,596),(cx+5,596),(cx+22,744),(cx+12,744)],INK,0,op=.95))
    bg.append(s.L((420,660),(700,664),5,INK,.95))
    for yy in (610,640,672,708): bg.append(s.L((395+(yy-600)*.2,yy),(600+(yy-600)*1.1,yy+3),1,INK,.35))
    for i in range(-5,6): bg.append(s.L((540+i*34,595),(540+i*60,745),1,INK,.18))
    # hatch opening in the floor (foreground)
    hat=[(216,690),(560,690),(600,792),(120,792)]
    # moved to the lower-left, partially off the light
    hat=[(150,672),(430,672),(470,792),(60,792)]
    bg.append(s.P(hat,INK,0)); bg.append(s.dots(hat,6,1.4,PAPER,op=.18))
    for sx,(a,b) in enumerate((((200,680),(160,792)),((380,680),(420,792)))):
        bg.append(s.L(a,b,5,PAPER,.95))
    for yy in (700,722,752,788): 
        k=(yy-680)/112; bg.append(s.L((200-40*k,yy),(380+40*k,yy),3,PAPER,.9))
    # ------- MID: stored furniture -------
    # sheet-covered chair, back right
    ch=[(690,436),(760,436),(774,500),(676,500)]
    mid.append(s.P(ch,INK,2.6,PAPER)); mid.append(s.P([(682,448),(700,436),(750,436),(768,448),(776,500),(674,500)],INK,2.6,PAPER))
    mid.append(s.ang_lines([(676,450),(772,450),(776,498),(674,498)],70,6,PAPER,1,.5,.3))
    mid.append(s.path("M674,498 q8,10 14,0 q8,12 16,0 q8,10 16,0 q8,12 16,0 q8,10 14,0",sw=2,stroke=PAPER))
    # leaning mirror/frame, back left
    mid.append(s.P([(432,420),(470,414),(474,498),(436,502)],INK,3,PAPER)); mid.append(s.P([(440,430),(464,426),(468,490),(442,494)],PAPER,0,op=.5))
    mid.append(s.ang_lines([(440,430),(464,426),(468,490),(442,494)],50,4,INK,1,.2,.3))
    mid.append(s.P([(340,430),(372,430),(374,500),(338,500)],INK,2.4,PAPER)); mid.append(s.ell(356,430,16,6,INK,2.2,PAPER)); mid.append(s.ell(356,430,8,3,"none",1.2,PAPER)); mid.append(s.ang_lines([(340,436),(372,436),(374,498),(338,498)],0,5,PAPER,1,.4,.3))
    # stacked boxes
    for (x,y,w_,h_) in ((560,462,56,40),(574,424,44,38)):
        mid.append(s.P([(x,y),(x+w_,y),(x+w_,y+h_),(x,y+h_)],INK,2.4,PAPER)); mid.append(s.L((x+4,y+h_*.4),(x+w_-4,y+h_*.4),1.2,PAPER,.7))
    mid.append(s.L((560,500),(620,500),3,INK))
    # ------- PROPS -------
    # cedar chest (left)
    c=[]
    c.append(s.P([(236,516),(396,516),(396,598),(236,598)],INK,3.4,PAPER))
    c.append(s.P([(236,516),(396,516),(414,498),(254,498)],INK,3,PAPER))
    c.append(s.P([(396,516),(414,498),(414,580),(396,598)],INK,3,PAPER))
    c.append(s.ang_lines([(240,520),(392,520),(392,594),(240,594)],2,5,PAPER,1.2,.45,.4))
    c.append(s.ang_lines([(256,500),(412,500),(396,514),(240,514)],2,4,PAPER,1,.4,.4))
    for xx in (262,372): c.append(s.P([(xx,516),(xx+10,516),(xx+10,598),(xx,598)],INK,1.8,PAPER))
    c.append(s.P([(310,514),(326,514),(326,538),(310,538)],PAPER,1.6)); c.append(s.ell(318,526,3,3,INK,0))
    c.append(s.dots([(236,522),(396,522),(396,598),(236,598)],8,1.2,PAPER,op=.18))
    props.append(hs("chest_cedar","".join(c)))
    # hat box (right)
    hb=[]
    cx,cy=770,574
    hb.append(s.ell(cx,cy+34,48,13,INK,0)); hb.append(s.P([(cx-48,cy-4),(cx+48,cy-4),(cx+48,cy+36),(cx-48,cy+36)],INK,0))
    hb.append(s.path(f"M{cx-48},{cy-4} L{cx-48},{cy+34} A48,13 0 0 0 {cx+48},{cy+34} L{cx+48},{cy-4}",sw=3,stroke=PAPER))
    hb.append(s.ell(cx,cy-4,48,13,INK,3,PAPER))
    hb.append(s.P([(cx-50,cy-22),(cx+50,cy-22),(cx+50,cy-4),(cx-50,cy-4)],INK,0))
    hb.append(s.path(f"M{cx-50},{cy-24} L{cx-50},{cy-6} A50,14 0 0 0 {cx+50},{cy-6} L{cx+50},{cy-24}",sw=3,stroke=PAPER))
    hb.append(s.ell(cx,cy-24,50,14,INK,3,PAPER))
    hb.append(s.ell(cx,cy-24,36,9,"none",1.2,PAPER))
    hb.append(s.dots([(cx-46,cy),(cx+46,cy),(cx+46,cy+32),(cx-46,cy+32)],6,1.4,PAPER,op=.5))
    hb.append(s.path(f"M{cx-12},{cy-30} q10,-20 24,-2 M{cx},{cy-26} q-16,-18 -28,2",sw=2.4,stroke=PAPER))  # ribbon
    props.append(hs("hatbox","".join(hb)))
    # sewing tin with A.M.
    tn=[]
    tx,ty=580,664
    R=62
    tn.append(s.ell(tx,ty+30,R,17,INK,0))
    tn.append(s.P([(tx-R,ty),(tx+R,ty),(tx+R,ty+30),(tx-R,ty+30)],ACC,0))
    tn.append(s.path(f"M{tx-R},{ty} L{tx-R},{ty+30} A{R},17 0 0 0 {tx+R},{ty+30} L{tx+R},{ty}",fill=ACC,sw=3.2,stroke=INK))
    tn.append(s.ang_lines([(tx-R+4,ty+2),(tx+R-4,ty+2),(tx+R-4,ty+34),(tx-R+4,ty+34)],80,5,INK,1.1,.6,.3))
    tn.append(s.path(f"M{tx-R},{ty+10} A{R},17 0 0 0 {tx+R},{ty+10}",sw=1.5,stroke=INK))
    if not tin_open:
        tn.append(s.ell(tx,ty,R,17,ACC,3.2,INK))
        tn.append(s.ell(tx,ty,R-9,12,"none",1.4,INK))
        tn.append(txt(tx,ty+5,"A.M.",14,INK,rot=-3,weight="bold"))
        tn.append(s.L((tx-22,ty+12),(tx+24,ty+9),1.2,INK,.6)); tn.append(s.L((tx-30,ty-8),(tx-14,ty-12),1.2,PAPER,.7))
        tn.append(s.P([(tx+30,ty-8),(tx+40,ty-10),(tx+38,ty-4)],PAPER,0,op=.8))
    else:
        tn.append(s.ell(tx,ty,R,17,INK,3.2,INK)); tn.append(s.ell(tx,ty,R-6,12,INK,1.4,PAPER))
        # recorder (micro-cassette recorder) poking out
        tn.append(s.P([(tx-40,ty-4),(tx-4,ty-8),(tx+0,ty-46),(tx-36,ty-42)],PAPER,2.4))
        tn.append(s.P([(tx-34,ty-38),(tx-8,ty-41),(tx-6,ty-26),(tx-32,ty-23)],INK,1.4))
        tn.append(s.ell(tx-26,ty-32,4,4,PAPER,0)); tn.append(s.ell(tx-15,ty-34,4,4,PAPER,0))
        tn.append(s.ang_lines([(tx-34,ty-20),(tx-4,ty-23),(tx-3,ty-9),(tx-36,ty-8)],0,3,INK,1,.2,.1))
        # tape cassette with rubber band around it
        tn.append(s.P([(tx+6,ty-4),(tx+38,ty-6),(tx+40,ty-26),(tx+8,ty-24)],PAPER,2.2))
        tn.append(s.P([(tx+12,ty-12),(tx+34,ty-13),(tx+34,ty-22),(tx+12,ty-21)],INK,1.2))
        tn.append(s.path(f"M{tx+4},{ty-14} q18,-6 38,-4 M{tx+5},{ty-9} q18,-6 36,-5",sw=3,stroke=ACC))
        # folded index card leaning, edge of paper
        tn.append(s.P([(tx+28,ty+2),(tx+58,ty-8),(tx+66,ty-30),(tx+34,ty-24)],PAPER,2))
        tn.append(s.L((tx+40,ty-18),(tx+58,ty-24),1.2,INK,.8)); tn.append(s.L((tx+42,ty-10),(tx+56,ty-16),1.2,INK,.8))
        # lid set aside, on its side, in front of the tin
        lx,ly=tx+120,ty+52
        tn.append(s.ell(lx,ly,38,24,ACC,3,INK)); tn.append(s.ell(lx,ly,28,16,"none",1.3,INK)); tn.append(txt(lx,ly+4,"A.M.",11,INK,rot=-8))
    props.append('<g id="hs_tin_sewing" transform="translate(%d %d) scale(1.4) translate(%d %d)">'%(tx,ty+30,-tx,-(ty+30))+"".join(tn)+"</g>")
    # window pole? no. ----- FG -----
    # hatch edge + lid leaning, cobwebs, dark beams in foreground
    fg.append(s.P([(0,0),(60,0),(30,792),(0,792)],INK,0)); fg.append(s.P([(W,0),(W-70,0),(W-30,792),(W,792)],INK,0))
    fg.append(s.P([(150,664),(432,664),(436,676),(146,676)],INK,3,PAPER))     # hatch lip/ frame
    fg.append(s.P([(30,672),(150,664),(146,676),(52,792),(30,792)],INK,3,PAPER))
    fg.append(s.ang_lines([(60,680),(140,672),(110,780),(60,780)],30,6,PAPER,1,.5,.3))
    fg.append(s.P([(0,60),(1056,50),(1056,96),(0,108)],INK,0,op=.0))
    fg.append(web(0,0,1,1,190)); fg.append(web(W,0,-1,1,170)); fg.append(web(436,420,-1,-1,60,op=.5))
    # strands across the dormer light
    fg.append(s.path("M440,540 q60,22 120,-6",sw=.8,stroke=PAPER)); 
    fg.append(s.dust(120,(120,200,900,780))); fg.append(s.grain())
    s.save(outdir)

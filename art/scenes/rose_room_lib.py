import sys; sys.path.insert(0,"art/scenes"); sys.path.insert(0,"art/lib")
from hlp import *
ACC="#d2392a"
def build(state,outdir):
    s=Scene("rose",accent=ACC,vp=(528,300),seed=52)
    bg,mid,props,fg=s.bg,s.mid,s.props,s.fg
    bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    # wall: vertical wallpaper strip hatching, denser at edges
    wall=[(0,0),(W,0),(W,600),(0,600)]
    bg.append(s.ang_lines(wall,90,13,PAPER,.9,.28,.35))
    bg.append(s.dots([(0,0),(180,0),(180,600),(0,600)],10,1.1,PAPER,op=.25))
    bg.append(s.dots([(W-200,0),(W,0),(W,600),(W-200,600)],10,1.1,PAPER,op=.22))
    # wall stains, cracks, tape ghosts where posters hung
    bg.append(stain(s,560,60,150,30,gap=8,op=.4)); bg.append(stain(s,40,300,40,100,gap=8,op=.35))
    bg.append(crack(s,610,0,95,140,op=.65)); bg.append(crack(s,300,520,-80,60,op=.5)); bg.append(crack(s,1010,70,100,90,op=.5))
    bg.append(web(0,0,1,1,150)); bg.append(web(W,0,-1,1,110))
    # picture rail + baseboard
    bg.append(s.L((0,70),(W,74),2.6,PAPER,.7)); bg.append(s.L((0,78),(W,82),1,PAPER,.45))
    bg.append(s.P([(0,584),(W,584),(W,604),(0,604)],INK,2.6,PAPER)); bg.append(s.L((0,590),(W,590),1,PAPER,.5))
    # floor: planks fanning, seams
    bg.append(s.P([(0,604),(W,604),(W,H),(0,H)],INK))
    for i in range(-10,24):
        x=i*52; bg.append(s.L((528+(x-528)*.62,604),(x,H),random.uniform(1,2),PAPER,.7))
    for y in (630,668,715,770):
        bg.append(s.L((random.uniform(0,50),y),(W-random.uniform(0,50),y),1,PAPER,.4))
    # window light spill on floor (hard-edged) with mullion bars
    spill=[(345,604),(615,604),(740,H),(230,H)]
    bg.append(s.P(spill,PAPER,0))
    for xx in (0.0,0.46,0.54,1.0):
        xa=345+270*xx; xb=230+510*xx; bg.append(s.P([(xa-5,604),(xa+5,604),(xb+9,H),(xb-9,H)],INK,0,op=.95))
    for y in (650,700,760): bg.append(s.L((345-(y-604)*.62,y),(615+(y-604)*.62,y),1,INK,.6))
    bg.append(s.ang_lines(spill,80,6,INK,.9,.25,.4))
    # ---------- WINDOW (props: hotspot) ----------
    wx0,wx1,wy0,wy1=330,620,105,400
    sky=[(wx0,wy0),(wx1,wy0),(wx1,wy1),(wx0,wy1)]
    win=[]
    win.append(s.P([(wx0-14,wy0-14),(wx1+14,wy0-14),(wx1+14,wy1+14),(wx0-14,wy1+14)],INK,3.4,PAPER))
    win.append(s.P(sky,PAPER,0))
    win.append(s.dots([(wx0,wy0),(wx1,wy0),(wx1,250),(wx0,250)],6,1.6,INK,op=.35))
    # distant shore
    shore=[(wx0,285),(380,270),(420,278),(470,262),(520,272),(570,264),(wx1,276),(wx1,300),(wx0,300)]
    win.append(s.P(shore,INK,0))
    # lake
    win.append(s.P([(wx0,298),(wx1,298),(wx1,wy1),(wx0,wy1)],INK,0))
    for k in range(34):
        y=random.uniform(304,396); x=random.uniform(wx0+6,wx1-60); win.append(s.L((x,y),(x+random.uniform(14,50),y),1.1,PAPER,random.uniform(.4,.85)))
    # dock: planked pier going away into the lake, with posts
    win.append(s.P([(wx0,392),(420,392),(520,312),(508,310)],PAPER,0))
    win.append(s.P([(362,400),(436,400),(538,318),(522,314)],INK,1.6,PAPER,op=1))
    for k in range(7):
        t=k/6; xa=372+(528-372)*t*0.9 ; ya=396-(396-318)*t; win.append(s.L((xa-18*(1-t*.6),ya),(xa+14*(1-t*.5),ya-4),1.6,PAPER,.9))
    for (px,py,h) in ((430,380,26),(470,350,20),(505,328,14)):
        win.append(s.L((px,py),(px,py-h),3.4,PAPER)); win.append(s.L((px+16,py-8),(px+16,py-h-8),2.6,PAPER,.8))
    # boathouse at end of dock: black gabled shape with paper roof edge
    win.append(s.P([(518,318),(518,284),(548,268),(578,284),(578,320)],INK,2,PAPER))
    win.append(s.L((526,286),(548,274),1.4,PAPER)); win.append(s.L((548,274),(572,288),1.4,PAPER))
    win.append(s.P([(536,320),(536,298),(560,298),(560,320)],PAPER,0))
    # mullions + sash
    mx=(wx0+wx1)/2
    win.append(s.P([(mx-5,wy0),(mx+5,wy0),(mx+5,wy1),(mx-5,wy1)],INK,1.6,PAPER)); win.append(s.P([(wx0,250),(wx1,250),(wx1,260),(wx0,260)],INK,1.6,PAPER))
    win.append(s.P([(wx0-24,wy1+14),(wx1+24,wy1+14),(wx1+30,wy1+26),(wx0-30,wy1+26)],PAPER,2.4))
    # a crack in the glass
    win.append(crack(s,wx0+20,wy0+10,60,110,PAPER,1,.8,False))
    props.append(hs("window","".join(win)))
    # ---------- BED (stripped) ----------
    bed=[]
    bed.append(s.P([(24,470),(52,470),(52,620),(24,620)],INK,3,PAPER))              # headboard post
    bed.append(s.P([(24,440),(52,440),(52,476),(24,476)],INK,3,PAPER))
    bed.append(s.P([(300,512),(318,512),(318,620),(300,620)],INK,3,PAPER))          # foot
    bed.append(s.P([(52,520),(310,520),(310,590),(52,590)],INK,3.2,PAPER))          # frame rail
    bed.append(s.P([(52,486),(310,490),(318,520),(46,522)],PAPER,2.6))              # mattress top edge
    bed.append(s.P([(52,478),(310,484),(312,520),(52,520)],PAPER,2.6)); bed.append(s.dots([(60,500),(300,500),(300,518),(60,518)],5,1.4,INK,op=.5))
    for k in range(10):
        x=66+k*24; bed.append(s.L((x,482),(x+1,512),1.6+(k%3)*.8,INK,.75))                      # ticking stripes
    bed.append(stain(s,170,502,26,9,INK,5,1.6,.9))
    bed.append(s.L((52,540),(310,540),1.4,PAPER,.6))
    bed.append(s.ang_lines([(52,545),(310,545),(310,588),(52,588)],0,6,PAPER,1,.5,.3))
    mid.extend(bed)
    # shadow under bed
    mid.append(s.P([(40,606),(330,606),(350,630),(30,630)],INK,0))
    # ---------- DESK ----------
    d=[]
    d.append(s.P([(300,428),(660,428),(676,448),(286,448)],INK,3.4,PAPER))           # top
    d.append(s.P([(310,448),(650,448),(650,470),(310,470)],INK,2.4,PAPER))
    for lx in (312,632):
        d.append(s.P([(lx,470),(lx+16,470),(lx+16,596),(lx,596)],INK,2.6,PAPER))
    d.append(s.L((330,590),(640,590),1.5,PAPER,.5))
    d.append(s.P([(330,540),(630,540),(630,548),(330,548)],INK,1.6,PAPER))             # stretcher
    # right side drawer stack (3 small) + searched-and-put-back-wrong: askew handles
    for k in range(3):
        y0=470+k*24; d.append(s.P([(540,y0),(632,y0),(632,y0+22),(540,y0+22)],INK,1.8,PAPER))
        d.append(s.L((574+k*4,y0+11),(598+k*4,y0+11+(k-1)*1.5),2.4,PAPER))
    # desk clutter: lamp base, pencil cup, cassette
    d.append(s.P([(560,420),(600,420),(604,428),(556,428)],PAPER,2))
    d.append(s.L((580,420),(560,372),2.6,PAPER)); d.append(s.L((560,372),(534,380),2.6,PAPER)); d.append(s.P([(522,380),(548,380),(540,394),(530,394)],PAPER,1.6))
    d.append(s.P([(344,410),(374,410),(374,428),(344,428)],PAPER,0)); 
    for k in range(5): d.append(s.L((350+k*5,410),(350+k*5+random.uniform(-3,3),392+random.uniform(0,6)),1.8,PAPER))
    d.append(s.P([(396,418),(444,418),(444,428),(396,428)],INK,1.6,PAPER))
    mid.extend(d)
    # chair pushed in (silhouette)
    mid.append(s.P([(380,470),(560,470),(556,520),(384,520)],INK,2.2,PAPER,op=1)); mid.append(s.ang_lines([(384,474),(556,474),(552,516),(388,516)],88,5,PAPER,1,.5,.3))
    # drawer (props) with TAPES tag, key peeking
    dr=[]
    dr.append(s.P([(372,452),(528,452),(528,498),(372,498)],INK,3,PAPER))
    dr.append(s.P([(380,460),(520,460),(520,490),(380,490)],INK,1.4,PAPER))
    dr.append(s.L((432,474),(468,476),4,PAPER)); dr.append(s.L((432,474),(468,476),1.4,INK))
    # label tag with arrow pointing at nothing
    dr.append(s.P([(384,500),(458,500),(458,516),(384,516)],PAPER,2))
    dr.append(txt(410,513,"TAPES",10,INK)); dr.append(s.L((434,508),(452,508),1.6,INK)); dr.append(s.path("M446,504 L452,508 L446,512",sw=1.6))
    dr.append(s.ang_lines([(372,452),(528,452),(528,498),(372,498)],6,7,PAPER,.9,.35,.3))
    props.append(hs("desk_drawer","".join(dr)))
    # ---------- CALENDAR ----------
    cx0,cy0,cw,ch=80,140,196,226
    c=[]
    c.append(s.P([(cx0-2,cy0-2),(cx0+cw+2,cy0-2),(cx0+cw-2,cy0+ch),(cx0,cy0+ch+2)],PAPER,2.6))
    c.append(s.P([(cx0,cy0),(cx0+cw,cy0),(cx0+cw,cy0+34),(cx0,cy0+34)],INK,0)); c.append(s.L((cx0+cw/2,cy0-12),(cx0+cw/2,cy0+2),3,INK))
    c.append(txt(cx0+cw/2,cy0+23,"OCTOBER 1991",14,PAPER))
    cell=cw/7
    for i,dn in enumerate("SMTWTFS"): c.append(txt(cx0+cell*(i+.5),cy0+48,dn,8,INK,weight="normal"))
    for r_ in range(0,6):
        c.append(s.L((cx0,cy0+52+r_*34),(cx0+cw,cy0+52+r_*34),.8,INK,.6))
    for n in range(1,32):
        idx=n+1; col=idx%7; row=idx//7
        px=cx0+cell*(col+.5)
        py=cy0+76+row*34
        c.append(txt(px-5,py+4+row*0,str(n),10,INK,weight="normal"))
    def cellc(n):
        idx=n+1; col=idx%7; row=idx//7; return cx0+cell*(col+.5), cy0+76+row*34
    x18,y18=cellc(18); x23,y23=cellc(23); x25,y25=cellc(25)
    c.append(s.ell(x18-1,y18-3,17,16,"none",3.2,ACC))
    c.append(s.path(f"M{x18-14},{y18+4} Q{x18-2},{y18+17} {x18+13},{y18-4}",sw=1.6,stroke=ACC))
    # star on 23
    st=[]
    for k in range(10):
        r=7 if k%2==0 else 3; a=-1.5708+k*0.6283; st.append((x23-3+math.cos(a)*r,y23+7+math.sin(a)*r))
    c.append(s.P(st,ACC,1))
    c.append(txt(x25,y25+16,"hide it",7,"#6a665c",rot=-6,weight="normal"))
    c.append(s.L((x25-15,y25+18),(x25+15,y25+14),.8,INK,.5))
    # blank after 26: faint diagonal strike? no - leave blank
    props.append(hs("calendar","".join(c)))
    # ---------- CORK BOARD ----------
    kx0,ky0,kx1,ky1=655,110,865,330
    k=[]
    k.append(s.P([(kx0-9,ky0-9),(kx1+9,ky0-9),(kx1+9,ky1+9),(kx0-9,ky1+9)],INK,3.4,PAPER))
    k.append(s.P([(kx0,ky0),(kx1,ky0),(kx1,ky1),(kx0,ky1)],INK,0))
    k.append(s.dots([(kx0,ky0),(kx1,ky0),(kx1,ky1),(kx0,ky1)],6,1.5,PAPER,op=.55))
    # syllabus
    k.append(s.P([(kx0+88,ky0+18),(kx1-14,ky0+14),(kx1-10,ky0+130),(kx0+84,ky0+134)],PAPER,2))
    k.append(txt(kx0+147,ky0+38,"J-214",11,INK)); k.append(txt(kx0+147,ky0+52,"AUDIO REPORTING",7.5,INK))
    for q in range(7): k.append(s.L((kx0+100,ky0+66+q*9),(kx0+100+random.uniform(60,90),ky0+66+q*9),1.2,INK,.8))
    k.append(s.L((kx0+100,ky0+120),(kx0+140,ky0+120),2,INK))
    k.append(f'<circle cx="{kx0+147}" cy="{ky0+22}" r="4.5" fill="{ACC}" stroke="{INK}" stroke-width="1.2" filter="url(#ink)"/>' if False else s.ell(kx0+148,ky0+19,4,4,PAPER,1.5))
    # press passes (hanging cards with lanyard clip)
    for (px,py,rot) in ((kx0+12,ky0+16,-4),(kx0+14,ky0+86,3)):
        k.append(s.P([(px,py),(px+62,py+2),(px+60,py+62),(px-2,py+60)],PAPER,2))
        k.append(s.P([(px+6,py+8),(px+24,py+8),(px+24,py+30),(px+6,py+30)],INK,0)); k.append(s.ell(px+15,py+15,4,5,PAPER,0))
        k.append(s.L((px+30,py+12),(px+54,py+12),2,INK)); k.append(s.L((px+30,py+20),(px+50,py+20),1.2,INK)); k.append(txt(px+30,py+52,"PRESS",9,INK,weight="bold",anchor="middle"))
    # radio schedule grid
    k.append(s.P([(kx0+10,ky0+158),(kx0+88,ky0+156),(kx0+90,ky0+206),(kx0+8,ky0+208)],PAPER,2))
    for q in range(5): k.append(s.L((kx0+14,ky0+168+q*8),(kx0+84,ky0+167+q*8),1,INK,.8))
    for q in range(3): k.append(s.L((kx0+30+q*20,ky0+160),(kx0+30+q*20,ky0+204),.8,INK,.7))
    # Polaroid of a mixing board
    px,py=kx0+104,ky0+144
    k.append(s.P([(px,py),(px+72,py-2),(px+74,py+70),(px+2,py+72)],PAPER,2))
    k.append(s.P([(px+7,py+7),(px+66,py+5),(px+67,py+50),(px+8,py+52)],INK,0))
    for q in range(6):
        xx=px+13+q*9; k.append(s.L((xx,py+16),(xx,py+44),1.2,PAPER,.8)); k.append(s.P([(xx-2,py+30+q%3*3),(xx+2,py+30+q%3*3),(xx+2,py+35+q%3*3),(xx-2,py+35+q%3*3)],PAPER,0))
    k.append(s.dots([(px+7,py+7),(px+66,py+5),(px+67,py+50),(px+8,py+52)],5,.8,PAPER,op=.4))
    # handwritten note, pins
    k.append(s.P([(kx0+190,ky0+150),(kx1-6,ky0+148),(kx1-4,ky0+205),(kx0+188,ky0+207)],PAPER,2))
    k.append(txt(kx0+198,ky0+166,"Bring tapes.",9,INK,rot=-3,weight="normal",anchor="start")); k.append(txt(kx0+198,ky0+180,"Monday.",9,INK,rot=-3,weight="normal",anchor="start"))
    k.append(txt(kx0+198,ky0+196,"Don't forget",8,INK,rot=-3,weight="normal",anchor="start"))
    props.append(hs("corkboard","".join(k)))
    # ---------- SHELF with dust-free rectangle ----------
    sh=[]
    sh.append(s.P([(640,388),(880,388),(884,404),(636,404)],PAPER,2.6))
    sh.append(s.L((662,404),(662,440),3,PAPER)); sh.append(s.L((858,404),(858,440),3,PAPER))
    sh.append(s.dots([(646,376),(874,376),(878,388),(642,388)],5,1.3,PAPER,op=.7))
    sh.append(s.P([(722,364),(790,364),(790,388),(722,388)],INK,1.6,PAPER,op=1))     # clean rectangle (dust-free)
    sh.append(s.ang_lines([(722,364),(790,364),(790,388),(722,388)],30,5,PAPER,.8,.35,.4))
    # few books/dust balls leaning at far end
    sh.append(s.P([(820,350),(836,350),(836,388),(820,388)],PAPER,1.6)); sh.append(s.P([(838,356),(852,356),(852,388),(838,388)],INK,1.6,PAPER))
    props.append(hs("shelf_rectangle","".join(sh)))
    # ---------- CLOSET ----------
    cl=[]
    X0,X1,Y0,Y1=876,1008,176,604
    jam=s.P([(X0-12,Y0-12),(X1+10,Y0-12),(X1+10,Y1),(X0-12,Y1)],INK,3.4,PAPER)
    if state=="closed":
        cl.append(jam)
        cl.append(s.P([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],INK,3.4,PAPER))
        cl.append(s.P([(X0+14,Y0+16),(X1-14,Y0+16),(X1-14,Y0+176),(X0+14,Y0+176)],INK,1.8,PAPER))
        cl.append(s.P([(X0+14,Y0+196),(X1-14,Y0+196),(X1-14,Y1-20),(X0+14,Y1-20)],INK,1.8,PAPER))
        cl.append(s.ang_lines([(X0+16,Y0+198),(X1-16,Y0+198),(X1-16,Y1-22),(X0+16,Y1-22)],84,6,PAPER,1,.4,.3))
        cl.append(s.ell(X0+22,Y0+212,8,12,PAPER,1.6)); cl.append(s.L((X0+22,Y0+208),(X0+22,Y0+220),3,INK))   # keyhole escutcheon
        cl.append(s.ell(X0+22,Y0+206,6,6,INK,0))
        cl.append(s.L((X0+30,Y0+232),(X0+14,Y0+232),3,PAPER))
    else:
        cl.append(jam)
        cl.append(s.P([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],INK,0))
        bx0,bx1,by0,by1=926,1006,252,552
        cl.append(s.P([(bx0,by0),(bx1,by0),(bx1,by1),(bx0,by1)],INK,2,PAPER))   # back wall
        for (a,b) in (((X0,Y0),(bx0,by0)),((X1,Y0),(bx1,by0)),((X0,Y1),(bx0,by1)),((X1,Y1),(bx1,by1))): cl.append(s.L(a,b,2.2,PAPER,.9))
        cl.append(s.ang_lines([(X0,Y0),(X1,Y0),(bx1,by0),(bx0,by0)],0,5,PAPER,.9,.35,.3))   # ceiling hatching
        cl.append(s.ang_lines([(X0,Y1),(X1,Y1),(bx1,by1),(bx0,by1)],0,6,PAPER,1,.5,.3))
        # empty rail and hangers
        cl.append(s.L((X0+6,310),(X1-6,310),3.4,PAPER))
        for hx in (940,964,996):
            cl.append(s.path(f"M{hx},310 l0,-8 m0,8 l-14,16 l28,0 z",sw=1.6,stroke=PAPER))
        # shelf with a lone shoebox
        cl.append(s.L((bx0,380),(bx1,380),2.4,PAPER,.7)); cl.append(s.P([(938,352),(990,352),(990,380),(938,380)],PAPER,1.6))
        # door swung open toward viewer, left of the opening
        cl.append(s.P([(X0,Y0-8),(X0-30,Y0-22),(X0-30,Y1+30),(X0,Y1)],INK,3.2,PAPER))
        cl.append(s.P([(X0-5,Y0+8),(X0-24,Y0-6),(X0-24,Y1+10),(X0-6,Y1-14)],INK,1.4,PAPER))
        cl.append(s.ang_lines([(X0-4,Y0+60),(X0-25,Y0+46),(X0-25,Y1+14),(X0-4,Y1-20)],88,5,PAPER,1,.5,.3))
        cl.append(s.ell(X0-16,Y0+268,3,3,PAPER,0))
        # hatch in ceiling
        hq=[(912,Y0+12),(996,Y0+12),(980,Y0+70),(928,Y0+70)]
        if state=="open":
            cl.append(s.P(hq,PAPER,2.8,PAPER,op=.18)); cl.append(s.P(hq,"none",3,PAPER)); cl.append(s.dots(hq,5,1.3,PAPER,op=.6))
            for q in (.33,.66): cl.append(s.L((912+(928-912)*q+4,Y0+12+58*q),(996-(996-980)*q-4,Y0+12+58*q),1.4,INK,.9))
            cl.append(s.ell(954,Y0+54,5,4,INK,1.6,PAPER))
            cl.append(s.path(f"M954,{Y0+58} L954,{Y0+136}",sw=2,stroke=PAPER))
            cl.append(s.ell(954,Y0+150,8,13,"none",2.8,ACC))             # string loop
        else:
            cl.append(s.P(hq,INK,0))
            cl.append(s.dots(hq,5,1.2,PAPER,op=.5))
            cl.append(s.P(hq,"none",2.4,PAPER))
            cl.append(s.ang_lines([(936,Y0+16),(998,Y0+16),(988,Y0+60),(944,Y0+60)],70,4,PAPER,1,.6,.3))
            # hatch panel hanging on its hinge, with a folding ladder down to the closet floor
            cl.append(s.P([(930,Y0+70),(978,Y0+70),(984,Y0+176),(926,Y0+176)],INK,2.8,PAPER))
            cl.append(s.ang_lines([(932,Y0+74),(976,Y0+74),(980,Y0+172),(930,Y0+172)],90,5,PAPER,1,.5,.3))
            cl.append(s.ell(954,Y0+164,5,4,PAPER,0))
            for sx in (-1,1):
                cl.append(s.L((954+sx*20,Y0+176),(954+sx*40,Y1-4),4,PAPER))
            for yy in range(0,6):
                yv=Y0+200+yy*40; hw=22+yy*3.4; cl.append(s.L((954-hw,yv),(954+hw,yv),3,PAPER,.95))
            cl.append(s.ell(1000,Y0+140,6,10,"none",2.4,ACC)); cl.append(s.path(f"M1000,{Y0+130} L1000,{Y0+70}",sw=1.8,stroke=PAPER))
    props.append(hs("closet","".join(cl)))
    if state=="hatch":
        # window pole leaning on the jamb, hook end up near the opened hatch
        props.append(hs("pole",s.P([(818,606),(826,606),(806,196),(798,196)],PAPER,1.6)+s.path("M802,198 q-3,-22 -22,-20 q-12,3 -8,16",sw=3.6,stroke=PAPER)+s.L((812,560),(809,300),1.2,INK,.7)))
    # ---------- fg ----------
    fg.append(s.P([(0,0),(56,0),(24,792),(0,792)],INK,0)); fg.append(s.P([(W,0),(W-48,0),(W-18,792),(W,792)],INK,0))
    fg.append(s.L((28,40),(14,780),1.8,PAPER,.45))
    # door edge in fg lower right corner (the room door ajar)
    fg.append(s.P([(W-18,640),(W-120,792),(W-18,792)],INK,0))
    fg.append(s.dust(55,(200,120,860,780))); fg.append(s.grain())
    s.save(outdir)

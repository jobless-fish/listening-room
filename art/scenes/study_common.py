import sys; sys.path.insert(0,"art/scenes")
from roomkit import *

def skew_text(s,q,lines,size=11,col=INK,dx=6,dy=15):
    sl=(q[1][1]-q[0][1])/(q[1][0]-q[0][0]); ang=math.degrees(math.atan(sl)); o=[]
    for i,t in enumerate(lines): o.append(txt(0,i*(size+3),t,size,col,0,"start"))
    return f'<g transform="translate({q[0][0]+dx:.1f},{q[0][1]+dy:.1f}) skewY({ang:.1f})">{"".join(o)}</g>'

def build(variant):
    night=variant=="night"; ACC={"day":"#e8a53a","drawer":"#e8a53a","night":"#7fc4d6"}[variant]
    s=Scene("study_"+variant,accent=ACC,vp=(500,385),seed={"day":11,"drawer":11,"night":23}[variant])
    back=[(250,195),(810,195),(810,545),(250,545)]
    Lw=[(0,0),(250,195),(250,545),(0,792)]; Rw=[(W,0),(810,195),(810,545),(W,792)]
    ceil=[(0,0),(W,0),(810,195),(250,195)]; flr=[(0,792),(W,792),(810,545),(250,545)]
    B,M,Pr,Fg=s.bg,s.mid,s.props,s.fg
    B.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    # back wall: dark with vertical paper hatch (panelled), lighter at day
    B.append(s.P(back,INK,3,PAPER))
    hatch(s,B,back,88,9 if not night else 14,PAPER,1.1,.55 if not night else .25,.3)
    for xx in range(290,810,86): B.append(sL(s,(xx,205),(xx,535),1.2,PAPER,.35 if not night else .15))
    sL_=lambda *a,**k:B.append(sL(s,*a,**k))
    sL_((250,420),(810,420),2,PAPER,.4 if not night else .2)  # dado rail
    for w_,n,op in ((Lw,260,.7),(Rw,300,.65),(ceil,160,.65)):
        B.append(s.P(w_,INK)); B.append(s.rad_lines(w_,n if not night else n//3,PAPER,1.15,op if not night else .45,ln=(40,180)))
    B.append(s.P(flr,INK)); floor_lines(s,B,flr,0,PAPER,1.4,.7 if not night else .3,y0=545)
    stains(s,B,(260,210,800,520),8,PAPER if not night else INK,.12,34); crack(s,B,330,198,80,PAPER,1.2,.6,80); crack(s,B,770,420,60,PAPER,1.1,.5,100)
    # ---- window (east, back wall right)
    wx0,wx1,wy0,wy1=590,760,232,420
    M.append(s.P([(wx0-12,wy0-12),(wx1+12,wy0-12),(wx1+12,wy1+16),(wx0-12,wy1+16)],INK,0))
    if not night:
        M.append(s.P(rect(wx0,wy0,wx1-wx0,wy1-wy0),ACC,3.4)); M.append(s.dots(rect(wx0,wy0,170,70),6,1.3,INK,op=.25)); M.append(s.P(rect(wx0+4,wy0+4,60,40),PAPER,0,op=.55))
        # bare branches outside
        for (x,y,a) in ((600,330,-30),(720,300,-150),(660,250,-90)):
            d=f"M{x},{y}"; xx,yy=x,y
            for _ in range(5):
                aa=math.radians(a+random.uniform(-35,35)); xx+=math.cos(aa)*random.uniform(14,28); yy+=math.sin(aa)*random.uniform(14,28); d+=f"L{xx:.0f},{yy:.0f}"
            M.append(s.path(d,"none",2.2))
        M.append(s.P(rect(wx0,wy0+95,wx1-wx0,60),INK,0,op=.0))
        M.append(sL(s,(675,wy0),(675,wy1),4.5)); M.append(sL(s,(wx0,320),(wx1,320),4.5))
        # lake strip pale
        M.append(s.P(rect(wx0+6,372,wx1-wx0-12,40),INK,0,op=.55)); 
    else:
        M.append(s.P(rect(wx0,wy0,wx1-wx0,wy1-wy0),INK,3.2,PAPER))
        for i in range(10): sL_((wx0+random.uniform(6,90),wy0+10+i*17),(wx0+random.uniform(100,160),wy0+10+i*17+random.uniform(-4,4)),1.2,ACC,.5) if False else None
        M.append(sL(s,(675,wy0),(675,wy1),4,PAPER,.8)); M.append(sL(s,(wx0,320),(wx1,320),4,PAPER,.8))
        M.append(s.ell(700,285,7,7,PAPER,0,op=.8)); M.append(s.dots(rect(wx0,wy0,170,188),9,1.2,PAPER,op=.18))
    M.append(s.P(rect(wx0-18,wy1+14,wx1-wx0+36,12),PAPER,2.6))
    # ---- calendar (back wall left)
    cal=[]
    cx0,cy0=330,250
    cal.append(s.P(rect(cx0,cy0,110,150),PAPER,2.8)); cal.append(s.P(rect(cx0,cy0,110,34),INK,2,PAPER))
    cal.append(txt(cx0+55,cy0+15,"OCTOBER",11,PAPER)); cal.append(txt(cx0+55,cy0+28,"1991",10,PAPER))
    for r in range(6):
        for c in range(7):
            x=cx0+6+c*14.5; y=cy0+44+r*16
            if 1<=r*7+c-1<=31 or (r*7+c-2)>=0 and (r*7+c-2)<31:
                cal.append(s.P(rect(x,y,10,10),"none",.9,INK,.8))
    cal.append(s.ell(cx0+6+14.5*3+5,cy0+44+16*2+5,9,8,"none",1.8,ACC if False else INK))
    cal.append(s.P([(cx0+50,cy0-6),(cx0+60,cy0-6),(cx0+55,cy0+3)],INK,1.2,PAPER))
    cal.append(s.P(rect(cx0+4,cy0+140,100,6),INK,0,op=.15))
    Pr.append(hs("calendar",*cal))
    # ---- filing cabinet (right wall) props
    q=s.wq(850,985,300,598); fc=[s.P(q,PAPER,3)]
    fc.append(s.dots(q,7,1.5,INK,op=.28))
    labels=["MEDICAL","TAXES","HOUSE"]
    for i,lb in enumerate(labels):
        yt=312+i*95; dq=s.wq(858,978,yt,yt+86); fc.append(s.P(dq,"none",2.4,INK))
        # handle
        hq=s.wq(900,940,yt+14,yt+24); fc.append(s.P(hq,INK,0))
        lq=s.wq(880,950,yt+48,yt+72); fc.append(s.P(lq,PAPER,1.8,INK)); fc.append(skew_text(s,lq,[lb],8.5,INK,4,17))
    shadow(s,fc,s.wq(978,985,300,598),INK,.55)
    Pr.append(hs("filing_cabinet",*fc))
    # ---- chair behind desk (Richard's chair)
    chx=470 if not night else 400
    if not night:
        ch=[s.P([(chx-55,430),(chx+55,430),(chx+62,540),(chx-62,540)],INK,3,PAPER),s.dots([(chx-50,436),(chx+50,436),(chx+56,534),(chx-56,534)],8,1.7,PAPER,op=.4),
            s.P(rect(chx-10,540,20,40),INK,2.4,PAPER)]
        M.extend(ch)
    # ---- desk
    cx=520 if not night else 560; yt=520 if not night else 468
    top=[(cx-215,yt),(cx+215,yt),(cx+268,yt+62),(cx-268,yt+62)]
    desk=[]
    # back legs / body
    desk.append(s.P([(cx-250,yt+62),(cx+250,yt+62),(cx+250,yt+214),(cx-250,yt+214)],INK,3,PAPER))
    desk.append(s.P(rect(cx-246,yt+62,492,28),"#d8d1bd",2.4)); desk.append(s.dots(rect(cx-246,yt+62,492,28),6,1.2,INK,op=.25))
    # kneehole
    desk.append(s.P(rect(cx-220,yt+92,170,118),INK,2.4,PAPER)); desk.append(s.rad_lines(rect(cx-220,yt+92,170,118),30,PAPER,.9,.35,r0=(10,50),ln=(10,30)))
    # pedestal drawers (right)
    pdx=cx+30
    desk.append(s.P(rect(pdx,yt+92,216,120),INK,2.6,PAPER))
    for i,(yy,hh) in enumerate(((yt+96,34),(yt+134,38),(yt+176,34))):
        desk.append(s.P(rect(pdx+8,yy,200,hh),"none",2.2,PAPER)); desk.append(s.P(rect(pdx+88,yy+hh/2-3,40,6),PAPER,0))
    # top surface
    desk.append(s.P(top,PAPER,3.4)); hatch(s,desk,top,8,12,INK,1,.45,.35); desk.append(s.dots(top,9,1.5,INK,op=.22))
    desk.append(s.P([(cx-268,yt+62),(cx+268,yt+62),(cx+266,yt+70),(cx-266,yt+70)],INK,0,op=.5))
    desk.append(s.P([(cx-20,yt+14),(cx+10,yt+13),(cx+12,yt+36),(cx-18,yt+40)],"none",1.2,INK,.5))  # ring stain
    stains(s,desk,(cx-200,yt+8,cx+200,yt+55),4,INK,.18,12)
    M.extend(desk)
    # locked drawer (props). 'drawer' variant: pulled open
    ddx,ddy=pdx+8,yt+96
    if variant!="drawer":
        lk=[s.P(rect(ddx,ddy,200,34),INK,2.6,PAPER),s.P(rect(ddx+80,ddy+7,40,7),PAPER,0),
            s.P([(ddx+92,ddy+17),(ddx+110,ddy+17),(ddx+110,ddy+29),(ddx+92,ddy+29)],"#d8c070",1.6,INK),s.ell(ddx+101,ddy+21,2.4,2.4,INK,0),sL(s,(ddx+101,ddy+22),(ddx+101,ddy+27),1.4,INK)]
        Pr.append(hs("desk_drawer_locked",*lk))
    else:
        dr=[]
        dr.append(s.P([(ddx+4,ddy+30),(ddx+196,ddy+30),(ddx+222,ddy+70),(ddx-22,ddy+70)],INK,2.6,PAPER))  # drawer box from above
        dr.append(s.P([(ddx-22,ddy+70),(ddx+222,ddy+70),(ddx+222,ddy+110),(ddx-22,ddy+110)],PAPER,3)); dr.append(s.P(rect(ddx+80,ddy+84,64,9),INK,0))
        dr.append(s.dots(rect(ddx-22,ddy+70,244,40),7,1.5,INK,op=.3))
        # contents seen from above: papers, receipts stack w/ band, opener, clipping, envelope
        dr.append(s.P([(ddx+6,ddy+38),(ddx+80,ddy+36),(ddx+84,ddy+64),(ddx+2,ddy+66)],PAPER,2)) 
        for k in range(3): dr.append(sL(s,(ddx+12,ddy+44+k*7),(ddx+70,ddy+43+k*7),1,INK,.6))
        dr.append(s.P([(ddx+96,ddy+42),(ddx+136,ddy+40),(ddx+140,ddy+62),(ddx+98,ddy+64)],"#d8d1bd",2)); dr.append(sL(s,(ddx+96,ddy+52),(ddx+139,ddy+51),3,ACC,.95))  # receipts + rubber band (accent)
        dr.append(s.P([(ddx+150,ddy+44),(ddx+196,ddy+46),(ddx+190,ddy+52),(ddx+148,ddy+50)],PAPER,1.8))  # letter opener
        dr.append(s.P([(ddx+160,ddy+56),(ddx+198,ddy+54),(ddx+196,ddy+66),(ddx+162,ddy+66)],"#c9c0a0",1.6))
        dr.append(s.P([(ddx+30,ddy+52),(ddx+70,ddy+54),(ddx+66,ddy+66),(ddx+26,ddy+64)],"#c9c0a0",1.6)) # envelope
        Pr.append(hs("desk_drawer_open",*dr))
        Pr.append(hs("brass_lock",s.P(rect(ddx+1,ddy-1,6,6),"#d8c070",1,INK)))
    # ---- typewriter under cloth (props)
    tx,ty=cx-232,yt+10
    cl=[(tx,ty+52),(tx+4,ty+8),(tx+34,ty-34),(tx+60,ty-52),(tx+100,ty-50),(tx+140,ty-22),(tx+162,ty+14),(tx+176,ty+54),(tx+90,ty+62)]
    tw=[s.P(cl,INK,3,PAPER)]
    tw.append(s.dots(cl,7,1.4,PAPER,op=.35))
    for (a,b) in (((tx+36,ty-10),(tx+22,ty+50)),((tx+74,ty-30),(tx+66,ty+58)),((tx+118,ty-20),(tx+130,ty+54)),((tx+4,ty+36),(tx+70,ty+22)),((tx+90,ty+10),(tx+170,ty+30))):
        tw.append(s.path(f"M{a[0]},{a[1]}Q{(a[0]+b[0])/2+random.uniform(-6,6)},{(a[1]+b[1])/2} {b[0]},{b[1]}","none",1.3,PAPER,.8))
    tw.append(s.P([(tx+150,ty+30),(tx+190,ty+44),(tx+182,ty+62),(tx+156,ty+56)],INK,2.2,PAPER))   # cloth hem tail
    Pr.append(hs("typewriter",*tw))
    # ---- desk lamp: day=none ; night=lamp
    if night:
        lamp=[s.P(rect(cx+150,yt-4,30,8),INK,2.4,PAPER),sL(s,(cx+165,yt-4),(cx+150,yt-70),3.4,PAPER),sL(s,(cx+150,yt-70),(cx+110,yt-96),3.4,PAPER),
              s.P([(cx+80,yt-98),(cx+130,yt-110),(cx+136,yt-84),(cx+96,yt-76)],PAPER,2.6)]
        Pr.append(hs("desk_lamp",*lamp))
        # light pool cold accent
        pool=[(cx+100,yt-80),(cx+130,yt-80),(cx+130,yt-80)]
        cone=[(cx+90,yt-80),(cx+128,yt-92),(cx-120,yt+70),(cx-260,yt+70)]
        # light cone & table pool
        M2=[s.P(cone,ACC,0,op=.5),s.P([(cx-300,yt+20),(cx+120,yt+20),(cx+190,yt+66),(cx-360,yt+66)],ACC,0,op=.0)]
        Pr.insert(0,"".join(M2)); Pr.insert(1,s.dots(cone,6,1.5,INK,op=.5))
        tc=s.clip(top); pl=[(cx-300,yt),(cx+230,yt),(cx+268,yt+62),(cx-268,yt+62)]
        Pr.append(f'<g clip-path="url(#{tc})">'+s.ell(cx+30,yt+36,250,46,ACC,0,op=.42,filt="soft")+s.dots(pl,7,1.6,ACC,op=.55)+s.ell(cx+60,yt+40,120,22,ACC,0,op=.3,filt="soft")+'</g>')
        Pr.append(s.ell(cx+105,yt-84,22,10,"#fff",0,op=.9,filt="soft"))
    else:
        # amber window light: soft shaft in air + crisp barred patches on desk top and floor
        Fg.append(s.P([(wx0,wy1),(wx1,wy1),(600,792),(140,792)],ACC,0,op=.10,filt="soft"))
        topc=s.clip(top)
        bars="".join(s.P([(x,yt-4),(x+16,yt-4),(x-40,yt+66),(x-56,yt+66)],INK,0) for x in (560,640,730))
        patch=[(450,yt),(790,yt),(790,yt+66),(380,yt+66)]
        Fg.append(f'<g clip-path="url(#{topc})">'+s.P(patch,ACC,0,op=.55,filt="ink")+bars.replace(INK,INK)+'</g>')
        fl=[(150,752),(520,752),(540,792),(110,792)]
        Fg.append(s.P(fl,ACC,0,op=.6)); Fg.append(s.dots(fl,7,1.6,INK,op=.5))
        for x in (230,330,430): Fg.append(s.P([(x,752),(x+14,752),(x+4,792),(x-12,792)],INK,0))
    # ---- floor rug & waste bin
    rug=[(330,700),(770,700),(820,780),(280,780)] if not night else [(320,620),(800,620),(860,780),(260,780)]
    B.append(s.P(rug,"none",2.6,PAPER,.7)); B.append(s.dots(rug,12,1.8,PAPER,op=.25 if night else .35))
    # ---- Helen (night only): back, silhouette, folded hands
    if night:
        hx=cx-90
        chair=[(hx-110,520),(hx+110,520),(hx+130,792),(hx-130,792)]
        Fg.append(s.P(chair,INK,3,PAPER)); Fg.append(s.rad_lines(chair,40,PAPER,1,.3,r0=(10,60),ln=(10,40)))
        body=[(hx-120,792),(hx-112,660),(hx-84,612),(hx-40,584),(hx-12,560),(hx-12,520),(hx+36,520),(hx+36,560),(hx+70,586),(hx+112,614),(hx+130,660),(hx+138,792)]
        H_=[s.P(body,"#050505",3.2,PAPER)]
        H_.append(s.ell(hx+12,488,31,37,"#050505",3,PAPER))
        H_.append(s.ell(hx-10,458,19,15,"#050505",2.6,PAPER)); H_.append(s.path(f"M{hx-14},{470}Q{hx-22},{500} {hx-8},{520}","none",2,PAPER,.5))
        H_.append(s.path(f"M{hx-108},{664}Q{hx-86},{616} {hx-40},{588}","none",2.6,ACC,.9)); H_.append(s.path(f"M{hx-18},{470}Q{hx-22},{490} {hx-14},{512}","none",2.4,ACC,.9))
        H_.append(sL(s,(hx+14,600),(hx+10,740),1.3,PAPER,.45)); H_.append(sL(s,(hx-60,640),(hx-70,792),1.2,PAPER,.4))
        H_.append(s.dots([(hx-110,660),(hx-40,610),(hx-30,792),(hx-118,792)],7,1.5,PAPER,op=.22))
        Fg.append(hs("helen_silhouette",*H_))
        # right forearm reaching onto desk, hands folded in the lamp pool
        arm=[(hx+84,612),(hx+118,640),(hx+176,yt+64),(hx+146,yt+40)]
        hands=[s.P(arm,"#050505",2.8,PAPER)]
        hands+=[s.P([(hx+130,yt+30),(hx+180,yt+20),(hx+208,yt+36),(hx+200,yt+56),(hx+164,yt+62),(hx+138,yt+50)],PAPER,2.8),
               s.path(f"M{hx+138},{yt+34}Q{hx+176},{yt+26} {hx+202},{yt+40}","none",1.5),s.path(f"M{hx+144},{yt+46}Q{hx+172},{yt+38} {hx+198},{yt+50}","none",1.4),
               sL(s,(hx+156,yt+26),(hx+160,yt+58),1.2),sL(s,(hx+174,yt+23),(hx+178,yt+56),1.2),s.ell(hx+168,yt+44,9,5,INK,0,op=.3)]
        Fg.append(hs("helen_hands",*hands))
        Fg.append(s.P([(0,0),(W,0),(W,H),(0,H)],"none",0))
        Fg.append(f'<rect width="{W}" height="{H}" fill="{INK}" fill-opacity=".0"/>')
        # night darkening vignette via soft ellipse hole is hard; use dark overlay on walls only
        B.append(f'<rect width="{W}" height="{H}" fill="{INK}" fill-opacity=".35"/>')
    # frame darkness
    Fg.append(s.P([(0,0),(34,0),(52,792),(0,792)],INK,0)); Fg.append(s.P([(W,0),(W-40,0),(W-30,792),(W,792)],INK,0))
    s.fg=Fg
    finish(s,f"art/scenes/s08_study_{ {'day':'day','drawer':'drawer_open','night':'night'}[variant]}",36,(300,200,820,780),.3)

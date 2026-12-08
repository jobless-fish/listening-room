import sys; sys.path.insert(0,"art/scenes"); sys.path.insert(0,"art/lib")
from s10_common import *
def build(night,out):
    ACC="#a9c9dc" if night else "#d98a3d"
    s=Scene("dock",accent=ACC,vp=(530,400),seed=21 if night else 5)
    HZ=400; VPx=530
    BG=INK if night else PAPER; FG=PAPER if night else INK   # sky/ground tone logic
    s.bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    sky=[(0,0),(W,0),(W,HZ),(0,HZ)]; wat=[(0,HZ),(W,HZ),(W,792),(0,792)]
    if night:
        s.bg.append(s.P(sky,INK,0))
        for _ in range(140):
            x=random.uniform(0,W); y=random.uniform(0,HZ-30); r=random.choice([.8,1,1,1.4,1.9])
            s.bg.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{PAPER}" fill-opacity="{random.uniform(.4,.95):.2f}"/>')
        s.bg.append(s.ang_lines([(0,40),(W,40),(W,HZ-60),(0,HZ-60)],-4,26,PAPER,1,.18,.5))   # thin cloud streaks
        mx,my=250,170
        s.bg.append(moon(s,mx,my,34,ACC))
        s.bg.append(s.ell(mx,my,64,64,"none",1.2,PAPER,.5)); s.bg.append(s.ell(mx,my,92,92,"none",.9,PAPER,.3))
        s.bg.append(s.dots(circ(mx,my,125),10,1.5,ACC,op=.4))
    else:
        s.bg.append(s.P(sky,PAPER,0))
        s.bg.append(s.dots([(0,220),(W,220),(W,HZ),(0,HZ)],8,1.7,ACC,ang=20,op=.55))
        for cx,cy,l in ((220,110,260),(700,70,300),(820,190,200),(120,230,180)):
            for k in range(6): s.bg.append(hl(s,cx+k*9,cx+l-k*20,cy+k*9,1.8+(k%2),INK,.8))
        
    # far shore: jagged tree line
    pts_=[(0,HZ)]; x=0
    while x<W:
        x+=random.uniform(10,26); pts_.append((x,HZ-random.uniform(8,48)*(1+.6*math.sin(x/90))))
    pts_.append((W,HZ))
    s.bg.append(s.P(pts_,INK,0 if night else 2,PAPER if night else INK))
    if night: s.bg.append(s.path("M"+" L".join(f"{f(a)},{f(b)}" for a,b in pts_[1:-1]),"none",1.3,PAPER,.55))
    else: s.bg.append(s.dots(pts_,5,1,PAPER,op=.5))
    # water
    s.bg.append(s.P(wat,INK,0))
    s.bg.append(water(s,wat,n=170,w=(1,3.6),ln=(40,200),op=.9))
    # moon reflection : hard white dashes in a column
    if night:
        for i in range(13):
            y=HZ+14+i*i*2.3; hw=22+i*11; cx=mx
            for k in range(2):
                dx=random.uniform(-hw*.3,hw*.3); l=hw*random.uniform(.6,1.2)
                s.bg.append(hl(s,cx+dx-l,cx+dx+l,y+k*3.5,1.8+i*.35,PAPER,.97))
    else:
        for i in range(8):
            y=HZ+20+i*i*3; s.bg.append(hl(s,200+i*8,330+i*14,y,1.8+i*.4,PAPER,.85))
    # horizon line
    s.bg.append(hl(s,0,W,HZ,1.6,PAPER if night else INK,.8))
    # --- boathouse wall on the right (bg)
    wl=s.wq(580,1056,150,460)
    wall=[(580,s.wy(580,150,580)),(W,s.wy(580,150,W)),(W,s.wy(580,460,W)),(580,s.wy(580,460,580))]
    wallpoly=[(560,300),(W,s.wy(560,300,W)),(W,s.wy(560,430,W)),(560,430)]
    s.mid.append(s.P(wallpoly,INK,3,PAPER if night else INK))
    if night:
        s.mid.append(s.rad_lines(wallpoly,230,PAPER,1.4,.75,r0=(30,500),ln=(40,170)))
    else:
        s.mid.append(s.P(wallpoly,PAPER,0)); s.mid.append(s.rad_lines(wallpoly,230,INK,1.5,.85,r0=(30,500),ln=(40,170)))
    for k in range(16):   # horizontal-ish board seams converge to VP (vertical positions)
        yy=300+k*(130/15.0); s.mid.append(s.L((560,yy),(W,s.wy(560,yy,W)),1.4,FG if night else INK,.5))
    # window and door on wall (door closed)
    dw=s.wq(640,760,310,430)
    s.mid.append(s.P(dw,INK,3.4,PAPER if night else INK)); 
    s.mid.append(s.ang_lines(dw,95,7,PAPER if night else INK,1.3,.8,.1))
    s.mid.append(s.L(dw[0],dw[3],5,PAPER if night else INK))
    wn=s.wq(830,960,260,340)
    s.mid.append(s.P(wn,INK if night else PAPER,3,PAPER if night else INK))
    s.mid.append(s.L((895,s.wy(830,260,895)),(895,s.wy(830,340,895)),2.4,PAPER if night else INK))
    if night: s.mid.append(s.P([wn[0],wn[1],(wn[1][0],wn[1][1]+30),(wn[0][0],wn[0][1]+30)],PAPER,0,op=.06))
    # --- dock planks
    left=[(500,430),(560,430),(920,792),(138,792)]
    dock=[(500,430),(560,430),(920,792),(138,792)]
    s.mid.append(s.P(dock,INK if night else PAPER,0))
    if not night: s.mid.append(s.dots(dock,6,1.1,INK,op=.28))
    for i in range(-9,10):
        xx=530+i*60; xt=530+(xx-530)*.07; yy0=430
        s.mid.append(s.L((530+ (xx-530)*.07,yy0),(xx*1.0+(xx-530)*.28,792),1.6 if i%2 else 2.6,PAPER if night else INK,.85 if night else .8))
    # cross seams, perspective spacing
    y=432; d=3.0
    while y<792:
        t=(y-430)/362.0; xl=500+(138-500)*t; xr=560+(920-560)*t
        s.mid.append(hl(s,xl,xr,y,1.2+t*2.4,PAPER if night else INK,.6))
        d*=1.22; y+=d
    # moon highlight (hard white cut) across dock: night only
    if night:
        cut=[(520,432),(545,432),(760,792),(420,792)]
        s.mid.append(s.P(cut,PAPER,0,op=.88))
        y=432; d=3.0
        while y<792:
            t=(y-430)/362.0; xl=520-100*t*1.0; xr=545+215*t
            s.mid.append(hl(s,xl,xr,y,1.2+t*2.6,INK,.95)); d*=1.22; y+=d
        for i in range(-3,4):
            xx=530+i*35; s.mid.append(s.L((530+(xx-530)*.07,432),(xx+(xx-530)*.28+90,792),2+abs(i)*.3,INK,.8))
    # dock edge timbers
    s.mid.append(s.L((500,430),(138,792),5,PAPER if night else INK)); s.mid.append(s.L((560,430),(920,792),5,PAPER if night else INK))
    # mooring posts on the water side (left edge), with rope
    for t,ph in ((0.18,70),(0.45,150),(.85,260)):
        x=500+(138-500)*t; y=430+362*t
        pw=10+t*34; 
        post=[(x-pw/2,y-ph*.9),(x+pw/2,y-ph*.9),(x+pw/2+2,y+4),(x-pw/2-2,y+4)]
        s.mid.append(s.P(post,INK if night else PAPER,3.4,PAPER if night else INK))
        s.mid.append(s.P([(x-pw/2-3,y-ph*.9-3),(x+pw/2+3,y-ph*.9-3),(x+pw/2,y-ph*.9+6),(x-pw/2,y-ph*.9+6)],INK if night else PAPER,2.6,PAPER if night else INK))
        s.mid.append(grain_lines(s,post,90,5,PAPER if night else INK,1,.55,.2) if night else s.ang_lines(post,90,5,INK,1.1,.8,.2))
        s.mid.append(s.L((x-pw/2,y-ph*.55),(x+pw/2,y-ph*.5),2.4,PAPER if night else INK))   # rope wrap
        s.mid.append(s.path(f"M{f(x-pw/2)},{f(y-ph*.5)} q-{pw*.8:.0f},{ph*.25:.0f} {pw*.6:.0f},{ph*.55:.0f}","none",2.2,PAPER if night else INK,.9))
    # coiled rope on dock + a cleat + a bucket (prop-ish detail, not clickable)
    rc=PAPER if night else ACC
    s.props.append('<g id="hs_rope">'+rope_coil(s,600,640,52,16,6,rc,3.4)+'</g>')
    s.props.append('<g id="hs_door_boathouse">'+s.P(dw,"none",0)+'</g>')
    # empty dock end: nothing. fg shadows and dust
    s.fg.append(s.P([(0,0),(32,0),(14,792),(0,792)],INK,0)); s.fg.append(s.P([(W,0),(W-26,0),(W-12,792),(W,792)],INK,0))
    if night: s.fg.append(s.dust(50,(0,0,W,500)))
    s.fg.append(s.grain(.3))
    s.save(out)
if __name__=="__main__":
    n=sys.argv[0].endswith("night.py")
    build(n,"art/scenes/s10_dock_night" if n else "art/scenes/s10_dock_day")

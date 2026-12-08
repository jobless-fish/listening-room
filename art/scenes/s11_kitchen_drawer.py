import sys; sys.path.insert(0,"art/scenes"); sys.path.insert(0,"art/lib")
from s10_common import *
ACC="#d98a3d"
s=Scene("kitchen_drawer",accent=ACC,vp=(528,250),seed=33)
s.bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
# vignette frame: only the middle is lit; edges fall to black
# backsplash tiles (hard white pool of kitchen light)
tile=[(130,60),(930,60),(930,330),(130,330)]
s.bg.append(s.P(tile,INK,0))
for i in range(0,14):
    x=130+i*57; s.bg.append(s.L((x,60),(x,330),1.5,PAPER,.7))
for j in range(0,6):
    y=60+j*47; s.bg.append(hl(s,130,930,y,1.5,PAPER,.7))
s.bg.append(s.dots([(130,60),(930,60),(930,330),(130,330)],9,1.8,PAPER,op=.35))
# light cut: a bright slanted pool on tiles, with window bar shadows
pool=[(380,60),(780,60),(700,330),(300,330)]
s.bg.append(s.P(pool,PAPER,0,op=.95))
for k in range(4): 
    x=420+k*90; s.bg.append(s.P([(x,60),(x+22,60),(x-18,330),(x-40,330)],INK,0,op=.9))
for j in range(0,6):
    y=60+j*47; s.bg.append(hl(s,300,780,y,1.4,INK,.55))
# hanging towel rail / small hook details left, a mug right
s.bg.append(s.L((170,110),(170,300),2,PAPER,.8)); s.bg.append(s.P([(150,150),(190,150),(188,250),(152,250)],INK,2.4,PAPER))
s.bg.append(s.ell(170,250,20,5,INK,2,PAPER))
# edge fades to black via halftone ramps
for k,x in enumerate(range(0,130,26)): s.bg.append(s.P([(x,0),(x+26,0),(x+26,792),(x,792)],INK,0,op=.4+k*.12))
# counter top
ctr=[(70,330),(986,330),(1010,392),(46,392)]
s.bg.append(s.P(ctr,PAPER,3,INK)); 
for x in range(60,990,48): s.bg.append(s.L((x,340),(x+random.uniform(-6,6),385),1,INK,.35))
s.bg.append(s.P([(46,392),(1010,392),(1010,408),(46,408)],INK,3,PAPER))
# cabinet front: black with white frames; drawer row
cab=[(46,408),(1010,408),(1010,792),(46,792)]
s.bg.append(s.P(cab,INK,0))
s.bg.append(s.rad_lines(cab,90,PAPER,1,.25,r0=(300,900),ln=(30,100)))
for (x0,x1) in ((70,330),(726,986)):   # side drawers closed
    s.mid.append(s.P([(x0,430),(x1,430),(x1,540),(x0,540)],INK,3.2,PAPER))
    s.mid.append(s.P([(x0+14,444),(x1-14,444),(x1-14,526),(x0+14,526)],INK,1.4,PAPER))
    s.mid.append(s.ell((x0+x1)/2,486,10,10,PAPER,0))
    for xx in range(x0+30,x1-20,34): s.mid.append(s.L((xx,452),(xx+random.uniform(-3,3),520),.9,PAPER,.3))
for (x0,x1) in ((70,330),(726,986)):
    s.mid.append(s.P([(x0,560),(x1,560),(x1,780),(x0,780)],INK,3.2,PAPER)); s.mid.append(s.P([(x0+14,574),(x1-14,574),(x1-14,766),(x0+14,766)],INK,1.4,PAPER))
    s.mid.append(s.ell(x1-30,600,7,7,PAPER,0))
# the open drawer cavity: wide, pulled toward viewer
cav=[(350,416),(706,416),(776,548),(280,548)]
s.mid.append(s.P([(340,408),(716,408),(716,422),(340,422)],INK,0))
# PROPS: the drawer (open)
g=['<g id="drawer_open">']
box=[(340,436),(716,436),(790,596),(266,596)]
g.append(s.P(box,INK,4,PAPER))                              # interior: black
inner=[(356,446),(700,446),(764,586),(292,586)]
g.append(s.P(inner,INK,1.6,PAPER))
# side walls of the box and dividers
g.append(s.L((340,436),(266,596),4,PAPER)); g.append(s.L((716,436),(790,596),4,PAPER))
g.append(s.L((470,446),(444,586),2.4,PAPER,.85)); g.append(s.L((590,446),(612,586),2.4,PAPER,.85))
g.append(s.dots([(356,446),(700,446),(764,586),(292,586)],8,1.3,PAPER,op=.22))
# front panel, pulled out and raised; the knob
fp=[(246,596),(810,596),(816,692),(240,692)]
g.append(s.P(fp,INK,4,PAPER)); g.append(s.P([(268,610),(788,610),(790,676),(266,676)],INK,1.6,PAPER))
for xx in range(280,780,36): g.append(s.L((xx,616),(xx+random.uniform(-3,3),670),.9,PAPER,.3))
g.append(s.ell(528,643,16,16,PAPER,0)); g.append(s.ell(523,638,5,5,INK,0,op=.45))
# slide rails
g.append(s.L((300,596),(296,640),3,PAPER)); g.append(s.L((756,596),(760,640),3,PAPER))
g.append('</g>'); s.props.append("".join(g))
# utensils (white outlined shapes on black), each varied in stroke weight
U=['<g id="hs_utensils">']
# left compartment: wooden spoons, ladle
U.append(s.path("M318,576 L408,460","none",6,PAPER)); U.append(s.ell(420,452,15,24,"none",3,PAPER)); 
U.append(s.path("M346,580 L430,490","none",4.4,PAPER))
U.append(s.path("M440,486 q28,-6 22,18 q-10,20 -26,0 z",INK,2.8,PAPER))
# fork
U.append(s.path("M380,580 L450,520","none",4,PAPER))
for i in range(4): U.append(s.L((452+i*5,514-i*3),(470+i*5,498-i*3),2,PAPER))
# middle: knives with hard highlights, whisk
U.append(s.P([(482,470),(498,470),(494,566),(486,566)],INK,2.8,PAPER)); U.append(s.P([(512,466),(526,466),(530,540),(516,568),(508,560)],PAPER,2.6,INK))
U.append(s.L((540,470),(548,566),5,PAPER)); U.append(s.path("M548,566 q-18,10 -6,22","none",3,PAPER))
for i in range(5): U.append(s.path(f"M{560+i*4},{478} q{-10+i*5},{44} {2},{70}","none",1.8,PAPER))
# right: can opener, rubber bands, twine, matchbook
U.append(s.ell(660,520,24,12,"none",3,PAPER)); U.append(s.ell(660,520,14,6,"none",1.8,PAPER)); U.append(s.ell(660,520,32,18,"none",1.2,PAPER,.7))
U.append(s.rope_coil if False else rope_coil(s,718,508,18,9,4,PAPER,2.6))
U.append(s.path("M606,484 l60,-8 l8,26 l-60,8 z",INK,2.6,PAPER)); U.append(s.ell(636,490,4,4,PAPER,0))
U.append('</g>'); s.props.append("".join(U))
# the receipt: small, tilted, bright, with accent stamp; lying across the front rail
R=['<g id="hs_receipt" transform="translate(690,552) rotate(8) scale(1.55) translate(-375,-575)">']
rc=[(332,548),(404,536),(418,598),(346,612)]
R.append(s.P(rc,PAPER,2.6,INK))
for i in range(7):
    t=i/7; R.append(s.L((342+t*10,556+t*48),(396+t*10-(i%3)*8,545+t*48),1.5,INK,.85))
R.append(s.P([(336,558),(406,546),(407,552),(337,564)],ACC,0))
R.append(s.P([(352,590),(392,583),(394,597),(354,604)],INK,0)); R.append(s.L((356,596),(388,590),1.6,PAPER,.9))
R.append(s.path("M404,536 l12,-6 l2,22 z",PAPER,1.6,INK))
R.append('</g>'); s.props.append("".join(R))
# soft shadow under the drawer
s.mid.append(s.ell(528,700,300,16,INK,0,op=.8))
s.fg.append(s.P([(0,0),(52,0),(30,792),(0,792)],INK,0)); s.fg.append(s.P([(W,0),(W-50,0),(W-30,792),(W,792)],INK,0))
s.fg.append(s.dust(30,(200,80,860,700))); s.fg.append(s.grain())
s.save("art/scenes/s11_kitchen_drawer")

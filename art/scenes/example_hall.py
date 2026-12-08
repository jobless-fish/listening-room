# Reference example: how to build a scene with the shared lib. Copy its structure.
import sys; sys.path.insert(0,"art/lib")
from ink import *
s=Scene("hall",accent="#e0bf2a")
back=[(420,230),(640,230),(640,470),(420,470)]
Lw=[(0,0),(420,230),(420,470),(0,792)]; Rw=[(W,0),(640,230),(640,470),(W,792)]
ceil=[(0,0),(W,0),(640,230),(420,230)]; flr=[(0,792),(W,792),(640,470),(420,470)]
s.bg.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
s.bg.append(s.P(Lw,INK)); s.bg.append(s.rad_lines(Lw,260,PAPER,1.4,.8,ln=(50,200)))
s.bg.append(s.P(Rw,INK)); s.bg.append(s.rad_lines(Rw,420,PAPER,1.1,.6,ln=(50,220)))
s.bg.append(s.P(ceil,INK)); s.bg.append(s.rad_lines(ceil,170,PAPER,1.2,.75,ln=(60,200)))
s.bg.append(s.P(flr,INK))
for i in range(-16,18):
    x=530+i*78; s.bg.append(s.L((530+(x-530)*.26,470),(x,792),1.6,PAPER,.8))
s.props.append(s.P(s.wq(92,188,326,408),PAPER,3.2))          # a framed picture on the left wall
s.props.append(s.ell(858,s.wy(1000,420,858),27,40,"none",2.2,PAPER))  # the clean circle on the wall
s.fg.append(s.dust(40)); s.fg.append(s.grain())
s.save("art/scenes/example_hall")

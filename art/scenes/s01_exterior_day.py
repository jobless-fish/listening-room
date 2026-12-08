import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from ext_noir import *
s=Scene("s01_exterior_day",accent="#7fc7d0",vp=(530,446),seed=5)
build(s,"day")
save(s,"art/scenes/s01_exterior_day")

import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from ext_noir import *
s=Scene("s01_exterior_dusk",accent="#f0a640",vp=(530,446),seed=5)
build(s,"dusk")
save(s,"art/scenes/s01_exterior_dusk")
from pure import purify; purify("art/scenes/s01_exterior_dusk/scene.svg", s.ACC)

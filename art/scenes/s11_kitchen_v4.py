import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from kitchen_noir import *
s=Scene("s11_kitchen",accent="#d9962e",vp=VP,seed=11)
build(s)
save(s,"art/scenes/s11_kitchen")
from pure import purify; purify("art/scenes/s11_kitchen/scene.svg", s.ACC)

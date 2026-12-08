import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from hall_noir import *
s=Scene("hall",accent="#e0bf2a",seed=3)
build(s,machine_on=False)
save(s,"art/scenes/s02_hall")
from pure import purify; purify("art/scenes/s02_hall/scene.svg", s.ACC)

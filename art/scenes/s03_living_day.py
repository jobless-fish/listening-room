import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from living_noir_v2 import *
s=Scene("s03_living_day",accent="#62c08a",seed=6)
build(s,night=False)
save(s,"art/scenes/s03_living_day")
from pure import purify; purify("art/scenes/s03_living_day/scene.svg", s.ACC)

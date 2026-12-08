import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from living_noir import *
s=Scene("s03_living_night",accent="#f0a640",seed=6)
build(s,night=True)
save(s,"art/scenes/s03_living_night")
from pure import purify; purify("art/scenes/s03_living_night/scene.svg", s.ACC)

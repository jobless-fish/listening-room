import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from study_noir import *
s=Scene("s08_study_day",accent="#c8141e",vp=VP,seed=8)
build(s)
save(s,"art/scenes/s08_study_day")
from pure import purify; purify("art/scenes/s08_study_day/scene.svg", s.ACC)

import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from hall_noir import *
s=Scene("hall_machine_on",accent="#ff4a2a",seed=3)   # accent = the red light; raincoat goes paper-white
build(s,machine_on=True)
save(s,"art/scenes/s02_hall_machine_on")
from pure import purify; purify("art/scenes/s02_hall_machine_on/scene.svg", s.ACC)

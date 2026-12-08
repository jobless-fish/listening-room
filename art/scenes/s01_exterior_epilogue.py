import sys; sys.path.insert(0,"art/lib"); sys.path.insert(0,"art/scenes")
from ext_noir import *
s=Scene("s01_exterior_epilogue",accent="#e0663a",vp=(530,446),seed=5)
build(s,"epi")
save(s,"art/scenes/s01_exterior_epilogue")

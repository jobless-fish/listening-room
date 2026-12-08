import sys; sys.path.insert(0,"art/scenes")
from dock_noir import build, ACC
build("art/scenes/s10_dock_night")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s10_dock_night/scene.svg", ACC)

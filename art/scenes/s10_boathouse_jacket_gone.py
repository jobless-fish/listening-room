import sys; sys.path.insert(0,"art/scenes")
from boathouse_noir import build
build("gone","art/scenes/s10_boathouse_jacket_gone")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s10_boathouse_jacket_gone/scene.svg", "#3f9c8a")

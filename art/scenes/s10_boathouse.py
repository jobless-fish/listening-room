import sys; sys.path.insert(0,"art/scenes")
from boathouse_noir import build
build("jacket","art/scenes/s10_boathouse")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s10_boathouse/scene.svg", "#3f9c8a")

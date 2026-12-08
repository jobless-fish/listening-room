import sys; sys.path.insert(0,"art/scenes")
from rose_noir import build
build("hatch","art/scenes/s05_rose_room_hatch_down")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s05_rose_room_hatch_down/scene.svg", "#d2392a")

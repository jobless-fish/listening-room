import sys; sys.path.insert(0,"art/scenes")
from rose_noir import build
build("closed","art/scenes/s05_rose_room")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s05_rose_room/scene.svg", "#d2392a")

import sys; sys.path.insert(0,"art/scenes")
from rose_noir import build
build("open","art/scenes/s05_rose_room_closet_open")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s05_rose_room_closet_open/scene.svg", "#d2392a")

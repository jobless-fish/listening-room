import sys; sys.path.insert(0,"art/scenes")
from lily_noir import build, ACC
build("art/scenes/s07_lily_room")
import sys; sys.path.insert(0,"art/lib")
from pure import purify; purify("art/scenes/s07_lily_room/scene.svg", ACC)

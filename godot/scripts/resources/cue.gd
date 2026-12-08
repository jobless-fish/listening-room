class_name Cue
extends Resource
## One subtitle line tied to a time range on a tape.

@export var start: float = 0.0
@export var end: float = 0.0
@export var text: String = ""
## 0 = clean subtitle, 1 = heavily corrupted. Keep it low enough that the meaning survives.
@export_range(0.0, 1.0) var glitch: float = 0.0

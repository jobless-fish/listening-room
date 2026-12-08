class_name HiddenSound
extends Resource
## A sound on the tape the player can find with Mark.
## If `known` is true it is already in the typed transcript (a decoy that gives no evidence).

@export var time: float = 0.0
@export var window: float = 1.0
@export var label: String = ""
@export var evidence_id: StringName = &""
@export var known: bool = false
@export var found_text: String = ""

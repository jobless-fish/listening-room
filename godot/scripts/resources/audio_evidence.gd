class_name AudioEvidence
extends Resource
## A tape: the audio, its subtitle cues, hidden sounds, and an optional gate.
## The gate stops playback at `gate_time` until `gate_flag` is set.

@export var id: StringName = &""
@export var stream: AudioStream
@export var cues: Array[Cue] = []
@export var hidden_sounds: Array[HiddenSound] = []
@export var gate_time: float = -1.0
@export var gate_flag: StringName = &""

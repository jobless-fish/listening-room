extends Node
## Creates the "TapeVoice" audio bus at startup: muffled, crushed, slightly wobbling, small room.
## Built in code so no bus-layout file has to be hand-edited.

const BUS_NAME := "TapeVoice"

var pitch_effect: AudioEffectPitchShift

func _ready() -> void:
	if AudioServer.get_bus_index(BUS_NAME) != -1:
		return
	AudioServer.add_bus()
	var idx := AudioServer.bus_count - 1
	AudioServer.set_bus_name(idx, BUS_NAME)
	AudioServer.set_bus_send(idx, "Master")

	var lowpass := AudioEffectLowPassFilter.new()
	lowpass.cutoff_hz = 3200.0
	AudioServer.add_bus_effect(idx, lowpass)

	var crush := AudioEffectDistortion.new()
	crush.mode = AudioEffectDistortion.MODE_LOFI
	crush.drive = 0.3
	AudioServer.add_bus_effect(idx, crush)

	pitch_effect = AudioEffectPitchShift.new()
	pitch_effect.pitch_scale = 1.0
	AudioServer.add_bus_effect(idx, pitch_effect)

	var room := AudioEffectReverb.new()
	room.room_size = 0.2
	room.wet = 0.08
	AudioServer.add_bus_effect(idx, room)

func _process(_delta: float) -> void:
	# slow wow/flutter: a tiny wobble in pitch
	if pitch_effect:
		var t := Time.get_ticks_msec() / 1000.0
		pitch_effect.pitch_scale = 1.0 + 0.010 * sin(t * 3.1) + 0.004 * sin(t * 11.3)

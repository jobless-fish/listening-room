class_name CassetteDeck
extends VBoxContainer
## Cassette deck: PLAY / STOP / REW / FF / MARK, a tape counter, and a VU meter.
## Godot cannot play audio backwards, so REW and FF step through short high-pitched snippets.

signal mark_pressed(time: float)
signal position_changed(time: float)
signal gate_hit
signal tape_finished

enum Mode { STOPPED, PLAYING, REWIND, FAST_FORWARD }

const SEEK_SPEED := 8.0          # tape seconds per real second while seeking
const SNIPPET_INTERVAL := 0.10   # real seconds between snippets while seeking
const FALLBACK_LENGTH := 150.0   # used when no audio stream is loaded

var evidence: AudioEvidence
var mode: Mode = Mode.STOPPED
var position_s: float = 0.0
## the MARK button, so the desk can make it glow softly near something worth marking
var mark_button: Button

var _player: AudioStreamPlayer
var _counter: Label
var _vu: ProgressBar
var _snippet_timer: float = 0.0
var _bus_index: int = -1

func _ready() -> void:
	_player = AudioStreamPlayer.new()
	_player.bus = &"TapeVoice"
	_player.finished.connect(_on_player_finished)
	add_child(_player)
	_bus_index = AudioServer.get_bus_index(&"TapeVoice")

	_counter = Label.new()
	_counter.text = "00:00"
	_counter.add_theme_font_override("font", Ink.font("type"))
	_counter.add_theme_font_size_override("font_size", 44)
	_counter.add_theme_color_override("font_color", Ink.PAPER)
	_counter.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	add_child(_counter)

	_vu = ProgressBar.new()
	_vu.min_value = 0.0
	_vu.max_value = 1.0
	_vu.step = 0.001
	_vu.show_percentage = false
	_vu.custom_minimum_size = Vector2(0, 4)
	add_child(_vu)

	var row1 := HBoxContainer.new()
	add_child(row1)
	_add_button(row1, "REW", func(): _start_seek(Mode.REWIND))
	_add_button(row1, "PLAY", _play)
	_add_button(row1, "FF", func(): _start_seek(Mode.FAST_FORWARD))
	_add_button(row1, "STOP", _stop)

	var mark := Button.new()
	mark_button = mark
	mark.text = "● 표시 MARK" if GameState.lang == "ko" else "● MARK"
	mark.add_theme_font_override("font", Ink.font("bold"))
	mark.custom_minimum_size = Vector2(0, 40)
	mark.add_theme_color_override("font_color", Ink.RED)
	mark.add_theme_color_override("font_hover_color", Ink.PAPER)
	mark.add_theme_stylebox_override("normal", _box(Color(0, 0, 0, 0), Ink.RED))
	mark.add_theme_stylebox_override("hover", _box(Color(Ink.RED, 0.6), Ink.RED))
	mark.add_theme_stylebox_override("pressed", _box(Ink.RED, Ink.RED))
	mark.pressed.connect(func(): mark_pressed.emit(position_s))
	add_child(mark)

func setup(ev: AudioEvidence) -> void:
	evidence = ev
	if _player and ev.stream:
		_player.stream = ev.stream

static func _box(bg: Color, border: Color) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = bg
	sb.border_color = border
	sb.set_border_width_all(2)
	sb.set_content_margin_all(6)
	return sb

func _add_button(parent: Control, label: String, callback: Callable) -> void:
	var b := Button.new()
	b.text = label
	b.add_theme_font_size_override("font_size", 16)
	b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	b.pressed.connect(callback)
	parent.add_child(b)

func _has_stream() -> bool:
	return evidence != null and evidence.stream != null

func _length() -> float:
	if _has_stream():
		return evidence.stream.get_length()
	return FALLBACK_LENGTH

func _gate_active() -> bool:
	return evidence != null and evidence.gate_time >= 0.0 and not GameState.has_flag(evidence.gate_flag)

func _limit() -> float:
	if _gate_active():
		return evidence.gate_time
	return _length()

func _play() -> void:
	if evidence == null or mode == Mode.PLAYING:
		return
	if position_s >= _limit() - 0.05:
		if _gate_active():
			gate_hit.emit()
		return
	mode = Mode.PLAYING
	if _has_stream():
		_player.pitch_scale = 1.0
		_player.play(position_s)

func _stop() -> void:
	_player.stop()
	mode = Mode.STOPPED

func _start_seek(new_mode: Mode) -> void:
	if evidence == null:
		return
	_player.stop()
	mode = new_mode
	_snippet_timer = 0.0

func _process(delta: float) -> void:
	if evidence == null:
		return
	match mode:
		Mode.PLAYING:
			if _has_stream():
				if _player.playing:
					position_s = _player.get_playback_position()
			else:
				position_s += delta
			if position_s >= _limit():
				var hit_gate := _gate_active()
				position_s = _limit()
				_stop()
				if hit_gate:
					gate_hit.emit()
				else:
					tape_finished.emit()
		Mode.REWIND:
			position_s = maxf(0.0, position_s - SEEK_SPEED * delta)
			_seek_snippet(delta)
			if position_s <= 0.0:
				_stop()
		Mode.FAST_FORWARD:
			position_s = minf(_limit(), position_s + SEEK_SPEED * delta)
			_seek_snippet(delta)
			if position_s >= _limit():
				var hit_gate := _gate_active()
				_stop()
				if hit_gate:
					gate_hit.emit()
	_counter.text = _format_time(position_s)
	_update_vu()
	position_changed.emit(position_s)

func _seek_snippet(delta: float) -> void:
	if not _has_stream():
		return
	_snippet_timer += delta
	if _snippet_timer >= SNIPPET_INTERVAL:
		_snippet_timer = 0.0
		_player.pitch_scale = 3.0
		_player.play(minf(position_s, _length() - 0.1))

func _update_vu() -> void:
	if _bus_index < 0:
		return
	var db := AudioServer.get_bus_peak_volume_left_db(_bus_index, 0)
	var target := clampf((db + 60.0) / 60.0, 0.0, 1.0)
	_vu.value = lerpf(_vu.value, target, 0.3)

func _on_player_finished() -> void:
	if mode == Mode.PLAYING:
		position_s = _length()
		mode = Mode.STOPPED
		tape_finished.emit()

static func _format_time(t: float) -> String:
	var s := int(t)
	return "%02d:%02d" % [floori(s / 60.0), s % 60]

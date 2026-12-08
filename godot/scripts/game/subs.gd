class_name Subs
extends Control
## Bottom subtitle panel. Plays the line's voice (pre-rendered babble), reveals the text in step with it,
## and waits for a click (or a short auto-advance after the voice ends).

signal advanced

var voice_index: Dictionary = {}
var _panel: PanelContainer
var _who: Label
var _text: RichTextLabel
var _prompt: Label
var _player: AudioStreamPlayer
var _tick: AudioStreamPlayer
var _waiting := false
var _skip := false
var auto_advance := true

const WHO := {"narr": "", "look": "", "dana": "DANA", "rose": "ROSE", "rose_ghost": "ROSE", "helen": "HELEN", "helen_muffled": "HELEN (through the door)", "pete": "PETE LUND", "lily_ghost": "LILY", "lily": "LILY", "jace": "JACE", "okafor": "MRS. OKAFOR", "depot": "BUS DEPOT", "richard": "RICHARD", "machine": "", "june": "JUNE KEMP"}
const WHO_KO := {"dana": "다나", "rose": "로즈", "rose_ghost": "로즈", "helen": "헬렌", "helen_muffled": "헬렌 (문 너머)", "pete": "피트 룬드", "lily_ghost": "릴리", "lily": "릴리", "jace": "제이스", "okafor": "오카포 부인", "depot": "버스 회사", "richard": "리처드", "june": "준 켐프"}

func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_panel = PanelContainer.new()
	_panel.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.035, 0.03, 0.028, 0.82), Color(0, 0, 0, 0)))
	_panel.position = Vector2(88, 612)
	_panel.size = Vector2(880, 150)
	_panel.custom_minimum_size = Vector2(880, 0)
	_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_panel)
	var v := VBoxContainer.new()
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_panel.add_child(v)
	_who = Ink.label("", 15, "bold", Ink.RED)
	v.add_child(_who)
	_text = RichTextLabel.new()
	_text.bbcode_enabled = true
	_text.fit_content = true
	_text.scroll_active = false
	_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_text.custom_minimum_size = Vector2(850, 0)
	_text.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_text.add_theme_font_override("normal_font", Ink.font("body"))
	_text.add_theme_font_size_override("normal_font_size", 21)
	_text.add_theme_color_override("default_color", Ink.PAPER)
	_text.install_effect(CensorEffect.new())
	v.add_child(_text)
	_prompt = Ink.label("▸", 18, "body", Ink.DIM)
	_prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	v.add_child(_prompt)
	_player = AudioStreamPlayer.new(); _player.bus = &"Voice"; add_child(_player)
	_tick = AudioStreamPlayer.new(); _tick.stream = load("res://audio/sfx/type.wav"); _tick.volume_db = -14.0; _tick.bus = &"Sfx"; add_child(_tick)
	_panel.visible = false

func is_open() -> bool:
	return _panel.visible

func hide_panel() -> void:
	_panel.visible = false

## line: {who, en, ko}. ghost_lead: seconds the text shows before the voice starts.
func say(line: Dictionary, ghost_lead := 0.0, top := false) -> void:
	var who: String = line.get("who", "narr")
	_panel.position.y = 40 if top else 612
	var name := ""
	if GameState.lang == "ko":
		name = WHO_KO.get(who, "")
	else:
		name = WHO.get(who, "")
	_who.text = name
	_who.visible = name != ""
	var txt := Ink.t(line)
	var is_look := who == "look"
	_text.add_theme_font_override("normal_font", Ink.font("type" if is_look else "body"))
	_text.add_theme_color_override("default_color", Ink.DIM.lerp(Ink.PAPER, 0.6) if is_look else Ink.PAPER)
	_text.text = txt
	_text.visible_ratio = 0.0
	_panel.visible = true
	_panel.modulate.a = 0.0
	create_tween().tween_property(_panel, "modulate:a", 1.0, 0.18)
	_prompt.visible = false
	_skip = false
	var key: String = "%s|%s" % [who, line.get("en", "")]
	var dur := 0.0
	var vi: Dictionary = voice_index.get(key, {})
	var nchar := _text.get_total_character_count()
	var reveal := maxf(0.6, nchar / 42.0)
	if not vi.is_empty():
		dur = vi["dur"]
		reveal = maxf(0.5, dur * 0.85)
	if ghost_lead > 0.0:
		# subtitles appear before the voice does
		reveal = minf(reveal, ghost_lead + 0.5)
	var t := 0.0
	var voice_started := false
	var last_tick := 0
	while t < reveal and not _skip:
		await get_tree().process_frame
		var d := get_process_delta_time()
		t += d
		_text.visible_ratio = clampf(t / reveal, 0.0, 1.0)
		if not voice_started and not vi.is_empty() and t >= ghost_lead:
			_player.stream = load(vi["file"]); _player.play(); voice_started = true
		var shown := int(_text.visible_ratio * nchar)
		if is_look and shown - last_tick >= 3:
			_tick.pitch_scale = randf_range(0.9, 1.15); _tick.play(); last_tick = shown
	_text.visible_ratio = 1.0
	if not voice_started and not vi.is_empty():
		_player.stream = load(vi["file"]); _player.play()
	_prompt.visible = true
	_skip = false
	_waiting = true
	var wait_left := 1.4 + nchar / 60.0
	while _waiting:
		await get_tree().process_frame
		if auto_advance and not _player.playing:
			wait_left -= get_process_delta_time()
			if wait_left <= 0.0:
				break
		if _skip:
			break
	_waiting = false
	_player.stop()
	_panel.visible = false
	advanced.emit()

func click() -> void:
	_skip = true

func _unhandled_input(ev: InputEvent) -> void:
	if not _panel.visible:
		return
	if (ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT) or ev.is_action_pressed("ui_accept"):
		_skip = true
		get_viewport().set_input_as_handled()

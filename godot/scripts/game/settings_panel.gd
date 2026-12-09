extends Control
## Settings: four volumes, language, fullscreen, flashing and subtitle auto-advance. Used by the title screen and the pause menu.
## Volumes apply while the slider moves and are saved when it is let go.

signal closed

const W := 460
const ROWS := [["master", "전체 볼륨", "MASTER"], ["music", "음악", "MUSIC"], ["voice", "목소리", "VOICES"], ["sfx", "효과음 · 환경음", "SOUND EFFECTS"]]

var game: Node   # for the click sound, if any
var _title: Label
var _row_labels := {}
var _lang: Button
var _full: Button
var _calm: Button
var _subs: Button
var _back: Button

func _ko() -> bool:
	return GameState.lang == "ko"

func _ready() -> void:
	size = Vector2(W, 456)
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bg := Panel.new()
	bg.size = size
	bg.add_theme_stylebox_override("panel", Ink.panel_style(Color(Ink.INK, 0.96)))
	add_child(bg)
	_title = Ink.label("", 20, "bold", Ink.PAPER)
	_title.position = Vector2(28, 22)
	add_child(_title)
	var rule := ColorRect.new(); rule.color = Ink.RED; rule.size = Vector2(36, 2); rule.position = Vector2(30, 56)
	add_child(rule)
	var y := 78.0
	for r in ROWS:
		var l := Ink.label("", 15, "body", Color(Ink.PAPER, 0.8))
		l.position = Vector2(30, y)
		l.size = Vector2(170, 24)
		add_child(l)
		_row_labels[r[0]] = l
		var sl := HSlider.new()
		sl.min_value = 0.0
		sl.max_value = 1.0
		sl.step = 0.05
		sl.value = float(GameState.volume[r[0]])
		sl.position = Vector2(200, y + 2)
		sl.size = Vector2(220, 22)
		sl.focus_mode = Control.FOCUS_NONE
		_style_slider(sl)
		var key: String = r[0]
		sl.value_changed.connect(func(v: float): GameState.set_volume(key, v))
		sl.drag_ended.connect(func(_changed: bool): GameState.save_settings())
		# a click on the track (no drag) still has to be saved
		sl.gui_input.connect(func(ev: InputEvent):
			if ev is InputEventMouseButton and not ev.pressed:
				GameState.save_settings())
		add_child(sl)
		y += 42.0
	y += 8.0
	_lang = _button(Vector2(28, y), func():
		GameState.toggle_lang())
	_full = _button(Vector2(28, y + 38), func():
		GameState.toggle_fullscreen()
		_relabel())
	_calm = _button(Vector2(28, y + 76), func():
		GameState.calm = not GameState.calm
		GameState.save_settings()
		_relabel())
	_subs = _button(Vector2(28, y + 114), func():
		GameState.auto_subs = not GameState.auto_subs
		GameState.save_settings()
		_relabel())
	_back = _button(Vector2(28, y + 166), func():
		GameState.save_settings()
		closed.emit())
	GameState.language_changed.connect(_relabel)
	_relabel()

func _button(pos: Vector2, on_press: Callable) -> Button:
	var b := Button.new()
	b.position = pos
	b.size = Vector2(W - 56, 32)
	b.flat = true
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.focus_mode = Control.FOCUS_NONE
	b.add_theme_font_override("font", Ink.font("bold"))
	b.add_theme_font_size_override("font_size", 16)
	b.add_theme_color_override("font_color", Color(Ink.PAPER, 0.6))
	b.add_theme_color_override("font_hover_color", Ink.PAPER)
	b.add_theme_color_override("font_pressed_color", Ink.RED)
	for st in ["normal", "hover", "pressed", "focus"]:
		b.add_theme_stylebox_override(st, StyleBoxEmpty.new())
	b.pressed.connect(func():
		if game:
			game.call("play_sfx", "deck_button", -6.0)
		on_press.call())
	add_child(b)
	return b

func _style_slider(sl: HSlider) -> void:
	var track := StyleBoxFlat.new()
	track.bg_color = Color(Ink.PAPER, 0.22)
	track.content_margin_top = 1
	track.content_margin_bottom = 1
	var fill := StyleBoxFlat.new()
	fill.bg_color = Color(Ink.PAPER, 0.75)
	fill.content_margin_top = 1
	fill.content_margin_bottom = 1
	sl.add_theme_stylebox_override("slider", track)
	sl.add_theme_stylebox_override("grabber_area", fill)
	sl.add_theme_stylebox_override("grabber_area_highlight", fill)
	var img := Image.create(10, 18, false, Image.FORMAT_RGBA8)
	img.fill(Ink.RED)
	var tex := ImageTexture.create_from_image(img)
	sl.add_theme_icon_override("grabber", tex)
	sl.add_theme_icon_override("grabber_highlight", tex)

func _relabel() -> void:
	var ko := _ko()
	_title.text = "설정" if ko else "SETTINGS"
	for r in ROWS:
		_row_labels[r[0]].text = r[1] if ko else r[2]
	_lang.text = "언어  ·  한국어" if ko else "LANGUAGE  ·  ENGLISH"
	var fs := get_window().mode == Window.MODE_FULLSCREEN
	_full.text = ("전체 화면  ·  " + ("켬" if fs else "끔")) if ko else ("FULLSCREEN  ·  " + ("ON" if fs else "OFF"))
	_calm.text = ("화면 번쩍임  ·  " + ("줄임" if GameState.calm else "보통")) if ko else ("FLASHING  ·  " + ("REDUCED" if GameState.calm else "NORMAL"))
	_subs.text = ("자막 자동 넘김  ·  " + ("켬" if GameState.auto_subs else "끔 (클릭해서 넘김)")) if ko else ("AUTO-ADVANCE SUBTITLES  ·  " + ("ON" if GameState.auto_subs else "OFF (click to go on)"))
	_back.text = "←  돌아가기" if ko else "←  BACK"

func _unhandled_input(ev: InputEvent) -> void:
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_ESCAPE:
		get_viewport().set_input_as_handled()
		GameState.save_settings()
		closed.emit()

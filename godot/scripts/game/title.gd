extends Control
## Title screen, made as one piece of key art.
## The Marlow house stands unlit in the rain above a black lake. One window burns red, like a REC lamp:
## the house is listening. Every so often the lamp goes out, a click and water, a ring of ripples,
## and sometimes the sisters stand at the upstairs windows, but only in the reflection.

signal chosen(what: String)

const BASE := Vector2(1056, 792)
const HOUSE_SCALE := 0.5
const HOUSE_POS := Vector2(330, 30)
const WATER_SQUASH := 1.45
const WATER := preload("res://shaders/title_water.gdshader")
const RAIN := preload("res://shaders/title_rain.gdshader")

var game: Node                     # game.gd, for sounds and the post shader

var _house: TextureRect
var _water: TextureRect
var _water_mat: ShaderMaterial
var _glow: TextureRect
var _lamp := 1.0                   # 0 = REC lamp out
var _menu: VBoxContainer
var _title_box: Control
var _rec: Label
var _foot: Label
var _labels := {}                  # key -> Label, for language swaps
var _armed_new := false            # BEGIN over a save asks once more
var _t := 0.0
var _next_event := 9.0
var _events := 0
var _page := "main"
var _ready_for_input := false
var _glow_off := Vector2.ZERO

func _ko() -> bool:
	return GameState.lang == "ko"

func _sfx(name: String, db := 0.0) -> void:
	if game:
		game.call("play_sfx", name, db)

func _post(param: String, v: float) -> void:
	if game and game.get("post"):
		(game.post.material as ShaderMaterial).set_shader_parameter(param, v)

# ------------------------------------------------------------------ build
func _ready() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; add_child(bg)

	var tex: Texture2D = load("res://assets/title/house.png")
	var meta: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://assets/title/title_meta.json"))
	var hs := tex.get_size() * HOUSE_SCALE

	_house = TextureRect.new()
	_house.texture = tex
	_house.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_house.size = hs
	_house.position = HOUSE_POS
	_house.modulate.a = 0.0
	add_child(_house)

	var waterline := HOUSE_POS.y + hs.y
	_water = TextureRect.new()
	_water.texture = tex
	_water.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_water.size = Vector2(hs.x, BASE.y - waterline)
	_water.position = Vector2(HOUSE_POS.x, waterline)
	_water_mat = ShaderMaterial.new()
	_water_mat.shader = WATER
	_water_mat.set_shader_parameter("ghost_tex", load("res://assets/title/house_ghost.png"))
	_water_mat.set_shader_parameter("squash", WATER_SQUASH)
	_water.material = _water_mat
	_water.modulate.a = 0.0
	add_child(_water)

	# the lamp in Rose's window
	var rw: Array = meta["rose_window"]
	var centre := HOUSE_POS + Vector2((rw[0] + rw[2] * 0.5) * hs.x, (rw[1] + rw[3] * 0.5) * hs.y)
	_glow = TextureRect.new()
	_glow.texture = load("res://assets/title/glow.png")
	_glow.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_glow.size = Vector2(230, 230)
	_glow.position = centre - _glow.size * 0.5
	_glow_off = _glow.position - HOUSE_POS
	var add := CanvasItemMaterial.new(); add.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_glow.material = add
	_glow.modulate.a = 0.0
	_glow.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_glow)

	# a hairline where the house meets the water
	var line := ColorRect.new()
	line.color = Color(Ink.PAPER, 0.18)
	line.position = Vector2(HOUSE_POS.x + 60, waterline)
	line.size = Vector2(hs.x - 120, 1)
	add_child(line)

	var rain := ColorRect.new()
	rain.size = BASE
	rain.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var rm := ShaderMaterial.new(); rm.shader = RAIN
	rm.set_shader_parameter("waterline", waterline / BASE.y)
	rain.material = rm
	add_child(rain)

	_build_type()
	_rec = Ink.label("", 12, "body", Ink.RED)
	_rec.position = Vector2(860, 26); _rec.size = Vector2(170, 20)
	_rec.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_rec.modulate.a = 0.0
	add_child(_rec)
	GameState.language_changed.connect(_relabel)

func _build_type() -> void:
	_title_box = Control.new()
	_title_box.position = Vector2(58, 110)
	_title_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_title_box)
	var the := Ink.label("T H E", 18, "type", Color(Ink.PAPER, 0.55))
	the.position = Vector2(2, 0)
	_title_box.add_child(the)
	var l1 := Ink.label("LISTENING", 50, "type", Ink.PAPER)
	l1.position = Vector2(0, 22)
	_title_box.add_child(l1)
	var l2 := Ink.label("ROOM", 50, "type", Ink.PAPER)
	l2.position = Vector2(0, 76)
	_title_box.add_child(l2)
	var rule := ColorRect.new(); rule.color = Ink.RED; rule.size = Vector2(46, 2); rule.position = Vector2(3, 146)
	_title_box.add_child(rule)
	_labels["sub"] = Ink.label("", 14, "body", Color(Ink.PAPER, 0.5))
	_labels["sub"].position = Vector2(2, 160)
	_title_box.add_child(_labels["sub"])
	_labels["tag"] = Ink.label("", 15, "type", Color(Ink.PAPER, 0.78))
	_labels["tag"].position = Vector2(2, 196)
	_labels["tag"].size = Vector2(270, 60)
	_labels["tag"].autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_title_box.add_child(_labels["tag"])
	for c in _title_box.get_children():
		c.modulate.a = 0.0

	_menu = VBoxContainer.new()
	_menu.position = Vector2(56, 470)
	_menu.size = Vector2(280, 220)
	_menu.add_theme_constant_override("separation", 6)
	_menu.modulate.a = 0.0
	add_child(_menu)

	_foot = Ink.label("", 11, "body", Color(Ink.PAPER, 0.32))
	_foot.position = Vector2(58, 752); _foot.size = Vector2(600, 20)
	_foot.modulate.a = 0.0
	add_child(_foot)
	_relabel()

func _relabel() -> void:
	var ko := _ko()
	_labels["sub"].text = "더 리스닝 룸  ·  1991 / 1999" if ko else "LAKE ROAD  ·  1991 / 1999"
	_labels["tag"].text = "어떤 테이프는 아직도 녹음 중이다." if ko else "Some tapes are still recording."
	_foot.text = ("17세 이상  ·  헤드폰 권장  ·  Esc: 메뉴  ·  버전 1.0" if ko else "17+  ·  headphones recommended  ·  Esc: menu  ·  version 1.0")
	_show_page(_page)

# ------------------------------------------------------------------ menu
func _items(page: String) -> Array:
	var ko := _ko()
	if page == "chapters":
		var out := []
		for i in CHAPTERS.size():
			var c: Array = CHAPTERS[i]
			if GameState.chapter_open(i):
				out.append([c[0], c[1] if ko else c[2]])
			else:
				out.append(["locked", ("%d장  ·  ─ ─ ─" % i) if ko else ("%d  ·  ─ ─ ─" % i)])
		out.append(["back", "←  뒤로" if ko else "←  BACK"])
		return out
	var items := []
	var last := GameState.last_chapter
	if GameState.has_slot():
		var c: Array = CHAPTERS[clampi(last, 0, 5)]
		items.append(["continue", ("이어하기  ·  저장한 곳  (" + c[1].get_slice("  ·  ", 0) + ")") if ko \
			else ("CONTINUE  ·  YOUR SAVE  (" + (c[2].get_slice("  ·  ", 0) if last <= 0 else "CHAPTER " + c[2].get_slice("  ·  ", 0)) + ")")])
	elif last >= 1:
		var c: Array = CHAPTERS[mini(last, 5)]
		items.append(["continue", ("이어하기  ·  " + c[1]) if ko else ("CONTINUE  ·  " + c[2])])
	if _armed_new:
		items.append(["new", "처음부터  —  저장이 지워진다. 한 번 더 누르면 시작" if ko else "BEGIN  —  your save will be lost. Click again"])
	else:
		items.append(["new", "처음부터" if ko else "BEGIN"])
	if GameState.reached >= 1 or OS.is_debug_build():
		items.append(["chapters", "장 선택" if ko else "CHAPTERS"])
	items.append(["settings", "설정" if ko else "SETTINGS"])
	items.append(["lang", "언어  ·  한국어  ·  English" if ko else "LANGUAGE  ·  ENGLISH  ·  한국어"])   # the other language is named in itself, to be found
	items.append(["credits", "만든 사람들" if ko else "CREDITS"])
	items.append(["quit", "끝내기" if ko else "QUIT"])
	return items

const CHAPTERS := [["new", "프롤로그  ·  1991 / 1999", "PROLOGUE  ·  1991 / 1999"],
		["ch1", "1장  ·  테이프 제로", "1  ·  TAPE ZERO"],
		["ch2", "2장  ·  로즈", "2  ·  ROSE"],
		["ch3", "3장  ·  누명", "3  ·  THE FRAME"],
		["ch4", "4장  ·  릴리와 물", "4  ·  LILY AND THE WATER"],
		["ch5", "5장  ·  청문", "5  ·  THE HEARING"]]

func _show_page(page: String) -> void:
	_page = page
	for c in _menu.get_children():
		c.queue_free()
	for it in _items(page):
		var b := Button.new()
		b.text = "    " + it[1]
		if it[0] == "locked":
			b.disabled = true
			b.add_theme_color_override("font_disabled_color", Color(Ink.PAPER, 0.22))
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.flat = true
		b.focus_mode = Control.FOCUS_NONE
		b.add_theme_font_override("font", Ink.font("bold"))
		b.add_theme_font_size_override("font_size", 18)
		b.add_theme_color_override("font_color", Color(Ink.PAPER, 0.55))
		b.add_theme_color_override("font_hover_color", Ink.PAPER)
		b.add_theme_color_override("font_pressed_color", Ink.RED)
		for st in ["normal", "hover", "pressed", "focus"]:
			b.add_theme_stylebox_override(st, StyleBoxEmpty.new())
		var mark := ColorRect.new()
		mark.color = Ink.RED
		mark.size = Vector2(14, 2)
		mark.position = Vector2(0, 14)
		mark.visible = false
		mark.mouse_filter = Control.MOUSE_FILTER_IGNORE
		b.add_child(mark)
		b.mouse_entered.connect(func():
			mark.visible = true
			_sfx("hover", -14.0))
		b.mouse_exited.connect(func(): mark.visible = false)
		b.pressed.connect(_on_item.bind(it[0]))
		_menu.add_child(b)

func _on_item(k: String) -> void:
	if not _ready_for_input:
		return
	_sfx("deck_button", -4.0)
	match k:
		"chapters":
			_armed_new = false
			_show_page("chapters")
		"back":
			_show_page("main")
		"lang":
			GameState.toggle_lang()
		"full":
			GameState.toggle_fullscreen()
			_show_page(_page)
		"settings":
			_open_panel(SETTINGS)
		"credits":
			_open_panel(CREDITS)
		"locked":
			pass
		"quit":
			get_tree().quit()
		"new":
			if GameState.has_slot() and not _armed_new:
				_armed_new = true
				_show_page("main")
				return
			_leave("new")
		"ch1", "ch2", "ch3", "ch4", "ch5", "continue":
			_leave(k)

const SETTINGS := preload("res://scripts/game/settings_panel.gd")
const CREDITS := preload("res://scripts/game/credits_panel.gd")
var _panel: Control

## Settings or credits over the title: the menu steps aside until the panel closes.
func _open_panel(script: GDScript) -> void:
	if _panel:
		return
	_menu.visible = false
	_panel = Control.new()
	_panel.set_script(script)
	_panel.set("game", game)
	_panel.position = Vector2(48, 300) if script == SETTINGS else Vector2(48, 60)
	add_child(_panel)
	_panel.connect("closed", func():
		_panel.queue_free()
		_panel = null
		_menu.visible = true
		_show_page(_page))

func _leave(what: String) -> void:
	_ready_for_input = false
	# the lamp goes out, then everything
	_sfx("title_leave", -7.0)
	_post("glitch", 0.3)
	get_tree().create_timer(0.35, false).timeout.connect(func(): _post("glitch", 0.0))
	var tw := create_tween()
	tw.tween_property(self, "_lamp", 0.0, 0.15)
	tw.tween_interval(0.5)
	tw.tween_property(self, "modulate:a", 0.0, 1.6)
	await tw.finished
	chosen.emit(what)

# ------------------------------------------------------------------ the opening of the title itself
## Content notice (once per session), then the house comes out of the dark around its one red light.
func play_in() -> void:
	if not GameState.has_meta("warned"):
		GameState.set_meta("warned", true)
		await _notice()
	_sfx("counter_tick", -8.0)
	var tw := create_tween()
	tw.tween_property(_glow, "modulate:a", 1.0, 1.4)
	tw.tween_interval(0.8)
	tw.set_parallel(true)
	tw.tween_property(_house, "modulate:a", 1.0, 2.6).set_trans(Tween.TRANS_SINE)
	tw.tween_property(_water, "modulate:a", 1.0, 3.4).set_trans(Tween.TRANS_SINE)
	tw.set_parallel(false)
	tw.tween_interval(0.2)
	await tw.finished
	for c in _title_box.get_children():
		if c is Label and (c as Label).get_theme_font("font") == Ink.font("type"):
			await _type_in(c)
		else:
			create_tween().tween_property(c, "modulate:a", 1.0, 0.8)
	var t2 := create_tween().set_parallel(true)
	t2.tween_property(_menu, "modulate:a", 1.0, 1.2)
	t2.tween_property(_foot, "modulate:a", 1.0, 1.2)
	t2.tween_property(_rec, "modulate:a", 1.0, 1.2)
	_ready_for_input = true

func _type_in(l: Label) -> void:
	l.modulate.a = 1.0
	l.visible_characters = 0
	var n := l.get_total_character_count()
	for i in n:
		l.visible_characters = i + 1
		if l.text[i] != " " and i % 2 == 0:
			_sfx("type", -10.0)
		await get_tree().create_timer(0.045 if n > 12 else 0.07, false).timeout
	l.visible_characters = -1   # all of it, whatever the language turns it into later

func _notice() -> void:
	var ko := _ko()
	var box := Control.new(); box.size = BASE; add_child(box)
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; box.add_child(bg)
	var head := Ink.label("17+", 30, "type", Ink.RED)
	head.position = Vector2(0, 250); head.size = Vector2(BASE.x, 40)
	head.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(head)
	var body := Ink.label("", 16, "body", Color(Ink.PAPER, 0.85))
	body.text = ("이 이야기에는 죽음과 시신, 신체 훼손, 가정 내 학대와 은폐,\n임신과 자살에 대한 언급, 강한 욕설이 나옵니다.\n\n헤드폰을 끼고, 불을 끄고 들어 주세요." if ko
		else "This story contains death and dead bodies, body horror,\ndomestic abuse and a cover-up, references to pregnancy and suicide,\nand strong language.\n\nHeadphones on. Lights off.")
	body.position = Vector2(0, 310); body.size = Vector2(BASE.x, 200)
	body.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(body)
	var cont := Ink.label("클릭하여 계속" if ko else "click to continue", 12, "body", Color(Ink.PAPER, 0.35))
	cont.position = Vector2(0, 700); cont.size = Vector2(BASE.x, 20)
	cont.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(cont)
	box.modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(box, "modulate:a", 1.0, 1.0)
	await tw.finished
	if game:
		await game.call("_wait_click", 1.2)
	var t2 := create_tween(); t2.tween_property(box, "modulate:a", 0.0, 1.0)
	await t2.finished
	box.queue_free()

# ------------------------------------------------------------------ alive
func _process(delta: float) -> void:
	_t += delta
	# the REC lamp breathes; the counter runs
	var breathe := 0.78 + 0.14 * sin(_t * 1.25) + 0.05 * sin(_t * 7.3)
	if _house.modulate.a > 0.0 or _glow.modulate.a > 0.0:
		_glow.self_modulate.a = breathe * _lamp
	var s := int(_t)
	var dot := "●" if (int(_t * 1.4) % 2 == 0 and _lamp > 0.5) else "  "
	_rec.text = "%s REC  %02d:%02d:%02d" % [dot, s / 3600, (s / 60) % 60, s % 60]
	# the camera never quite holds still
	var m := (get_viewport().get_mouse_position() / BASE - Vector2(0.5, 0.5))
	var drift := Vector2(sin(_t * 0.21) * 3.0, sin(_t * 0.17) * 2.0)
	_house.position = HOUSE_POS + drift - m * Vector2(10, 4)
	_water.position.x = _house.position.x
	_glow.position = _house.position + _glow_off
	if _ready_for_input:
		_next_event -= delta
		if _next_event <= 0.0:
			_next_event = randf_range(13.0, 19.0)
			_event()

## The picture tears in step with the title_glitch sting: a stutter (0-0.75 s), a held burst
## while the sisters show in the water (0.8-1.8 s), then a crackle that thins out.
const GLITCH_TRACK := [[0.0, 0.28], [0.12, 0.0], [0.2, 0.3], [0.45, 0.12], [0.6, 0.0], [0.66, 0.22], [0.76, 0.0],
	[0.8, 0.14], [1.8, 0.06], [1.95, 0.16], [2.05, 0.03], [2.35, 0.12], [2.45, 0.0], [3.05, 0.1], [3.2, 0.0]]
func _glitch_track() -> void:
	var tw := create_tween()
	var t := 0.0
	for k in GLITCH_TRACK:
		tw.tween_interval(maxf(0.0, float(k[0]) - t))
		var v: float = k[1]
		tw.tween_callback(func(): _post("glitch", v))
		t = float(k[0])

## The lamp cuts out with a stutter of a damaged tape, the lake shivers.
## Every second time it is the full sting, and the sisters are at the windows in the reflection.
func _event() -> void:
	_events += 1
	var with_ghost := _events % 2 == 0
	var tw := create_tween()
	tw.tween_property(self, "_lamp", 0.0, 0.08)
	if with_ghost:
		tw.tween_callback(func():
			_sfx("title_glitch", -9.0)
			_glitch_track())
	else:
		tw.tween_callback(func():
			_sfx("title_flicker", -11.0)
			_post("glitch", 0.16))
		tw.tween_interval(0.12)
		tw.tween_callback(func(): _post("glitch", 0.0))
		tw.tween_interval(0.08)
		tw.tween_callback(func(): _post("glitch", 0.1))
		tw.tween_interval(0.25)
		tw.tween_callback(func(): _post("glitch", 0.0))
	tw.tween_method(func(v): _water_mat.set_shader_parameter("pulse", v), 1.0, 0.0, 3.0)
	if with_ghost:
		# the sisters come up with the held burst of the sting (0.8 s in) and sink with its crackle
		var g := create_tween()
		g.tween_interval(0.75)
		g.tween_method(func(v): _water_mat.set_shader_parameter("ghost", v), 0.0, 1.0, 0.25)
		g.tween_interval(1.4)
		g.tween_method(func(v): _water_mat.set_shader_parameter("ghost", v), 1.0, 0.0, 1.1)
	var back := create_tween()
	back.tween_interval(3.0 if with_ghost else 1.4)
	back.tween_property(self, "_lamp", 1.0, 0.6)

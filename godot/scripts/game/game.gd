extends Node
## THE LISTENING ROOM — playable build (Chapter 1 + Chapter 2 to "Rose speaks").
## Builds everything in code: room view, HUD, overlays, post-processing; runs the action lists in data/game.json.

const BASE := Vector2(1056, 792)
const DESK_SCRIPT := preload("res://scripts/desk/desk.gd")
const RETRO := preload("res://shaders/retro.gdshader")
const POST := preload("res://shaders/post.gdshader")
const WIPE := preload("res://shaders/ink_wipe.gdshader")
const FLASH := preload("res://shaders/flash.gdshader")
const RESTORE := preload("res://scripts/game/restore.gd")

var data: Dictionary = {}
var hotspots_db: Dictionary = {}
var room_view: RoomView
var _tint_v := 0.0
var subs: Subs
var current_room := ""
var busy := false
var _seen_enter: Dictionary = {}
var _told_notebook := false   # the first objective also says where objectives and hints live
var _told_people := false     # the first time in the living room: where names and past lines are kept

# layers
var world: Control
var hud: CanvasLayer
var over: CanvasLayer
var trans: CanvasLayer
var post_layer: CanvasLayer
var cursor_layer: CanvasLayer
var post: ColorRect
var wipe: ColorRect
var black: ColorRect
var cursor: Node2D

# hud
var hover_label: Label
var hover_box: Control
var room_title: Label
var inv_box: HBoxContainer
var held_item := ""
var toast: Label
var notebook: Control
var nb_button: Button

# audio
var amb_a: AudioStreamPlayer
var amb_b: AudioStreamPlayer
var bed: AudioStreamPlayer
var music: AudioStreamPlayer        ## a second, quiet loop under the room ambience (vinyl crackle)
var _flash_rect: ColorRect
var _amb_name := ""
var sfx_players: Array[AudioStreamPlayer] = []

func _ready() -> void:
	randomize()
	_setup_buses()
	data = JSON.parse_string(FileAccess.get_file_as_string("res://data/game.json"))
	hotspots_db = JSON.parse_string(FileAccess.get_file_as_string("res://data/hotspots.json"))
	_build_tree()
	Input.mouse_mode = Input.MOUSE_MODE_HIDDEN
	GameState.items_changed.connect(_refresh_inventory)
	GameState.language_changed.connect(_on_lang)
	if "--autopilot" in OS.get_cmdline_user_args() and ResourceLoader.exists("res://tests/autopilot.gd"):   # tests stay out of a release
		var ap := Node.new()
		ap.set_script(load("res://tests/autopilot.gd"))
		ap.set("game", self)
		add_child(ap)
		return
	show_title()

func start() -> void:
	await run(data["sequences"][data["start"]])

# ------------------------------------------------------------------ title
const TITLE := preload("res://scripts/game/title.gd")

var in_title := false

func show_title() -> void:
	in_title = true
	busy = true
	nb_button.visible = false
	inv_box.visible = false
	var t := Control.new()
	t.set_script(TITLE)
	t.set("game", self)
	over.add_child(t)
	_set_wipe(0.0)
	_set_amb("rain")
	set_bed("vinyl", -24.0)
	set_music("lakehouse_midnight", -2.0, 2.0)
	t.call("play_in")
	var what: String = await t.chosen
	in_title = false
	black.visible = true
	black.modulate.a = 1.0
	t.queue_free()
	set_bed("", 0.0)
	set_music("lakehouse_midnight", MUSIC_ROOM_DB, 4.0)   # the score stays, low, under the house
	busy = false
	nb_button.visible = true
	inv_box.visible = true
	if what == "continue":
		var slot := GameState.read_slot()
		if not slot.is_empty():
			await load_game(slot)
			return
		what = ["new", "ch1", "ch2", "ch3", "ch4", "ch5"][clampi(GameState.last_chapter, 0, 5)]
	if what == "ch2":
		await start_ch2()
	elif what == "ch3":
		await start_ch3()
	elif what == "ch1":
		await start_ch1()
	elif what == "ch4":
		await start_ch4()
	elif what == "ch5":
		await start_ch5()
	else:
		await start()

## Chapter select: chapter 1 without the prologue.
func start_ch1() -> void:
	for f in ["prologue", "prologue_done"]:
		GameState.set_flag(StringName(f))
	await run(data["sequences"]["opening"])

## Chapter select: skip to the start of chapter 2 as if chapter 1 had been played.
func start_ch2() -> void:
	for f in ["door_opened", "note_read", "answering_machine_seen", "ch1_done", "ch2_begun"]:
		GameState.set_flag(StringName(f))
	await run([{"black": true}, {"card": "card_ch2"}, {"stamp": {"en": "Friday, November 12, 1999 · 11:40 p.m. · upstairs", "ko": "1999년 11월 12일 금요일 · 밤 11시 40분 · 2층"}}, {"go": "landing"}, {"objective": "obj_upstairs"}])

## Chapter select: skip to the start of chapter 3 (ch1 + ch2 played).
func start_ch3() -> void:
	for f in ["door_opened", "note_read", "answering_machine_seen", "ch1_done", "rose_spoke", "bill_found", "c1_verified",
			"verified_C1", "got_pete_card", "pete_called", "study_ajar", "ch2_done", "r3_restored"]:
		GameState.set_flag(StringName(f))
	for c in [["C1", "Helen was on the phone with someone that night. (Check against the phone bill.)", "그날 밤 헬렌은 누군가와 통화하고 있었다. (전화 요금 청구서와 대조할 것.)"],
			["C2", "Helen sent Rose to the lake. (Unverified. Revisit.)", "헬렌이 로즈를 호수로 보냈다. (미확인. 다시 확인할 것.)"],
			["C3", "They put a paper in front of Dad. (Look for the paper.)", "사람들이 아빠 앞에 서류를 내밀었다. (그 서류를 찾을 것.)"]]:
		GameState.add_claim(c)
	for e in ["ev_click_water", "ev_recorder", "ev_take_care", "ev_phone_motel", "ev_pete_photocopy", "ev_source_helen"]:
		GameState.add_evidence(StringName(e))
	for m in CH3_MAT:
		add_material(str(m[0]), str(m[1]))
	await run([{"black": true}, {"seq": "ch3_start"}])

# ------------------------------------------------------------------ chapters 4 and 5: overlays
const TAPE_DECK := preload("res://scripts/game/tape_deck.gd")
const LINK := preload("res://scripts/game/link.gd")
const TIMELINE := preload("res://scripts/game/timeline.gd")
const INTERVIEW := preload("res://scripts/game/interview.gd")
const BROADCAST := preload("res://scripts/game/broadcast.gd")

func open_overlay(script: GDScript, key: String, payload: Dictionary) -> void:
	await _close_closeup()
	var c := Control.new()
	c.set_script(script)
	c.set("game", self)
	c.set(key, payload)
	c.set("autopilot", "--autopilot" in OS.get_cmdline_user_args())
	over.add_child(c)
	var nb := nb_button.visible; var inv := inv_box.visible
	nb_button.visible = false; inv_box.visible = false
	await c.call("play")
	c.queue_free()
	nb_button.visible = nb; inv_box.visible = inv

## A plain choice: {prompt:{en,ko}?, options:[{en, ko, do:[steps]}]}
func choice(d: Dictionary) -> void:
	if d.has("prompt"):
		await subs.say(d["prompt"])
	var box := VBoxContainer.new(); box.position = Vector2(220, 300); box.custom_minimum_size = Vector2(616, 0)
	box.add_theme_constant_override("separation", 8)
	over.add_child(box)
	var pick := [-1]
	var opts: Array = d["options"]
	for j in opts.size():
		var b := Button.new(); b.text = Ink.t(opts[j]); b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		b.add_theme_font_override("font", Ink.font("ko" if GameState.lang == "ko" else "body")); b.add_theme_font_size_override("font_size", 18)
		b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.95)))
		b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.15, 0.13, 0.11, 0.97), Ink.RED))
		b.add_theme_color_override("font_color", Ink.PAPER)
		b.pressed.connect(func(): pick[0] = j)
		box.add_child(b)
	if "--autopilot" in OS.get_cmdline_user_args():
		await get_tree().create_timer(0.8, false).timeout
		pick[0] = int(d.get("auto", 0))
	while pick[0] < 0:
		await get_tree().process_frame
	box.queue_free()
	play_sfx("deck_button", -10.0)
	await run(opts[pick[0]].get("do", []))

## A haunt image (assets/haunt or assets/docs) flashed over everything, glitching.
func flash(name: String, hold := 2.5) -> void:
	name = name.replace("{lang}", GameState.lang)
	var path := "res://assets/haunt/%s.png" % name
	if not ResourceLoader.exists(path):
		path = "res://assets/docs/%s.png" % name
	var img := TextureRect.new(); img.texture = load(path)
	img.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; img.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	img.size = BASE; img.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	over.add_child(bg); over.add_child(img)
	var pm := post.material as ShaderMaterial
	play_sfx("glitch_hd", -9.0)
	create_tween().tween_method(func(v): pm.set_shader_parameter("glitch", v), 0.7, 0.05, 0.8)
	await get_tree().create_timer(hold, false).timeout
	pm.set_shader_parameter("glitch", 0.5); play_sfx("glitch", -10.0)
	await get_tree().create_timer(0.15, false).timeout
	pm.set_shader_parameter("glitch", 0.0)
	img.queue_free(); bg.queue_free()

## Night grading over a day room (the study for the interview): 0 = none, 1 = full night.
var _tint_rect: ColorRect
func set_tint(v: float) -> void:
	_tint_v = v
	if _tint_rect == null or not is_instance_valid(_tint_rect):
		_tint_rect = ColorRect.new(); _tint_rect.size = BASE; _tint_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_tint_rect.color = Color(0.02, 0.03, 0.06, 0.0)
		world.add_child(_tint_rect)
	create_tween().tween_property(_tint_rect, "color:a", 0.62 * v, 2.0)

const CH3_FLAGS := ["door_opened", "note_read", "answering_machine_seen", "ch1_done", "rose_spoke", "bill_found", "c1_verified",
	"verified_C1", "got_pete_card", "pete_called", "study_ajar", "ch2_done", "r3_restored", "ch3_started", "ch3_done",
	"cabinet_open", "k1_forgery", "k1b_typewriter", "receipt_found", "lawyer_read", "ch3_knew"]
const CH3_EV := ["ev_phone_motel", "ev_pete_photocopy", "ev_source_helen", "ev_pete_widow", "ev_recorder", "ev_take_care",
	"ev_click_water", "ev_dawn_vs_2340", "ev_same_source", "ev_genuine", "ev_closing", "ev_forgery", "ev_typewriter",
	"ev_copy_receipt", "ev_lawyer"]
const CH4_FLAGS := ["ch4_started", "lily_opened", "walkman_heard", "jacket_searched", "r2_heard", "machine_heard", "okafor_heard",
	"p9_done", "k4_bus", "k2_arrival", "ch4_done", "refuted_C2", "refuted_C4"]
const CH4_EV := ["ev_lily_sketch", "ev_walkman", "ev_keys", "ev_bus_stub", "ev_r2", "ev_almanac", "ev_r2_content", "ev_r2_nine",
	"ev_machine_bus", "ev_bill_bus", "ev_richard_motel", "ev_pete_call", "ev_okafor", "ev_take_care_resolved", "ev_timeline",
	"ev_watch", "ev_depot_noshow", "ev_lily_last"]

## What the notebook's material page holds after each chapter, for chapter select ([kind, id]; a doc by its title_en)
const CH3_MAT := [["paper", "d_series_1976"], ["paper", "d_story_1991"], ["paper", "d_blotter"], ["doc", "A note taped to the lid"],
	["tape", "machine"], ["doc", "Index card, Rose's handwriting"]]
const CH4_MAT := [["paper", "d_copy_receipt"], ["paper", "d_lawyer_letter"]]
const CH5_MAT := [["paper", "d_bus_stub"], ["paper", "d_almanac"], ["tape", "r2"], ["tape", "dana2"]]

func _preset(flags: Array, evs: Array, mats: Array = []) -> void:
	for room in ["ext", "hall", "living", "landing", "rose", "attic", "study", "kitchen"]:
		_seen_enter[room] = true
	for f in flags: GameState.set_flag(StringName(f))
	for e in evs:
		if data["evidence"].has(e): GameState.add_evidence(StringName(e))
	for m in mats:
		add_material(str(m[0]), str(m[1]))

## Files a paper, tape or doc on the notebook's material page under its own title.
func add_material(kind: String, id: String) -> void:
	match kind:
		"paper":
			var d: Dictionary = data["papers"].get(id, {})
			GameState.add_material("paper", id, str(d.get("title_en", id)), str(d.get("title_ko", "")))
		"tape":
			var t: Dictionary = data["tapes"].get(id, {})
			if t.has("label_en"):
				GameState.add_material("tape", id, str(t["label_en"]), str(t.get("label_ko", "")))
		"doc":
			var dd := _find_doc(data["rooms"], id)
			if not dd.is_empty():
				GameState.add_material("doc", id, id, str(dd.get("title_ko", "")), dd)

func _find_doc(x: Variant, title_en: String) -> Dictionary:
	if x is Dictionary:
		if x.has("doc") and x["doc"] is Dictionary and str(x["doc"].get("title_en", "")) == title_en:
			return x["doc"]
		for v in x.values():
			var r := _find_doc(v, title_en)
			if not r.is_empty():
				return r
	elif x is Array:
		for v in x:
			var r := _find_doc(v, title_en)
			if not r.is_empty():
				return r
	return {}

## Chapter select: chapter 4 / chapter 5 as if everything before had been played.
func start_ch4() -> void:
	_preset(CH3_FLAGS, CH3_EV, CH3_MAT + CH4_MAT)
	await run([{"seq": "ch4_start"}])

func start_ch5() -> void:
	_preset(CH3_FLAGS + CH4_FLAGS, CH3_EV + CH4_EV, CH3_MAT + CH4_MAT + CH5_MAT)
	for room in ["lily", "dock", "boathouse"]:
		_seen_enter[room] = true
	GameState.give("desk_key")
	await run([{"seq": "ch5_start"}])

func to_title() -> void:
	get_tree().paused = false
	GameState.reset()
	GameState.restart_scene()   # the house is freed whole, then built again (see GameState.restart_scene)

# ------------------------------------------------------------------ save (Esc menu) and load (continue)
## One save: wherever the player stands, between scenes. Chapter starts save by themselves (GameState);
## whichever is newer is what CONTINUE opens.
func can_save() -> bool:
	return not in_title and not busy and _run_depth == 0 and current_room != "" and not black.visible

func save_game() -> bool:
	if not can_save():
		return false
	var pm := post.material as ShaderMaterial
	GameState.write_slot({"gs": GameState.snapshot(), "room": current_room, "seen": _seen_enter.keys(),
		"slots": Array(_slots), "item_hints": _item_hint_shown.keys(), "told": [_told_notebook, _told_people],
		"tint": _tint_v, "cold": float(pm.get_shader_parameter("cold") if pm.get_shader_parameter("cold") != null else 0.0),
		"music": music.stream.resource_path.get_file().get_basename() if music.playing and music.stream != null else "",
		"music_db": music.volume_db})
	return true

func load_game(d: Dictionary) -> void:
	GameState.restore(d.get("gs", {}))
	_seen_enter.clear()
	for r in d.get("seen", []): _seen_enter[str(r)] = true
	var sl: Array = d.get("slots", [])
	for i in _slots.size():
		_slots[i] = str(sl[i]) if i < sl.size() else ""
	_item_hint_shown.clear()
	for it in d.get("item_hints", []): _item_hint_shown[str(it)] = true
	var told: Array = d.get("told", [true, true])
	_told_notebook = bool(told[0]); _told_people = bool(told[1])
	set_tint(float(d.get("tint", 0.0)))
	(post.material as ShaderMaterial).set_shader_parameter("cold", float(d.get("cold", 0.0)))
	set_music(str(d.get("music", "lakehouse_midnight")), float(d.get("music_db", MUSIC_ROOM_DB)), 3.0)
	_refresh_inventory()
	_refresh_notebook()
	await change_room(str(d.get("room", "hall")))
	if GameState.objective != "" and data["objectives"].has(GameState.objective):
		show_toast(("목표: " if GameState.lang == "ko" else "Objective: ") + Ink.t(data["objectives"][GameState.objective]))

# ------------------------------------------------------------------ pause (Esc)
const PAUSE := preload("res://scripts/game/pause_menu.gd")
var _pause: CanvasLayer

func open_pause() -> void:
	if _pause and is_instance_valid(_pause):
		return
	_pause = CanvasLayer.new()
	_pause.set_script(PAUSE)
	_pause.set("game", self)
	add_child(_pause)

# ================================================================== tree
func _setup_buses() -> void:
	for b in ["Voice", "Sfx", "Amb", "Music"]:
		if AudioServer.get_bus_index(b) == -1:
			AudioServer.add_bus()
			var i := AudioServer.bus_count - 1
			AudioServer.set_bus_name(i, b)
			AudioServer.set_bus_send(i, "Master")
	var vi := AudioServer.get_bus_index("Voice")
	if AudioServer.get_bus_effect_count(vi) == 0:
		var rv := AudioEffectReverb.new(); rv.room_size = 0.25; rv.wet = 0.06
		AudioServer.add_bus_effect(vi, rv)
	# room tone sits under everything: rain and tape hiss were drowning the score
	var ai := AudioServer.get_bus_index("Amb")
	AudioServer.set_bus_volume_db(ai, -13.0)
	if AudioServer.get_bus_effect_count(ai) == 0:
		var lp := AudioEffectLowPassFilter.new(); lp.cutoff_hz = 3800.0
		AudioServer.add_bus_effect(ai, lp)
	GameState.apply_audio()   # the player's volumes on top of these levels

func _build_tree() -> void:
	world = Control.new()
	world.size = BASE
	world.mouse_filter = Control.MOUSE_FILTER_PASS
	add_child(world)
	room_view = RoomView.new()
	world.add_child(room_view)
	room_view.hotspot_hovered.connect(_on_hover)
	room_view.hotspot_unhovered.connect(_on_unhover)
	room_view.hotspot_clicked.connect(_on_click)

	hud = CanvasLayer.new(); hud.layer = 5; add_child(hud)
	over = CanvasLayer.new(); over.layer = 10; add_child(over)
	trans = CanvasLayer.new(); trans.layer = 50; add_child(trans)
	post_layer = CanvasLayer.new(); post_layer.layer = 90; add_child(post_layer)
	cursor_layer = CanvasLayer.new(); cursor_layer.layer = 100; add_child(cursor_layer)
	cursor_layer.process_mode = Node.PROCESS_MODE_ALWAYS   # the cursor still moves over the pause menu

	black = ColorRect.new(); black.color = Ink.INK; black.size = BASE; black.visible = false
	black.mouse_filter = Control.MOUSE_FILTER_IGNORE
	over.add_child(black)

	subs = Subs.new()
	var vi_path := "res://data/voice_index.json"
	if FileAccess.file_exists(vi_path):
		subs.voice_index = JSON.parse_string(FileAccess.get_file_as_string(vi_path))
	var subs_layer := CanvasLayer.new(); subs_layer.layer = 20; add_child(subs_layer)
	subs_layer.add_child(subs)

	# hover
	hover_box = Control.new(); hover_box.mouse_filter = Control.MOUSE_FILTER_IGNORE; hover_box.visible = false
	hover_box.draw.connect(_draw_hover_box)
	hud.add_child(hover_box)
	hover_label = Ink.label("", 17, "bold", Ink.PAPER)
	hover_label.add_theme_color_override("font_outline_color", Ink.INK)
	hover_label.add_theme_constant_override("outline_size", 6)
	hover_label.visible = false
	hud.add_child(hover_label)
	room_title = Ink.label("", 20, "type", Ink.PAPER)
	room_title.position = Vector2(28, 22)
	room_title.add_theme_color_override("font_outline_color", Ink.INK)
	room_title.add_theme_constant_override("outline_size", 6)
	hud.add_child(room_title)
	toast = Ink.label("", 16, "body", Ink.PAPER)
	toast.position = Vector2(560, 22); toast.size = Vector2(470, 60)
	toast.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	toast.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	toast.add_theme_color_override("font_outline_color", Ink.INK)
	toast.add_theme_constant_override("outline_size", 6)
	toast.modulate.a = 0.0
	hud.add_child(toast)
	# the hotbar: four numbered slots at the bottom centre; 1-4 picks a thing up (the same key again puts it away)
	inv_box = HBoxContainer.new()
	inv_box.position = Vector2(BASE.x / 2, BASE.y - HOTBAR_SLOT - 14)
	inv_box.add_theme_constant_override("separation", HOTBAR_GAP)
	inv_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.add_child(inv_box)
	nb_button = Button.new()
	nb_button.position = Vector2(24, 728)
	nb_button.add_theme_font_override("font", Ink.font("bold"))
	nb_button.add_theme_font_size_override("font_size", 15)
	nb_button.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.75)))
	nb_button.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.12, 0.1, 0.09, 0.9), Ink.PAPER))
	nb_button.add_theme_stylebox_override("pressed", Ink.panel_style(Color(0.12, 0.1, 0.09, 0.9), Ink.PAPER))
	nb_button.add_theme_color_override("font_color", Ink.PAPER)
	nb_button.pressed.connect(toggle_notebook)
	hud.add_child(nb_button)
	_build_notebook()
	_on_lang()

	# post + transition
	wipe = ColorRect.new(); wipe.size = BASE; wipe.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var wm := ShaderMaterial.new(); wm.shader = WIPE
	var nt := NoiseTexture2D.new(); nt.width = 512; nt.height = 512; nt.seamless = true
	var fn := FastNoiseLite.new(); fn.frequency = 0.012; fn.fractal_octaves = 5; nt.noise = fn
	wm.set_shader_parameter("noise_tex", nt)
	wipe.material = wm
	trans.add_child(wipe)
	post = ColorRect.new(); post.size = BASE; post.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var pm := ShaderMaterial.new(); pm.shader = POST; post.material = pm
	pm.set_shader_parameter("calm", 1.0 if GameState.calm else 0.0)
	GameState.settings_changed.connect(func(): pm.set_shader_parameter("calm", 1.0 if GameState.calm else 0.0))
	post_layer.add_child(post)
	_set_wipe(1.0)

	cursor = Node2D.new()
	cursor.set_script(load("res://scripts/game/cursor.gd"))
	cursor_layer.add_child(cursor)

	for i in 6:
		var p := AudioStreamPlayer.new(); p.bus = &"Sfx"; add_child(p); sfx_players.append(p)
	amb_a = AudioStreamPlayer.new(); amb_a.bus = &"Amb"; add_child(amb_a)
	amb_b = AudioStreamPlayer.new(); amb_b.bus = &"Amb"; add_child(amb_b)
	bed = AudioStreamPlayer.new(); bed.bus = &"Amb"; add_child(bed)
	music = AudioStreamPlayer.new(); music.bus = &"Music"; add_child(music)
	_flash_rect = ColorRect.new(); _flash_rect.color = Color(0.97, 0.96, 0.92); _flash_rect.size = BASE
	_flash_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE; _flash_rect.modulate.a = 0.0
	var flash_layer := CanvasLayer.new(); flash_layer.layer = 60; add_child(flash_layer)
	flash_layer.add_child(_flash_rect)
	_storm()

func _on_lang() -> void:
	nb_button.text = "수첩  [N]" if GameState.lang == "ko" else "NOTEBOOK  [N]"
	if current_room != "":
		room_title.text = Ink.t(data["rooms"][current_room], "title")
	if room_view:
		room_view.relabel()
	_refresh_notebook()

# ================================================================== input
func _unhandled_input(ev: InputEvent) -> void:
	if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_RIGHT and held_item != "":
		drop_item()
		return
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_ESCAPE and held_item != "":
		drop_item()
		return
	if ev is InputEventKey and ev.pressed and not ev.echo:
		var slot := -1
		if ev.keycode >= KEY_1 and ev.keycode < KEY_1 + HOTBAR_SIZE:
			slot = ev.keycode - KEY_1
		elif ev.keycode >= KEY_KP_1 and ev.keycode < KEY_KP_1 + HOTBAR_SIZE:
			slot = ev.keycode - KEY_KP_1
		if slot >= 0:
			select_slot(slot)
			return
		match ev.keycode:
			KEY_N, KEY_TAB:
				toggle_notebook()
			KEY_L:
				if in_title:   # the language is chosen on the title screen, never mid-game
					GameState.toggle_lang()
			KEY_F11:
				GameState.toggle_fullscreen()
			KEY_ESCAPE:
				if notebook.visible:
					toggle_notebook()
				elif not in_title:
					get_viewport().set_input_as_handled()
					open_pause()

func _on_hover(h: Dictionary, rect: Rect2) -> void:
	if busy:
		return
	hover_box.position = rect.position
	hover_box.size = rect.size
	hover_box.visible = true
	hover_box.queue_redraw()
	hover_label.text = Ink.t(h, "label")
	if held_item != "":
		hover_label.text = Ink.t(data["items"][held_item]) + "  →  " + Ink.t(h, "label")
	hover_label.visible = true
	cursor.set("mode", h.get("cursor", "look"))
	play_sfx("hover", -18.0)

func _on_unhover() -> void:
	hover_box.visible = false
	hover_label.visible = false
	cursor.set("mode", "idle")

func _draw_hover_box() -> void:
	# ink corner brackets around the hotspot
	var s := hover_box.size
	var L := minf(22.0, minf(s.x, s.y) * 0.3)
	var c := Color(Ink.PAPER, 0.85)
	for p in [Vector2.ZERO, Vector2(s.x, 0), Vector2(0, s.y), s]:
		var dx := 1.0 if p.x == 0.0 else -1.0
		var dy := 1.0 if p.y == 0.0 else -1.0
		hover_box.draw_line(p, p + Vector2(L * dx, 0), c, 2.0)
		hover_box.draw_line(p, p + Vector2(0, L * dy), c, 2.0)

func _process(delta: float) -> void:
	if hover_label.visible:
		var m := get_viewport().get_mouse_position()
		hover_label.position = (m + Vector2(22, 16)).clamp(Vector2(8, 8), BASE - Vector2(300, 40))
	if hover_box.visible:
		hover_box.modulate.a = 0.6 + 0.4 * sin(Time.get_ticks_msec() / 220.0)
	# the hotbar steps back under a subtitle (they share the bottom of the screen) and comes back after
	var want := 0.18 if subs.is_open() else 1.0
	inv_box.modulate.a = move_toward(inv_box.modulate.a, want, delta * 4.0)

func _on_click(h: Dictionary) -> void:
	if busy or notebook.visible:
		return
	_on_unhover()
	var using := ""
	if held_item != "":
		var it := held_item
		var is_exit: bool = h.get("cursor", "") in ["go", "back"]
		if _uses_item(h, it) or is_exit:
			# a locked door is an exit too: the key is used on it; any other exit just puts the item away
			using = it if _uses_item(h, it) else ""
			drop_item()
		else:
			var nm := Ink.t(data["items"][it])
			await run_action([{"say": {"who": "look", "en": "The %s won't do anything there." % nm.to_lower(), "ko": "%s: 거기엔 쓸 데가 없다." % nm}}])
			return
	# items are used by picking them up from the inventory and clicking: owning one isn't enough
	GameState.use_mode = true
	GameState.using_item = using
	await run_action(h.get("do", []))
	GameState.use_mode = false
	GameState.using_item = ""
	if using == "":
		for it in GameState.items:
			if _uses_item(h, it) and not _item_hint_shown.has(it):
				_item_hint_shown[it] = true
				var ko := GameState.lang == "ko"
				show_toast(("가진 것 중에 쓸 만한 게 있다: %s — 아래 소지품에서 클릭하거나 숫자 키로 들고, 여기를 클릭." % Ink.t(data["items"][it])) if ko
					else ("Something I'm carrying might work here: %s. Pick it up from the bar below (click it or press its number), then click here." % Ink.t(data["items"][it])))
				break

var _item_hint_shown := {}
## An item is "for" a hotspot when that hotspot's action checks for it ("!item:x", "doesn't have it", doesn't count).
func _uses_item(h: Dictionary, it: String) -> bool:
	var s := JSON.stringify(h.get("do", []))
	return s.count("item:" + it) > s.count("!item:" + it)

func hold_item(it: String) -> void:
	held_item = it
	var d: Dictionary = data["items"][it]
	cursor.set("held", load("res://assets/items/%s.png" % d["icon"]))
	var ko := GameState.lang == "ko"
	show_toast(Ink.t(d) + " — " + Ink.t(d, "desc") + ("   (쓸 곳을 클릭 · 같은 숫자 키나 우클릭으로 내려놓기)" if ko else "   (click where to use it · same number or right-click to put it away)"))
	play_sfx("pickup", -10.0)
	_refresh_inventory()

func drop_item() -> void:
	if held_item == "":
		return
	held_item = ""
	cursor.set("held", null)
	_refresh_inventory()

func _on_slot(ev: InputEvent, it: String) -> void:
	if not (ev is InputEventMouseButton and ev.pressed) or busy or notebook.visible:
		return
	if ev.button_index == MOUSE_BUTTON_LEFT:
		_toggle_item(it)
	elif ev.button_index == MOUSE_BUTTON_RIGHT:
		drop_item()
	get_viewport().set_input_as_handled()

## Number key i (0-based): pick up the thing in that slot, or put it away if it is already in hand.
func select_slot(i: int) -> void:
	if busy or notebook.visible or not inv_box.visible or i < 0 or i >= _slots.size() or _slots[i] == "":
		return
	_toggle_item(_slots[i])

func _toggle_item(it: String) -> void:
	if held_item == it:
		drop_item()
	else:
		hold_item(it)

## Used by the autopilot / tests.
func click_hotspot(hid: String) -> bool:
	for h in room_view.room.get("hotspots", []) + room_view.room.get("exits", []):
		if h["id"] == hid:
			var r := room_view.hotspot_rect(hid)
			cursor.call("glide_to", r.get_center())
			await get_tree().create_timer(0.6, false).timeout
			_on_hover(h, r)
			await get_tree().create_timer(0.5, false).timeout
			_on_unhover()
			# same rules as a player's click: an item only counts if it is held on the cursor
			GameState.use_mode = true
			GameState.using_item = held_item if _uses_item(h, held_item) else ""
			if held_item != "": drop_item()
			await run_action(h.get("do", []))
			GameState.use_mode = false
			GameState.using_item = ""
			return true
	push_warning("no hotspot " + hid + " in " + current_room)
	return false

func run_action(steps: Array) -> void:
	busy = true
	room_view.set_input(false)
	await run(steps)
	await _close_closeup()
	busy = false
	room_view.set_input(true)

# ================================================================== runner
var _run_depth := 0   ## > 0 while any action list is running (a scene, a puzzle): no saving then

func run(steps: Array) -> void:
	_run_depth += 1
	await _run_steps(steps)
	_run_depth -= 1

func _run_steps(steps: Array) -> void:
	var chain_done := false
	for st in steps:
		if not (st is Dictionary):
			continue
		if st.has("if"):
			if chain_done:
				continue
			if GameState.check(st["if"]):
				chain_done = true
				await run(st["then"])
			continue
		if st.has("else"):
			if not chain_done:
				await run(st["else"])
			chain_done = false
			continue
		chain_done = false
		await _step(st)

func _step(st: Dictionary) -> void:
	if st.has("say"):
		await subs.say(st["say"])
	elif st.has("closeup"):
		await show_closeup(st["closeup"])
	elif st.has("doc"):
		var dd: Dictionary = st["doc"]
		GameState.add_material("doc", str(dd.get("title_en", "")), str(dd.get("title_en", "")), str(dd.get("title_ko", "")), dd)
		await show_doc(dd)
	elif st.has("flag"):
		GameState.set_flag(StringName(st["flag"]))
	elif st.has("give"):
		GameState.give(st["give"])
		play_sfx("pickup")
		var it: Dictionary = data["items"][st["give"]]
		show_toast(("획득: " if GameState.lang == "ko" else "Taken: ") + Ink.t(it))
	elif st.has("take"):
		GameState.take(st["take"])
	elif st.has("evidence"):
		GameState.add_evidence(StringName(st["evidence"]))
		play_sfx("duct_tape", -12.0)
		var ev: Array = data["evidence"].get(st["evidence"], ["", ""])
		show_toast(("증거: " if GameState.lang == "ko" else "Evidence: ") + (ev[1] if GameState.lang == "ko" else ev[0]))
		_refresh_notebook()
	elif st.has("claim"):
		GameState.add_claim(st["claim"])
		var c: Array = st["claim"]
		show_toast(("수첩 · 미확인 주장 " if GameState.lang == "ko" else "Notebook · unverified claim ") + c[0])
		_refresh_notebook()
		await get_tree().create_timer(1.2, false).timeout
	elif st.has("question"):
		GameState.add_claim(st["question"])
		show_toast(("수첩 · 미해결 의문 " if GameState.lang == "ko" else "Notebook · open question ") + str(st["question"][0]))
		_refresh_notebook()
		await get_tree().create_timer(1.0, false).timeout
	elif st.has("verify"):
		GameState.set_flag(StringName("verified_" + str(st["verify"])))
		show_toast(("수첩 · 주장 %s 확인됨" if GameState.lang == "ko" else "Notebook · claim %s verified") % st["verify"])
	elif st.has("refute"):
		# a claim the evidence shows to be wrong (ghost testimony is true in feeling, wrong in detail)
		GameState.set_flag(StringName("refuted_" + str(st["refute"])))
		show_toast(("수첩 · 주장 %s, 사실과 다름" if GameState.lang == "ko" else "Notebook · claim %s disproved") % st["refute"])
		_refresh_notebook()
	elif st.has("bill"):
		await open_bill(st["bill"])
	elif st.has("call"):
		await open_call(st["call"])
	elif st.has("puzzle"):
		await open_puzzle(st["puzzle"])
	elif st.has("paper"):
		if data["papers"].get(st["paper"], {}).get("file", true):
			add_material("paper", str(st["paper"]))
		await show_paper(st["paper"])
	elif st.has("ghostline"):
		await ghostline(st["ghostline"])
	elif st.has("tape"):
		add_material("tape", str(st["tape"]))
		await open_overlay(TAPE_DECK, "tape", data["tapes"][st["tape"]])
	elif st.has("link"):
		await open_overlay(LINK, "pz", data["links"][st["link"]])
	elif st.has("timeline"):
		await open_overlay(TIMELINE, "pz", data["timelines"][st["timeline"]])
	elif st.has("interview"):
		await open_overlay(INTERVIEW, "pz", data["interview"])
	elif st.has("broadcast"):
		await open_overlay(BROADCAST, "pz", data["broadcast"])
	elif st.has("choice"):
		await choice(st["choice"])
	elif st.has("flash"):
		await flash(str(st["flash"]), float(st.get("hold", 2.5)))
	elif st.has("tint"):
		set_tint(float(st["tint"]))
	elif st.has("music"):
		set_music(str(st["music"]), float(st.get("db", -10.0)), float(st.get("fade", 3.0)))
	elif st.has("amb"):
		_set_amb(str(st["amb"]))
	elif st.has("lightning"):
		lightning(float(st["lightning"]))
	elif st.has("bed"):
		set_bed(str(st["bed"]), float(st.get("db", -12.0)))
	elif st.has("cold"):
		var pm := post.material as ShaderMaterial
		var cv = pm.get_shader_parameter("cold")
		var from: float = cv if cv != null else 0.0
		create_tween().tween_method(func(v): pm.set_shader_parameter("cold", v), from, float(st["cold"]), 2.5)
	elif st.has("objective"):
		GameState.objective = st["objective"]
		var o: Dictionary = data["objectives"][st["objective"]]
		var tail := ""
		if not _told_notebook:
			_told_notebook = true
			tail = " — 할 일과 힌트는 수첩 [N]에서 언제든 다시 볼 수 있다." if GameState.lang == "ko" else " — Your objective and hints are always in the notebook [N]."
		show_toast(("목표: " if GameState.lang == "ko" else "Objective: ") + Ink.t(o) + tail)
		_refresh_notebook()
	elif st.has("sfx"):
		play_sfx(st["sfx"], float(st.get("db", 0.0)))
		await get_tree().create_timer(0.25, false).timeout
	elif st.has("wait"):
		await get_tree().create_timer(float(st["wait"]), false).timeout
	elif st.has("go"):
		await change_room(st["go"], st.get("silent", false))
	elif st.has("refresh"):
		await refresh_room()
	elif st.has("card"):
		await show_card(st["card"])
	elif st.has("stamp"):
		await show_stamp(st["stamp"])
	elif st.has("black"):
		black.visible = true
		black.modulate.a = 1.0
		_set_wipe(0.0)
	elif st.has("desk"):
		await open_desk()
	elif st.has("restore"):
		await open_restore(st["restore"])
	elif st.has("seq"):
		await run(data["sequences"][st["seq"]])
	elif st.has("ghost"):
		await ghost(st["ghost"])
	elif st.has("hint"):
		pass
	elif st.has("end"):
		await show_end(st["end"])

# ================================================================== rooms
func _art_for(id: String) -> String:
	var r: Dictionary = data["rooms"][id]
	for pair in r.get("art_if", []):
		if GameState.check(pair[0]):
			return pair[1]
	return r["art"]

func change_room(id: String, silent := false) -> void:
	await _close_closeup()
	var had_room := current_room != ""
	if had_room and not black.visible:
		play_sfx("footsteps", -6.0)
		await _wipe_to(1.0, 0.7)
	current_room = id
	var r: Dictionary = data["rooms"][id]
	room_view.build(id, r, _art_for(id), hotspots_db)
	room_view.set_input(false)
	_set_amb(r.get("ambient", "house"))
	(post.material as ShaderMaterial).set_shader_parameter("flicker", 0.08 if _art_for(id).ends_with("night") else 0.035)
	if black.visible:
		var tw := create_tween(); tw.tween_property(black, "modulate:a", 0.0, 1.4)
		await tw.finished
		black.visible = false
		_set_wipe(0.0)
	else:
		await _wipe_to(0.0, 0.9)
	_show_room_title(Ink.t(r, "title"))
	if id == "living" and not _told_people:
		_told_people = true
		show_toast("처음 듣는 이름은 수첩 [N] → '인물'에, 지나간 대사는 '기록'에 있다." if GameState.lang == "ko" else "New names are in the notebook [N] under PEOPLE; anything said is kept under RECORD.")
	if not _seen_enter.has(id) and r.has("enter_once"):
		_seen_enter[id] = true
		await run(r["enter_once"])
	room_view.set_input(not busy)

func refresh_room() -> void:
	# swap art in place (door opens, hatch drops): quick ink flash, same camera
	var r: Dictionary = data["rooms"][current_room]
	await _wipe_to(0.55, 0.25)
	room_view.build(current_room, r, _art_for(current_room), hotspots_db)
	room_view.set("_enter_t", 99.0)
	room_view.set_input(false)
	await _wipe_to(0.0, 0.45)

func _show_room_title(t: String) -> void:
	room_title.text = t
	room_title.visible_ratio = 0.0
	room_title.modulate.a = 1.0
	var tw := create_tween()
	tw.tween_property(room_title, "visible_ratio", 1.0, 0.8)
	tw.tween_interval(3.0)
	tw.tween_property(room_title, "modulate:a", 0.0, 1.2)

func _set_wipe(p: float) -> void:
	(wipe.material as ShaderMaterial).set_shader_parameter("progress", p)
	wipe.visible = p > 0.002
	wipe.set_meta("p", p)

func _wipe_to(p: float, d: float) -> void:
	var from: float = wipe.get_meta("p", 0.0)
	var tw := create_tween()
	tw.tween_method(_set_wipe, from, p, d).set_trans(Tween.TRANS_SINE)
	await tw.finished

## Loads res://audio/<dir>/<name>.ogg (user-supplied recordings) or .wav (procedural), looping.
func loop_stream(dir: String, name: String) -> AudioStream:
	var ogg := "res://audio/%s/%s.ogg" % [dir, name]
	if ResourceLoader.exists(ogg):
		var o: AudioStreamOggVorbis = load(ogg).duplicate()
		o.loop = true
		return o
	var wav := "res://audio/%s/%s.wav" % [dir, name]
	if ResourceLoader.exists(wav):
		var w: AudioStreamWAV = load(wav).duplicate()
		w.loop_mode = AudioStreamWAV.LOOP_FORWARD
		w.loop_end = w.data.size() / 2
		return w
	return null

## Score (Suno, "The Lakehouse at Midnight"): loud on the title and end cards, low under the rooms,
## and out of the way whenever a tape is playing (duck_music).
const MUSIC_ROOM_DB := -15.0
var _music_ducked := false
func duck_music(on: bool) -> void:
	if on == _music_ducked or not music.playing:
		_music_ducked = on and music.playing
		return
	_music_ducked = on
	var tw := create_tween()
	tw.tween_property(music, "volume_db", -60.0 if on else MUSIC_ROOM_DB, 1.2 if on else 3.0)


func set_music(name: String, db := -10.0, fade := 3.0) -> void:
	var tw := create_tween()
	if name == "":
		tw.tween_property(music, "volume_db", -60.0, fade)
		tw.tween_callback(music.stop)
		return
	var path := "res://audio/music/%s.ogg" % name
	if not ResourceLoader.exists(path):
		return
	if music.playing and music.stream != null and music.stream.resource_path == path:
		tw.tween_property(music, "volume_db", db, fade)
		return
	var o: AudioStreamOggVorbis = load(path)
	o.loop = true
	music.stream = o
	music.volume_db = -60.0
	music.play()
	tw.tween_property(music, "volume_db", db, fade)

## The quiet second loop; "" fades it out.
func set_bed(name: String, db := -12.0) -> void:
	var tw := create_tween()
	if name == "":
		tw.tween_property(bed, "volume_db", -50.0, 1.5)
		tw.tween_callback(bed.stop)
		return
	bed.stream = loop_stream("amb", name)
	bed.volume_db = -50.0
	bed.play()
	tw.tween_property(bed, "volume_db", db, 2.0)

## Lightning: two quick white flickers over everything, then the thunder (the recording starts on the crack).
func lightning(strength := 1.0) -> void:
	play_sfx("lightning_a" if randf() < 0.5 else "lightning_b", -6.0 + 4.0 * strength)
	var tw := create_tween()
	if GameState.calm:   # reduce flashing: one slow, faint glow instead of a double strobe
		tw.tween_property(_flash_rect, "modulate:a", 0.12 * strength, 0.4)
		tw.tween_property(_flash_rect, "modulate:a", 0.0, 0.9)
		return
	tw.tween_property(_flash_rect, "modulate:a", 0.75 * strength, 0.04)
	tw.tween_property(_flash_rect, "modulate:a", 0.1, 0.08)
	tw.tween_property(_flash_rect, "modulate:a", 0.55 * strength, 0.05)
	tw.tween_property(_flash_rect, "modulate:a", 0.0, 0.5)

## While the room (or the title) is in the rain, lightning now and then.
func _storm() -> void:
	while is_inside_tree():
		await get_tree().create_timer(randf_range(22.0, 48.0), false).timeout
		var raining: bool = _amb_name == "rain"
		if raining and not black.visible and not GameState.has_flag(&"_autopilot"):
			lightning(randf_range(0.5, 1.0))

func _set_amb(name: String) -> void:
	if name == _amb_name:
		return
	_amb_name = name
	var s := loop_stream("amb", name)
	if s == null:
		return
	var old := amb_a
	amb_a = amb_b; amb_b = old
	amb_a.stream = s; amb_a.volume_db = -40.0; amb_a.play()
	var tw := create_tween().set_parallel(true)
	tw.tween_property(amb_a, "volume_db", 0.0, 1.5)
	tw.tween_property(amb_b, "volume_db", -40.0, 1.5)
	tw.chain().tween_callback(amb_b.stop)

## bus: "Sfx" for the room; "TapeVoice" for a sound that was recorded on a tape (narrow, wobbling, hissy like the voices)
func play_sfx(name: String, db := 0.0, bus := &"Sfx") -> void:
	var path := "res://audio/sfx/%s.ogg" % name
	if not ResourceLoader.exists(path):
		path = "res://audio/sfx/%s.wav" % name
	if not ResourceLoader.exists(path):
		return
	if AudioServer.get_bus_index(bus) < 0:
		bus = &"Sfx"
	for p in sfx_players:
		if not p.playing:
			p.bus = bus
			p.stream = load(path); p.volume_db = db; p.pitch_scale = randf_range(0.96, 1.04); p.play()
			return

# ================================================================== overlays
var _closeup: TextureRect

func show_closeup(name: String) -> void:
	if _closeup:
		await _close_closeup()
	var tex: Texture2D = load("res://assets/closeups/%s.png" % name)
	var tr := TextureRect.new()
	tr.texture = tex
	tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var sz := Vector2(880, 600)
	tr.size = sz
	tr.pivot_offset = sz / 2
	tr.position = (BASE - sz) / 2 + Vector2(0, -50)
	tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var frame := ColorRect.new(); frame.color = Color(0, 0, 0, 0.0); frame.size = BASE
	frame.mouse_filter = Control.MOUSE_FILTER_IGNORE
	over.add_child(frame)
	over.add_child(tr)
	tr.set_meta("frame", frame)
	tr.scale = Vector2(0.35, 0.35)
	tr.modulate.a = 0.0
	tr.rotation = deg_to_rad(randf_range(-2.5, 2.5))
	play_sfx("paper", -4.0)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(frame, "color:a", 0.72, 0.35)
	tw.tween_property(tr, "scale", Vector2.ONE, 0.45).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(tr, "modulate:a", 1.0, 0.25)
	tw.tween_property(tr, "rotation", deg_to_rad(randf_range(-0.8, 0.8)), 0.45)
	_closeup = tr
	await tw.finished
	# slow drift while it stays up
	var drift := create_tween().set_loops()
	drift.tween_property(tr, "scale", Vector2(1.03, 1.03), 4.0).set_trans(Tween.TRANS_SINE)
	drift.tween_property(tr, "scale", Vector2(1.0, 1.0), 4.0).set_trans(Tween.TRANS_SINE)
	tr.set_meta("drift", drift)

func _close_closeup() -> void:
	if _closeup == null:
		return
	var tr := _closeup
	_closeup = null
	var drift: Tween = tr.get_meta("drift", null)
	if drift:
		drift.kill()
	var frame: ColorRect = tr.get_meta("frame")
	var tw := create_tween().set_parallel(true)
	tw.tween_property(tr, "scale", Vector2(0.8, 0.8), 0.25)
	tw.tween_property(tr, "modulate:a", 0.0, 0.25)
	tw.tween_property(frame, "color:a", 0.0, 0.3)
	await tw.finished
	tr.queue_free(); frame.queue_free()

var waiting_click := false
func _wait_click(min_t := 0.4) -> void:
	waiting_click = true
	await get_tree().create_timer(min_t, false).timeout
	while true:
		await get_tree().process_frame
		if Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT) or Input.is_action_pressed("ui_accept") or _auto_click:
			_auto_click = false
			break
	while Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
		await get_tree().process_frame
	waiting_click = false

var _auto_click := false
func auto_click() -> void:
	_auto_click = true
	subs.click()

func show_doc(d: Dictionary) -> void:
	var shade := ColorRect.new(); shade.color = Color(0, 0, 0, 0); shade.size = BASE
	over.add_child(shade)
	var paper := PanelContainer.new()
	var st := StyleBoxFlat.new(); st.bg_color = Ink.PAPER; st.set_content_margin_all(38)
	st.shadow_color = Color(0, 0, 0, 0.6); st.shadow_size = 18; st.shadow_offset = Vector2(6, 10)
	paper.add_theme_stylebox_override("panel", st)
	paper.custom_minimum_size = Vector2(620, 0)
	var v := VBoxContainer.new(); v.add_theme_constant_override("separation", 14); paper.add_child(v)
	var title := Ink.label(Ink.t(d, "title"), 14, "bold", Color(0.35, 0.33, 0.3))
	v.add_child(title)
	var body := Ink.label(Ink.t(d), 21 if d.get("hand", false) else 19, "type", Ink.INK)
	body.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	body.custom_minimum_size = Vector2(560, 0)
	v.add_child(body)
	var hint := Ink.label("▸", 16, "body", Color(0.4, 0.38, 0.35)); hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	v.add_child(hint)
	over.add_child(paper)
	await get_tree().process_frame
	paper.position = (BASE - paper.size) / 2
	paper.pivot_offset = paper.size / 2
	paper.rotation = deg_to_rad(randf_range(-2.0, 2.0))
	paper.position.y += 60
	paper.modulate.a = 0.0
	body.visible_ratio = 0.0
	play_sfx("paper")
	var tw := create_tween().set_parallel(true)
	tw.tween_property(shade, "color:a", 0.65, 0.3)
	tw.tween_property(paper, "position:y", paper.position.y - 60, 0.4).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	tw.tween_property(paper, "modulate:a", 1.0, 0.3)
	tw.chain().tween_property(body, "visible_ratio", 1.0, body.get_total_character_count() / 90.0)
	await _wait_click(0.6)
	tw.kill()
	body.visible_ratio = 1.0
	var tw2 := create_tween().set_parallel(true)
	tw2.tween_property(paper, "modulate:a", 0.0, 0.25)
	tw2.tween_property(shade, "color:a", 0.0, 0.3)
	await tw2.finished
	paper.queue_free(); shade.queue_free()

func show_card(name: String) -> void:
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; over.add_child(bg)
	var tr := TextureRect.new()
	tr.texture = load("res://assets/cards/%s.png" % name)
	tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	tr.size = BASE; tr.pivot_offset = BASE / 2
	tr.scale = Vector2(1.18, 1.18); tr.modulate.a = 0.0
	over.add_child(tr)
	# the card's title is painted in English; in Korean, its name goes just under it
	var ko_name := _card_name_ko(name)
	if ko_name != "":
		var kl := Ink.label(ko_name, 22, "ko", Ink.PAPER)
		kl.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		kl.position = Vector2(0, 94); kl.size = Vector2(BASE.x, 34)
		kl.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.9))
		kl.add_theme_constant_override("shadow_offset_x", 2); kl.add_theme_constant_override("shadow_offset_y", 2)
		tr.add_child(kl)
	_set_amb("eerie_wind")
	play_sfx("card")
	var pm := post.material as ShaderMaterial
	var tw := create_tween().set_parallel(true)
	tw.tween_property(tr, "modulate:a", 1.0, 0.25)
	tw.tween_property(tr, "scale", Vector2(1.02, 1.02), 7.0).set_trans(Tween.TRANS_QUART).set_ease(Tween.EASE_OUT)
	tw.tween_method(func(v): pm.set_shader_parameter("glitch", v), 0.8, 0.0, 0.6)
	await get_tree().create_timer(1.2, false).timeout
	var t := 0.0
	while t < 4.5 and not _auto_click:
		await get_tree().process_frame
		t += get_process_delta_time()
		if Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
			break
	_auto_click = false
	var tw2 := create_tween().set_parallel(true)
	tw2.tween_property(tr, "modulate:a", 0.0, 0.9)
	tw2.tween_property(tr, "scale", Vector2(0.98, 0.98), 0.9)
	await tw2.finished
	tr.queue_free()
	if current_room == "" or black.visible:
		bg.queue_free()
	else:
		black.visible = true; black.modulate.a = 1.0
		bg.queue_free()

const ENDING_NAMES_KO := {"ending_full_truth": "결말: 온전한 진실", "ending_tidy_story": "결말: 깔끔한 이야기", "ending_voices": "결말: 목소리들"}

func _card_name_ko(name: String) -> String:
	if GameState.lang != "ko":
		return ""
	if ENDING_NAMES_KO.has(name):
		return ENDING_NAMES_KO[name]
	if name.begins_with("card_ch"):
		var cn: Dictionary = data.get("chapter_names", {})
		var k := name.trim_prefix("card_ch")
		if cn.has(k):
			return str(cn[k][1])
	return ""

## A field-notes stamp between parts: day, time and place typed out on black, so a jump in time reads as one.
func show_stamp(d: Dictionary) -> void:
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	over.add_child(bg)
	var lb := Label.new()
	lb.add_theme_font_override("font", Ink.font("ko" if GameState.lang == "ko" else "bold"))
	lb.add_theme_font_size_override("font_size", 24)
	lb.add_theme_color_override("font_color", Ink.PAPER)
	lb.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	lb.size = Vector2(BASE.x, 80); lb.position = Vector2(0, BASE.y * 0.5 - 40)
	lb.mouse_filter = Control.MOUSE_FILTER_IGNORE
	over.add_child(lb)
	var full := Ink.t(d)
	await get_tree().create_timer(0.5, false).timeout
	for i in full.length():
		lb.text = full.substr(0, i + 1)
		if full[i] != " ": play_sfx("type_key", -12.0)
		await get_tree().create_timer(0.045, false).timeout
		if _auto_click: break
	lb.text = full
	var t := 0.0
	while t < 2.2 and not _auto_click:
		await get_tree().process_frame
		t += get_process_delta_time()
		if Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT) and t > 0.4:
			break
	_auto_click = false
	var tw := create_tween(); tw.tween_property(lb, "modulate:a", 0.0, 0.6); await tw.finished
	lb.queue_free()
	if current_room == "" or black.visible:
		black.visible = true; black.modulate.a = 1.0
	bg.queue_free()

# ------------------------------------------------------------------ desk
var desk_node: Control
func open_desk() -> void:
	GameState.objective = data.get("desk_objective", "")
	_refresh_notebook()
	await _wipe_to(1.0, 0.6)
	duck_music(true)
	var holder := Control.new(); holder.size = BASE; over.add_child(holder)
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; holder.add_child(bg)
	var container := SubViewportContainer.new()
	container.stretch = true
	container.stretch_shrink = 1   # full resolution: the papers have to be readable
	container.size = BASE
	var mat := ShaderMaterial.new(); mat.shader = RETRO; container.material = mat
	mat.set_shader_parameter("levels", 28.0)
	mat.set_shader_parameter("dither_strength", 0.2)
	mat.set_shader_parameter("scanline_strength", 0.05)
	mat.set_shader_parameter("grain_strength", 0.02)
	holder.add_child(container)
	var vp := SubViewport.new(); vp.handle_input_locally = true; container.add_child(vp)
	var desk := Control.new(); desk.set_script(DESK_SCRIPT); desk.set("embedded", true); desk.set("game", self)
	vp.add_child(desk)
	desk_node = desk
	var leave := Button.new()
	leave.text = "◂ 책상에서 일어나기" if GameState.lang == "ko" else "◂ LEAVE THE DESK"
	leave.add_theme_font_override("font", Ink.font("bold"))
	leave.add_theme_font_size_override("font_size", 14)
	leave.position = Vector2(860, 760)
	holder.add_child(leave)
	var relabel := func():
		if not leave.text.begins_with("▸"):
			leave.text = "◂ 책상에서 일어나기" if GameState.lang == "ko" else "◂ LEAVE THE DESK"
	GameState.language_changed.connect(relabel)
	leave.tree_exiting.connect(func(): GameState.language_changed.disconnect(relabel))
	nb_button.visible = false
	inv_box.visible = false
	_set_amb("house")
	await _wipe_to(0.0, 0.6)
	var result := [""]
	var tape_done := [false]
	# the tape running out doesn't throw you out of the chair: the deck clicks off, the button changes,
	# and you stand up when you're ready
	desk.connect("finished", func():
		tape_done[0] = true
		play_sfx("deck_button", -6.0)
		leave.text = "▸ 카세트를 꺼내고 일어선다" if GameState.lang == "ko" else "▸ TAKE OUT THE TAPE AND STAND UP"
		leave.add_theme_color_override("font_color", Ink.PAPER)
		leave.position = Vector2(780, 760)
		var pulse := leave.create_tween().set_loops()
		pulse.tween_property(leave, "modulate:a", 0.55, 0.8); pulse.tween_property(leave, "modulate:a", 1.0, 0.8))
	leave.pressed.connect(func(): result[0] = "done" if tape_done[0] else "leave")
	if "--autopilot" in OS.get_cmdline_user_args():
		desk.connect("finished", func(): result[0] = "done")
	while result[0] == "":
		await get_tree().process_frame
	if result[0] == "done":
		play_sfx("deck_button", -8.0)
		await get_tree().create_timer(0.8, false).timeout
	await _wipe_to(1.0, 0.8)
	holder.queue_free()
	desk_node = null
	duck_music(false)
	nb_button.visible = true
	inv_box.visible = true
	await _wipe_to(0.0, 0.6)
	if result[0] == "done":
		await run(data["sequences"][data["desk_done_seq"]])

# ------------------------------------------------------------------ restore puzzle (P4)
func open_restore(tape_id: String) -> void:
	await _close_closeup()
	GameState.objective = data.get("restore_objective", "")
	_refresh_notebook()
	var tape: Dictionary = data["tapes"][tape_id]
	var r := Control.new()
	r.set_script(RESTORE)
	r.set("game", self)
	r.set("tape", tape)
	over.add_child(r)
	duck_music(true)
	await r.call("play")
	r.queue_free()
	duck_music(false)
	await run(tape.get("after", []))

# ------------------------------------------------------------------ P5: the phone bill (2.6)
const BILL := preload("res://scripts/game/bill_check.gd")
func open_bill(id: String) -> void:
	await _close_closeup()
	var b := Control.new()
	b.set_script(BILL)
	b.set("game", self)
	b.set("bill", data["bills"][id])
	over.add_child(b)
	nb_button.visible = false
	await b.call("play")
	b.queue_free()
	nb_button.visible = true

# ------------------------------------------------------------------ phone call (2.7)
const CALL := preload("res://scripts/game/phone_call.gd")
func open_call(id: String) -> void:
	await _close_closeup()
	var c := Control.new()
	c.set_script(CALL)
	c.set("game", self)
	c.set("conv", data["calls"][id])
	over.add_child(c)
	nb_button.visible = false
	inv_box.visible = false
	await c.call("play")
	c.queue_free()
	nb_button.visible = true
	inv_box.visible = true

# ------------------------------------------------------------------ chapter 3: P6 forgery, P7 typewriter
const FORGERY := preload("res://scripts/game/forgery.gd")
const BOARD := preload("res://scripts/game/board.gd")
const TYPEWRITER := preload("res://scripts/game/typewriter.gd")
## The one-line goal a puzzle shows on its screen (data["goals"][key] = [en, ko]).
func goal_text(key: String) -> String:
	var g: Array = data.get("goals", {}).get(key, [])
	if g.is_empty():
		return ""
	return Ink.keep_words(str(g[1])) if GameState.lang == "ko" else str(g[0])

func open_puzzle(id: String) -> void:
	await _close_closeup()
	var pz: Dictionary = data["puzzles"][id]
	var c := Control.new()
	c.set_script(FORGERY if pz["kind"] == "forgery" else TYPEWRITER)
	c.set("game", self)
	c.set("puzzle", pz)
	c.set("autopilot", "--autopilot" in OS.get_cmdline_user_args())
	over.add_child(c)
	nb_button.visible = false
	inv_box.visible = false
	await c.call("play")
	c.queue_free()
	nb_button.visible = true
	inv_box.visible = true

## a typeset document image (assets/docs) with, in Korean, a translation under it
func show_paper(id: String) -> void:
	var d: Dictionary = data["papers"].get(id, {})
	var shade := ColorRect.new(); shade.color = Color(0, 0, 0, 0); shade.size = BASE; over.add_child(shade)
	var tex: Texture2D = load("res://assets/docs/%s.png" % str(d.get("img", id)))
	var tr := TextureRect.new(); tr.texture = tex
	tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var ko := GameState.lang == "ko" and d.has("ko")
	var box := Vector2(560, 700) if not ko else Vector2(460, 620)
	tr.size = box
	tr.position = Vector2(110 if ko else (BASE.x - box.x) / 2, 40)
	tr.pivot_offset = box / 2
	tr.rotation = deg_to_rad(randf_range(-1.6, 1.6))
	tr.modulate.a = 0.0
	tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
	over.add_child(tr)
	var cap := Ink.label(Ink.t(d, "title"), 13, "bold", Color(Ink.PAPER, 0.55))
	cap.position = Vector2(tr.position.x, 14); over.add_child(cap)
	var tl: Label = null
	if ko:
		tl = Ink.label(str(d["ko"]), 16, "ko", Ink.PAPER)
		tl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		tl.position = Vector2(600, 120); tl.size = Vector2(400, 520)
		tl.modulate.a = 0.0
		over.add_child(tl)
	play_sfx("paper")
	var tw := create_tween().set_parallel(true)
	tw.tween_property(shade, "color:a", 0.78, 0.3)
	tw.tween_property(tr, "modulate:a", 1.0, 0.35)
	if tl: tw.tween_property(tl, "modulate:a", 1.0, 0.8).set_delay(0.3)
	await tw.finished
	await _wait_click(0.6)
	var tw2 := create_tween().set_parallel(true)
	tw2.tween_property(tr, "modulate:a", 0.0, 0.25); tw2.tween_property(cap, "modulate:a", 0.0, 0.25)
	if tl: tw2.tween_property(tl, "modulate:a", 0.0, 0.25)
	tw2.tween_property(shade, "color:a", 0.0, 0.3)
	await tw2.finished
	tr.queue_free(); shade.queue_free(); cap.queue_free()
	if tl: tl.queue_free()

## 3.6: the cloth slides off, a line types itself on the blank sheet, then runs off the paper like water
const GHOST_INK := preload("res://shaders/ghost_ink.gdshader")
func ghostline(_d: Dictionary) -> void:
	await _close_closeup()
	set_bed("vinyl", -8.0)
	var holder := Control.new(); holder.size = BASE; holder.modulate.a = 0.0; over.add_child(holder)
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; holder.add_child(bg)
	var mk := func(n: String) -> TextureRect:
		var t := TextureRect.new(); t.texture = load("res://assets/closeups/%s.png" % n)
		t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; t.stretch_mode = TextureRect.STRETCH_SCALE
		t.size = BASE; t.mouse_filter = Control.MOUSE_FILTER_IGNORE
		holder.add_child(t); return t
	mk.call("cu_c12_base")
	var line: TextureRect = mk.call("cu_c12_ghostline")
	var meta: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/docs3.json"))["ghostline"]
	var m := ShaderMaterial.new(); m.shader = GHOST_INK
	m.set_shader_parameter("x0", float(meta["x0"]) / float(meta["size"][0]))
	m.set_shader_parameter("x1", float(meta["x1"]) / float(meta["size"][0]))
	m.set_shader_parameter("reveal", 0.0)
	line.material = m
	var cloth: TextureRect = mk.call("cu_c12_cloth")
	# the cloth starts over the machine, as on the desk
	cloth.position = Vector2(420, -40); cloth.rotation = deg_to_rad(-8)
	var tw := create_tween(); tw.tween_property(holder, "modulate:a", 1.0, 1.0)
	await tw.finished
	await get_tree().create_timer(1.0, false).timeout
	play_sfx("cloth_slide")
	var t2 := create_tween().set_parallel(true)
	t2.tween_property(cloth, "position", Vector2(-120, 760), 2.2).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	t2.tween_property(cloth, "rotation", deg_to_rad(14), 2.2)
	await t2.finished
	await get_tree().create_timer(1.2, false).timeout
	# nobody at the keys: sixteen strikes
	var n := 16
	for i in n:
		m.set_shader_parameter("reveal", float(i + 1) / n)
		if "she did not know"[i] != " ":
			play_sfx("type_key", -3.0)
		await get_tree().create_timer(randf_range(0.16, 0.3), false).timeout
	await get_tree().create_timer(2.6, false).timeout
	play_sfx("counter_tick", -10.0)
	await get_tree().create_timer(1.4, false).timeout
	var t3 := create_tween()
	t3.tween_method(func(v): m.set_shader_parameter("dissolve", v), 0.0, 1.0, 5.0)
	await t3.finished
	await get_tree().create_timer(1.0, false).timeout
	var t4 := create_tween(); t4.tween_property(holder, "modulate:a", 0.0, 1.2)
	await t4.finished
	holder.queue_free()

# ------------------------------------------------------------------ ghost (2.5)
func ghost(tape_id: String) -> void:
	var tape: Dictionary = data["tapes"][tape_id]
	duck_music(true)
	var pm := post.material as ShaderMaterial
	var shade := ColorRect.new(); shade.color = Color(0, 0, 0, 0); shade.size = BASE; over.add_child(shade)
	var img := TextureRect.new()
	img.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	img.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	img.size = BASE; img.pivot_offset = BASE / 2
	var fm := ShaderMaterial.new(); fm.shader = FLASH; img.material = fm
	over.add_child(img)
	var counter := Ink.label("01:00", 30, "bold", Ink.RED)
	counter.position = Vector2(900, 26)
	counter.add_theme_color_override("font_outline_color", Ink.INK)
	counter.add_theme_constant_override("outline_size", 8)
	over.add_child(counter)
	var hiss := AudioStreamPlayer.new(); hiss.bus = &"Amb"
	hiss.stream = loop_stream("amb", "static"); hiss.volume_db = -20.0; add_child(hiss); hiss.play()
	var deep := AudioStreamPlayer.new(); deep.bus = &"Amb"
	deep.stream = loop_stream("amb", "underwater"); deep.volume_db = -60.0; add_child(deep); deep.play()
	create_tween().tween_property(deep, "volume_db", -14.0, 6.0)
	play_sfx("breath_cold")
	play_sfx("ghostbreath", -12.0)
	var breath := AudioStreamPlayer.new(); breath.bus = &"Amb"
	breath.stream = loop_stream("amb", "breath_loop"); breath.volume_db = -60.0; add_child(breath); breath.play()
	create_tween().tween_property(breath, "volume_db", -24.0, 8.0)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(shade, "color:a", 0.88, 2.5)
	tw.tween_method(func(v): pm.set_shader_parameter("cold", v), 0.0, 0.75, 4.0)
	await get_tree().create_timer(2.0, false).timeout
	var t0 := 75.0
	var cur := ""
	for line in tape["lines"]:
		var c: float = line.get("counter", t0)
		counter.text = "%02d:%02d" % [int(c) / 60, int(c) % 60]
		var fl: String = line.get("flash", "")
		if fl != "" and fl != cur:
			cur = fl
			img.texture = load("res://assets/haunt/%s.png" % fl)
			img.scale = Vector2(1.0, 1.0)
			play_sfx("flash", -3.0)
			play_sfx("glitch_hd", -9.0)
			play_sfx("whale" if fl == "H01_deck_voice" else "alien", -8.0)
			var t1 := create_tween().set_parallel(true)
			t1.tween_method(func(v): fm.set_shader_parameter("reveal", v), 0.0, 1.0, 0.45)
			t1.tween_method(func(v): fm.set_shader_parameter("amount", v), 1.0, 0.12, 1.2)
			t1.tween_method(func(v): pm.set_shader_parameter("glitch", v), 0.55, 0.0, 0.6)
			t1.tween_property(img, "scale", Vector2(1.08, 1.08), 9.0).set_trans(Tween.TRANS_SINE)
		elif fl == "" and cur != "":
			cur = ""
			var t2 := create_tween()
			t2.tween_method(func(v): fm.set_shader_parameter("reveal", v), 1.0, 0.0, 1.6)
		await subs.say(line, 0.9)
		# brief tape dropout between lines
		pm.set_shader_parameter("glitch", 0.35)
		play_sfx("glitch", -14.0)
		await get_tree().create_timer(0.18, false).timeout
		pm.set_shader_parameter("glitch", 0.0)
	counter.text = "02:30"
	await get_tree().create_timer(1.6, false).timeout
	var tw3 := create_tween().set_parallel(true)
	tw3.tween_property(shade, "color:a", 0.0, 3.0)
	tw3.tween_property(img, "modulate:a", 0.0, 1.5)
	tw3.tween_property(counter, "modulate:a", 0.0, 1.5)
	tw3.tween_property(hiss, "volume_db", -60.0, 3.0)
	tw3.tween_property(deep, "volume_db", -60.0, 4.0)
	tw3.tween_property(breath, "volume_db", -60.0, 1.0)
	play_sfx("breath_out", -10.0)
	tw3.tween_method(func(v): pm.set_shader_parameter("cold", v), 0.75, 0.0, 4.0)
	await tw3.finished
	hiss.queue_free(); deep.queue_free(); breath.queue_free(); img.queue_free(); shade.queue_free(); counter.queue_free()
	duck_music(false)

# ------------------------------------------------------------------ end
func show_end(d: Dictionary) -> void:
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; bg.modulate.a = 0.0; over.add_child(bg)
	var l := Ink.label(Ink.t(d), 26, "type", Ink.PAPER)
	l.size = Vector2(900, 500); l.position = Vector2(78, 150)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.visible_ratio = 0.0
	over.add_child(l)
	var sub := Ink.label("THE LISTENING ROOM · 1.0 · %s" % ("클릭하면 처음부터" if GameState.lang == "ko" else "click to start over"), 14, "body", Ink.DIM)
	sub.position = Vector2(0, 730); sub.size = Vector2(1056, 30); sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	sub.modulate.a = 0.0
	over.add_child(sub)
	_set_amb("eerie_wind")
	set_music("lakehouse_midnight", -4.0, 4.0)
	var tw := create_tween()
	tw.tween_property(bg, "modulate:a", 1.0, 2.0)
	tw.tween_property(l, "visible_ratio", 1.0, 4.0)
	tw.tween_property(sub, "modulate:a", 1.0, 1.0)
	await tw.finished
	GameState.mark_finished()
	await _wait_click(1.0)
	if "--autopilot" in OS.get_cmdline_user_args():
		get_tree().quit()   # a recorded run ends here instead of looping back to the title
		return
	to_title()

# ================================================================== hud bits
## Toasts wait their turn instead of covering each other. An objective stays up longer; anything else
## is cut a little shorter while more are waiting.
var _toasts: Array[String] = []
var _toast_busy := false

func show_toast(t: String) -> void:
	if t in _toasts or (_toast_busy and toast.text == t):
		return
	_toasts.append(t)
	if not _toast_busy:
		_run_toasts()

func _run_toasts() -> void:
	_toast_busy = true
	while not _toasts.is_empty():
		var t: String = _toasts.pop_front()
		toast.text = t
		var hold := 5.0 if (t.begins_with("목표") or t.begins_with("Objective")) else (2.4 if not _toasts.is_empty() else 3.2)
		var tw := create_tween()
		tw.tween_property(toast, "modulate:a", 1.0, 0.25)
		tw.tween_interval(hold)
		tw.tween_property(toast, "modulate:a", 0.0, 0.5)
		await tw.finished
	_toast_busy = false

## The game never has more than two things in hand at once (brass key + pole; Pete's copy + Jace's key),
## so four slots, keys 1-4, are plenty. Like a hotbar, a thing keeps its slot until it is used up.
const HOTBAR_SIZE := 4
const HOTBAR_SLOT := 60   # outer size of one slot
const HOTBAR_GAP := 6
var _slots: Array[String] = ["", "", "", ""]

func _refresh_inventory() -> void:
	if held_item != "" and not held_item in GameState.items:
		held_item = ""
		cursor.set("held", null)
	# keep each thing in its slot; a new thing takes the first free one
	var fresh: Array[String] = []
	for i in _slots.size():
		if _slots[i] != "" and not _slots[i] in GameState.items:
			_slots[i] = ""
	for it in GameState.items:
		if not it in _slots:
			var free := _slots.find("")
			if free < 0:
				_slots.append(it)   # never expected; the bar just grows rather than lose something
			else:
				_slots[free] = it
			fresh.append(it)
	for c in inv_box.get_children():
		inv_box.remove_child(c)
		c.queue_free()
	var ko := GameState.lang == "ko"
	for i in _slots.size():
		var it: String = _slots[i]
		var held: bool = it != "" and it == held_item
		var slot := PanelContainer.new()
		var sb := StyleBoxFlat.new()
		sb.bg_color = Color(0.05, 0.045, 0.04, 0.82 if it != "" else 0.45)
		sb.border_color = Ink.RED if held else Color(Ink.PAPER, 0.4 if it != "" else 0.16)
		sb.set_border_width_all(3 if held else 2)
		sb.set_content_margin_all(4)
		slot.add_theme_stylebox_override("panel", sb)
		slot.custom_minimum_size = Vector2(HOTBAR_SLOT, HOTBAR_SLOT)
		slot.mouse_filter = Control.MOUSE_FILTER_STOP if it != "" else Control.MOUSE_FILTER_IGNORE
		# everything inside the slot lets the click through to it: the whole square is the button, icon included
		var face := Control.new(); face.mouse_filter = Control.MOUSE_FILTER_IGNORE
		face.custom_minimum_size = Vector2(HOTBAR_SLOT - 8, HOTBAR_SLOT - 8)
		slot.add_child(face)
		if it != "":
			var d: Dictionary = data["items"][it]
			slot.tooltip_text = Ink.t(d) + "\n" + Ink.t(d, "desc") + ("\n[클릭 또는 %d: 들기]" % (i + 1) if ko else "\n[click or %d: pick up]" % (i + 1))
			slot.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
			slot.gui_input.connect(_on_slot.bind(it))
			slot.mouse_entered.connect(func(): play_sfx("hover", -18.0))
			var bgp := ColorRect.new(); bgp.color = Ink.PAPER if not held else Color(1.0, 0.93, 0.9)
			bgp.mouse_filter = Control.MOUSE_FILTER_IGNORE
			bgp.set_anchors_preset(Control.PRESET_FULL_RECT)
			face.add_child(bgp)
			var tr := TextureRect.new()
			tr.texture = load("res://assets/items/%s.png" % d["icon"])
			tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			tr.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
			tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
			tr.set_anchors_preset(Control.PRESET_FULL_RECT)
			face.add_child(tr)
		var num := Ink.label(str(i + 1), 14, "bold", Ink.RED if held else (Ink.INK if it != "" else Color(Ink.PAPER, 0.3)))
		num.mouse_filter = Control.MOUSE_FILTER_IGNORE
		num.position = Vector2(2, -2)
		if it != "":
			num.add_theme_color_override("font_outline_color", Ink.PAPER)
			num.add_theme_constant_override("outline_size", 4)
		face.add_child(num)
		inv_box.add_child(slot)
		if it in fresh:   # a thing just picked up pops into its slot
			slot.pivot_offset = Vector2(HOTBAR_SLOT, HOTBAR_SLOT) / 2.0
			slot.scale = Vector2(1.6, 1.6)
			create_tween().tween_property(slot, "scale", Vector2.ONE, 0.4).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	var n := _slots.size()
	var w := n * HOTBAR_SLOT + maxi(n - 1, 0) * HOTBAR_GAP
	inv_box.size = Vector2(w, HOTBAR_SLOT)
	inv_box.position = Vector2(round((BASE.x - w) / 2.0), BASE.y - HOTBAR_SLOT - 14)

func _build_notebook() -> void:
	notebook = BOARD.new()
	notebook.visible = false
	hud.add_child(notebook)
	notebook.setup(self)

func _on_hint() -> void:
	var o := GameState.objective
	if o == "" or not data["objectives"].has(o):
		return
	var hs: Array = data["objectives"][o].get("hints", [])
	if hs.is_empty():
		return
	GameState.hint_level[o] = mini(GameState.hint_level.get(o, 0) + 1, hs.size())
	_refresh_notebook()

## The next hint for an objective, for puzzles that cover the notebook (P4): raises the hint level like the
## notebook's HINT button and returns the newest hint in the current language ("" if there is none).
func next_hint(o: String) -> String:
	if not data["objectives"].has(o):
		return ""
	var hs: Array = data["objectives"][o].get("hints", [])
	if hs.is_empty():
		return ""
	var lv: int = mini(GameState.hint_level.get(o, 0) + 1, hs.size())
	GameState.hint_level[o] = lv
	var h: Array = hs[lv - 1]
	return str(h[1] if GameState.lang == "ko" else h[0])

func _refresh_notebook() -> void:
	if notebook != null:
		notebook.refresh()

## The notebook's material page: read a paper again, or hear a tape again, then back to the notebook.
func review_material(m: Dictionary) -> void:
	if busy:
		return
	busy = true
	notebook.visible = false
	match str(m["kind"]):
		"paper":
			await show_paper(str(m["id"]))
		"doc":
			await show_doc(m["data"])
		"tape":
			await open_overlay(TAPE_DECK, "tape", data["tapes"][str(m["id"])])
	busy = false
	notebook.visible = true
	_refresh_notebook()
	room_view.set_input(false)

func toggle_notebook() -> void:
	notebook.visible = not notebook.visible
	_refresh_notebook()
	play_sfx("paper", -6.0)
	room_view.set_input(not notebook.visible and not busy)

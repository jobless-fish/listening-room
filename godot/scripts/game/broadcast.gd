extends Control
## P13, the broadcast edit. Eight segments on index cards; a 26-minute slot of which 24 are yours
## (two go to the station ID and the news). Click a segment to put it on the reel, click it on the reel
## to take it off; order is the order you add them. Unverified material can be chosen. Facts you never
## verified are greyed out. AIR IT, then (if the road or the boathouse tape is in) whether to name the driver.
## pz: {title_en/ko, intro:[say], max_min, max_n, segments:[{id, en, ko, min, need, verified, note_en/ko}], hint:[say], name:{pre:[say], prompt, a, b}}

var game: Node
var pz: Dictionary
var autopilot := false
const BASE := Vector2(1056, 792)
var _ink: Control

var reel: Array = []
var _cards := {}
var _air: Button
var _sum: Label
var _done := false
var _armed := false   # AIR IT was pressed once; the second press sends it
var _hint_i := 0
var _notes := {}      # id -> the note label shown inside a card (hidden while the card is on the reel)

func _ko() -> bool: return GameState.lang == "ko"
func _say(lines: Array) -> void: await game.call("run", lines)

func _seg(id: String) -> Dictionary:
	for s in pz["segments"]:
		if s["id"] == id: return s
	return {}

func _minutes() -> int:
	var m := 0
	for id in reel: m += int(_seg(id)["min"])
	return m

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bg := ColorRect.new(); bg.color = Color(0.045, 0.04, 0.036, 1); bg.size = BASE; bg.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(bg)
	_ink = Control.new(); _ink.size = BASE; _ink.mouse_filter = Control.MOUSE_FILTER_IGNORE; _ink.draw.connect(_draw_ink); add_child(_ink)
	var head := Ink.label(Ink.t(pz, "title"), 18, "bold", Ink.RED); head.position = Vector2(28, 18); add_child(head)
	var l1 := Ink.label("세그먼트" if _ko() else "SEGMENTS", 13, "bold", Ink.DIM); l1.position = Vector2(34, 56); add_child(l1)
	var l2 := Ink.label("방송 릴" if _ko() else "THE REEL", 13, "bold", Ink.DIM); l2.position = Vector2(600, 56); add_child(l2)
	var i := 0
	for s in pz["segments"]:
		var ok := GameState.check(s.get("need", ""))
		var b := Button.new()
		var mark := ("✓ " if s["verified"] else "? ") if ok else "— "
		b.text = ""
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.clip_contents = true
		# the title on the first line, the note under it in small print
		var ft := Ink.label("%s%s · %s  (%d%s)" % [mark, s["id"], Ink.t(s), int(s["min"]), "분" if _ko() else " min"], 15, "ko" if _ko() else "type", Ink.INK if ok else Color(Ink.PAPER, 0.35))
		ft.position = Vector2(12, 6); b.add_child(ft)
		var fn := Ink.label(Ink.t(s, "note"), 12, "ko" if _ko() else "body", Color(Ink.INK, 0.72) if ok else Color(Ink.PAPER, 0.3))
		fn.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; fn.position = Vector2(14, 28); fn.size = Vector2(514, 34)
		fn.add_theme_constant_override("line_spacing", -2)
		b.add_child(fn); _notes[s["id"]] = fn
		b.custom_minimum_size = Vector2(540, 64); b.size = Vector2(540, 64)
		b.position = Vector2(30, 80 + i * 74)
		b.add_theme_font_override("font", Ink.font("ko" if _ko() else "type")); b.add_theme_font_size_override("font_size", 15)
		b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.94, 0.91, 0.84, 1) if ok else Color(0.2, 0.19, 0.18, 1), Color(Ink.INK, 0.6)))
		b.add_theme_stylebox_override("hover", Ink.panel_style(Color(1, 0.98, 0.92, 1), Ink.RED))
		b.add_theme_stylebox_override("disabled", Ink.panel_style(Color(0.2, 0.19, 0.18, 1)))
		b.add_theme_color_override("font_color", Ink.INK); b.add_theme_color_override("font_hover_color", Ink.INK)
		b.add_theme_color_override("font_disabled_color", Color(Ink.PAPER, 0.35))
		b.disabled = not ok
		b.tooltip_text = Ink.t(s, "note")
		b.set_meta("home", b.position)
		b.pressed.connect(_toggle.bind(s["id"]))
		add_child(b); _cards[s["id"]] = b; i += 1
	_sum = Ink.label("", 20, "bold", Ink.PAPER); _sum.position = Vector2(600, 660); add_child(_sum)
	var goal := Ink.label(str(game.call("goal_text", "p13")), 14, "ko" if _ko() else "body", Color(Ink.PAPER, 0.75))
	goal.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; goal.position = Vector2(600, 570); goal.size = Vector2(430, 80); add_child(goal)
	_air = Button.new(); _air.text = "●  방송한다" if _ko() else "●  AIR IT"
	_air.add_theme_font_override("font", Ink.font("bold")); _air.add_theme_font_size_override("font_size", 20)
	_air.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.55, 0.05, 0.08, 1), Ink.PAPER))
	_air.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.75, 0.08, 0.1, 1), Ink.PAPER))
	_air.add_theme_color_override("font_color", Ink.PAPER)
	_air.position = Vector2(820, 700); _air.pressed.connect(_on_air); add_child(_air)
	var hint := Button.new(); hint.text = "힌트" if _ko() else "HINT"
	hint.add_theme_font_override("font", Ink.font("bold")); hint.add_theme_font_size_override("font_size", 14)
	hint.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.95)))
	hint.add_theme_color_override("font_color", Ink.PAPER)
	hint.position = Vector2(700, 708); hint.pressed.connect(_on_hint); add_child(hint)
	_refresh()
	modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.6)
	await tw.finished
	await _say(pz.get("intro", []))
	if autopilot:
		var pick := ["S1", "S2", "S5", "S3", "S4", "S6"]
		if "--ending=tidy" in OS.get_cmdline_user_args(): pick = ["S1", "S3", "S8"]
		if "--ending=voices" in OS.get_cmdline_user_args(): pick = ["S1", "S2", "S5", "S3", "S7"]
		for id in pick:
			if not _cards[id].disabled: _toggle(id); await get_tree().create_timer(0.4, false).timeout
		_done = true
	while true:
		while not _done:
			await get_tree().process_frame
		if reel.is_empty():
			_done = false
			continue
		break
	# the naming prompt
	if "S3" in reel or "S4" in reel:
		var nm: Dictionary = pz["name"]
		await _say(nm.get("pre", []) + [nm["prompt"]])
		var pick := [-1]
		var row := HBoxContainer.new(); row.position = Vector2(300, 540); row.add_theme_constant_override("separation", 20); add_child(row)
		for j in 2:
			var b := Button.new(); b.text = Ink.t(nm["a" if j == 0 else "b"])
			b.add_theme_font_override("font", Ink.font("bold")); b.add_theme_font_size_override("font_size", 18)
			b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.06, 0.055, 0.05, 1), Ink.PAPER))
			b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.16, 0.14, 0.12, 1), Ink.RED))
			b.add_theme_color_override("font_color", Ink.PAPER)
			b.pressed.connect(func(): pick[0] = j); row.add_child(b)
		if autopilot: pick[0] = 0
		while pick[0] < 0: await get_tree().process_frame
		GameState.set_flag(&"name_jace" if pick[0] == 0 else &"name_driver")
		row.queue_free()
	for id in reel: GameState.set_flag(StringName("aired_" + id))
	var full := ("S1" in reel) and ("S2" in reel) and ("S5" in reel) and (("S3" in reel) or ("S4" in reel)) and not ("S7" in reel)
	if "S7" in reel: GameState.set_flag(&"ending_voices")
	elif full: GameState.set_flag(&"ending_full")
	else: GameState.set_flag(&"ending_tidy")
	game.call("play_sfx", "deck_button", -2.0)
	var o := create_tween(); o.tween_property(self, "modulate:a", 0.0, 1.0)
	await o.finished

## Airing can't be taken back, so the first press only says so.
func _on_air() -> void:
	if _armed:
		_done = true
		return
	_armed = true
	_air.text = "●  한 번 더: 방송" if _ko() else "●  AGAIN TO AIR"
	game.call("show_toast", "이대로 내보내면 되돌릴 수 없다. 한 번 더 누르면 방송이 나간다." if _ko() else "Once it airs, there's no taking it back. Press again to air it.")

func _toggle(id: String) -> void:
	_armed = false
	if _air:
		_air.text = "●  방송한다" if _ko() else "●  AIR IT"
	if id in reel:
		reel.erase(id); game.call("play_sfx", "cloth", -10.0)
	else:
		if reel.size() >= int(pz["max_n"]) or _minutes() + int(_seg(id)["min"]) > int(pz["max_min"]):
			game.call("play_sfx", "drawer_stuck", -8.0)
			show_toast_over()
			return
		reel.append(id); game.call("play_sfx", "duct_tape", -10.0)
	_refresh()

func show_toast_over() -> void:
	game.call("show_toast", ("릴이 꽉 찼다: 최대 %d분, %d개" if _ko() else "The reel is full: %d minutes, %d segments at most") % [int(pz["max_min"]), int(pz["max_n"])])

func _refresh() -> void:
	var k := 0
	for id in _cards:
		var b: Button = _cards[id]
		var to: Vector2 = b.get_meta("home")
		var w := 540.0
		if id in reel:
			to = Vector2(600, 80 + reel.find(id) * 74); w = 420.0
		var tw := create_tween().set_parallel(true)
		tw.tween_property(b, "position", to, 0.25); tw.tween_property(b, "size", Vector2(w, 64), 0.25)
		if _notes.has(id):
			_notes[id].visible = not id in reel
		k += 1
	_sum.text = ("%d / %d분 · %d / %d개" if _ko() else "%d / %d min · %d / %d segments") % [_minutes(), int(pz["max_min"]), reel.size(), int(pz["max_n"])]
	_air.disabled = reel.is_empty()
	_ink.queue_redraw()

func _on_hint() -> void:
	var h: Array = pz.get("hint", [])
	if h.is_empty(): return
	await _say([h[mini(_hint_i, h.size() - 1)]])
	_hint_i += 1

func _draw_ink() -> void:
	# the reel: a strip of brown tape down the right with splice marks between segments
	_ink.draw_rect(Rect2(590, 76, 440, int(pz["max_n"]) * 74 + 4), Color(0.18, 0.14, 0.1))
	for j in int(pz["max_n"]) + 1:
		_ink.draw_line(Vector2(590, 76 + j * 74), Vector2(1030, 76 + j * 74), Color(Ink.PAPER, 0.35), 1.0)
	# minutes bar
	var frac := float(_minutes()) / float(pz["max_min"])
	_ink.draw_rect(Rect2(600, 696, 200, 10), Color(Ink.PAPER, 0.2))
	_ink.draw_rect(Rect2(600, 696, 200 * frac, 10), Ink.RED)

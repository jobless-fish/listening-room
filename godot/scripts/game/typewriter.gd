extends Control
## P7 (3.3): the typewriter. Type a test line on the study Royal, then compare it letter by letter with the
## forged record under the magnifier. Same defect on both sheets = a match. Three matches (e, r, g) solve it.

const DOC := preload("res://scripts/game/doc_view.gd")
const LENS := preload("res://scripts/game/lens.gd")
const BASE := Vector2(1056, 792)
const SHEET := Rect2(382, 26, 292, 258)

var game: Node
var puzzle: Dictionary
var autopilot := false

var _ui: Dictionary
var _meta: Dictionary
var _test := -1
var _views: Array = []
var _test_view: Control
var _rec_view: Control
var _lens: TextureRect
var _pick_test := -1
var _matched: Array = []
var _rows: Dictionary = {}
var _guide: Label
var _close: Button
var _hint_i := 0
var _busy := false
var _done := false
var _stage := "pick"
var _machine: Control

func _ko() -> bool: return GameState.lang == "ko"
func _l(pair: Array) -> String: return str(pair[1] if _ko() else pair[0])

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_ui = puzzle["ui"][GameState.lang]
	_meta = JSON.parse_string(FileAccess.get_file_as_string("res://data/docs3.json"))
	_build_machine()
	modulate.a = 0.0
	game.call("play_sfx", "cloth", -2.0)
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.6)
	await tw.finished
	_build_pick()
	if autopilot:
		await get_tree().create_timer(0.8, false).timeout
		choose(0)
	while not _done:
		await get_tree().process_frame
	var t2 := create_tween(); t2.tween_property(self, "modulate:a", 0.0, 0.6)
	await t2.finished

# ------------------------------------------------------------------ the machine (close-up) + sentence choice
func _build_machine() -> void:
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; add_child(bg)
	_machine = Control.new(); _machine.size = BASE; _machine.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(_machine)
	for n in ["cu_c12_base", "cu_c12_cloth"]:
		var tr := TextureRect.new()
		tr.texture = load("res://assets/closeups/%s.png" % n)
		tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		tr.stretch_mode = TextureRect.STRETCH_SCALE
		tr.size = BASE; tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
		_machine.add_child(tr)

var _pick_box: VBoxContainer
func _build_pick() -> void:
	var panel := PanelContainer.new()
	panel.add_theme_stylebox_override("panel", Ink.panel_style(Color(Ink.INK, 0.92), Color(Ink.PAPER, 0.3)))
	panel.position = Vector2(196, 560)
	add_child(panel)
	_pick_box = VBoxContainer.new(); _pick_box.add_theme_constant_override("separation", 6); panel.add_child(_pick_box)
	_pick_box.add_child(Ink.label(_ui["pick"], 14, "bold", Color(Ink.PAPER, 0.6)))
	var i := 0
	for s in puzzle["tests"]:
		var b := _button("  " + str(s), false, Vector2(640, 34))
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.add_theme_font_override("font", Ink.font("type"))
		b.pressed.connect(choose.bind(i))
		_pick_box.add_child(b)
		i += 1
	panel.set_meta("is_pick", true)
	_pick_panel = panel

var _pick_panel: Control
func choose(i: int) -> void:
	if _stage != "pick":
		return
	_stage = "typing"
	_test = i
	var tw := create_tween(); tw.tween_property(_pick_panel, "modulate:a", 0.0, 0.3)
	await tw.finished
	_pick_panel.queue_free()
	await _type_it()
	await _build_compare()

## the test line types itself onto the sheet in the roller, key by key
func _type_it() -> void:
	var id := "test_%d" % _test
	var m: Dictionary = _meta[id]
	var tex: Texture2D = load("res://assets/docs/%s.png" % id)
	var k := SHEET.size.x / float(m["size"][0])
	var holder := Control.new(); holder.position = SHEET.position + Vector2(0, 70); holder.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(holder)
	var gl: Array = m["glyphs"]
	# one clip per typed line, so each line reveals left to right on its own
	var clips: Array = []
	var line_tops: Array = []
	for g in gl:
		var found := false
		for t in line_tops:
			if absf(g[2] - t) < 20: found = true
		if not found: line_tops.append(g[2])
	for t in line_tops:
		var c := Control.new(); c.clip_contents = true; c.mouse_filter = Control.MOUSE_FILTER_IGNORE
		c.position = Vector2(0, (t - 14) * k); c.size = Vector2(0, 40 * k)
		var tr := TextureRect.new(); tr.texture = tex
		tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; tr.stretch_mode = TextureRect.STRETCH_SCALE
		tr.size = Vector2(SHEET.size.x, m["size"][1] * k); tr.position = Vector2(0, -(t - 14) * k)
		tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
		c.add_child(tr); holder.add_child(c); clips.append(c)
	var cur := 0
	for g in gl:
		var li := 0
		for j in line_tops.size():
			if absf(g[2] - line_tops[j]) < 20: li = j
		if li != cur:
			game.call("play_sfx", "carriage_return", -6.0)
			await get_tree().create_timer(0.5, false).timeout
			cur = li
		clips[li].size.x = maxf(clips[li].size.x, (g[1] + g[3] + 2) * k)
		game.call("play_sfx", "type_key", -4.0)
		await get_tree().create_timer(0.07 if autopilot else randf_range(0.07, 0.13), false).timeout
	var clip := holder
	game.call("play_sfx", "typewriter_ding", -6.0)
	await get_tree().create_timer(0.9, false).timeout
	var tw := create_tween().set_parallel(true)
	tw.tween_property(clip, "modulate:a", 0.0, 0.5)
	tw.tween_property(_machine, "modulate:a", 0.12, 0.7)
	await tw.finished
	clip.queue_free()

# ------------------------------------------------------------------ comparison under the lens
func _build_compare() -> void:
	_stage = "compare"
	var title := Ink.label(_ui["title"], 13, "bold", Ink.RED); title.position = Vector2(30, 14); add_child(title)
	var sub := Ink.label(_ui["sub"], 14, "body", Color(Ink.PAPER, 0.75)); sub.position = Vector2(30, 34)
	sub.size = Vector2(990, 40); sub.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; add_child(sub)
	_test_view = Control.new(); _test_view.set_script(DOC)
	_test_view.call("setup", "test_%d" % _test, _meta, 0.74, "glyphs")
	_test_view.position = Vector2(30, 112)
	_test_view.connect("glyph_clicked", _on_glyph)
	add_child(_test_view)
	_rec_view = Control.new(); _rec_view.set_script(DOC)
	_rec_view.call("setup", "d_forged", _meta, 0.6, "glyphs")
	_rec_view.position = Vector2(620, 90)
	_rec_view.connect("glyph_clicked", _on_glyph)
	add_child(_rec_view)
	_views = [_test_view, _rec_view]
	var c1 := Ink.label(_ui["test"], 12, "bold", Color(Ink.PAPER, 0.55)); c1.position = Vector2(30, 92); add_child(c1)
	var c2 := Ink.label(_ui["record"], 12, "bold", Color(Ink.PAPER, 0.55)); c2.position = Vector2(620, 70); add_child(c2)
	# matches: three empty rows that fill in
	var fh := Ink.label(_ui["found"], 12, "bold", Color(Ink.PAPER, 0.5)); fh.position = Vector2(30, 362); add_child(fh)
	var y := 388.0
	for ch in ["e", "r", "g"]:
		var row := Ink.label("·  ·  ·", 16, "body", Color(Ink.PAPER, 0.3))
		row.position = Vector2(30, y); row.size = Vector2(560, 30); add_child(row)
		_rows[ch] = row
		y += 36
	_guide = Ink.label("▸ " + _ui["first"], 14, "body", Color(Ink.PAPER, 0.7))
	_guide.position = Vector2(30, 520); _guide.size = Vector2(560, 80); _guide.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	add_child(_guide)
	var hint := _button(_ui["hint"], false); hint.position = Vector2(30, 620); hint.pressed.connect(_on_hint); add_child(hint)
	_close = _button(_ui["close"], false); _close.position = Vector2(30, 670); _close.pressed.connect(func():
		if not _busy: _done = true)
	add_child(_close)
	_lens = TextureRect.new(); _lens.set_script(LENS); add_child(_lens)
	_lens.set("zoom", 3.0)
	modulate.a = 1.0
	if autopilot:
		await get_tree().create_timer(0.6, false).timeout
		for ch in ["e", "r", "g"]:
			await auto_match(ch)

func _process(_d: float) -> void:
	if _lens and _stage == "compare":
		_lens.call("follow", _views, get_global_mouse_position())

func _glyph(view: Control, i: int) -> Array:
	return view.meta["glyphs"][i]

func _on_glyph(doc_id: String, i: int) -> void:
	if _busy:
		return
	game.call("play_sfx", "type", -8.0)
	if doc_id.begins_with("test_"):
		_pick_test = -1 if _pick_test == i else i
		_test_view.selected = [] if _pick_test < 0 else [_pick_test]
		_test_view.queue_redraw()
		return
	if _pick_test < 0:
		_guide.text = "▸ " + _ui["first"]
		return
	_rec_view.selected = [i]; _rec_view.queue_redraw()
	_busy = true
	var a := _glyph(_test_view, _pick_test); var b := _glyph(_rec_view, i)
	var ch := str(a[0])
	if ch != str(b[0]):
		_guide.text = "▸ " + _ui["diff"]
	elif not (a[5] and b[5]):
		_guide.text = "▸ " + _ui["same_ok"]
	elif ch in _matched:
		_guide.text = "▸ " + _ui["again"]
	else:
		_matched.append(ch)
		var d: Array = puzzle["defects"][ch]
		_rows[ch].text = "%s   %s" % [ch, _l(d)]
		_rows[ch].add_theme_color_override("font_color", Ink.PAPER)
		_test_view.found.append(_pick_test); _rec_view.found.append(i)
		game.call("play_sfx", "deck_button", -2.0)
		_guide.text = "▸ " + _l(d)
	await get_tree().create_timer(0.5, false).timeout
	_pick_test = -1
	_test_view.selected = []; _rec_view.selected = []
	_test_view.queue_redraw(); _rec_view.queue_redraw()
	if _matched.size() >= int(puzzle["need"]):
		await get_tree().create_timer(0.6, false).timeout
		await game.call("run", puzzle["solve"])
		_done = true
		return
	_busy = false

## autopilot: find a defective `ch` on each sheet and click them
func auto_match(ch: String) -> void:
	var ti := -1; var ri := -1
	var tg: Array = _test_view.meta["glyphs"]; var rg: Array = _rec_view.meta["glyphs"]
	for k in tg.size():
		if str(tg[k][0]) == ch and tg[k][5]: ti = k; break
	for k in rg.size():
		if str(rg[k][0]) == ch and rg[k][5]: ri = k; break
	if ti < 0 or ri < 0:
		return
	_on_glyph(_test_view.doc_id, ti)
	await get_tree().create_timer(0.5, false).timeout
	await _on_glyph("d_forged", ri)
	await get_tree().create_timer(0.6, false).timeout

func _on_hint() -> void:
	var hs: Array = puzzle["hints"]
	_guide.text = "▸ " + _l(hs[mini(_hint_i, hs.size() - 1)])
	_hint_i += 1

func _button(text: String, accent: bool, sz := Vector2(160, 38)) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = sz
	b.focus_mode = Control.FOCUS_NONE
	b.add_theme_font_override("font", Ink.font("bold"))
	b.add_theme_font_size_override("font_size", 15)
	var col := Ink.RED if accent else Color(Ink.PAPER, 0.5)
	b.add_theme_color_override("font_color", col if accent else Ink.PAPER)
	b.add_theme_color_override("font_hover_color", Ink.PAPER)
	b.add_theme_stylebox_override("normal", _box(Color(0, 0, 0, 0), col))
	b.add_theme_stylebox_override("hover", _box(Color(Ink.PAPER, 0.12), col))
	b.add_theme_stylebox_override("pressed", _box(col, col))
	b.add_theme_stylebox_override("focus", StyleBoxEmpty.new())
	return b

static func _box(bg: Color, border: Color) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg; s.border_color = border
	s.set_border_width_all(1); s.set_content_margin_all(8)
	return s

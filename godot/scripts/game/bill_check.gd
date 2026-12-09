extends Control
## P5 (2.6): check a claim against the phone bill.
## Left: the notebook's claims as index cards. Right: the Lake Telephone bill, every line selectable.
## Pick a claim, pick a line, CHECK. The right pair verifies the claim; the bus call opens a question.

var game: Node
var bill: Dictionary
const BASE := Vector2(1056, 792)

var _ui: Dictionary = {}
var _claim := ""
var _row := -1
var _cards: Dictionary = {}        # claim id -> PanelContainer
var _rows: Array[PanelContainer] = []
var _guide: Label
var _check: Button
var _close: Button
var _done := false
var _busy := false
var autopilot := false

func _ko() -> bool:
	return GameState.lang == "ko"

func _t(d: Dictionary, key: String) -> String:
	return str(d.get(key + "_" + GameState.lang, d.get(key + "_en", "")))

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_ui = bill["ui"][GameState.lang]
	_build()
	modulate.a = 0.0
	game.call("play_sfx", "paper", -2.0)
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.5)
	await tw.finished
	_refresh()
	while not _done:
		await get_tree().process_frame
	var t2 := create_tween(); t2.tween_property(self, "modulate:a", 0.0, 0.6)
	await t2.finished

# ------------------------------------------------------------------ build
func _build() -> void:
	var shade := ColorRect.new(); shade.color = Color(Ink.INK, 0.9); shade.size = BASE; add_child(shade)

	# ---- claims (index cards)
	var head := Ink.label(_ui["claims"], 12, "bold", Color(Ink.PAPER, 0.5))
	head.position = Vector2(46, 78)
	add_child(head)
	var stack := VBoxContainer.new()
	stack.position = Vector2(40, 104)
	stack.add_theme_constant_override("separation", 14)
	add_child(stack)
	for c in GameState.claims:
		var id := str(c[0])
		if id.begins_with("Q"):
			continue
		var card := _card(id, str(c[2] if _ko() else c[1]))
		stack.add_child(card)
		_cards[id] = card

	# ---- the bill: a sheet laid slightly crooked on the desk, with its shadow
	var sheet_pos := Vector2(372, 64)
	var sheet_size := Vector2(626, 0)
	var shadow := ColorRect.new(); shadow.color = Color(0, 0, 0, 0.55)
	shadow.position = sheet_pos + Vector2(10, 12); shadow.size = sheet_size; shadow.rotation_degrees = -1.2
	add_child(shadow)
	var sheet := PanelContainer.new()
	sheet.position = sheet_pos; sheet.custom_minimum_size = sheet_size
	sheet.rotation_degrees = -1.2
	var sb := StyleBoxFlat.new(); sb.bg_color = Ink.PAPER; sb.set_content_margin_all(26); sb.content_margin_top = 14
	sheet.add_theme_stylebox_override("panel", sb)
	add_child(sheet)
	var col := VBoxContainer.new(); col.add_theme_constant_override("separation", 6); sheet.add_child(col)
	# perforation along the top edge
	col.add_child(Ink.label("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -", 11, "body", Color(Ink.INK, 0.3)))
	var title := Ink.label(_t(bill, "title"), 17, "bold", Ink.INK)
	title.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	col.add_child(title)
	col.add_child(Ink.label(_t(bill, "sub"), 13, "body", Color(Ink.INK, 0.7)))
	col.add_child(_rule(Color(Ink.INK, 0.8), 2))
	var gap := Control.new(); gap.custom_minimum_size = Vector2(0, 10); col.add_child(gap)
	var heads := HBoxContainer.new()
	heads.add_theme_constant_override("separation", 18)
	var widths := [58, 52, 330, 50]
	var names: Array = []
	for part in str(_ui["cols"]).split("   ", false):
		if part.strip_edges() != "":
			names.append(part.strip_edges())
	for k in mini(names.size(), widths.size()):
		var hl := Ink.label(names[k], 11, "bold", Color(Ink.INK, 0.5))
		hl.custom_minimum_size = Vector2(widths[k], 0)
		heads.add_child(hl)
	var hp := MarginContainer.new(); hp.add_theme_constant_override("margin_left", 5); hp.add_child(heads)
	col.add_child(hp)
	col.add_child(_rule(Color(Ink.INK, 0.25), 1))
	var i := 0
	for r in bill["rows"]:
		var row := _bill_row(i, r)
		col.add_child(row)
		_rows.append(row)
		i += 1
	col.add_child(_rule(Color(Ink.INK, 0.25), 1))
	var foot := Ink.label("PAGE 2 OF 2", 10, "body", Color(Ink.INK, 0.4))
	foot.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	col.add_child(foot)

	# the slip under the magnet
	var slip := PanelContainer.new()
	var ss := StyleBoxFlat.new(); ss.bg_color = Color(0.86, 0.83, 0.72); ss.set_content_margin_all(10)
	slip.add_theme_stylebox_override("panel", ss)
	slip.add_child(Ink.label(_t(bill, "slip"), 18, "type", Ink.INK))
	slip.position = Vector2(830, 40); slip.rotation_degrees = 5.0
	add_child(slip)
	# the shadow follows the sheet once it knows its height
	sheet.resized.connect(func(): shadow.size = sheet.size)
	var magnet := ColorRect.new(); magnet.color = Ink.INK; magnet.size = Vector2(16, 16); magnet.position = Vector2(858, 34)
	magnet.rotation_degrees = 45
	add_child(magnet)

	# ---- bottom: what to do, CHECK, put it back
	_guide = Ink.label("", 15, "body", Color(Ink.PAPER, 0.7))
	_guide.position = Vector2(46, 652); _guide.size = Vector2(620, 40)
	add_child(_guide)
	_check = _button(_ui["check"], true)
	_check.position = Vector2(700, 644)
	_check.pressed.connect(_on_check)
	add_child(_check)
	_close = _button(_ui["close"], false)
	_close.position = Vector2(860, 644)
	_close.pressed.connect(func():
		if not _busy:
			_done = true)
	add_child(_close)

func _rule(c: Color, h: int) -> ColorRect:
	var r := ColorRect.new(); r.color = c; r.custom_minimum_size = Vector2(0, h); return r

func _button(text: String, accent: bool) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = Vector2(140, 40)
	b.focus_mode = Control.FOCUS_NONE
	b.add_theme_font_override("font", Ink.font("bold"))
	b.add_theme_font_size_override("font_size", 15)
	var col := Ink.RED if accent else Color(Ink.PAPER, 0.5)
	b.add_theme_color_override("font_color", col if accent else Ink.PAPER)
	b.add_theme_color_override("font_hover_color", Ink.PAPER)
	b.add_theme_color_override("font_disabled_color", Color(Ink.PAPER, 0.25))
	b.add_theme_stylebox_override("normal", _box(Color(0, 0, 0, 0), col))
	b.add_theme_stylebox_override("hover", _box(Color(col, 0.55) if accent else Color(Ink.PAPER, 0.12), col))
	b.add_theme_stylebox_override("pressed", _box(col, col))
	b.add_theme_stylebox_override("disabled", _box(Color(0, 0, 0, 0), Color(Ink.PAPER, 0.12)))
	b.add_theme_stylebox_override("focus", StyleBoxEmpty.new())
	return b

static func _box(bg: Color, border: Color, left := 1, margin := 8) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg; s.border_color = border
	s.set_border_width_all(1); s.border_width_left = left
	s.set_content_margin_all(margin)
	return s

func _card(id: String, text: String) -> PanelContainer:
	var p := PanelContainer.new()
	p.custom_minimum_size = Vector2(300, 0)
	p.mouse_filter = Control.MOUSE_FILTER_STOP
	p.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	var v := VBoxContainer.new(); v.mouse_filter = Control.MOUSE_FILTER_IGNORE; p.add_child(v)
	var h := HBoxContainer.new(); h.mouse_filter = Control.MOUSE_FILTER_IGNORE; v.add_child(h)
	h.add_child(Ink.label(id, 20, "type", Ink.INK))
	if GameState.has_flag(StringName("verified_" + id)):
		var ok := Ink.label("   ✓ " + _ui["verified"], 13, "bold", Ink.RED)
		h.add_child(ok)
	var l := Ink.label(text, 14, "body", Ink.INK)
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.custom_minimum_size = Vector2(270, 0)
	v.add_child(l)
	p.gui_input.connect(func(e: InputEvent):
		if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
			pick_claim(id))
	p.mouse_entered.connect(func(): _hover(p, true))
	p.mouse_exited.connect(func(): _hover(p, false))
	return p

func _bill_row(i: int, r: Dictionary) -> PanelContainer:
	var p := PanelContainer.new()
	p.mouse_filter = Control.MOUSE_FILTER_STOP
	p.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	var h := HBoxContainer.new(); h.mouse_filter = Control.MOUSE_FILTER_IGNORE
	h.add_theme_constant_override("separation", 18)
	p.add_child(h)
	for part in [[str(r["d"]), 58], [str(r["t"]), 52], [str(r[GameState.lang] if r.has(GameState.lang) else r["en"]), 330], [str(r["m"]), 50]]:
		var l := Ink.label(part[0], 16, "body", Ink.INK)
		l.custom_minimum_size = Vector2(part[1], 0)
		l.clip_text = true
		h.add_child(l)
	p.gui_input.connect(func(e: InputEvent):
		if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
			pick_row(i))
	p.mouse_entered.connect(func(): _hover(p, true))
	p.mouse_exited.connect(func(): _hover(p, false))
	return p

# ------------------------------------------------------------------ state
func _hover(p: PanelContainer, on: bool) -> void:
	p.set_meta("hover", on)
	_paint()
	if on:
		game.call("play_sfx", "hover", -16.0)

func pick_claim(id: String) -> void:
	if _busy:
		return
	_claim = "" if _claim == id else id
	game.call("play_sfx", "paper", -12.0)
	_refresh()

func pick_row(i: int) -> void:
	if _busy:
		return
	_row = -1 if _row == i else i
	game.call("play_sfx", "type", -6.0)
	_refresh()

func _refresh() -> void:
	if _claim == "":
		_guide.text = "▸ " + _ui["pick_claim"]
	elif _row < 0:
		_guide.text = "▸ " + _ui["pick_row"]
	else:
		_guide.text = "▸ %s  ×  %s %s" % [_claim, bill["rows"][_row]["d"], bill["rows"][_row]["t"]]
	_check.disabled = _claim == "" or _row < 0 or _busy
	_close.disabled = _busy
	_paint()

func _paint() -> void:
	for id in _cards:
		var p: PanelContainer = _cards[id]
		var sel: bool = id == _claim
		var hov: bool = p.get_meta("hover", false)
		var bg := Ink.PAPER if not hov else Color(1, 0.98, 0.93)
		p.add_theme_stylebox_override("panel", _box(bg, Ink.RED if sel else Color(Ink.INK, 0.0), 6 if sel else 0, 12))
	for i in _rows.size():
		var p: PanelContainer = _rows[i]
		var sel := i == _row
		var hov: bool = p.get_meta("hover", false)
		var bg := Color(Ink.RED, 0.16) if sel else (Color(Ink.INK, 0.08) if hov else Color(0, 0, 0, 0))
		var s := _box(bg, Ink.RED if sel else Color(0, 0, 0, 0), 3 if sel else 0, 5)
		s.border_width_top = 0; s.border_width_bottom = 0; s.border_width_right = 0
		p.add_theme_stylebox_override("panel", s)

# ------------------------------------------------------------------ check
func _on_check() -> void:
	if _busy or _claim == "" or _row < 0:
		return
	_busy = true
	_refresh()
	game.call("play_sfx", "deck_button", -4.0)
	var field := str(bill["rows"][_row].get("field", ""))
	var solve: Dictionary = bill["solve"]
	var side: Dictionary = bill["side"]
	if field == solve["field"] and _claim == solve["claim"]:
		await game.call("run", solve["do"])
		GameState.set_flag(StringName(solve["flag"]))
		await game.call("run", [{"verify": solve["verify"]}])
		await get_tree().create_timer(1.2, false).timeout
		_done = true
		return
	if field == side["field"] and not GameState.has_flag(StringName(side["flag"])):
		GameState.set_flag(StringName(side["flag"]))
		await game.call("run", side["do"])
	else:
		await game.call("run", [bill["wrong"]])
	_row = -1
	_busy = false
	_refresh()

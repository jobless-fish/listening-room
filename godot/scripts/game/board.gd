extends Control
## The case board (the field notebook): the objective on a taped note, evidence photos pinned round the claim
## index cards, red string from each piece of evidence to the claims it holds up, open questions on torn scraps.
## Layout comes from data["board"] (tools/board_content.py); the pictures from art/board/make_board.py.

const DIR := "res://assets/board/"

var game: Node
var _cfg: Dictionary
var _cards := {}          # ev id -> Control
var _claims := {}         # claim id -> Control
var _strings: Control
var _note_text: RichTextLabel
var _tip: PanelContainer
var _tip_text: Label
var _q_box: Control
var _buttons := {}
## the notebook's other pages (people, record, material) and the tabs that switch to them
const PAGES := preload("res://scripts/game/notebook_pages.gd")
var pages: Control
var _tabs := {}
var tab := "board"
var _pin_tex: Texture2D

func setup(g: Node) -> void:
	game = g
	_cfg = game.data.get("board", {})
	size = Vector2(1056, 792)
	mouse_filter = Control.MOUSE_FILTER_STOP
	_pin_tex = load(DIR + "pin.png")
	var bg := TextureRect.new()
	bg.texture = load(DIR + "board_bg.png")
	bg.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	bg.size = size
	bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(bg)
	# the objective note, taped top-left
	var note := TextureRect.new()
	note.texture = load(DIR + "note.png")
	note.position = Vector2(_cfg["note"][0], _cfg["note"][1])
	note.scale = Vector2(0.5, 0.5)
	note.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(note)
	_note_text = RichTextLabel.new()
	_note_text.bbcode_enabled = true
	_note_text.position = Vector2(30, 30)
	_note_text.size = Vector2(550, 290)
	_note_text.scroll_active = false
	_note_text.add_theme_font_override("normal_font", Ink.font("type"))
	_note_text.add_theme_font_override("bold_font", Ink.font("bold"))
	_note_text.add_theme_font_size_override("normal_font_size", 25)
	_note_text.add_theme_font_size_override("bold_font_size", 25)
	_note_text.add_theme_color_override("default_color", Ink.INK)
	_note_text.mouse_filter = Control.MOUSE_FILTER_IGNORE
	note.add_child(_note_text)
	# claim cards
	for cid in _cfg["claims"]:
		var c := _claim_card(String(cid))
		_claims[cid] = c
		add_child(c)
	# evidence photos
	for eid in _cfg["cards"]:
		var c := _photo_card(String(eid), _cfg["cards"][eid])
		_cards[eid] = c
		add_child(c)
	# string and pins over everything pinned
	_strings = Control.new()
	_strings.size = size
	_strings.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_strings.draw.connect(_draw_strings)
	add_child(_strings)
	_q_box = Control.new()
	_q_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_q_box)
	# buttons, bottom right
	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 8)
	row.position = Vector2(620, 748)
	row.size = Vector2(420, 34)
	row.alignment = BoxContainer.ALIGNMENT_END
	add_child(row)
	# MENU opens the Esc menu (save, settings, main menu); the language is never changed during play
	var to_menu := func():
		game.toggle_notebook()
		game.open_pause()
	for spec in [["hint", game._on_hint], ["menu", to_menu], ["close", game.toggle_notebook]]:
		var b := Button.new()
		b.add_theme_font_override("font", Ink.font("bold"))
		b.add_theme_font_size_override("font_size", 15)
		b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.85)))
		b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
		b.add_theme_stylebox_override("pressed", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
		for st in ["normal", "hover", "pressed"]:
			(b.get_theme_stylebox(st) as StyleBoxFlat).set_content_margin_all(8)
		b.add_theme_color_override("font_color", Ink.PAPER)
		b.pressed.connect(spec[1])
		row.add_child(b)
		_buttons[spec[0]] = b
	# the other pages, and their tabs bottom-left
	pages = PAGES.new()
	pages.visible = false
	add_child(pages)
	pages.setup(game)
	var tabs := HBoxContainer.new()
	tabs.add_theme_constant_override("separation", 6)
	tabs.position = Vector2(24, 748)
	add_child(tabs)
	for k in ["board", "people", "record", "material"]:
		var t := Button.new()
		t.toggle_mode = true
		t.add_theme_font_override("font", Ink.font("bold"))
		t.add_theme_font_size_override("font_size", 15)
		t.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.85)))
		t.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
		t.add_theme_stylebox_override("pressed", Ink.panel_style(Color(0.55, 0.06, 0.09, 0.95), Ink.PAPER))
		for st in ["normal", "hover", "pressed"]:
			(t.get_theme_stylebox(st) as StyleBoxFlat).set_content_margin_all(8)
		t.add_theme_color_override("font_color", Ink.PAPER)
		t.add_theme_color_override("font_pressed_color", Ink.PAPER)
		t.pressed.connect(show_tab.bind(k))
		tabs.add_child(t)
		_tabs[k] = t
	row.move_to_front()   # hint / language / menu / close stay on top of every page
	# hover tooltip
	_tip = PanelContainer.new()
	_tip.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.94), Ink.RED))
	_tip.visible = false
	_tip.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tip_text = Ink.label("", 15, "body", Ink.PAPER)
	_tip_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_tip_text.custom_minimum_size = Vector2(320, 0)
	_tip.add_child(_tip_text)
	add_child(_tip)

func _photo_card(eid: String, d: Dictionary) -> Control:
	var c := Control.new()
	c.size = Vector2(300, 340)
	c.pivot_offset = Vector2(150, 170)
	c.position = Vector2(d["pos"][0], d["pos"][1]) - c.pivot_offset * (1.0 - _cfg["card_k"])
	c.scale = Vector2.ONE * _cfg["card_k"]
	c.rotation_degrees = d["rot"]
	c.mouse_filter = Control.MOUSE_FILTER_STOP
	var t := TextureRect.new()
	t.texture = load(DIR + eid + ".png")
	t.mouse_filter = Control.MOUSE_FILTER_IGNORE
	c.add_child(t)
	var l := Ink.label("", 23, "type", Ink.INK)
	l.position = Vector2(22, 264)
	l.size = Vector2(256, 66)
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	l.name = "cap"
	c.add_child(l)
	c.mouse_entered.connect(_hover.bind(c, eid, true))
	c.mouse_exited.connect(_hover.bind(c, eid, false))
	return c

func _claim_card(cid: String) -> Control:
	var c := Control.new()
	c.size = Vector2(476, 266)
	c.position = Vector2(_cfg["claims"][cid][0], _cfg["claims"][cid][1])
	c.scale = Vector2.ONE * _cfg["claim_k"]
	c.rotation_degrees = [-1.5, 1.0, -0.8, 1.6][_cfg["claims"].keys().find(cid) % 4]
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var t := TextureRect.new()
	t.texture = load(DIR + "claim_card.png")
	t.mouse_filter = Control.MOUSE_FILTER_IGNORE
	c.add_child(t)
	var idl := Ink.label(cid, 34, "bold", Ink.RED)
	idl.position = Vector2(22, 8)
	c.add_child(idl)
	var tx := Ink.label("", 25, "type", Ink.INK)
	tx.name = "text"
	tx.position = Vector2(22, 60)
	tx.size = Vector2(432, 196)
	tx.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	c.add_child(tx)
	var st := Ink.label("", 34, "bold", Ink.RED)
	st.name = "stamp"
	st.position = Vector2(236, 196)
	st.rotation_degrees = -7
	c.add_child(st)
	return c

func _hover(c: Control, eid: String, on: bool) -> void:
	var k: float = _cfg["card_k"] * (1.18 if on else 1.0)
	create_tween().tween_property(c, "scale", Vector2.ONE * k, 0.12)
	c.z_index = 2 if on else 0
	_tip.visible = on
	if on:
		var ev: Array = game.data["evidence"].get(eid, [eid, eid])
		_tip_text.text = ev[1] if GameState.lang == "ko" else ev[0]
		_tip.reset_size()
		var p := c.position + c.pivot_offset
		var y := p.y + 90.0 if p.y < 300 else p.y - 90.0 - _tip.size.y
		_tip.position = Vector2(clampf(p.x - _tip.size.x / 2, 10, 1046 - _tip.size.x), y)
	game.play_sfx("paper", -16.0)

func _pin_of(c: Control, local: Vector2) -> Vector2:
	return c.get_transform() * local

func _draw_strings() -> void:
	var red := Ink.RED
	for eid in _cards:
		var c: Control = _cards[eid]
		if not c.visible:
			continue
		var a := _pin_of(c, Vector2(150, 20))
		for cid in _cfg["cards"][eid]["links"]:
			if not _claims.has(cid) or not _claims[cid].visible:
				continue
			var below: bool = _cfg["cards"][eid]["pos"][1] > _cfg["claims"][cid][1]
			var b := _pin_of(_claims[cid], Vector2(238, 246) if below else Vector2(238, 24))
			var pts := PackedVector2Array()
			var sag := a.distance_to(b) * 0.08
			var mid := (a + b) / 2 + Vector2(0, sag)
			for i in 25:
				var t := i / 24.0
				pts.append(a.lerp(mid, t).lerp(mid.lerp(b, t), t))
			var sh := PackedVector2Array()
			for p in pts:
				sh.append(p + Vector2(2, 4))
			_strings.draw_polyline(sh, Color(0, 0, 0, 0.45), 2.6, true)
			_strings.draw_polyline(pts, red, 2.0, true)
	var pins: Array = []
	for c in _cards.values():
		if c.visible:
			pins.append(_pin_of(c, Vector2(150, 20)))
	for c in _claims.values():
		if c.visible:
			pins.append(_pin_of(c, Vector2(238, 24)))
			pins.append(_pin_of(c, Vector2(238, 246)))
	for p in pins:
		_strings.draw_texture_rect(_pin_tex, Rect2(p - Vector2(16, 16), Vector2(32, 32)), false)

func show_tab(k: String) -> void:
	tab = k
	for t in _tabs:
		_tabs[t].set_pressed_no_signal(t == k)
	pages.show_page(k)
	game.play_sfx("paper", -12.0)

func refresh() -> void:
	var ko := GameState.lang == "ko"
	var names := {"board": ["보드", "BOARD"], "people": ["인물", "PEOPLE"], "record": ["기록", "RECORD"], "material": ["자료", "MATERIAL"]}
	for t in _tabs:
		_tabs[t].text = names[t][0 if ko else 1]
		_tabs[t].set_pressed_no_signal(t == tab)
	if pages and pages.visible:
		pages.refresh()
	# objective + hints
	var s := "[b]%s[/b]\n" % ("취재 수첩 · 목표" if ko else "FIELD NOTES · NOW")
	var o: String = GameState.objective
	if o != "":
		var od: Dictionary = game.data["objectives"][o]
		s += Ink.t(od) + "\n"
		var hl: int = GameState.hint_level.get(o, 0)
		for i in hl:
			var hpair: Array = od["hints"][i]
			s += "[color=#8a1f1f]· %s[/color]\n" % (Ink.keep_words(hpair[1]) if ko else hpair[0])
	else:
		s += "—"
	_note_text.text = s
	# evidence
	for eid in _cards:
		var c: Control = _cards[eid]
		c.visible = GameState.evidence.has(eid) or GameState.evidence.has(StringName(eid))
		var d: Dictionary = _cfg["cards"][eid]
		(c.get_node("cap") as Label).text = Ink.keep_words(d["ko"]) if ko else d["en"]
	# claims
	var held := {}
	for cl in GameState.claims:
		held[str(cl[0])] = cl
	for cid in _claims:
		var c: Control = _claims[cid]
		c.visible = held.has(cid)
		if c.visible:
			var cl: Array = held[cid]
			(c.get_node("text") as Label).text = Ink.keep_words(cl[2]) if ko else cl[1]
			var stamp := ""
			if GameState.has_flag(StringName("refuted_" + cid)):
				stamp = "✗ 사실 아님" if ko else "✗ FALSE"
			elif GameState.has_flag(StringName("verified_" + cid)):
				stamp = "✓ 확인" if ko else "✓ VERIFIED"
			(c.get_node("stamp") as Label).text = stamp
	# questions on scraps
	for ch in _q_box.get_children():
		ch.queue_free()
	var qs: Array = GameState.claims.filter(func(c): return str(c[0]).begins_with("Q"))
	for i in qs.size():
		var sc := TextureRect.new()
		sc.texture = load(DIR + "question_scrap.png")
		sc.scale = Vector2(0.48, 0.48)
		sc.position = Vector2(14 + (i % 3) * 200, _cfg["questions_y"] + (i / 3) * 70)
		sc.rotation_degrees = [-2.0, 1.5, -1.0][i % 3]
		sc.mouse_filter = Control.MOUSE_FILTER_IGNORE
		var l := Ink.label("?  " + str(qs[i][2] if ko else qs[i][1]), 24, "type", Ink.INK)
		l.position = Vector2(40, 12)
		l.size = Vector2(340, 116)
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		l.add_theme_constant_override("line_spacing", -2)
		sc.add_child(l)
		_q_box.add_child(sc)
	_buttons["hint"].text = "힌트" if ko else "HINT"
	_buttons["menu"].text = "메뉴  [Esc]" if ko else "MENU  [Esc]"
	_buttons["close"].text = "닫기  [N]" if ko else "CLOSE  [N]"
	_tip.visible = false
	_strings.queue_redraw()

extends Control
## The notebook's other pages, over the case board:
##   people   - who is who: the family tree and the people round it, each card filled in as the case goes on
##   record   - every line heard so far, by chapter, times picked out in red (nothing has to be remembered)
##   material - the papers and tapes seen so far; click one to read or hear it again
## People come from data["people"]: {id, x, y, en, ko, role_en, role_ko, if:[cond, ...], notes:[{if, en, ko}]}
## and data["people_links"]: [[a, b, "married" | "child" | "next" | "kin"], ...].

var game: Node
var page := ""
var _sheet: PanelContainer
var _body: Control
var _tree: Control
var _cards := {}             # person id -> PanelContainer
var _log: RichTextLabel
var _list: VBoxContainer
var _title: Label

const SHEET := Rect2(28, 24, 1000, 712)
const CARD := Vector2(214, 92)
const TIME_RE := "(\\d{1,2}:\\d{2}|\\d{1,2}시(?: \\d{1,2}분| 반)?|\\d{1,2}\\s?(?:a\\.m\\.|p\\.m\\.))"

func setup(g: Node) -> void:
	game = g
	size = Vector2(1056, 792)
	mouse_filter = Control.MOUSE_FILTER_STOP
	var shade := ColorRect.new()
	shade.color = Color(0.03, 0.028, 0.025, 0.9)
	shade.size = size
	shade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(shade)
	_sheet = PanelContainer.new()
	_sheet.position = SHEET.position
	_sheet.size = SHEET.size
	var st := Ink.panel_style(Color(0.93, 0.905, 0.84, 1.0), Color(0, 0, 0, 0))
	st.set_content_margin_all(22)
	st.shadow_color = Color(0, 0, 0, 0.5); st.shadow_size = 14; st.shadow_offset = Vector2(4, 8)
	_sheet.add_theme_stylebox_override("panel", st)
	_sheet.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_sheet)
	_body = Control.new()
	_body.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_sheet.add_child(_body)
	_title = Ink.label("", 15, "bold", Ink.RED)
	_title.position = SHEET.position + Vector2(22, -2)
	_title.visible = false
	GameState.heard_added.connect(func(): if visible and page == "record": _fill_record())

func show_page(p: String) -> void:
	page = p
	visible = p != "" and p != "board"
	for c in _body.get_children():
		c.queue_free()
	_cards.clear()
	_tree = null
	_log = null
	_list = null
	if not visible:
		return
	match p:
		"people": _build_people()
		"record": _build_record()
		"material": _build_material()

func refresh() -> void:
	if visible:
		show_page(page)

func _ko() -> bool:
	return GameState.lang == "ko"

func _any(conds: Array) -> bool:
	if conds.is_empty():
		return true
	for c in conds:
		if GameState.check(str(c)):
			return true
	return false

func _head(text: String, sub: String) -> void:
	var h := Ink.label(text, 22, "bold", Ink.INK)
	h.position = Vector2(0, 0)
	_body.add_child(h)
	var s := Ink.label(sub, 14, "body", Color(Ink.INK, 0.55))
	s.position = Vector2(0, 32)
	s.size = Vector2(SHEET.size.x - 44, 20)
	s.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_body.add_child(s)

# ------------------------------------------------------------------ people
func _build_people() -> void:
	var ko := _ko()
	_head("인물" if ko else "WHO'S WHO", "만난 사람, 이름이 나온 사람이 여기 채워진다. 카드에 마우스를 올리면 지금까지 알아낸 것." if ko else "Everyone met or named so far. Point at a card for what is known about them.")
	_tree = Control.new()
	_tree.position = Vector2(0, 0)
	_tree.size = SHEET.size - Vector2(44, 44)
	_tree.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_tree.draw.connect(_draw_links)
	_body.add_child(_tree)
	for sec in game.data.get("people_sections", []):
		var l := Ink.label(str(sec["ko"] if ko else sec["en"]), 13, "bold", Color(Ink.INK, 0.5))
		l.position = Vector2(sec["x"], sec["y"])
		_tree.add_child(l)
	for p in game.data.get("people", []):
		if not _any(p.get("if", [])):
			continue
		var c := _person_card(p)
		_cards[p["id"]] = c
		_tree.add_child(c)
	_tree.queue_redraw()

func _person_card(p: Dictionary) -> PanelContainer:
	var ko := _ko()
	var c := PanelContainer.new()
	var me: bool = p["id"] == "me"
	var dead: bool = p.get("dead", false)
	c.add_theme_stylebox_override("panel", Ink.panel_style(Color(1, 0.985, 0.94, 1) if not me else Color(0.12, 0.11, 0.1, 1), Color(Ink.RED, 0.8) if dead else Color(Ink.INK, 0.45)))
	c.position = Vector2(p["x"], p["y"]) - CARD / 2.0
	c.custom_minimum_size = CARD
	c.size = CARD
	c.mouse_filter = Control.MOUSE_FILTER_STOP
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 1)
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	c.add_child(v)
	var col := Ink.PAPER if me else Ink.INK
	var name := Ink.label(str(p["ko"] if ko else p["en"]), 16, "bold", Ink.RED if dead else col)
	name.mouse_filter = Control.MOUSE_FILTER_IGNORE
	v.add_child(name)
	var role := Ink.label(str(p["role_ko"] if ko else p["role_en"]), 13, "body", Color(col, 0.75))
	role.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	role.custom_minimum_size = Vector2(CARD.x - 16, 0)
	role.mouse_filter = Control.MOUSE_FILTER_IGNORE
	v.add_child(role)
	var known := _notes(p)
	if not known.is_empty():
		var n := Ink.label(("알아낸 것 %d" if ko else "%d noted") % known.size(), 12, "bold", Color(Ink.RED, 0.85))
		n.mouse_filter = Control.MOUSE_FILTER_IGNORE
		n.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		v.add_child(n)
	c.tooltip_text = ""
	c.mouse_entered.connect(_show_notes.bind(c, p))
	c.mouse_exited.connect(_hide_notes)
	return c

func _notes(p: Dictionary) -> Array:
	var out: Array = []
	for n in p.get("notes", []):
		if GameState.check(str(n.get("if", ""))):
			out.append(str(n["ko"] if _ko() else n["en"]))
	return out

var _tip: PanelContainer
func _show_notes(c: Control, p: Dictionary) -> void:
	_hide_notes()
	var known := _notes(p)
	if known.is_empty():
		return
	_tip = PanelContainer.new()
	_tip.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.96), Ink.RED))
	_tip.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var l := Ink.label("· " + "\n· ".join(PackedStringArray(known)), 15, "ko" if _ko() else "body", Ink.PAPER)
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.custom_minimum_size = Vector2(340, 0)
	_tip.add_child(l)
	add_child(_tip)
	var at := c.get_global_rect()
	_tip.reset_size()
	var pos := Vector2(at.end.x + 8, at.position.y)
	if pos.x + 360 > size.x:
		pos.x = at.position.x - 368
	_tip.position = pos.clamp(Vector2(8, 8), size - Vector2(370, 40))

func _hide_notes() -> void:
	if _tip:
		_tip.queue_free()
		_tip = null

func _draw_links() -> void:
	var ink := Color(Ink.INK, 0.55)
	for link in game.data.get("people_links", []):
		var a: String = link[0]
		var b: String = link[1]
		if not (_cards.has(a) and _cards.has(b)):
			continue
		var ra: Rect2 = Rect2(_cards[a].position, CARD)
		var rb: Rect2 = Rect2(_cards[b].position, CARD)
		match str(link[2]):
			"married":   # double line between the two
				var y := ra.get_center().y
				var x0 := minf(ra.end.x, rb.end.x)
				var x1 := maxf(ra.position.x, rb.position.x)
				_tree.draw_line(Vector2(x0, y - 3), Vector2(x1, y - 3), ink, 2.0)
				_tree.draw_line(Vector2(x0, y + 3), Vector2(x1, y + 3), ink, 2.0)
			"child":     # elbow from the parent's foot down to the child's head
				var top := Vector2(ra.get_center().x, ra.end.y)
				var bot := Vector2(rb.get_center().x, rb.position.y)
				var mid := (top.y + bot.y) / 2.0
				_tree.draw_polyline(PackedVector2Array([top, Vector2(top.x, mid), Vector2(bot.x, mid), bot]), ink, 2.0)
			"next":      # who took the case up after whom
				var p0 := Vector2(ra.end.x + 4, ra.get_center().y)
				var p1 := Vector2(rb.position.x - 6, rb.get_center().y)
				_tree.draw_line(p0, p1, Color(Ink.RED, 0.7), 2.0)
				_tree.draw_colored_polygon(PackedVector2Array([p1, p1 + Vector2(-9, -5), p1 + Vector2(-9, 5)]), Color(Ink.RED, 0.7))
			_:           # kin: a dotted line
				var p0 := ra.get_center()
				var p1 := rb.get_center()
				var n := int(p0.distance_to(p1) / 10.0)
				for i in n:
					if i % 2 == 0:
						_tree.draw_line(p0.lerp(p1, float(i) / n), p0.lerp(p1, float(i + 1) / n), ink, 1.5)

# ------------------------------------------------------------------ record
func _build_record() -> void:
	var ko := _ko()
	_head("기록" if ko else "THE RECORD", "지금까지 들은 말과 본 것, 들은 순서대로. 시각은 빨간색." if ko else "Everything heard and seen so far, in order. Times in red.")
	var scroll := ScrollContainer.new()
	scroll.position = Vector2(0, 62)
	scroll.size = SHEET.size - Vector2(44, 44 + 62)
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	_body.add_child(scroll)
	_log = RichTextLabel.new()
	_log.bbcode_enabled = true
	_log.fit_content = true
	_log.scroll_active = false
	_log.custom_minimum_size = Vector2(scroll.size.x - 18, 0)
	_log.add_theme_font_override("normal_font", Ink.font("ko" if ko else "body"))
	_log.add_theme_font_override("bold_font", Ink.font("bold"))
	_log.add_theme_font_size_override("normal_font_size", 16)
	_log.add_theme_font_size_override("bold_font_size", 16)
	_log.add_theme_color_override("default_color", Ink.INK)
	_log.add_theme_constant_override("line_separation", 3)
	scroll.add_child(_log)
	_fill_record()
	# newest at the bottom: open there
	await get_tree().process_frame
	await get_tree().process_frame
	if is_instance_valid(scroll):
		scroll.scroll_vertical = int(scroll.get_v_scroll_bar().max_value)

func _fill_record() -> void:
	if _log == null:
		return
	var ko := _ko()
	var re := RegEx.new()
	re.compile(TIME_RE)
	var names: Dictionary = game.data.get("chapter_names", {})
	var out := ""
	var ch := -1
	for h in GameState.heard:
		if int(h["ch"]) != ch:
			ch = int(h["ch"])
			var nm: Array = names.get(str(ch), ["", ""])
			out += "\n[b][color=#8a1f1f]%s[/color][/b]\n" % str(nm[1] if ko else nm[0])
		var who: String = h["who"]
		var name := ""
		if ko:
			name = str(Subs.WHO_KO.get(who, ""))
		else:
			name = str(Subs.WHO.get(who, ""))
		var text := str(h["ko"] if ko else h["en"]).replace("[", "⟦").replace("]", "⟧")
		text = text.replace("⟦censor⟧", "").replace("⟦/censor⟧", "")
		text = re.sub(text, "[color=#b0151d]$1[/color]", true)
		text = text.replace("⟦", "[lb]").replace("⟧", "[rb]")
		var col := "#3a3632" if who == "look" else "#14110e"
		if name != "":
			out += "[color=%s][b]%s[/b]  %s[/color]\n" % [col, name, text]
		elif who == "look":
			out += "[color=%s][i]%s[/i][/color]\n" % [col, text]
		else:
			out += "[color=%s]%s[/color]\n" % [col, text]
	if out == "":
		out = "—"
	_log.text = out.strip_edges()

# ------------------------------------------------------------------ material
func _build_material() -> void:
	var ko := _ko()
	_head("자료" if ko else "MATERIAL", "지금까지 본 서류와 들은 테이프. 누르면 다시 보거나 다시 듣는다." if ko else "The papers and tapes so far. Click one to read or hear it again.")
	var scroll := ScrollContainer.new()
	scroll.position = Vector2(0, 62)
	scroll.size = SHEET.size - Vector2(44, 44 + 62)
	_body.add_child(scroll)
	_list = VBoxContainer.new()
	_list.add_theme_constant_override("separation", 6)
	_list.custom_minimum_size = Vector2(scroll.size.x - 18, 0)
	scroll.add_child(_list)
	var groups := [["paper", "서류", "PAPERS"], ["doc", "쪽지와 메모", "NOTES"], ["tape", "테이프", "TAPES"]]
	var any := false
	for g in groups:
		var items: Array = GameState.material.filter(func(m): return m["kind"] == g[0])
		if items.is_empty():
			continue
		any = true
		var h := Ink.label(g[1] if ko else g[2], 14, "bold", Color(Ink.INK, 0.5))
		_list.add_child(h)
		for m in items:
			var b := Button.new()
			b.text = ("▶  " if m["kind"] == "tape" else "▤  ") + Ink.keep_words(str(m["ko"] if ko and str(m["ko"]) != "" else m["en"]))
			b.alignment = HORIZONTAL_ALIGNMENT_LEFT
			b.add_theme_font_override("font", Ink.font("ko" if ko else "body"))
			b.add_theme_font_size_override("font_size", 16)
			b.add_theme_stylebox_override("normal", Ink.panel_style(Color(1, 0.985, 0.94, 1), Color(Ink.INK, 0.3)))
			b.add_theme_stylebox_override("hover", Ink.panel_style(Color(1, 1, 0.97, 1), Ink.RED))
			b.add_theme_stylebox_override("pressed", Ink.panel_style(Color(1, 1, 0.97, 1), Ink.RED))
			for st in ["normal", "hover", "pressed"]:
				(b.get_theme_stylebox(st) as StyleBoxFlat).set_content_margin_all(8)
			b.add_theme_color_override("font_color", Ink.INK)
			b.add_theme_color_override("font_hover_color", Ink.RED)
			b.pressed.connect(func(): game.review_material(m))
			_list.add_child(b)
	if not any:
		_list.add_child(Ink.label("—", 16, "body", Ink.INK))

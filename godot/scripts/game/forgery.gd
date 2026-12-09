extends Control
## P6 (3.2): the forged record. Three papers on the desk under a magnifier.
## Pick two lines that can't both be true -> LINK. Pick one odd thing -> INSPECT. Three anomalies solve it.

const DOC := preload("res://scripts/game/doc_view.gd")
const LENS := preload("res://scripts/game/lens.gd")
const BASE := Vector2(1056, 792)

var game: Node
var puzzle: Dictionary
var autopilot := false

var _ui: Dictionary
var _meta: Dictionary
var _views: Array = []
var _lens: TextureRect
var _sel: Array = []          # "doc:field"
var _found: Array = []        # anomaly ids
var _found_fields: Array = []
var _slots: Array[Label] = []
var _list: VBoxContainer
var _count: Label
var _guide: Label
var _link: Button
var _inspect: Button
var _clear: Button
var _close: Button
var _hover_lbl: Label
var _trans: Control          # Korean reading copy of the three papers, over the desk
var _trans_btn: Button
var _hint_i := 0
var _wrong_i := 0
var _busy := false
var _done := false

func _ko() -> bool: return GameState.lang == "ko"
func _l(pair: Array) -> String: return str(pair[1] if _ko() else pair[0])

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_ui = puzzle["ui"][GameState.lang]
	_meta = JSON.parse_string(FileAccess.get_file_as_string("res://data/docs3.json"))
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

func _build() -> void:
	var shade := ColorRect.new(); shade.color = Color(Ink.INK, 0.94); shade.size = BASE; add_child(shade)
	var title := Ink.label(_ui["title"], 13, "bold", Ink.RED); title.position = Vector2(30, 14); add_child(title)
	var sub := Ink.label(_ui["sub"], 14, "body", Color(Ink.PAPER, 0.75)); sub.position = Vector2(30, 34); add_child(sub)
	var lay := [["d_forged", Vector2(26, 78), 0.52], ["d_genuine", Vector2(374, 78), 0.52], ["d_clinic_closing", Vector2(724, 96), 0.58]]
	var names: Dictionary = {}
	for d in puzzle["docs"]:
		names[d["id"]] = d["ko"] if _ko() else d["en"]
	for L in lay:
		var v := Control.new(); v.set_script(DOC)
		v.call("setup", L[0], _meta, L[2], "fields")
		v.position = L[1]
		v.connect("field_clicked", _on_field)
		v.connect("field_hovered", _on_hover)
		add_child(v)
		_views.append(v)
		var cap := Ink.label(names.get(L[0], L[0]), 12, "bold", Color(Ink.PAPER, 0.55))
		cap.position = L[1] + Vector2(0, -18); add_child(cap)
	# what the pointer is over, in the player's language (the papers themselves are English)
	_hover_lbl = Ink.label("", 14, "body", Color(Ink.PAPER, 0.85)); _hover_lbl.position = Vector2(30, 508); _hover_lbl.size = Vector2(1000, 22)
	_hover_lbl.clip_text = true; add_child(_hover_lbl)
	if _ko() and puzzle.has("translations"):
		_build_translation(lay)
	# bottom: the two slots, buttons, found list
	var y0 := 536.0
	for i in 2:
		var s := Ink.label("", 16, "body", Ink.PAPER)
		s.position = Vector2(30, y0 + i * 32); s.size = Vector2(560, 28); s.clip_text = true
		add_child(s); _slots.append(s)
	_link = _button(_ui["link"], true); _link.position = Vector2(30, y0 + 74); _link.pressed.connect(_on_link); add_child(_link)
	_inspect = _button(_ui["inspect"], true); _inspect.position = Vector2(182, y0 + 74); _inspect.pressed.connect(_on_inspect); add_child(_inspect)
	_clear = _button(_ui["clear"], false); _clear.position = Vector2(334, y0 + 74); _clear.pressed.connect(func(): _sel.clear(); _refresh()); add_child(_clear)
	var hint := _button(_ui["hint"], false); hint.position = Vector2(486, y0 + 74); hint.pressed.connect(_on_hint); add_child(hint)
	_guide = Ink.label("", 14, "body", Color(Ink.PAPER, 0.7)); _guide.position = Vector2(30, y0 + 126); _guide.size = Vector2(620, 60)
	_guide.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; add_child(_guide)
	var fh := Ink.label(_ui["found"], 12, "bold", Color(Ink.PAPER, 0.5)); fh.position = Vector2(690, y0 - 4); add_child(fh)
	_count = Ink.label("", 22, "type", Ink.RED); _count.position = Vector2(960, y0 - 12); add_child(_count)
	_list = VBoxContainer.new(); _list.position = Vector2(690, y0 + 22); _list.add_theme_constant_override("separation", 8); add_child(_list)
	_close = _button(_ui["close"], false); _close.position = Vector2(886, 740); _close.pressed.connect(func():
		if not _busy: _done = true)
	add_child(_close)
	_lens = TextureRect.new(); _lens.set_script(LENS); add_child(_lens)

func _process(_d: float) -> void:
	if _lens:
		if _trans != null and _trans.visible:
			_lens.visible = false
		else:
			_lens.call("follow", _views, get_global_mouse_position())

## A dark sheet over each paper with its Korean text; toggled by the 번역 button (the papers stay English).
func _build_translation(lay: Array) -> void:
	_trans = Control.new(); _trans.size = Vector2(BASE.x, 505); _trans.visible = false   # the desk only; the buttons stay live
	_trans.mouse_filter = Control.MOUSE_FILTER_STOP
	_trans.gui_input.connect(func(e):
		if e is InputEventMouseButton and e.pressed: _toggle_translation())
	for L in lay:
		var v: Control = null
		for vv in _views:
			if vv.doc_id == L[0]: v = vv
		var pnl := PanelContainer.new()
		pnl.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.06, 0.055, 0.05, 0.95), Color(Ink.PAPER, 0.4)))
		pnl.position = L[1]; pnl.custom_minimum_size = v.size if v else Vector2(330, 420)
		pnl.mouse_filter = Control.MOUSE_FILTER_IGNORE
		var t := Ink.label(Ink.keep_words(str(puzzle["translations"].get(L[0], ""))), 14, "body", Ink.PAPER)
		t.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		t.custom_minimum_size = Vector2(pnl.custom_minimum_size.x - 20, 0)
		t.mouse_filter = Control.MOUSE_FILTER_IGNORE
		pnl.add_child(t); _trans.add_child(pnl)
	add_child(_trans)
	_trans_btn = _button("번역 보기", false); _trans_btn.position = Vector2(886, 18)
	_trans_btn.pressed.connect(_toggle_translation); add_child(_trans_btn)

func _toggle_translation() -> void:
	if _trans == null:
		return
	_trans.visible = not _trans.visible
	_trans_btn.text = "원문 보기" if _trans.visible else "번역 보기"
	game.call("play_sfx", "paper", -12.0)

func _on_hover(doc_id: String, field: String) -> void:
	_hover_lbl.text = "" if field == "" else "▸ " + _label_of(doc_id + ":" + field)

# ------------------------------------------------------------------ picking
func _on_field(doc_id: String, field: String) -> void:
	if _busy:
		return
	var key := doc_id + ":" + field
	game.call("play_sfx", "paper", -12.0)
	if key in _sel:
		_sel.erase(key)
	elif _sel.size() < 2:
		_sel.append(key)
	else:
		_sel[1] = key
	_refresh()

## for the autopilot / tests
func pick(key: String) -> void:
	var p := key.split(":")
	_on_field(p[0], p[1])

func _label_of(key: String) -> String:
	var f: Dictionary = puzzle["fields"]
	return _l(f[key]) if f.has(key) else key

func _refresh() -> void:
	for i in 2:
		var txt: String = _ui["slot_a"] if i == 0 else _ui["slot_b"]
		var col := Color(Ink.PAPER, 0.35)
		if i < _sel.size():
			txt = ("A  " if i == 0 else "B  ") + _label_of(_sel[i]); col = Ink.PAPER
		_slots[i].text = txt
		_slots[i].add_theme_color_override("font_color", col)
	_link.disabled = _busy or _sel.size() != 2
	_inspect.disabled = _busy or _sel.size() != 1
	_clear.disabled = _busy or _sel.is_empty()
	_close.disabled = _busy
	_count.text = _ui["of"] % [_found.size(), int(puzzle["need"])]
	for v in _views:
		var sel: Array = []; var fnd: Array = []
		for k in _sel:
			if k.begins_with(v.doc_id + ":"): sel.append(k.split(":")[1])
		for k in _found_fields:
			if k.begins_with(v.doc_id + ":"): fnd.append(k.split(":")[1])
		v.selected = sel; v.found = fnd; v.queue_redraw()
	if _guide.text == "":
		_guide.text = "▸ " + _ui["lens"]

func _say(en: String, ko: String) -> void:
	await game.call("run", [{"say": {"who": "narr", "en": en, "ko": ko}}])

func _add_found(a: Dictionary, fields: Array) -> void:
	_found.append(a["id"])
	_found_fields.append_array(fields)
	var row := Ink.label("%s  %s" % [a["id"], a["short_ko"] if _ko() else a["short_en"]], 15, "body", Ink.PAPER)
	row.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; row.custom_minimum_size = Vector2(340, 0)
	_list.add_child(row)
	game.call("play_sfx", "deck_button", -2.0)

func _on_link() -> void:
	if _busy or _sel.size() != 2:
		return
	_busy = true; _refresh()
	var a: String = _sel[0]; var b: String = _sel[1]
	var hit: Dictionary = {}
	for l in puzzle["links"]:
		if (l["a"] == a and l["b"] == b) or (l["a"] == b and l["b"] == a):
			hit = l
	if not hit.is_empty():
		if hit["id"] in _found:
			_guide.text = "▸ " + ("이미 찾았다." if _ko() else "Already found.")
		else:
			_add_found(hit, [a, b])
			await _say(hit["en"], hit["ko"])
	elif a.split(":")[0] == b.split(":")[0]:
		_guide.text = "▸ " + _ui["same_doc"]
	else:
		var near: Dictionary = puzzle.get("near", {})
		var nk := a + "|" + b if near.has(a + "|" + b) else b + "|" + a
		if near.has(nk):
			await _say(near[nk][0], near[nk][1])
		else:
			var w: Array = puzzle["wrong"][_wrong_i % puzzle["wrong"].size()]; _wrong_i += 1
			await _say(w[0], w[1])
	_sel.clear()
	await _after()

func _on_inspect() -> void:
	if _busy or _sel.size() != 1:
		return
	_busy = true; _refresh()
	var a: String = _sel[0]
	var hit: Dictionary = {}
	for x in puzzle["inspect"]:
		if x["f"] == a: hit = x
	if not hit.is_empty() and not (hit["id"] in _found):
		_add_found(hit, [a])
		await _say(hit["en"], hit["ko"])
	elif not hit.is_empty():
		_guide.text = "▸ " + ("이미 찾았다." if _ko() else "Already found.")
	else:
		var w: Array = puzzle["inspect_wrong"][0]
		await _say(w[0], w[1])
	_sel.clear()
	await _after()

func _after() -> void:
	if _found.size() >= int(puzzle["need"]):
		_guide.text = "▸ " + _ui["done"]
		_refresh()
		await get_tree().create_timer(0.8, false).timeout
		await game.call("run", puzzle["solve"])
		_done = true
		return
	_busy = false
	_refresh()

## Hints run in order, general to explicit. A hint may name the anomaly it points at as a third element;
## once that anomaly is found the hint is skipped. Past the end, the last one still pointing at something
## unfound repeats.
func _on_hint() -> void:
	var hs: Array = puzzle["hints"]
	var pick := -1
	var i := _hint_i
	while i < hs.size():
		var c: Array = hs[i]
		if c.size() < 3 or not (str(c[2]) in _found):
			pick = i; break
		i += 1
	if pick >= 0:
		_hint_i = pick + 1
	else:
		for j in range(hs.size() - 1, -1, -1):
			var c: Array = hs[j]
			if c.size() >= 3 and not (str(c[2]) in _found):
				pick = j; break
		if pick < 0: pick = hs.size() - 1
	_guide.text = "▸ " + _l(hs[pick])
	game.call("play_sfx", "paper", -10.0)

func _button(text: String, accent: bool) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = Vector2(140, 38)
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

static func _box(bg: Color, border: Color) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg; s.border_color = border
	s.set_border_width_all(1); s.set_content_margin_all(8)
	return s

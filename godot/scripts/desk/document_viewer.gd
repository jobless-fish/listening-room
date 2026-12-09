class_name DocumentViewer
extends Control
## Dana's box on the desk (the right half of it).
## Until the tape has been heard up to the gate the box stays shut. Then her papers lie in an overlapping pile:
## click one to pull it out and read it, click the desk around it to put it back. Lines that can be compared
## carry a margin rule. In Korean, the line under the pointer is translated in a strip under the paper (no
## second window to read). Contradictions found are pinned along the bottom: the two lines themselves, cut from
## the papers and joined by a red thread, under a red stamp.
## Emits a reference like "d_story_1991:found_dawn".

signal field_selected(ref: String)
signal box_clicked
signal paper_changed(index: int)   # the paper pulled out; -1 once it is back on the pile

const META_PATH := "res://data/docs3.json"
const INK := Color(0.055, 0.05, 0.045)
const PAPER := Color(0.937, 0.914, 0.847)
const RED := Color(0.80, 0.08, 0.12)
## Clickable lines carry a faint margin rule so they read as "you can pick this".
const FIELD_IDLE := [Color(0.055, 0.05, 0.045, 0.04), Color(0.055, 0.05, 0.045, 0.35)]
const FIELD_HOVER := [Color(0.055, 0.05, 0.045, 0.12), Color(0.055, 0.05, 0.045, 0.9)]
## a line that matters for an open question: only a warmer margin rule, never a giveaway
const FIELD_HINT := [Color(0.80, 0.08, 0.12, 0.05), Color(0.80, 0.08, 0.12, 0.55)]
const FIELD_SELECTED := [Color(0.80, 0.08, 0.12, 0.18), Color(0.80, 0.08, 0.12, 1.0)]
const PIN_H := 112.0       # the strip along the bottom where found things are pinned
const CAPTION_H := 48.0    # the strip under an open paper (translation / how to put it back)
## where each paper lies in the pile: x as a share of the width, a little drop, a tilt in degrees
const PILE := [[0.29, 0.03, -7.0], [0.50, -0.04, 2.5], [0.71, 0.02, 6.5]]

var docs: Array[DocEvidence] = []
var ui: Dictionary = {}
## evidence id -> title in the current language (for the tape card)
var evidence_titles: Dictionary = {}
var hint_refs: Array = []
var locked := true

var _meta: Dictionary = {}
var _tex: Array[Texture2D] = []
var _open := -1             # the paper pulled out of the pile
var _pull := 0.0            # 0 = lying in the pile, 1 = held up in front
var _spill := 0.0           # 0 = in the shut box, 1 = spread on the desk
var _hover_paper := -1
var _hover_line := ""       # "head" or "b<i>" on the open paper
var _hover_box := false
var _hover_pin := -1        # a found thing under the pointer (in Korean its lines are translated)
var _selected: Array = []
## the open paper: ref -> {"rect": Rect2 in picture pixels}
var _fields: Dictionary = {}
## kept for callers: visible while a paper is out
var _paper: Control
var _caption_box: PanelContainer
var _caption: Label
## found things: {"kind": "pair", "a": ref, "b": ref} or {"kind": "tape", "id": evidence id, "time": seconds}
var _pins: Array = []
var _pin_anim := 1.0        # 0..1 while the newest pair is shown big and stamped, then flies to its place
var _pull_tween: Tween
var _sfx: AudioStreamPlayer

func _ready() -> void:
	clip_contents = true
	mouse_filter = Control.MOUSE_FILTER_STOP
	var parsed = JSON.parse_string(FileAccess.get_file_as_string(META_PATH)) if FileAccess.file_exists(META_PATH) else null
	if parsed is Dictionary:
		_meta = parsed
	_paper = Control.new()
	_paper.visible = false
	_paper.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_paper)
	_caption_box = PanelContainer.new()
	var cs := StyleBoxFlat.new()
	cs.bg_color = Color(0.03, 0.028, 0.025, 0.92)
	cs.border_color = Color(PAPER, 0.18)
	cs.border_width_top = 2
	cs.set_content_margin_all(8)
	_caption_box.add_theme_stylebox_override("panel", cs)
	_caption_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_caption_box.visible = false
	add_child(_caption_box)
	_caption = Label.new()
	_caption.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_caption.add_theme_font_size_override("font_size", 17)
	_caption.add_theme_color_override("font_color", PAPER)
	_caption.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_caption_box.add_child(_caption)
	_sfx = AudioStreamPlayer.new()
	_sfx.bus = &"Sfx" if AudioServer.get_bus_index(&"Sfx") >= 0 else &"Master"
	add_child(_sfx)
	resized.connect(_layout_caption)

## The papers in the box, the desk's strings and evidence titles; keeps what is open and pinned.
func setup(new_docs: Array[DocEvidence], new_ui: Dictionary, titles: Dictionary) -> void:
	docs = new_docs
	ui = new_ui
	evidence_titles = titles
	_tex.clear()
	for d in docs:
		var path := "res://assets/docs/%s.png" % d.id
		_tex.append(load(path) if ResourceLoader.exists(path) else null)
	if _open >= 0:
		_build_fields(_open)
	_update_caption()
	queue_redraw()

func _tr(key: String) -> String:
	return str(ui.get(key, ""))

## Open the box: the papers slide out into the pile.
func unlock(animated := true) -> void:
	if not locked:
		return
	locked = false
	_hover_box = false
	if animated and is_inside_tree():
		_play_sfx("box")
		var tw := create_tween()
		tw.tween_property(self, "_spill", 1.0, 0.9).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	else:
		_spill = 1.0
	queue_redraw()

## Pull the paper out of the pile (or swap to it).
func show_doc(doc: DocEvidence) -> void:
	for i in docs.size():
		if docs[i].id == doc.id:
			_open_paper(i)
			return

func put_back() -> void:
	if _open < 0:
		return
	_hover_line = ""
	_play_sfx("paper")
	if _pull_tween:
		_pull_tween.kill()
	_pull_tween = create_tween()
	_pull_tween.tween_property(self, "_pull", 0.0, 0.28).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_IN)
	_pull_tween.tween_callback(func():
		_open = -1
		_fields.clear()
		_paper.visible = false
		_update_caption()
		paper_changed.emit(-1))
	_caption_box.visible = false

func set_hints(refs: Array) -> void:
	hint_refs = refs
	queue_redraw()

func set_selected(refs: Array) -> void:
	_selected = refs
	queue_redraw()

## A contradiction found: show the two lines big under the stamp, then pin them along the bottom.
func pin_pair(field_a: String, field_b: String) -> void:
	for p in _pins:
		if p["kind"] == "pair" and ((p["a"] == field_a and p["b"] == field_b) or (p["a"] == field_b and p["b"] == field_a)):
			return
	if _open >= 0:
		put_back()
	_pins.append({"kind": "pair", "a": field_a, "b": field_b})
	_pin_anim = 0.0
	var tw := create_tween()
	tw.tween_property(self, "_pin_anim", 1.0, 2.8)
	get_tree().create_timer(0.62, false).timeout.connect(func(): _play_sfx("card", -2.0))

## Something marked on the tape: a small card in the same strip.
func pin_tape(ev_id: String, time: float) -> void:
	for p in _pins:
		if p["kind"] == "tape" and p["id"] == ev_id:
			return
	_pins.insert(0, {"kind": "tape", "id": ev_id, "time": time})
	queue_redraw()

# ------------------------------------------------------------------ poses
func _nat(i: int) -> Vector2:
	var m: Dictionary = _meta.get(str(docs[i].id), {})
	if m.has("size"):
		return Vector2(m["size"][0], m["size"][1])
	return Vector2(760, 900)

func _area() -> Rect2:
	return Rect2(0, 0, size.x, size.y - PIN_H - 6.0)

func _pile_pose(i: int) -> Array:
	var a := _area()
	var nat := _nat(i)
	var k := minf(a.size.x * 0.37 / nat.x, a.size.y * 0.78 / nat.y)
	var p: Array = PILE[i % PILE.size()]
	return [Vector2(a.size.x * p[0], a.size.y * (0.52 + p[1])), k, deg_to_rad(p[2])]

func _box_rect() -> Rect2:
	var a := _area()
	var w := minf(330.0, a.size.x * 0.56)
	var h := w * 0.58
	return Rect2(a.get_center() - Vector2(w, h) / 2.0, Vector2(w, h))

func _box_pose(i: int) -> Array:
	var b := _box_rect()
	var nat := _nat(i)
	return [b.get_center() + Vector2((i - 1) * 14.0, 0), b.size.x * 0.7 / nat.x, 0.0]

func _read_pose(i: int) -> Array:
	var nat := _nat(i)
	var s := float(_meta.get(str(docs[i].id), {}).get("scale", 1))
	var avail := Vector2(size.x - 20.0, size.y - CAPTION_H - 18.0)
	var k := minf(minf(avail.x / nat.x, avail.y / nat.y), 1.0 / maxf(s, 1.0) * 1.1)
	return [Vector2(size.x / 2.0, (size.y - CAPTION_H) / 2.0), k, 0.0]

static func _mix(a: Array, b: Array, t: float) -> Array:
	return [(a[0] as Vector2).lerp(b[0], t), lerpf(a[1], b[1], t), lerp_angle(a[2], b[2], t)]

func _pose(i: int) -> Array:
	var p := _pile_pose(i)
	if _spill < 1.0:
		p = _mix(_box_pose(i), p, _spill)
	if i == _hover_paper and _open < 0 and not locked:
		p = [p[0] + Vector2(0, -10), p[1] * 1.035, p[2] * 0.6]
	if i == _open:
		p = _mix(p, _read_pose(i), _pull)
	return p

func _to_img(i: int, at: Vector2) -> Vector2:
	var p := _pose(i)
	return (at - p[0]).rotated(-p[2]) / p[1] + _nat(i) / 2.0

func _order() -> Array:
	var order: Array = []
	for i in docs.size():
		if i != _hover_paper and i != _open:
			order.append(i)
	if _hover_paper >= 0 and _hover_paper != _open:
		order.append(_hover_paper)
	if _open >= 0:
		order.append(_open)
	return order

func _paper_at(at: Vector2) -> int:
	var order := _order()
	for j in range(order.size() - 1, -1, -1):
		var i: int = order[j]
		if Rect2(Vector2.ZERO, _nat(i)).has_point(_to_img(i, at)):
			return i
	return -1

# ------------------------------------------------------------------ the open paper
func _open_paper(i: int) -> void:
	if locked or i < 0 or i >= docs.size():
		return
	if _open == i and _pull > 0.0:
		return
	if _open >= 0 and _open != i:
		_pull = 0.0
	_open = i
	_hover_paper = -1
	_build_fields(i)
	_paper.visible = true
	_play_sfx("paper")
	if _pull_tween:
		_pull_tween.kill()
	_pull_tween = create_tween()
	_pull_tween.tween_property(self, "_pull", 1.0, 0.34).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	_update_caption()
	paper_changed.emit(i)

func _build_fields(i: int) -> void:
	_fields.clear()
	var m: Dictionary = _meta.get(str(docs[i].id), {})
	var fm: Dictionary = m.get("fields", {})
	for f in fm:
		var r: Array = fm[f]
		_fields["%s:%s" % [docs[i].id, f]] = {"rect": Rect2(r[0], r[1], r[2], r[3])}

func _line_rects(i: int) -> Dictionary:
	var out := {}
	var lm: Dictionary = _meta.get(str(docs[i].id), {}).get("lines", {})
	for k in lm:
		var r: Array = lm[k]
		out[k] = Rect2(r[0], r[1], r[2], r[3])
	return out

func _field_of_line(i: int, key: String) -> String:
	if not key.begins_with("b"):
		return ""
	var bi := int(key.substr(1))
	if bi < 0 or bi >= docs[i].blocks.size():
		return ""
	var f := str(docs[i].blocks[bi].get("field", ""))
	return "%s:%s" % [docs[i].id, f] if f != "" else ""

func _line_under(at: Vector2) -> String:
	if _open < 0:
		return ""
	var p := _to_img(_open, at)
	var lines := _line_rects(_open)
	for k in lines:
		if (lines[k] as Rect2).grow(4.0).has_point(p):
			return k
	return ""

const PIN_CAPTION_H := 68.0

func _layout_caption() -> void:
	if _open < 0:   # over a pinned card: just above the strip
		_caption_box.position = Vector2(8, size.y - PIN_H - PIN_CAPTION_H - 4)
		_caption_box.size = Vector2(size.x - 16, PIN_CAPTION_H)
		return
	_caption_box.position = Vector2(8, size.y - CAPTION_H - 6)
	_caption_box.size = Vector2(size.x - 16, CAPTION_H)

## The text of a picked line in the current language.
func _line_text(ref: String) -> String:
	var i := _ref_doc(ref)
	if i < 0:
		return ""
	var f := ref.get_slice(":", 1)
	for b in docs[i].blocks:
		if str(b.get("field", "")) == f:
			return str(b.get("text", ""))
	return ""

func _update_caption() -> void:
	_layout_caption()
	var ko := GameState.lang == "ko"
	if _open < 0:
		var pin: Dictionary = _pins[_hover_pin] if _hover_pin >= 0 and _hover_pin < _pins.size() else {}
		_caption_box.visible = ko and pin.get("kind", "") == "pair"
		if _caption_box.visible:
			_caption.text = Ink.keep_words("A  " + _line_text(pin["a"])) + "\n" + Ink.keep_words("B  " + _line_text(pin["b"]))
			_caption.add_theme_color_override("font_color", PAPER)
			_caption.add_theme_font_size_override("font_size", 15)
		return
	_caption_box.visible = true
	var doc := docs[_open]
	var text := ""
	var faint := false
	if ko and _hover_line == "head":
		text = doc.title + ("  ·  " + doc.subtitle if doc.subtitle != "" else "")
	elif ko and _hover_line.begins_with("b"):
		var bi := int(_hover_line.substr(1))
		if bi >= 0 and bi < doc.blocks.size():
			text = str(doc.blocks[bi].get("text", ""))
	if text == "":
		faint = true
		text = (_tr("translate_hint") + "  ·  " if ko and _tr("translate_hint") != "" else "") + _tr("put_back")
	_caption.text = Ink.keep_words(text)
	_caption.add_theme_color_override("font_color", Color(PAPER, 0.45) if faint else PAPER)
	_caption.add_theme_font_size_override("font_size", 15 if faint else 17)

# ------------------------------------------------------------------ input
func _notification(what: int) -> void:
	if what == NOTIFICATION_MOUSE_EXIT and (_hover_pin >= 0 or _hover_paper >= 0 or _hover_line != ""):
		_hover_pin = -1
		_hover_paper = -1
		_hover_line = ""
		_update_caption()

func _gui_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion:
		_on_move(event.position)
	elif event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		_on_press(event.position)
		accept_event()

func _on_move(at: Vector2) -> void:
	var shape := Control.CURSOR_ARROW
	if locked:
		_hover_box = _box_rect().has_point(at)
		if _hover_box:
			shape = Control.CURSOR_POINTING_HAND
	elif _open < 0:
		var pj := -1
		if _pin_anim >= 1.0:
			var slots := _pin_slots()
			for j in slots.size():
				if (slots[j] as Rect2).has_point(at):
					pj = j
		if pj != _hover_pin:
			_hover_pin = pj
			_update_caption()
		var i := _paper_at(at) if _area().has_point(at) else -1
		if i != _hover_paper:
			_hover_paper = i
			if i >= 0:
				_play_sfx("hover", -20.0)
		if i >= 0:
			shape = Control.CURSOR_POINTING_HAND
	elif _pull > 0.95:
		var line := _line_under(at)
		if line != _hover_line:
			_hover_line = line
			_update_caption()
		if _field_of_line(_open, line) != "":
			shape = Control.CURSOR_POINTING_HAND
	mouse_default_cursor_shape = shape
	queue_redraw()

func _on_press(at: Vector2) -> void:
	if locked:
		if _box_rect().has_point(at):
			box_clicked.emit()
		return
	if _pin_anim < 1.0:
		return
	if _open < 0:
		var i := _paper_at(at) if _area().has_point(at) else -1
		if i >= 0:
			_open_paper(i)
		return
	# a paper is out: a line on it is picked; the desk around it puts it back
	if _paper_at(at) == _open:
		var f := _field_of_line(_open, _line_under(at))
		if f != "":
			field_selected.emit(f)
		return
	put_back()

func _process(_delta: float) -> void:
	queue_redraw()

# ------------------------------------------------------------------ drawing
func _draw() -> void:
	if docs.is_empty():
		return
	var font := Ink.font("bold")
	# the shut box (fading as it opens)
	if _spill < 1.0:
		_draw_box(1.0 - _spill)
	if not locked or _spill > 0.0:
		for i in _order():
			if i == _open and _pull > 0.0:
				draw_rect(Rect2(Vector2.ZERO, size), Color(0.02, 0.02, 0.02, 0.55 * _pull))
			_draw_paper(i)
		if _open < 0 and _spill > 0.6:
			for i in docs.size():
				_draw_tab(i, font, (_spill - 0.6) / 0.4)
	_draw_pins(font)

func _draw_box(alpha: float) -> void:
	var b := _box_rect()
	var edge := Color(PAPER, (0.75 if _hover_box else 0.45) * alpha)
	# the box from above: body, lid seam, a label typed on a scrap of paper
	draw_rect(Rect2(b.position + Vector2(6, 8), b.size), Color(0, 0, 0, 0.5 * alpha))
	draw_rect(b, Color(0.17, 0.155, 0.135, alpha))
	draw_rect(b, edge, false, 2.0)
	draw_rect(b.grow(-10.0), Color(PAPER, 0.12 * alpha), false, 1.0)
	draw_line(b.position + Vector2(0, b.size.y * 0.5), b.position + Vector2(b.size.x, b.size.y * 0.5), Color(0, 0, 0, 0.35 * alpha), 2.0)
	var lab := Rect2(b.get_center() - Vector2(92, 30), Vector2(184, 60))
	draw_rect(lab, Color(PAPER, 0.92 * alpha))
	var tf := Ink.font("type")
	draw_string(tf, lab.position + Vector2(12, 26), "D. ORTIZ", HORIZONTAL_ALIGNMENT_LEFT, -1, 18, Color(INK, alpha))
	draw_string(tf, lab.position + Vector2(12, 48), "MARLOW  10/91", HORIZONTAL_ALIGNMENT_LEFT, -1, 15, Color(INK, 0.8 * alpha))
	# a strip of tape across the lid
	draw_rect(Rect2(b.position + Vector2(b.size.x * 0.5 - 14, -4), Vector2(28, b.size.y + 8)), Color(PAPER, 0.10 * alpha))

func _draw_paper(i: int) -> void:
	if _tex[i] == null:
		return
	var p := _pose(i)
	var nat := _nat(i)
	var k: float = p[1]
	var lift := 1.0 + (0.8 if i == _hover_paper else 0.0) + 1.4 * (_pull if i == _open else 0.0)
	draw_set_transform(p[0] + Vector2(3, 5) * lift, p[2], Vector2(k, k))
	draw_rect(Rect2(-nat / 2.0 + Vector2(6, 6), nat - Vector2(12, 12)), Color(0, 0, 0, 0.42))
	draw_set_transform(p[0], p[2], Vector2(k, k))
	var r := Rect2(-nat / 2.0, nat)
	draw_texture_rect(_tex[i], r, false)
	# what is picked shows on the paper even in the pile; the rest of the marks only on the open paper
	var picked := _picked_on(i)
	if i == _open and _pull > 0.9:
		for ref in _fields:
			var rr: Rect2 = _fields[ref]["rect"]
			rr.position -= nat / 2.0
			var c: Array = _state(ref)
			draw_rect(rr, c[0])
			draw_rect(Rect2(rr.position.x - 6.0 / k, rr.position.y + 1.0 / k, 3.0 / k, rr.size.y - 2.0 / k), c[1])
			if ref in _selected:
				draw_rect(rr, Color(RED, 0.8), false, 1.6 / k)
		if _hover_line != "" and _field_of_line(i, _hover_line) == "":
			var lr: Rect2 = _line_rects(i).get(_hover_line, Rect2())
			if lr.size != Vector2.ZERO:
				lr.position -= nat / 2.0
				draw_rect(lr, Color(INK, 0.06))
	elif not picked.is_empty():
		for ref in picked:
			var rr: Rect2 = _fields_of(i).get(ref, Rect2())
			if rr.size != Vector2.ZERO:
				rr.position -= nat / 2.0
				draw_rect(rr, FIELD_SELECTED[0])
				draw_rect(Rect2(rr.position.x - 6.0 / k, rr.position.y, 3.0 / k, rr.size.y), FIELD_SELECTED[1])
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

func _fields_of(i: int) -> Dictionary:
	var out := {}
	var fm: Dictionary = _meta.get(str(docs[i].id), {}).get("fields", {})
	for f in fm:
		var r: Array = fm[f]
		out["%s:%s" % [docs[i].id, f]] = Rect2(r[0], r[1], r[2], r[3])
	return out

func _picked_on(i: int) -> Array:
	var out: Array = []
	for ref in _selected:
		if str(ref).begins_with(str(docs[i].id) + ":"):
			out.append(ref)
	return out

func _state(ref: String) -> Array:
	if ref in _selected:
		return FIELD_SELECTED
	if _open >= 0 and _field_of_line(_open, _hover_line) == ref:
		return FIELD_HOVER
	if ref in hint_refs:
		return FIELD_HINT
	return FIELD_IDLE

## The paper's name on a little tab at its top edge, in the current language; warm red while it holds an open question.
func _draw_tab(i: int, font: Font, alpha: float) -> void:
	var p := _pose(i)
	var nat := _nat(i)
	var top: Vector2 = p[0] + Vector2(0, -nat.y / 2.0 * p[1]).rotated(p[2])
	var label := docs[i].tab_label if docs[i].tab_label != "" else docs[i].title
	var lit := false
	for r in hint_refs:
		if str(r).begins_with(str(docs[i].id) + ":"):
			lit = true
	if not _picked_on(i).is_empty():
		label = "● " + label
	var fs := 14
	var tw := font.get_string_size(label, HORIZONTAL_ALIGNMENT_LEFT, -1, fs).x
	draw_set_transform(top, p[2], Vector2.ONE)
	var tab := Rect2(Vector2(-tw / 2.0 - 8, -24), Vector2(tw + 16, 22))
	draw_rect(tab, Color(0.07, 0.065, 0.06, 0.92 * alpha))
	draw_rect(tab, Color(RED if lit else PAPER, (0.8 if lit else 0.35) * alpha), false, 1.0)
	draw_string(font, Vector2(-tw / 2.0, -8), label, HORIZONTAL_ALIGNMENT_LEFT, -1, fs, Color(Color(0.95, 0.5, 0.5) if lit else PAPER, alpha))
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

# ------------------------------------------------------------------ pinned along the bottom
func _ref_doc(ref: String) -> int:
	var id := ref.get_slice(":", 0)
	for i in docs.size():
		if str(docs[i].id) == id:
			return i
	return -1

func _pin_slots() -> Array:
	var out: Array = []
	var widths := _pin_widths()
	var x := 0.0
	for j in _pins.size():
		out.append(Rect2(Vector2(x, size.y - PIN_H + 18), Vector2(widths[j], PIN_H - 20)))
		x += widths[j] + 10.0
	return out

func _pin_widths() -> Array:
	var units := 0.0
	for p in _pins:
		units += 2.0 if p["kind"] == "pair" else 1.0
	var gap := 10.0
	var unit := (size.x - gap * maxf(_pins.size() - 1, 0)) / maxf(units, 1.0)
	var out: Array = []
	for p in _pins:
		out.append(minf(310.0, unit * 2.0) if p["kind"] == "pair" else minf(170.0, unit))
	return out

func _draw_pins(font: Font) -> void:
	var top := size.y - PIN_H
	if _open >= 0 and _pull > 0.0:
		return
	var pairs := 0
	for p in _pins:
		if p["kind"] == "pair":
			pairs += 1
	var head := _tr("found")
	if head != "" and not locked:
		draw_string(font, Vector2(2, top + 12), "%s  %d" % [head, pairs], HORIZONTAL_ALIGNMENT_LEFT, -1, 13, Color(PAPER, 0.5))
	var slots := _pin_slots()
	var newest := -1
	for j in _pins.size():
		if _pins[j]["kind"] == "pair":
			newest = j
	for j in _pins.size():
		if j == newest and _pin_anim < 1.0:
			continue   # drawn last, on top of everything
		var slot: Rect2 = slots[j]
		if j == _hover_pin:
			slot = Rect2(slot.position - Vector2(0, 3), slot.size)
		_draw_pin(_pins[j], slot, 1.0, font)
	if newest >= 0 and _pin_anim < 1.0:
		var slot: Rect2 = slots[newest]
		var bw := minf(size.x * 0.86, 470.0)
		var big := Rect2(Vector2((size.x - bw) / 2.0, (size.y - PIN_H) / 2.0 - bw * 0.2), Vector2(bw, bw * 0.4))
		var t := _pin_anim
		var fly := clampf((t - 0.72) / 0.28, 0.0, 1.0)
		fly = fly * fly * (3.0 - 2.0 * fly)
		draw_rect(Rect2(Vector2.ZERO, size), Color(0, 0, 0, 0.6 * (1.0 - fly)))
		var appear := clampf(t / 0.12, 0.0, 1.0)
		var r := Rect2(big.position.lerp(slot.position, fly), big.size.lerp(slot.size, fly))
		if appear < 1.0:
			r = Rect2(r.get_center() - r.size * (0.5 + 0.1 * (1.0 - appear)) , r.size * (1.0 + 0.2 * (1.0 - appear)))
		var stamp := clampf((t - 0.2) / 0.08, 0.0, 1.0)
		_draw_pin(_pins[newest], r, stamp, font, appear)

func _draw_pin(pin: Dictionary, r: Rect2, stamp: float, font: Font, alpha := 1.0) -> void:
	if pin["kind"] == "tape":
		draw_rect(r, Color(0.09, 0.085, 0.075, alpha))
		draw_rect(r, Color(PAPER, 0.35 * alpha), false, 1.0)
		draw_string(Ink.font("type"), r.position + Vector2(10, 26), "▶ " + _mmss(float(pin["time"])), HORIZONTAL_ALIGNMENT_LEFT, -1, 20, Color(RED.lightened(0.2), alpha))
		var title := str(evidence_titles.get(str(pin["id"]), _tr("tape_card")))
		draw_multiline_string(font, r.position + Vector2(10, 46), title, HORIZONTAL_ALIGNMENT_LEFT, r.size.x - 20, 12, 4, Color(PAPER, 0.8 * alpha))
		return
	# the card, the two lines cut from the papers, the thread, the stamp
	draw_rect(Rect2(r.position + Vector2(3, 4), r.size), Color(0, 0, 0, 0.45 * alpha))
	draw_rect(r, Color(0.86, 0.83, 0.76, alpha))
	var snips: Array = []
	for ref in [pin["a"], pin["b"]]:
		var i := _ref_doc(ref)
		var src: Rect2 = _fields_of(i).get(ref, Rect2()) if i >= 0 else Rect2()
		snips.append([i, src])
	var inner := r.grow(-8.0)
	inner.position.x += 10.0
	inner.size.x -= 10.0
	var gap := maxf(6.0, inner.size.y * 0.1)
	var heights: Array = []
	var total := 0.0
	for s in snips:
		var src: Rect2 = s[1]
		var h := inner.size.x * src.size.y / maxf(src.size.x, 1.0) if src.size.x > 0.0 else 20.0
		heights.append(h)
		total += h
	var fit := minf(1.0, (inner.size.y - gap) / maxf(total, 1.0))
	var y := inner.position.y + (inner.size.y - gap - total * fit) / 2.0
	var ends: Array = []
	for j in 2:
		var i: int = snips[j][0]
		var src: Rect2 = snips[j][1]
		var w := inner.size.x * fit
		var h: float = heights[j] * fit
		var dst := Rect2(Vector2(inner.position.x + (inner.size.x - w) / 2.0, y), Vector2(w, h))
		if i >= 0 and _tex[i] != null and src.size.x > 0.0:
			draw_texture_rect_region(_tex[i], dst, src, Color(1, 1, 1, alpha))
		ends.append(Vector2(dst.position.x - 4.0, dst.get_center().y))
		y += h + gap
	# red thread from one line to the other, bowed out into the margin, a pin at each end
	var a: Vector2 = ends[0]
	var b: Vector2 = ends[1]
	var bow := Vector2(-maxf(10.0, r.size.x * 0.05), 0)
	var pts := PackedVector2Array()
	for s in 17:
		pts.append(a.bezier_interpolate(a + bow, b + bow, b, s / 16.0))
	draw_polyline(pts, Color(RED, 0.9 * alpha), maxf(1.5, r.size.x * 0.006), true)
	for e in [a, b]:
		draw_circle(e, maxf(3.0, r.size.x * 0.011), Color(RED, alpha))
	# the stamp thumps down on the card's top-right corner, half off it, so the lines stay readable
	if stamp > 0.0:
		var word := _tr("stamp")
		var fs := int(clampf(r.size.y * 0.17, 11.0, 28.0))
		var tw := font.get_string_size(word, HORIZONTAL_ALIGNMENT_LEFT, -1, fs).x
		var sc := lerpf(1.7, 1.0, stamp)
		var c := r.position + Vector2(r.size.x - tw / 2.0 - 12.0, fs * 0.05)
		draw_set_transform(c, deg_to_rad(-11.0), Vector2(sc, sc))
		var box := Rect2(Vector2(-tw / 2.0 - 8, -fs * 0.8), Vector2(tw + 16, fs * 1.3))
		var sa := alpha * stamp * 0.85
		draw_rect(box, Color(RED, 0.08 * sa))
		draw_rect(box, Color(RED, sa), false, 2.0)
		draw_string(font, Vector2(-tw / 2.0, fs * 0.3), word, HORIZONTAL_ALIGNMENT_LEFT, -1, fs, Color(RED, sa))
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

static func _mmss(t: float) -> String:
	var s := int(t)
	return "%02d:%02d" % [floori(s / 60.0), s % 60]

func _play_sfx(name: String, db := -8.0) -> void:
	var path := "res://audio/sfx/%s.ogg" % name
	if not ResourceLoader.exists(path):
		path = "res://audio/sfx/%s.wav" % name
	if not ResourceLoader.exists(path) or _sfx == null:
		return
	_sfx.stream = load(path)
	_sfx.volume_db = db
	_sfx.play()

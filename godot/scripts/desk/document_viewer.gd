class_name DocumentViewer
extends PanelContainer
## Shows one paper as the paper itself: the typeset clipping or photocopy (assets/docs/<id>.png, with its
## clickable lines in data/docs3.json) lying on the dark desk. In Korean, Dana's translation card sits beside it,
## line for line; the line on the paper and its translation pick the same field.
## Emits a reference like "d_story_1991:found_dawn". A paper with no picture falls back to typed text.

signal field_selected(ref: String)

const META_PATH := "res://data/docs3.json"
const PAPER := Color(0.937, 0.914, 0.847)
const CARD := Color(0.905, 0.885, 0.83)
const INK := Color(0.055, 0.05, 0.045)
const RED := Color(0.80, 0.08, 0.12)
## Clickable lines carry a faint margin rule so they read as "you can pick this".
const FIELD_IDLE := [Color(0.055, 0.05, 0.045, 0.04), Color(0.055, 0.05, 0.045, 0.35)]
const FIELD_HOVER := [Color(0.055, 0.05, 0.045, 0.12), Color(0.055, 0.05, 0.045, 0.9)]
## a line that matters for an open question: only a warmer margin rule, never a giveaway
const FIELD_HINT := [Color(0.80, 0.08, 0.12, 0.05), Color(0.80, 0.08, 0.12, 0.55)]
const FIELD_SELECTED := [Color(0.80, 0.08, 0.12, 0.18), Color(0.80, 0.08, 0.12, 1.0)]
const GAP := 14.0
const SIDE := 12.0

var _row: HBoxContainer
var _paper: Control            # holds the picture and the marks drawn over it
var _tex: TextureRect
var _marks: Control
var _card: PanelContainer      # the translation card (Korean) or the typed fallback
var _card_col: VBoxContainer
## ref -> {"rect": Rect2 in picture pixels (or empty), "panel": the card line (or null)}
var _fields: Dictionary = {}
var _selected: Array = []
var hint_refs: Array = []
var _hover := ""
var _doc: DocEvidence
var _meta: Dictionary = {}
var _img_size := Vector2.ZERO
var _last_w := -1.0

func _ready() -> void:
	var felt := StyleBoxFlat.new()
	felt.bg_color = Color(0, 0, 0, 0)
	felt.set_content_margin_all(SIDE)
	add_theme_stylebox_override("panel", felt)
	var parsed = JSON.parse_string(FileAccess.get_file_as_string(META_PATH)) if FileAccess.file_exists(META_PATH) else null
	if parsed is Dictionary:
		_meta = parsed
	_row = HBoxContainer.new()
	_row.add_theme_constant_override("separation", int(GAP))
	_row.alignment = BoxContainer.ALIGNMENT_CENTER
	add_child(_row)

	_paper = Control.new()
	_paper.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_paper.size_flags_vertical = Control.SIZE_SHRINK_BEGIN   # never stretched to the card's height
	_row.add_child(_paper)
	_tex = TextureRect.new()
	_tex.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_tex.stretch_mode = TextureRect.STRETCH_SCALE
	_tex.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	_tex.set_anchors_preset(Control.PRESET_FULL_RECT)
	_tex.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_paper.add_child(_tex)
	_marks = Control.new()
	_marks.set_anchors_preset(Control.PRESET_FULL_RECT)
	_marks.mouse_filter = Control.MOUSE_FILTER_PASS   # the wheel still scrolls the box
	_marks.draw.connect(_draw_marks)
	_marks.gui_input.connect(_on_paper_input)
	_marks.mouse_exited.connect(func(): _set_hover(""))
	_paper.add_child(_marks)

	_card = PanelContainer.new()
	_card.size_flags_vertical = Control.SIZE_SHRINK_BEGIN
	var cs := StyleBoxFlat.new()
	cs.bg_color = CARD
	cs.set_content_margin_all(12)
	cs.shadow_color = Color(0, 0, 0, 0.45)
	cs.shadow_size = 6
	cs.shadow_offset = Vector2(2, 3)
	_card.add_theme_stylebox_override("panel", cs)
	_row.add_child(_card)
	_card_col = VBoxContainer.new()
	_card_col.add_theme_constant_override("separation", 8)
	_card.add_child(_card_col)
	resized.connect(_layout)

func show_doc(doc: DocEvidence) -> void:
	_doc = doc
	for child in _card_col.get_children():
		child.queue_free()
	_fields.clear()
	_selected = []
	_hover = ""
	var m: Dictionary = _meta.get(str(doc.id), {})
	var path := "res://assets/docs/%s.png" % doc.id
	var has_pic := not m.is_empty() and ResourceLoader.exists(path)
	_paper.visible = has_pic
	if has_pic:
		_tex.texture = load(path)
		_img_size = Vector2(m["size"][0], m["size"][1])
		var fm: Dictionary = m.get("fields", {})
		for f in fm:
			var r: Array = fm[f]
			_fields["%s:%s" % [doc.id, f]] = {"rect": Rect2(r[0], r[1], r[2], r[3]), "panel": null}
	var ko := GameState.lang == "ko"
	# the card: Dana's translation in Korean; the typed text itself when there is no picture
	_card.visible = ko or not has_pic
	if _card.visible:
		if has_pic:
			var head := _make_label("번역 메모", 13, Color(INK, 0.5))
			_card_col.add_child(head)
		_card_col.add_child(_make_label(doc.title, 16 if has_pic else 20, INK, "bold"))
		if doc.subtitle != "":
			_card_col.add_child(_make_label(doc.subtitle, 14 if has_pic else 18, Color(INK, 0.6)))
		var rule := ColorRect.new()
		rule.color = Color(INK, 0.4)
		rule.custom_minimum_size = Vector2(0, 2)
		_card_col.add_child(rule)
		for block in doc.blocks:
			var text := str(block.get("text", ""))
			var field := str(block.get("field", ""))
			var fs := 16 if has_pic else 20
			if field == "":
				_card_col.add_child(_make_label(text, fs, INK))
			else:
				var ref := "%s:%s" % [doc.id, field]
				var panel := _make_field(text, ref, fs)
				if not _fields.has(ref):
					_fields[ref] = {"rect": Rect2(), "panel": null}
				_fields[ref]["panel"] = panel
				_card_col.add_child(panel)
	_last_w = -1.0
	_layout()
	_repaint()

func set_hints(refs: Array) -> void:
	hint_refs = refs
	_repaint()

func set_selected(refs: Array) -> void:
	_selected = refs
	_repaint()

# ------------------------------------------------------------------ layout
func _layout() -> void:
	if _doc == null or _row == null:
		return
	var w := size.x - 2.0 * SIDE
	if w <= 0.0 or absf(w - _last_w) < 0.5:
		return
	_last_w = w
	var scale_px := float(_meta.get(str(_doc.id), {}).get("scale", 1))
	var natural := _img_size / maxf(scale_px, 1.0)
	if not _paper.visible:
		_card.custom_minimum_size = Vector2(w, 0)
		_card.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		return
	var img_w := natural.x
	if _card.visible:
		var card_w := clampf(w * 0.36, 200.0, 290.0)
		img_w = minf(natural.x, w - card_w - GAP)
		_card.custom_minimum_size = Vector2(w - img_w - GAP, 0)
	else:
		img_w = minf(natural.x, w)
	_paper.custom_minimum_size = Vector2(img_w, img_w * natural.y / natural.x)
	_marks.queue_redraw()

# ------------------------------------------------------------------ marks on the paper
func _k() -> float:
	return _paper.size.x / _img_size.x if _img_size.x > 0.0 else 1.0

func _rect_on_paper(ref: String) -> Rect2:
	var r: Rect2 = _fields[ref]["rect"]
	var k := _k()
	return Rect2(r.position * k, r.size * k)

func _state(ref: String) -> Array:
	if ref in _selected:
		return FIELD_SELECTED
	if ref == _hover:
		return FIELD_HOVER
	if ref in hint_refs:
		return FIELD_HINT
	return FIELD_IDLE

func _draw_marks() -> void:
	for ref in _fields:
		var r: Rect2 = _fields[ref]["rect"]
		if r.size == Vector2.ZERO:
			continue
		var rr := _rect_on_paper(ref)
		var c: Array = _state(ref)
		_marks.draw_rect(rr, c[0])
		# the margin rule, just left of the line, like a pencil tick down the column
		_marks.draw_rect(Rect2(rr.position.x - 5.0, rr.position.y + 1.0, 3.0, rr.size.y - 2.0), c[1])
		if ref in _selected:
			_marks.draw_rect(rr, Color(RED, 0.75), false, 1.5)

func _field_at(p: Vector2) -> String:
	for ref in _fields:
		var r: Rect2 = _fields[ref]["rect"]
		if r.size != Vector2.ZERO and _rect_on_paper(ref).grow(3.0).has_point(p):
			return ref
	return ""

func _on_paper_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion:
		var f := _field_at(event.position)
		_set_hover(f)
		_marks.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND if f != "" else Control.CURSOR_ARROW
	elif event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		var f := _field_at(event.position)
		if f != "":
			_marks.accept_event()
			field_selected.emit(f)

func _set_hover(ref: String) -> void:
	if ref == _hover:
		return
	_hover = ref
	_repaint()

func _repaint() -> void:
	if _marks:
		_marks.queue_redraw()
	for ref in _fields:
		var p = _fields[ref]["panel"]
		if p is PanelContainer:
			_set_panel_color(p, _state(ref))

# ------------------------------------------------------------------ the card
func _make_label(text: String, fsize: int, col: Color, font := "") -> Label:
	var l := Label.new()
	l.text = Ink.keep_words(text)   # Korean breaks between words, never inside one
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.add_theme_font_size_override("font_size", fsize)
	l.add_theme_color_override("font_color", col)
	if font != "":
		l.add_theme_font_override("font", Ink.font(font))
	return l

func _make_field(text: String, ref: String, fsize: int) -> PanelContainer:
	var panel := PanelContainer.new()
	panel.mouse_filter = Control.MOUSE_FILTER_STOP
	panel.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	var label := _make_label(text, fsize, INK)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(label)
	_set_panel_color(panel, FIELD_IDLE)
	panel.mouse_entered.connect(func(): _set_hover(ref))
	panel.mouse_exited.connect(func(): if _hover == ref: _set_hover(""))
	panel.gui_input.connect(func(event: InputEvent):
		if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
			field_selected.emit(ref)
	)
	return panel

func _set_panel_color(panel: PanelContainer, color: Array) -> void:
	var sb := StyleBoxFlat.new()
	sb.bg_color = color[0]
	sb.border_color = color[1]
	sb.border_width_left = 4
	sb.set_content_margin_all(4)
	sb.content_margin_left = 10
	panel.add_theme_stylebox_override("panel", sb)

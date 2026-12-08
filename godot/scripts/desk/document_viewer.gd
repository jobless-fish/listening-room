class_name DocumentViewer
extends PanelContainer
## Shows one paper document. Blocks with a "field" id are selectable.
## Emits a reference like "d_story_1991:found_dawn".

signal field_selected(ref: String)

const PAPER := Color(0.937, 0.914, 0.847)
const INK := Color(0.055, 0.05, 0.045)
const RED := Color(0.80, 0.08, 0.12)
## Clickable lines carry a faint margin rule so they read as "you can pick this".
const FIELD_IDLE := [Color(0.055, 0.05, 0.045, 0.04), Color(0.055, 0.05, 0.045, 0.35)]
const FIELD_HOVER := [Color(0.055, 0.05, 0.045, 0.12), Color(0.055, 0.05, 0.045, 0.9)]
## a line that matters for an open question: only a warmer margin rule, never a giveaway
const FIELD_HINT := [Color(0.80, 0.08, 0.12, 0.05), Color(0.80, 0.08, 0.12, 0.55)]
const FIELD_SELECTED := [Color(0.80, 0.08, 0.12, 0.18), Color(0.80, 0.08, 0.12, 1.0)]

var _content: VBoxContainer
var _fields: Dictionary = {}   # ref -> PanelContainer
var _selected: Array = []
var hint_refs: Array = []

func _ready() -> void:
	var paper := StyleBoxFlat.new()
	paper.bg_color = PAPER
	paper.set_content_margin_all(16)
	add_theme_stylebox_override("panel", paper)
	_content = VBoxContainer.new()
	_content.add_theme_constant_override("separation", 8)
	add_child(_content)

func show_doc(doc: DocEvidence) -> void:
	for child in _content.get_children():
		child.queue_free()
	_fields.clear()
	_selected = []

	var title := _make_label(doc.title, 20, true)
	title.add_theme_font_override("font", Ink.font("bold"))
	_content.add_child(title)
	if doc.subtitle != "":
		var sub := _make_label(doc.subtitle, 18, false)
		sub.add_theme_color_override("font_color", Color(INK, 0.6))
		_content.add_child(sub)
	var rule := ColorRect.new()
	rule.color = Color(INK, 0.5)
	rule.custom_minimum_size = Vector2(0, 2)
	_content.add_child(rule)

	for block in doc.blocks:
		var text := str(block.get("text", ""))
		var field := str(block.get("field", ""))
		if field == "":
			_content.add_child(_make_label(text, 20, false))
		else:
			var ref := "%s:%s" % [doc.id, field]
			var panel := _make_field(text, ref)
			_fields[ref] = panel
			_content.add_child(panel)

func set_hints(refs: Array) -> void:
	hint_refs = refs
	for ref in _fields:
		_paint(ref, false)

func set_selected(refs: Array) -> void:
	_selected = refs
	for ref in _fields:
		_paint(ref, false)

func _make_label(text: String, size: int, bold: bool) -> Label:
	var l := Label.new()
	l.text = text
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", INK)
	if bold:
		l.add_theme_constant_override("outline_size", 0)
	return l

func _make_field(text: String, ref: String) -> PanelContainer:
	var panel := PanelContainer.new()
	panel.mouse_filter = Control.MOUSE_FILTER_STOP
	panel.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	var label := _make_label(text, 20, false)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.add_child(label)
	_set_panel_color(panel, FIELD_IDLE)
	panel.mouse_entered.connect(func(): _paint(ref, true))
	panel.mouse_exited.connect(func(): _paint(ref, false))
	panel.gui_input.connect(func(event: InputEvent):
		if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
			field_selected.emit(ref)
	)
	return panel

func _paint(ref: String, hovering: bool) -> void:
	if not _fields.has(ref):
		return
	var color: Array = FIELD_IDLE
	if ref in _selected:
		color = FIELD_SELECTED
	elif hovering:
		color = FIELD_HOVER
	elif ref in hint_refs:
		color = FIELD_HINT
	_set_panel_color(_fields[ref], color)

func _set_panel_color(panel: PanelContainer, color: Array) -> void:
	var sb := StyleBoxFlat.new()
	sb.bg_color = color[0]
	sb.border_color = color[1]
	sb.border_width_left = 4
	sb.set_content_margin_all(4)
	sb.content_margin_left = 10
	panel.add_theme_stylebox_override("panel", sb)

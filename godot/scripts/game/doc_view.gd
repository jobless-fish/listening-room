extends Control
## A typeset document (godot/assets/docs/<id>.png + data/docs3.json) laid on the desk.
## mode "fields": clickable field rects.  mode "glyphs": every typed letter is clickable.

signal field_clicked(doc_id: String, field: String)
signal glyph_clicked(doc_id: String, index: int)
signal field_hovered(doc_id: String, field: String)   # "" when the pointer leaves every field

var doc_id := ""
var meta: Dictionary = {}
var tex: Texture2D
var k := 0.5                         # display scale
var mode := "fields"
var selected: Array = []             # field names or glyph indices
var found: Array = []
var _hover = null

func setup(id: String, all_meta: Dictionary, scale_k: float, m := "fields") -> void:
	doc_id = id; meta = all_meta[id]; k = scale_k; mode = m
	tex = load("res://assets/docs/%s.png" % id)
	size = Vector2(meta["size"][0], meta["size"][1]) * k
	custom_minimum_size = size
	mouse_filter = Control.MOUSE_FILTER_STOP
	mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND

func local_to_doc(p: Vector2) -> Vector2:
	return p / k

func _rect_of(key) -> Rect2:
	if mode == "fields":
		var r: Array = meta["fields"][key]
		return Rect2(r[0], r[1], r[2], r[3])
	var g: Array = meta["glyphs"][key]
	return Rect2(g[1], g[2], g[3], g[4]).grow(2)

func _keys() -> Array:
	if mode == "fields":
		return meta["fields"].keys()
	return range(meta.get("glyphs", []).size())

func pick_at(p: Vector2):
	var d := local_to_doc(p)
	var best = null; var best_area := INF
	for key in _keys():
		var r := _rect_of(key)
		if r.has_point(d) and r.get_area() < best_area:
			best = key; best_area = r.get_area()
	return best

func screen_rect_of(key) -> Rect2:
	var r := _rect_of(key)
	return Rect2(global_position + r.position * k, r.size * k)

func _gui_input(e: InputEvent) -> void:
	if e is InputEventMouseMotion:
		var h = pick_at(e.position)
		if h != _hover:
			_hover = h
			queue_redraw()
			if mode == "fields":
				field_hovered.emit(doc_id, "" if h == null else str(h))
	elif e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		var key = pick_at(e.position)
		if key == null:
			return
		if mode == "fields":
			field_clicked.emit(doc_id, str(key))
		else:
			glyph_clicked.emit(doc_id, int(key))

func _notification(what: int) -> void:
	if what == NOTIFICATION_MOUSE_EXIT:
		if _hover != null and mode == "fields":
			field_hovered.emit(doc_id, "")
		_hover = null
		queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(Vector2(8, 10), size), Color(0, 0, 0, 0.5))      # shadow on the desk
	draw_texture_rect(tex, Rect2(Vector2.ZERO, size), false)
	for key in found:
		_mark(key, Color(Ink.INK, 0.55), 1.5, false)
	if _hover != null and not (_hover in selected):
		_mark(_hover, Color(Ink.RED, 0.45), 1.5, false)
	for key in selected:
		_mark(key, Ink.RED, 2.5, true)

func _mark(key, col: Color, w: float, fill: bool) -> void:
	var r := _rect_of(key)
	var sr := Rect2(r.position * k, r.size * k)
	if fill:
		draw_rect(sr, Color(Ink.RED, 0.10))
	draw_rect(sr, col, false, w)

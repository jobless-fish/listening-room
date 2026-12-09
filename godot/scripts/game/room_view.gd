class_name RoomView
extends Control
## One room: four parallax ink layers (bg / mid / props / fg), hotspots that ride on the props layer,
## and ambient motion (camera breathing, push-in on enter, rain, dust in the light, cold breath).

signal hotspot_hovered(h: Dictionary, rect: Rect2)
signal hotspot_unhovered
signal hotspot_clicked(h: Dictionary)

const BASE := Vector2(1056, 792)
const ZOOM := 1.07
const AMP := {"bg": 5.0, "mid": 11.0, "props": 15.0, "fg": 30.0}

var room_id := ""
var room: Dictionary = {}
var layers: Dictionary = {}       # name -> TextureRect
var hs_root: Control
## Exits that lead back the way you came sit in a small labelled tab in the corner, not in an invisible strip
## along the bottom of the picture (where the hotbar, the notebook button and the subtitles also are).
var tab_root: Control
var fx_back: Node2D
var fx_front: Node2D
var _t := 0.0
var _enter_t := 0.0
var _mouse_n := Vector2.ZERO
var _hover_id := ""
var input_enabled := true
var _breath_timer := 3.0

func _init() -> void:
	mouse_filter = Control.MOUSE_FILTER_PASS
	size = BASE
	clip_contents = true

func build(id: String, data: Dictionary, art: String, hotspots_db: Dictionary) -> void:
	room_id = id
	room = data
	for c in get_children():
		c.queue_free()
	layers.clear()
	for lname in ["bg", "mid", "props", "fg"]:
		if lname == "fg":
			fx_back = Node2D.new(); add_child(fx_back)
		var tr := TextureRect.new()
		tr.texture = load("res://assets/scenes/%s/%s.png" % [art, lname])
		tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		tr.stretch_mode = TextureRect.STRETCH_SCALE
		tr.size = BASE
		tr.pivot_offset = BASE / 2
		tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
		add_child(tr)
		layers[lname] = tr
		if lname == "props":
			hs_root = Control.new()
			hs_root.size = BASE
			hs_root.pivot_offset = BASE / 2
			hs_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	fx_front = Node2D.new(); add_child(fx_front)
	add_child(hs_root)
	tab_root = Control.new()
	tab_root.size = BASE
	tab_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(tab_root)
	_make_hotspots(art, hotspots_db)
	_make_fx(data.get("fx", []))
	_enter_t = 0.0

func _make_hotspots(art: String, db: Dictionary) -> void:
	var rects: Dictionary = db.get(art, {})
	var over: Dictionary = room.get("rect", {})
	var all: Array = room.get("hotspots", []).duplicate()
	all.append_array(room.get("exits", []))
	for h in all:
		var hid: String = h["id"]
		if h.has("only_if") and not GameState.check(h["only_if"]):
			continue
		var r: Array = h.get("rect", over.get(hid, rects.get(hid, [])))
		if r.is_empty():
			continue
		if room.get("exits", []).has(h) and float(r[1]) + float(r[3]) >= BASE.y - 4.0:
			_make_back_tab(h)
			continue
		var rect := Rect2(r[0], r[1], r[2], r[3]).intersection(Rect2(Vector2.ZERO, BASE))
		var c := Control.new()
		c.position = rect.position
		c.size = rect.size
		c.mouse_filter = Control.MOUSE_FILTER_STOP
		c.set_meta("h", h)
		c.mouse_entered.connect(_on_enter.bind(c))
		c.mouse_exited.connect(_on_exit.bind(c))
		c.gui_input.connect(_on_gui.bind(c))
		hs_root.add_child(c)

func _make_back_tab(h: Dictionary) -> void:
	var tab := PanelContainer.new()
	tab.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.8), Color(Ink.PAPER, 0.45)))
	tab.mouse_filter = Control.MOUSE_FILTER_STOP
	tab.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	var l := Ink.label("", 15, "bold", Ink.PAPER)
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	tab.add_child(l)
	tab.set_meta("h", h)
	tab.set_meta("tab", true)
	tab.mouse_entered.connect(_on_enter.bind(tab))
	tab.mouse_exited.connect(_on_exit.bind(tab))
	tab.gui_input.connect(_on_gui.bind(tab))
	tab.resized.connect(func(): tab.position = Vector2(BASE.x - tab.size.x - 16.0, BASE.y - tab.size.y - 12.0))
	tab_root.add_child(tab)
	_label_tab(tab)

func _label_tab(tab: Control) -> void:
	var l: Label = tab.get_child(0)
	l.text = "▾  " + Ink.t(tab.get_meta("h"), "label")
	tab.reset_size()
	tab.position = Vector2(BASE.x - tab.size.x - 16.0, BASE.y - tab.size.y - 12.0)

## The language changed: relabel the back tab.
func relabel() -> void:
	if tab_root:
		for t in tab_root.get_children():
			_label_tab(t)

func _all_hotspots() -> Array:
	var out: Array = []
	if hs_root:
		out.append_array(hs_root.get_children())
	if tab_root:
		out.append_array(tab_root.get_children())
	return out

func refresh_hotspots(art: String, db: Dictionary) -> void:
	for c in _all_hotspots():
		c.queue_free()
	_make_hotspots(art, db)

func hotspot_rect(hid: String) -> Rect2:
	for c in _all_hotspots():
		if c.get_meta("h")["id"] == hid and not c.is_queued_for_deletion():
			return _screen_rect(c)
	return Rect2()

func hotspot_ids() -> Array:
	var out := []
	for c in _all_hotspots():
		if not c.is_queued_for_deletion():
			out.append(c.get_meta("h")["id"])
	return out

func _screen_rect(c: Control) -> Rect2:
	if c.has_meta("tab"):
		return c.get_global_rect()
	var xf := hs_root.get_global_transform()
	return Rect2(xf * c.position, c.size * hs_root.scale)

func _on_enter(c: Control) -> void:
	if not input_enabled:
		return
	_hover_id = c.get_meta("h")["id"]
	hotspot_hovered.emit(c.get_meta("h"), _screen_rect(c))

func _on_exit(c: Control) -> void:
	if _hover_id == c.get_meta("h")["id"]:
		_hover_id = ""
		hotspot_unhovered.emit()

func _on_gui(ev: InputEvent, c: Control) -> void:
	if not input_enabled:
		return
	if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT:
		accept_event()
		hotspot_clicked.emit(c.get_meta("h"))

func set_input(on: bool) -> void:
	input_enabled = on
	if hs_root:
		hs_root.visible = on
	if tab_root:
		tab_root.visible = on
	if not on and _hover_id != "":
		_hover_id = ""
		hotspot_unhovered.emit()

# ------------------------------------------------------------------ motion
func _process(delta: float) -> void:
	_t += delta
	_enter_t += delta
	var vp := get_viewport_rect().size
	var m := get_local_mouse_position()
	var target := ((m / BASE) - Vector2(0.5, 0.5)) * 2.0
	target = target.clamp(Vector2(-1, -1), Vector2(1, 1))
	_mouse_n = _mouse_n.lerp(target, clampf(delta * 2.5, 0.0, 1.0))
	var push := 1.0 + 0.10 * pow(1.0 - clampf(_enter_t / 2.2, 0.0, 1.0), 3.0)   # push-in on enter
	var breathe := 1.0 + 0.004 * sin(_t * 0.55)
	var drift := Vector2(sin(_t * 0.23) * 2.5, cos(_t * 0.31) * 1.8)
	for lname in layers:
		var tr: TextureRect = layers[lname]
		var a: float = AMP[lname]
		tr.scale = Vector2.ONE * ZOOM * push * breathe * (1.0 + (0.015 if lname == "fg" else 0.0))
		tr.position = -_mouse_n * a + drift * (a / 15.0)
		if lname == "props":
			hs_root.scale = tr.scale
			hs_root.position = tr.position
	if fx_front:
		fx_front.position = -_mouse_n * 22.0
	_tick_breath(delta)

# ------------------------------------------------------------------ ambient fx
func _make_fx(fx: Array) -> void:
	if "rain" in fx:
		fx_back.add_child(_rain(220, 0.22, 900.0, Vector2(0.9, 0.6)))
		fx_front.add_child(_rain(140, 0.45, 1400.0, Vector2(1.0, 1.3)))
	if "dust_light" in fx:
		fx_front.add_child(_dust())

func _streak_tex(w: int, h: int) -> ImageTexture:
	var img := Image.create(w, h, false, Image.FORMAT_RGBA8)
	for y in h:
		var a := sin(PI * float(y) / float(h - 1))
		for x in w:
			img.set_pixel(x, y, Color(0.94, 0.92, 0.86, a))
	return ImageTexture.create_from_image(img)

func _rain(amount: int, alpha: float, speed: float, sc: Vector2) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.amount = amount
	p.lifetime = 1.1
	p.preprocess = 2.0
	p.texture = _streak_tex(2, 28)
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(700, 10)
	p.position = Vector2(560, -40)
	p.direction = Vector2(-0.18, 1.0)
	p.spread = 2.0
	p.gravity = Vector2.ZERO
	p.initial_velocity_min = speed * 0.85
	p.initial_velocity_max = speed
	p.scale_amount_min = sc.x
	p.scale_amount_max = sc.y
	p.particle_flag_align_y = true
	p.color = Color(1, 1, 1, alpha)
	return p

func _dot_tex() -> ImageTexture:
	var img := Image.create(8, 8, false, Image.FORMAT_RGBA8)
	for y in 8:
		for x in 8:
			var d := Vector2(x - 3.5, y - 3.5).length() / 3.5
			img.set_pixel(x, y, Color(0.94, 0.92, 0.86, clampf(1.0 - d, 0.0, 1.0)))
	return ImageTexture.create_from_image(img)

func _dust() -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.amount = 70
	p.lifetime = 9.0
	p.preprocess = 9.0
	p.texture = _dot_tex()
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(560, 420)
	p.position = BASE / 2
	p.direction = Vector2(0.3, -1)
	p.spread = 180.0
	p.gravity = Vector2(0, 2)
	p.initial_velocity_min = 3.0
	p.initial_velocity_max = 12.0
	p.scale_amount_min = 0.2
	p.scale_amount_max = 0.6
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 0))
	g.add_point(0.3, Color(1, 1, 1, 0.55))
	g.add_point(0.7, Color(1, 1, 1, 0.4))
	g.set_color(g.get_point_count() - 1, Color(1, 1, 1, 0))
	p.color_ramp = g
	return p

func _tick_breath(delta: float) -> void:
	if not "breath" in room.get("fx", []):
		return
	_breath_timer -= delta
	if _breath_timer > 0.0:
		return
	_breath_timer = randf_range(4.5, 7.0)
	var s := Sprite2D.new()
	var gt := GradientTexture2D.new()
	gt.fill = GradientTexture2D.FILL_RADIAL
	gt.fill_from = Vector2(0.5, 0.5)
	gt.fill_to = Vector2(1.0, 0.5)
	var g := Gradient.new()
	g.set_color(0, Color(0.9, 0.9, 0.92, 0.5))
	g.set_color(1, Color(0.9, 0.9, 0.92, 0.0))
	gt.gradient = g
	gt.width = 256
	gt.height = 256
	s.texture = gt
	s.position = Vector2(528 + randf_range(-40, 40), 800)
	s.scale = Vector2(0.6, 0.4)
	s.modulate.a = 0.0
	fx_front.add_child(s)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(s, "position:y", 640.0, 2.6).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_SINE)
	tw.tween_property(s, "scale", Vector2(2.6, 1.6), 2.6).set_ease(Tween.EASE_OUT)
	tw.tween_property(s, "modulate:a", 0.35, 0.6)
	tw.chain().tween_property(s, "modulate:a", 0.0, 2.0)
	tw.chain().tween_callback(s.queue_free)

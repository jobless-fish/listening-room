extends Control
## 2.7: the call to Pete Lund. A split frame: our side (the Marlow hall phone) on the left,
## his side (a bottle, a glass, one lamp; never his face) on the right. Between them, the line:
## a red hairline that shivers with whoever is talking.
## Questions can be asked in any order, once each; after `min` answers the player can close the call.
## The dial and the ringing can be clicked through.

var game: Node
var conv: Dictionary
const BASE := Vector2(1056, 792)
const MID := 528.0

var _left: Control
var _right: Control
var _lamp: TextureRect
var _line: Line2D
var _menu: VBoxContainer
var _asked: Array[String] = []
var _pick := ""
var _t := 0.0
var _talk := 0.0
var _voice_bus := -1
var autopilot := false
var _ring: AudioStreamPlayer   # dial and ringback on their own player, so a click can cut them
var _skip_ring := false
var _ring_note: Label

func _ko() -> bool:
	return GameState.lang == "ko"

func _sfx(n: String, db := 0.0) -> void:
	game.call("play_sfx", n, db)

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_voice_bus = AudioServer.get_bus_index("Voice")
	_build()
	modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.8)
	await tw.finished
	# lift, dial, ring (a click skips to the pickup)
	_ring = AudioStreamPlayer.new(); _ring.bus = &"Sfx"; add_child(_ring)
	_ring_note = Ink.label("클릭하면 건너뛴다" if _ko() else "click to skip", 13, "ko" if _ko() else "body", Color(Ink.PAPER, 0.45))
	_ring_note.position = Vector2(MID - 200, 752); _ring_note.size = Vector2(400, 24); _ring_note.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	add_child(_ring_note)
	_sfx("phone_lift", -4.0)
	await _ring_wait(1.2)
	_ring_play("dial", 0.0)
	await _ring_wait(3.8)
	_ring_play("ringback", -6.0)
	await _ring_wait(3.4)
	_ring.stop(); _ring_note.queue_free()
	_sfx("pickup_line")
	var on := create_tween().set_parallel(true)
	on.tween_property(_right, "modulate:a", 1.0, 1.6)
	on.tween_property(_line, "modulate:a", 1.0, 0.6)
	await _wait(0.8)
	await game.call("run", conv["intro"])
	# questions
	while true:
		var opts := _open_options()
		var can_close := _asked.size() >= int(conv.get("min", 2))
		if opts.is_empty():
			break
		_show_menu(opts, can_close)
		_pick = ""
		if autopilot:
			await _wait(1.0)
			_pick = opts[0]["id"] if _asked.size() < int(conv.get("min", 2)) + 1 else "__hangup"
		while _pick == "":
			await get_tree().process_frame
		_hide_menu()
		if _pick == "__hangup":
			await game.call("run", [{"say": {"who": "narr", "en": conv["hangup_en"], "ko": conv["hangup_ko"]}}])
			break
		for o in opts:
			if o["id"] == _pick:
				_asked.append(_pick)
				await game.call("run", [{"say": {"who": "narr", "en": o["en"], "ko": o["ko"]}}])
				await game.call("run", o["do"])
	await game.call("run", conv["closing"])
	# the line clicks; the dial tone; his side goes dark
	_sfx("hangup")
	var off := create_tween().set_parallel(true)
	off.tween_property(_right, "modulate:a", 0.0, 0.25)
	off.tween_property(_line, "modulate:a", 0.0, 0.25)
	await _wait(2.6)
	var out := create_tween(); out.tween_property(self, "modulate:a", 0.0, 1.0)
	await out.finished

func _wait(s: float) -> void:
	await get_tree().create_timer(s, false).timeout

func _ring_play(n: String, db: float) -> void:
	if _skip_ring:
		return
	_ring.stream = load("res://audio/sfx/%s.wav" % n); _ring.volume_db = db; _ring.play()

func _ring_wait(s: float) -> void:
	var t := 0.0
	while t < s and not _skip_ring:
		await get_tree().process_frame
		t += get_process_delta_time()

## Taken before the two halves of the frame (plain Controls that stop the mouse) can swallow it.
func _input(ev: InputEvent) -> void:
	if _skip_ring or _ring == null:
		return
	if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT:
		_skip_ring = true

func _open_options() -> Array:
	var out: Array = []
	for o in conv["options"]:
		if o["id"] in _asked:
			continue
		if not GameState.check(str(o.get("if", ""))):
			continue
		out.append(o)
	return out

# ------------------------------------------------------------------ look
func _build() -> void:
	var bg := ColorRect.new(); bg.color = Ink.INK; bg.size = BASE; add_child(bg)

	# our side: the hall phone, under the hall's grey light
	_left = Control.new(); _left.size = Vector2(MID, BASE.y); add_child(_left)
	var glowL := _radial(Color(Ink.PAPER, 0.10), Vector2(560, 560)); glowL.position = Vector2(-40, 150); _left.add_child(glowL)
	var phone := _prop("res://assets/props/rotary_phone.png", 330.0)
	phone.position = Vector2(90, 296)
	_left.add_child(phone)
	var table := ColorRect.new(); table.color = Color(Ink.PAPER, 0.25); table.size = Vector2(470, 2); table.position = Vector2(30, 574)
	_left.add_child(table)
	var here := Ink.label("말로 가 · 복도" if _ko() else "THE MARLOW HOUSE · HALL", 12, "bold", Color(Ink.PAPER, 0.45))
	here.position = Vector2(40, 40)
	_left.add_child(here)

	# his side: a bottle, a glass, one lamp. We never see him.
	_right = Control.new(); _right.size = Vector2(BASE.x - MID, BASE.y); _right.position = Vector2(MID, 0); add_child(_right)
	_lamp = _radial(Color(1.0, 0.97, 0.88, 0.22), Vector2(620, 620)); _lamp.position = Vector2(-60, 40); _right.add_child(_lamp)
	var bottle := _prop("res://assets/props/bourbon.png", 280.0)
	bottle.position = Vector2(140, 196)
	_right.add_child(bottle)
	var desk := ColorRect.new(); desk.color = Color(Ink.PAPER, 0.25); desk.size = Vector2(440, 2); desk.position = Vector2(40, 574)
	_right.add_child(desk)
	var who := Ink.label(str(conv["name"]), 30, "type", Ink.PAPER)
	who.position = Vector2(40, 40)
	_right.add_child(who)
	var sub := Ink.label(str(conv["sub_ko"] if _ko() else conv["sub_en"]), 12, "bold", Color(Ink.PAPER, 0.45))
	sub.position = Vector2(42, 80)
	_right.add_child(sub)
	_right.modulate.a = 0.0

	# the line between the two
	_line = Line2D.new()
	_line.width = 2.0
	_line.default_color = Ink.RED
	_line.modulate.a = 0.0
	add_child(_line)
	var seam := ColorRect.new(); seam.color = Color(Ink.PAPER, 0.12); seam.size = Vector2(1, BASE.y); seam.position = Vector2(MID, 0)
	add_child(seam)

	_menu = VBoxContainer.new()
	_menu.position = Vector2(46, 92)
	_menu.size = Vector2(460, 300)
	_menu.add_theme_constant_override("separation", 10)
	_menu.visible = false
	add_child(_menu)

func _prop(path: String, w: float) -> TextureRect:
	var tr := TextureRect.new()
	var tex: Texture2D = load(path)
	tr.texture = tex
	tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	tr.size = Vector2(w, w * tex.get_height() / tex.get_width())
	tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return tr

func _radial(c: Color, s: Vector2) -> TextureRect:
	var g := Gradient.new()
	g.set_color(0, c)
	g.set_color(1, Color(c, 0.0))
	var gt := GradientTexture2D.new()
	gt.gradient = g
	gt.fill = GradientTexture2D.FILL_RADIAL
	gt.fill_from = Vector2(0.5, 0.5)
	gt.fill_to = Vector2(1.0, 0.5)
	gt.width = 256; gt.height = 256
	var tr := TextureRect.new()
	tr.texture = gt
	tr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	tr.size = s
	tr.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return tr

# ------------------------------------------------------------------ menu
func _show_menu(opts: Array, can_close: bool) -> void:
	for c in _menu.get_children():
		c.queue_free()
	var head := Ink.label("질문" if _ko() else "ASK", 12, "bold", Color(Ink.PAPER, 0.45))
	_menu.add_child(head)
	for o in opts:
		_menu.add_child(_item(str(o["ko"] if _ko() else o["en"]), str(o["id"])))
	if can_close:
		_menu.add_child(_item(str(conv["hangup_ko"] if _ko() else conv["hangup_en"]), "__hangup", true))
	_menu.visible = true
	_menu.modulate.a = 0.0
	create_tween().tween_property(_menu, "modulate:a", 1.0, 0.4)

func _hide_menu() -> void:
	_menu.visible = false

func _item(text: String, id: String, quiet := false) -> Button:
	var b := Button.new()
	b.text = "—  " + Ink.keep_words(text)
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	b.custom_minimum_size = Vector2(460, 0)
	b.focus_mode = Control.FOCUS_NONE
	b.add_theme_font_override("font", Ink.font("bold"))
	b.add_theme_font_size_override("font_size", 17)
	b.add_theme_color_override("font_color", Color(Ink.PAPER, 0.45 if quiet else 0.75))
	b.add_theme_color_override("font_hover_color", Ink.PAPER)
	b.add_theme_color_override("font_pressed_color", Ink.RED)
	for st in ["normal", "hover", "pressed", "focus"]:
		var s := StyleBoxFlat.new()
		s.bg_color = Color(0, 0, 0, 0.0)
		s.border_color = Ink.RED
		s.border_width_left = 3 if st == "hover" else 0
		s.content_margin_left = 10; s.content_margin_top = 4; s.content_margin_bottom = 4
		b.add_theme_stylebox_override(st, s)
	b.mouse_entered.connect(func(): _sfx("hover", -16.0))
	b.pressed.connect(func():
		_sfx("deck_button", -6.0)
		_pick = id)
	return b

# ------------------------------------------------------------------ alive
func _process(delta: float) -> void:
	_t += delta
	if _lamp:
		_lamp.modulate.a = 0.92 + 0.05 * sin(_t * 1.7) + 0.03 * sin(_t * 13.0)
	var level := 0.0
	if _voice_bus >= 0:
		var db := AudioServer.get_bus_peak_volume_left_db(_voice_bus, 0)
		level = clampf((db + 48.0) / 40.0, 0.0, 1.0)
	_talk = lerpf(_talk, level, 0.35)
	# the line: a hairline from our receiver to his glass, shivering with the voice
	if _line:
		var pts := PackedVector2Array()
		var a := Vector2(400, 440)
		var b := Vector2(MID + 372, 520)
		for i in 49:
			var f := i / 48.0
			var p := a.lerp(b, f)
			p.y += sin(f * PI) * 70.0           # the cord sags
			var wob := sin(f * 40.0 - _t * 18.0) * 7.0 * _talk + sin(f * 9.0 + _t * 2.0) * 1.2
			p.y += wob * sin(f * PI)
			pts.append(p)
		_line.points = pts

extends Control
## Plays a recorded tape (not a ghost): R2 from the boathouse, the answering machine, Dana's tape two, the last tape.
## An ink-drawn machine fills the upper half (two reels or a micro-cassette window, a counter, the label);
## the lines play through the subtitle panel with the counter jumping to each stamp. Lines with "cue_en" are
## sounds on the tape, shown as a bracketed description in the typewriter face, and may fire an sfx.
## tape: {label_en, label_ko, kind: micro|cassette|machine|walkman, lines: [{t, who, en, ko, cue_en, cue_ko, sfx, db, g}]}

var game: Node
var tape: Dictionary
var autopilot := false
const BASE := Vector2(1056, 792)

var _ctr: Label
var _t := 0.0
var _spin := 0.0
var _running := false
var _light := 0.0
var _tex: Texture2D
var _meta: Dictionary = {}
var _rect := Rect2()

func _ko() -> bool: return GameState.lang == "ko"

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var art: String = str(tape.get("art", ""))
	if art != "" and ResourceLoader.exists("res://assets/tapes/%s.png" % art):
		_tex = load("res://assets/tapes/%s.png" % art)
		var j = JSON.parse_string(FileAccess.get_file_as_string("res://assets/tapes/tapes.json"))
		if j is Dictionary: _meta = j.get(art, {})
		var tw0 := 520.0 if tape.get("kind", "") == "cassette" else 440.0
		var sz := Vector2(tw0, tw0 * _tex.get_height() / _tex.get_width())
		_rect = Rect2(Vector2(528 - sz.x / 2, 250 - sz.y / 2), sz)
	var lab := Ink.label(str(tape.get("label_ko" if _ko() else "label_en", "")), 18, "type", Ink.INK)
	lab.position = Vector2(390, 214); lab.size = Vector2(276, 30); lab.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	if _tex:
		# the label is on the tape itself; the caption under it is the localized one
		lab.add_theme_color_override("font_color", Color(Ink.PAPER, 0.7)); lab.add_theme_font_size_override("font_size", 15)
		lab.position = Vector2(278, _rect.end.y + 12); lab.size = Vector2(500, 24)
	lab.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(lab)
	_ctr = Ink.label("00:00", 28, "bold", Ink.RED)
	_ctr.position = Vector2(482, 372); _ctr.mouse_filter = Control.MOUSE_FILTER_IGNORE
	if _tex:
		_ctr.position = Vector2(484, _rect.end.y + 44)
	add_child(_ctr)
	modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.5)
	game.call("play_sfx", "deck_button", -4.0)
	await tw.finished
	var hiss := AudioStreamPlayer.new(); hiss.bus = &"Amb"
	hiss.stream = game.call("loop_stream", "amb", "hiss"); hiss.volume_db = -26.0; add_child(hiss); hiss.play()
	_running = true
	var pm: ShaderMaterial = game.post.material
	for line in tape["lines"]:
		_ctr.text = str(line.get("t", _ctr.text))
		if line.has("sfx"):
			# a sound described on the tape was recorded with it: it goes through the tape's own bus, degraded like
			# the voices. The deck's own buttons and counter are in the room, clean.
			var on_tape: bool = line.has("cue_en")
			game.call("play_sfx", str(line["sfx"]), float(line.get("db", -6.0)) + (3.0 if on_tape else 0.0), &"TapeVoice" if on_tape else &"Sfx")
		var g: float = float(line.get("g", 0.0))
		if g > 0.25:
			pm.set_shader_parameter("glitch", g * 0.5)
			create_tween().tween_method(func(v): pm.set_shader_parameter("glitch", v), g * 0.5, 0.0, 0.8)
		if line.has("cue_en"):
			await game.subs.say({"who": "look", "en": "[" + str(line["cue_en"]) + "]", "ko": "[" + str(line.get("cue_ko", line["cue_en"])) + "]"})
		else:
			_light = 1.0
			await game.subs.say(line)
	_running = false
	game.call("play_sfx", "deck_button", -4.0)
	create_tween().tween_property(hiss, "volume_db", -60.0, 0.8)
	await get_tree().create_timer(0.9).timeout
	var o := create_tween(); o.tween_property(self, "modulate:a", 0.0, 0.5)
	await o.finished

func _process(delta: float) -> void:
	_t += delta
	if _running:
		_spin += delta * 2.4
	_light = maxf(0.0, _light - delta * 0.8)
	queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, BASE), Color(Ink.INK, 0.94))
	if _tex:
		_draw_tape()
		return
	var kind: String = tape.get("kind", "cassette")
	var c := Vector2(528, 300)
	# the machine body: a black slab with paper rims, lit from the upper left
	var body := Rect2(c - Vector2(300, 170), Vector2(600, 330))
	if kind == "machine":
		body = Rect2(c - Vector2(260, 150), Vector2(520, 290))
	draw_rect(body, Color(0.07, 0.065, 0.06))
	draw_rect(body, Color(Ink.PAPER, 0.85), false, 3.0)
	draw_line(body.position + Vector2(6, 6), body.position + Vector2(body.size.x - 6, 6), Ink.PAPER, 2.0)
	# the cassette window with the label strip
	var win := Rect2(c - Vector2(150, 92), Vector2(300, 150))
	if kind == "micro":
		win = Rect2(c - Vector2(110, 80), Vector2(220, 122))
	draw_rect(win, Ink.PAPER)
	draw_rect(Rect2(win.position + Vector2(10, 8), Vector2(win.size.x - 20, 34)), Color(0.94, 0.91, 0.84))
	draw_line(win.position + Vector2(14, 38), win.position + Vector2(win.size.x - 14, 38), Ink.RED, 2.0)
	var r := 26.0 if kind != "micro" else 18.0
	for k in [-1, 1]:
		var rc := Vector2(c.x + k * (win.size.x * 0.27), win.position.y + win.size.y * 0.66)
		draw_circle(rc, r + 6, Ink.INK)
		draw_circle(rc, r - 8, Ink.PAPER)
		for s in 6:
			var a := _spin * (1.0 if k < 0 else 1.15) + s * TAU / 6.0
			draw_line(rc, rc + Vector2(cos(a), sin(a)) * (r - 9), Ink.INK, 3.0)
		draw_circle(rc, 5, Ink.INK)
	# tape between the reels
	draw_line(Vector2(c.x - win.size.x * 0.27, win.position.y + win.size.y * 0.66 + r + 6), Vector2(c.x + win.size.x * 0.27, win.position.y + win.size.y * 0.66 + r + 6), Color(0.3, 0.24, 0.18), 3.0)
	# counter window and buttons
	draw_rect(Rect2(Vector2(470, 366), Vector2(116, 44)), Ink.INK)
	draw_rect(Rect2(Vector2(470, 366), Vector2(116, 44)), Color(Ink.PAPER, 0.6), false, 2.0)
	for i in 5:
		var b := Rect2(Vector2(c.x - 170 + i * 70, body.end.y - 52), Vector2(58, 30))
		draw_rect(b, Ink.PAPER if (i == 1 and _running) else Color(0.16, 0.15, 0.14))
		draw_rect(b, Color(Ink.PAPER, 0.7), false, 2.0)
	# the record light (red, the accent) pulses with each spoken line
	var lc := Vector2(body.end.x - 40, body.position.y + 36)
	draw_circle(lc, 9, Color(0.25, 0.05, 0.05))
	draw_circle(lc, 7, Color(Ink.RED, 0.3 + 0.7 * (_light if _running else 0.0)))
	if kind == "machine":
		# answering-machine speaker grille
		for i in 7:
			draw_line(Vector2(body.position.x + 30, body.position.y + 60 + i * 14), Vector2(body.position.x + 120, body.position.y + 60 + i * 14), Color(Ink.PAPER, 0.5), 2.0)

## The drawn tape (assets/tapes), lying a little crooked, with its hubs turning; the counter and the record light under it.
func _draw_tape() -> void:
	var tilt := -0.025
	draw_set_transform(_rect.get_center(), tilt, Vector2.ONE)
	var local := Rect2(-_rect.size / 2, _rect.size)
	draw_rect(Rect2(local.position + Vector2(10, 12), local.size), Color(0, 0, 0, 0.45))
	draw_texture_rect(_tex, local, false)
	var k := _rect.size.x / float(_meta.get("size", [_tex.get_width(), 0])[0])
	var hr: float = float(_meta.get("hub_r", 30.0)) * k
	var hubs: Array = _meta.get("hubs", [])
	for i in hubs.size():
		var hc := local.position + Vector2(hubs[i][0], hubs[i][1]) * k
		draw_circle(hc, hr * 0.98, Ink.PAPER)
		draw_arc(hc, hr * 0.98, 0, TAU, 32, Ink.INK, 2.0)
		draw_circle(hc, hr * 0.42, Ink.INK)
		var sp := _spin * (1.0 if i == 0 else 1.25)
		for t in 6:
			var a := sp + t * TAU / 6.0
			draw_colored_polygon(PackedVector2Array([hc + Vector2(cos(a - 0.16), sin(a - 0.16)) * hr * 0.40,
				hc + Vector2(cos(a), sin(a)) * hr * 0.64, hc + Vector2(cos(a + 0.16), sin(a + 0.16)) * hr * 0.40]), Ink.INK)
		draw_circle(hc, hr * 0.2, Ink.PAPER)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	# counter window and the record light
	var cb := Rect2(Vector2(470, _rect.end.y + 40), Vector2(116, 44))
	draw_rect(cb, Ink.INK); draw_rect(cb, Color(Ink.PAPER, 0.6), false, 2.0)
	var lc := Vector2(cb.end.x + 30, cb.get_center().y)
	draw_circle(lc, 9, Color(0.25, 0.05, 0.05))
	draw_circle(lc, 7, Color(Ink.RED, 0.3 + 0.7 * (_light if _running else 0.0)))

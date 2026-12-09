extends Control
## P12, the interview. Helen in Richard's chair, against the study window: a silhouette, never a face.
## Openness 0..4 (four ticks by the recorder). Evidence in a respectful order opens her up; a Layer-3 item
## shown too early is a misstep ("Not like that.", -1), and a second misstep ends it. After any Layer-3 item
## the closing question; openness 4 with the recorder in view gives the admission clip.
## A talk option may carry "gain" (asking what she was protecting wins back a tick after a misstep).
## HINT (top right) reads pz["hints"] in order, one tier per press.
## The whole conversation is data (pz); see tools/ch5_content.py.

var game: Node
var pz: Dictionary
var autopilot := false
const BASE := Vector2(1056, 792)

var openness := 0
var missteps := 0
var shown := {}          # evidence ids presented
var talked := {}
var layer3 := false
var visible_recorder := false
var _menu: VBoxContainer
var _meter: Label
var _t := 0.0
var _speaking := 0.0
var _pick := ""
var _hint_i := 0

func _ko() -> bool: return GameState.lang == "ko"
func _say(lines: Array) -> void:
	_speaking = 1.0
	await game.call("run", lines)
	_speaking = 0.0

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_meter = Ink.label("", 14, "bold", Ink.PAPER); _meter.position = Vector2(820, 24); add_child(_meter)
	var goal := Ink.label(str(game.call("goal_text", "p12")), 14, "ko" if _ko() else "body", Color(Ink.PAPER, 0.8))
	goal.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; goal.position = Vector2(28, 20); goal.size = Vector2(760, 44); add_child(goal)
	_menu = VBoxContainer.new(); _menu.position = Vector2(560, 150); _menu.custom_minimum_size = Vector2(470, 0)
	_menu.add_theme_constant_override("separation", 6); add_child(_menu)
	if not pz.get("hints", []).is_empty():
		var hb := Button.new(); hb.text = "힌트" if _ko() else "HINT"
		hb.add_theme_font_override("font", Ink.font("bold")); hb.add_theme_font_size_override("font_size", 14)
		hb.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.95)))
		hb.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.96), Ink.RED))
		hb.add_theme_color_override("font_color", Ink.PAPER)
		hb.position = Vector2(946, 56); hb.pressed.connect(_on_hint); add_child(hb)
	_update_meter()
	modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 1.2)
	await tw.finished
	await _say(pz.get("intro", []))
	# opening: where the recorder goes
	var op: Dictionary = pz["opening"]
	var k := await _choose([op["a"], op["b"]], 1)
	if k == 1:
		visible_recorder = true; openness += 1
		await _say(op["b_reply"])
	else:
		await _say(op["a_reply"])
	_update_meter()
	await _say(pz["layer1"])
	var l2_said := false
	var ended_early := false
	while true:
		if openness >= 2 and not l2_said:
			l2_said = true
			await _say(pz["layer2_intro"])
		var opts: Array = []
		var keys: Array = []
		for t in pz["talk"]:
			if talked.has(t["id"]) or openness < int(t.get("need_open", 0)): continue
			opts.append({"en": "“" + t["en"] + "”", "ko": "“" + t["ko"] + "”"}); keys.append("t:" + t["id"])
		# kept the recorder in a pocket at the start? It can still go on the desk (no tick for it this late)
		if not visible_recorder and pz.has("recorder_late"):
			var rl: Dictionary = pz["recorder_late"]
			opts.append({"en": "◉ " + str(rl["en"]), "ko": "◉ " + str(rl["ko"])}); keys.append("rec")
		for e in pz["evidence"]:
			if shown.has(e["id"]) or not GameState.check(e["have"]): continue
			opts.append({"en": "▣ " + e["en"], "ko": "▣ " + e["ko"]}); keys.append("e:" + e["id"])
		if layer3:
			opts.append(pz["final"]["ask"]); keys.append("final")
		if opts.is_empty():
			keys.append("final"); opts.append(pz["final"]["ask"])
		var pick: String = keys[await _choose(opts, _auto_pick(keys))]
		if pick == "final":
			break
		if pick == "rec":
			visible_recorder = true
			await _say(pz["recorder_late"].get("lines", []))
			_update_meter()
			continue
		if pick.begins_with("t:"):
			var id := pick.substr(2); talked[id] = true
			for t in pz["talk"]:
				if t["id"] == id:
					await _say(t["lines"])
					if int(t.get("gain", 0)) > 0:
						openness = mini(4, openness + int(t["gain"])); _update_meter()
			continue
		var eid := pick.substr(2)
		var e: Dictionary = {}
		for x in pz["evidence"]:
			if x["id"] == eid: e = x
		if e.get("layer3", false) and openness < 3:
			missteps += 1
			game.call("play_sfx", "glitch", -12.0)
			if missteps >= 2:
				await _say(pz["end_early"]); ended_early = true
				break
			openness = maxi(0, openness - 1); _update_meter()
			await _say(pz["misstep"] + (pz.get("misstep_first", []) if missteps == 1 else []))
			continue
		var req: String = e.get("requires", "")
		if req != "" and not shown.has(req):
			await _say(e["deflect"])
			continue
		shown[eid] = true
		await _say(e["lines"])
		if e.get("layer3", false):
			layer3 = true
		openness = mini(4, openness + int(e.get("gain", 0))); _update_meter()
	if not ended_early:
		var fin: Dictionary = pz["final"]
		await _say(fin["lines"])
		var r := await _choose(fin["options"], 0)
		GameState.set_flag(StringName(fin["options"][r]["flag"]))
		await _say(fin["options"][r].get("lines", []))
		if openness >= 4 and visible_recorder and shown.has("E1") and shown.has("E3") and shown.has("E6"):
			await _say(pz["admission"])
			GameState.set_flag(&"admission_clip")
		else:
			await _say(pz["no_admission"])
		var gb: Dictionary = pz["goodbye"]
		await _say(gb["lines"])
		var g := await _choose(gb["options"], 0)
		await _say(gb["options"][g]["lines"])
	else:
		GameState.set_flag(&"interview_early")
	GameState.set_flag(&"interview_done")
	var o := create_tween(); o.tween_property(self, "modulate:a", 0.0, 1.0)
	await o.finished

## One hint tier per press, never over a line that is still playing; the choices wait while it speaks.
func _on_hint() -> void:
	var h: Array = pz.get("hints", [])
	if h.is_empty() or _speaking > 0.0: return
	_menu.visible = false
	await _say([h[mini(_hint_i, h.size() - 1)]])
	_hint_i += 1
	_menu.visible = true

func _auto_pick(keys: Array) -> int:
	for want in ["e:E1", "e:E2", "e:E3", "e:E6", "t:protect", "e:E5", "e:E4", "e:E7", "final"]:
		var i := keys.find(want)
		if i >= 0: return i
	return 0

func _choose(opts: Array, auto_i: int) -> int:
	for c in _menu.get_children(): c.queue_free()
	_pick = ""
	for j in opts.size():
		var b := Button.new(); b.text = Ink.t(opts[j]); b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; b.custom_minimum_size = Vector2(470, 0)
		b.add_theme_font_override("font", Ink.font("ko" if _ko() else "body")); b.add_theme_font_size_override("font_size", 15)
		b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.06, 0.055, 0.05, 0.94)))
		b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.96), Ink.RED))
		b.add_theme_color_override("font_color", Ink.PAPER)
		b.pressed.connect(func(): _pick = str(j))
		_menu.add_child(b)
	if autopilot:
		await get_tree().create_timer(0.8, false).timeout
		_pick = str(auto_i)
	while _pick == "":
		await get_tree().process_frame
	for c in _menu.get_children(): c.queue_free()
	game.call("play_sfx", "deck_button", -12.0)
	return int(_pick)

func _update_meter() -> void:
	var s := ""
	for i in 4: s += "■ " if i < openness else "□ "
	_meter.text = ("마음을 연 정도  " if _ko() else "OPENNESS  ") + s

func _process(delta: float) -> void:
	_t += delta
	queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, BASE), Ink.INK)
	# the study window behind her: night, the slats of the blind as paper bars
	var win := Rect2(90, 70, 380, 430)
	draw_rect(win, Color(0.10, 0.10, 0.11))
	for i in 13:
		var y := win.position.y + 14 + i * 32
		draw_rect(Rect2(win.position.x + 10, y, win.size.x - 20, 14), Color(Ink.PAPER, 0.85))
	# Helen: a seated silhouette in a wool coat, hair set, head turned a little toward the window
	var cx := 290.0; var by := 610.0
	var breathe := sin(_t * 1.3) * 2.0
	var body := PackedVector2Array([Vector2(cx - 150, BASE.y), Vector2(cx - 140, by - 120), Vector2(cx - 92, by - 230 + breathe),
		Vector2(cx - 34, by - 262 + breathe), Vector2(cx + 34, by - 262 + breathe), Vector2(cx + 96, by - 226 + breathe),
		Vector2(cx + 142, by - 110), Vector2(cx + 156, BASE.y)])
	draw_colored_polygon(body, Ink.INK)
	draw_polyline(PackedVector2Array([Vector2(cx - 92, by - 230 + breathe), Vector2(cx - 140, by - 120), Vector2(cx - 150, BASE.y)]), Color(Ink.PAPER, 0.8), 2.0)
	# collar
	draw_colored_polygon(PackedVector2Array([Vector2(cx - 40, by - 262 + breathe), Vector2(cx, by - 200 + breathe), Vector2(cx + 40, by - 262 + breathe), Vector2(cx + 56, by - 240 + breathe), Vector2(cx, by - 176 + breathe), Vector2(cx - 58, by - 240 + breathe)]), Color(0.03, 0.03, 0.03))
	# neck and head (set hair), rim light on the window side only
	draw_rect(Rect2(cx - 20, by - 300 + breathe, 40, 44), Ink.INK)
	var hc := Vector2(cx + 6, by - 340 + breathe)
	draw_circle(hc, 52, Ink.INK)
	draw_circle(hc + Vector2(-6, -18), 50, Ink.INK)
	draw_arc(hc + Vector2(-6, -10), 56, PI * 0.62, PI * 1.38, 24, Color(Ink.PAPER, 0.9), 2.5)
	# the right of the room: a filing cabinet in the dark, Richard's lamp, the Royal under its light
	var cab := Rect2(900, 250, 130, 440)
	draw_rect(cab, Color(0.035, 0.033, 0.03))
	for k in 3:
		var dy := cab.position.y + 22 + k * 140
		draw_rect(Rect2(cab.position.x + 12, dy, cab.size.x - 24, 120), Color(Ink.PAPER, 0.18), false, 1.5)
		draw_rect(Rect2(cab.position.x + 46, dy + 18, 38, 12), Color(Ink.PAPER, 0.35), false, 1.0)
	var flick := 0.92 + 0.08 * sin(_t * 7.0) * sin(_t * 2.3)
	var cone := PackedVector2Array([Vector2(700, 470), Vector2(560, 690), Vector2(900, 690)])
	draw_colored_polygon(cone, Color(Ink.PAPER, 0.10 * flick))
	draw_line(Vector2(760, 690), Vector2(760, 500), Color(Ink.PAPER, 0.5), 3.0)
	draw_line(Vector2(760, 500), Vector2(716, 462), Color(Ink.PAPER, 0.5), 3.0)
	draw_colored_polygon(PackedVector2Array([Vector2(676, 470), Vector2(724, 440), Vector2(744, 470)]), Ink.INK)
	draw_polyline(PackedVector2Array([Vector2(676, 470), Vector2(724, 440), Vector2(744, 470)]), Color(Ink.PAPER, 0.8), 2.0)
	# the typewriter: a black hump with paper rims where the lamp catches it, a sheet in the roller
	draw_colored_polygon(PackedVector2Array([Vector2(610, 690), Vector2(626, 640), Vector2(700, 622), Vector2(810, 622), Vector2(838, 650), Vector2(846, 690)]), Ink.INK)
	draw_rect(Rect2(668, 572, 120, 52), Color(Ink.PAPER, 0.82))
	for k in 3:
		draw_line(Vector2(680, 586 + k * 10), Vector2(680 + 70 - k * 18, 586 + k * 10), Color(Ink.INK, 0.6), 1.5)
	draw_line(Vector2(626, 640), Vector2(700, 622), Color(Ink.PAPER, 0.7), 2.0)
	draw_line(Vector2(700, 622), Vector2(810, 622), Color(Ink.PAPER, 0.7), 2.0)
	for k in 9:
		draw_circle(Vector2(640 + k * 22, 668), 4, Color(Ink.PAPER, 0.35))
	# the recorder on the desk (only if put where she can see it), its red light pulsing
	draw_rect(Rect2(40, 690, 1000, 110), Color(0.08, 0.075, 0.07))
	draw_line(Vector2(40, 690), Vector2(1040, 690), Color(Ink.PAPER, 0.6), 2.0)
	if visible_recorder:
		draw_rect(Rect2(470, 646, 90, 52), Color(0.14, 0.13, 0.12)); draw_rect(Rect2(470, 646, 90, 52), Color(Ink.PAPER, 0.7), false, 2.0)
		draw_circle(Vector2(548, 658), 5, Color(Ink.RED, 0.5 + 0.5 * sin(_t * 3.0)))
	else:
		draw_circle(Vector2(1010, 770), 4, Color(Ink.RED, 0.3 + 0.3 * sin(_t * 3.0)))

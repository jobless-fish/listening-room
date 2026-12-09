extends Control
## P4: restore the warped micro-cassette. Chase the wow with the SPEED wheel (mouse wheel or drag),
## set HISS so the voice comes out of the noise without going dull. Hold the needle in the green for
## HOLD seconds with clarity over 70% to restore a section; each section then plays clean.
## Tuned against a simulated human (0.25-0.6 s reaction, notch-by-notch wheel): the wow drifts slowly,
## the green band is wide, holding the needle in it steadies the tape (GRIP), and slipping out only
## drains the progress slowly. Run with --human to have the autopilot play it that way.
## For players who never find the HISS slider: after 30 s with the clarity never over the line, the hint
## line says so by itself; after 3 minutes on one section a small button lets them make do and move on.

var game: Node
var tape: Dictionary
const HOLD := 7.0
const TOL := 0.2          # half-width of the green band
const GRIP := 0.6         # the wow slows to this while the needle is held in the green
const DECAY := 0.8        # progress lost per second outside the band
const DRIFT := 1.2        # wow speed
const ASSIST_AFTER := 60.0   # seconds stuck on one section before the green band starts to widen
const ASSIST_MAX := 0.75     # ...up to this much wider, a minute later
const NUDGE_AFTER := 30.0    # seconds with the clarity never over the line before the hint line says to use HISS
const GIVE_UP_AFTER := 180.0 # seconds on one section before "make do with what I can hear" appears
const BASE := Vector2(1056, 792)

var wheel := 0.0          # player's speed correction
var hiss := 0.35          # 0 = no reduction, 1 = full (starts a short push from the line)
var _t := 0.0
var _hold := 0.0
var _section := 0
var _done_section := false
var _drag := ""
var _needle := 0.0
var _clarity := 0.0
var _voice: AudioStreamPlayer
var _noise: AudioStreamPlayer
var _bus := -1
var _lp: AudioEffectLowPassFilter
var _sub: RichTextLabel
var _info: Label
var _sec_label: Label
var _hint_label: Label
var _wheel_rect := Rect2(150, 300, 90, 260)
var _hiss_rect := Rect2(330, 600, 400, 40)
var _gauge_c := Vector2(528, 430)
var autopilot := false
var human := false        # autopilot plays like a person: late, notch by notch
var _tt := 0.0            # tape time: slows while held
var _seen: Array[float] = []
var _next_notch := 0.0
var _rng := RandomNumberGenerator.new()
var _sec_t := 0.0
var _clear_once := false  # has the clarity ever been over the line?
var _give_up: Button

func _ready() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bi := AudioServer.get_bus_index("Restore")
	if bi == -1:
		AudioServer.add_bus(); bi = AudioServer.bus_count - 1
		AudioServer.set_bus_name(bi, "Restore"); AudioServer.set_bus_send(bi, "Voice")
		_lp = AudioEffectLowPassFilter.new(); AudioServer.add_bus_effect(bi, _lp)
		var pitch := AudioEffectPitchShift.new(); AudioServer.add_bus_effect(bi, pitch)
	else:
		_lp = AudioServer.get_bus_effect(bi, 0)
	_bus = bi
	_voice = AudioStreamPlayer.new(); _voice.bus = &"Restore"; add_child(_voice)
	_noise = AudioStreamPlayer.new(); _noise.bus = &"Sfx"; add_child(_noise)
	_noise.stream = game.call("loop_stream", "amb", "static")
	_sub = RichTextLabel.new()
	_sub.bbcode_enabled = true; _sub.fit_content = true; _sub.scroll_active = false
	_sub.position = Vector2(110, 120); _sub.size = Vector2(836, 120)
	_sub.add_theme_font_override("normal_font", Ink.font("body"))
	_sub.add_theme_font_size_override("normal_font_size", 22)
	_sub.add_theme_color_override("default_color", Ink.PAPER)
	_sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_sub.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_sub.install_effect(CensorEffect.new())
	add_child(_sub)
	_sec_label = Ink.label("", 16, "bold", Ink.DIM); _sec_label.position = Vector2(40, 30); add_child(_sec_label)
	_info = Ink.label("", 15, "body", Ink.DIM); _info.position = Vector2(40, 716); _info.size = Vector2(980, 56); add_child(_info)
	_info.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_info.text = Ink.keep_words("① 잡음 줄이기 막대를 끌어 선명도를 빨간 선 위로 · ② 마우스 휠(또는 속도 바퀴를 위아래로 끌기)로 바늘을 초록 칸에 · 아래 막대가 다 차면 복원") if GameState.lang == "ko" else "① Drag the HISS slider until CLARITY is above the red line · ② mouse wheel (or drag the SPEED wheel up and down) to keep the needle in the green · the section is restored when the bar fills"
	_hint_label = Ink.label("", 16, "body", Color(0.85, 0.55, 0.5)); _hint_label.position = Vector2(40, 58); _hint_label.size = Vector2(820, 50)
	_hint_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; add_child(_hint_label)
	var hb := Button.new(); hb.text = "힌트" if GameState.lang == "ko" else "HINT"
	hb.focus_mode = Control.FOCUS_NONE; hb.position = Vector2(930, 24)
	hb.add_theme_font_override("font", Ink.font("bold")); hb.add_theme_font_size_override("font_size", 15)
	hb.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.85)))
	hb.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
	hb.add_theme_color_override("font_color", Ink.PAPER)
	hb.pressed.connect(_on_hint); add_child(hb)
	_give_up = Button.new(); _give_up.text = "대충 알아듣고 넘어간다" if GameState.lang == "ko" else "Make do with what I can hear"
	_give_up.focus_mode = Control.FOCUS_NONE; _give_up.position = Vector2(760, 652); _give_up.visible = false
	_give_up.add_theme_font_override("font", Ink.font("ko" if GameState.lang == "ko" else "body")); _give_up.add_theme_font_size_override("font_size", 14)
	_give_up.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.85)))
	_give_up.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
	_give_up.add_theme_color_override("font_color", Color(Ink.PAPER, 0.75))
	_give_up.pressed.connect(func():
		_give_up.visible = false
		_done_section = true)
	add_child(_give_up)
	_rng.seed = 7
	modulate.a = 0.0

func play() -> void:
	create_tween().tween_property(self, "modulate:a", 1.0, 0.6)
	var sections: Array = tape["sections"]
	_noise.play()
	for i in sections.size():
		_section = i
		_hold = 0.0
		_sec_t = 0.0
		_done_section = false
		_sec_label.text = ("테이프 R3 · 구간 %d / %d" if GameState.lang == "ko" else "TAPE R3 · SECTION %d / %d") % [i + 1, sections.size()] + "   " + str(game.call("goal_text", "restore"))
		var lines: Array = sections[i]
		var li := 0
		while not _done_section:
			# loop the section's damaged audio until it is held clean
			var line: Dictionary = lines[li % lines.size()]
			_play_line(line)
			while _voice.playing and not _done_section:
				await get_tree().process_frame
			li += 1
			await get_tree().create_timer(0.3, false).timeout
		_voice.stop()
		print("[restore] section %d held in %.1f s" % [i + 1, _sec_t])
		game.call("play_sfx", "deck_button")
		_sub.text = ""
		var tw := create_tween(); tw.tween_property(self, "modulate:a", 0.25, 0.4); await tw.finished
		_noise.volume_db = -30.0
		AudioServer.set_bus_bypass_effects(_bus, true)
		for line in lines:
			await game.subs.say(line)
		AudioServer.set_bus_bypass_effects(_bus, false)
		var tw2 := create_tween(); tw2.tween_property(self, "modulate:a", 1.0, 0.4); await tw2.finished
	_noise.stop()
	var tw3 := create_tween(); tw3.tween_property(self, "modulate:a", 0.0, 0.6); await tw3.finished

func _on_hint() -> void:
	var h: String = game.call("next_hint", "obj_restore")
	if h != "":
		_hint_label.text = "▸ " + (Ink.keep_words(h) if GameState.lang == "ko" else h)
		game.call("play_sfx", "paper", -10.0)

## The green band's half-width: after a minute stuck on one section it slowly widens (a quiet assist).
func _tol() -> float:
	return TOL * (1.0 + clampf((_sec_t - ASSIST_AFTER) / 60.0, 0.0, ASSIST_MAX))

func _play_line(line: Dictionary) -> void:
	var key: String = "%s|%s" % [line["who"], line["en"]]
	var vi: Dictionary = game.subs.voice_index.get(key, {})
	if vi.is_empty():
		return
	_voice.stream = load(vi["file"])
	_voice.play()
	_sub.set_meta("line", line)

func _wow(t: float) -> float:
	t *= DRIFT
	return 0.5 * sin(t * 0.42) + 0.22 * sin(t * 1.05 + 1.3)

func _human(delta: float) -> void:
	# sees the needle ~0.4 s late and a little wrong, rolls the wheel a notch at a time (about 6 a second)
	_seen.append(_needle)
	var k := int(0.4 / maxf(delta, 0.001))
	var seen: float = (_seen[_seen.size() - 1 - k] if _seen.size() > k else 0.0) + _rng.randfn(0.0, 0.05)
	if _seen.size() > 600: _seen = _seen.slice(-300)
	if _t >= _next_notch and absf(seen) > _tol() * 0.45:
		var ev := InputEventMouseButton.new(); ev.pressed = true; ev.position = _wheel_rect.get_center()
		ev.button_index = MOUSE_BUTTON_WHEEL_UP if seen > 0.0 else MOUSE_BUTTON_WHEEL_DOWN
		_gui_input(ev)
		_next_notch = _t + _rng.randf_range(0.12, 0.23)
	# drags the hiss slider over once, a bit past the sweet spot, then back
	if _t > 1.0 and _t < 1.1:
		var e := InputEventMouseButton.new(); e.button_index = MOUSE_BUTTON_LEFT; e.pressed = true
		e.position = Vector2(_hiss_rect.position.x + _hiss_rect.size.x * 0.75, _hiss_rect.get_center().y); _gui_input(e)
		e = InputEventMouseButton.new(); e.button_index = MOUSE_BUTTON_LEFT; e.pressed = false; _gui_input(e)
	elif _t > 2.5 and _t < 2.6:
		var e2 := InputEventMouseButton.new(); e2.button_index = MOUSE_BUTTON_LEFT; e2.pressed = true
		e2.position = Vector2(_hiss_rect.position.x + _hiss_rect.size.x * 0.6, _hiss_rect.get_center().y); _gui_input(e2)
		e2 = InputEventMouseButton.new(); e2.button_index = MOUSE_BUTTON_LEFT; e2.pressed = false; _gui_input(e2)

func _process(delta: float) -> void:
	_t += delta
	_sec_t += delta
	human = autopilot and "--human" in OS.get_cmdline_user_args()
	if human:
		_human(delta)
	elif autopilot:
		wheel = lerpf(wheel, _wow(_tt), clampf(delta * 5.0, 0.0, 1.0))
		hiss = lerpf(hiss, 0.62, clampf(delta * 1.5, 0.0, 1.0))
	_needle = clampf(_wow(_tt) - wheel, -1.2, 1.2)
	_clarity = clampf(100.0 * (1.0 - absf(hiss - 0.62) / 0.6), 0.0, 100.0)
	if _clarity > 70.0:
		_clear_once = true
	elif not _clear_once and _t > NUDGE_AFTER and _hint_label.text == "":
		_hint_label.text = "▸ " + ("먼저 '잡음 줄이기' 막대를 오른쪽으로 끌어 보자. 선명도가 빨간 선을 넘을 때까지." if GameState.lang == "ko" else "First drag the HISS slider to the right, until CLARITY is over the red line.")
	_give_up.visible = _sec_t > GIVE_UP_AFTER and not _done_section
	var tol := _tol()
	var ok := absf(_needle) < tol and _clarity > 70.0
	_tt += delta * (GRIP if absf(_needle) < tol else 1.0)
	if not _done_section:
		_hold = _hold + delta if ok else maxf(0.0, _hold - delta * DECAY)
		if _hold >= HOLD:
			_done_section = true
	# sound follows the controls
	_voice.pitch_scale = clampf(1.0 + _needle * 0.18, 0.6, 1.5)
	_noise.volume_db = lerpf(0.0, -26.0, hiss)
	if _lp:
		_lp.cutoff_hz = lerpf(9000.0, 700.0, clampf((hiss - 0.62) / 0.38, 0.0, 1.0))
	# subtitle degrades with damage
	if _sub.has_meta("line") and not _done_section:
		var line: Dictionary = _sub.get_meta("line")
		var dmg := clampf(absf(_needle) * 1.2 + (100.0 - _clarity) / 100.0, 0.0, 1.0)
		_sub.text = _garble(Ink.t(line), dmg)
	queue_redraw()

func _garble(s: String, amt: float) -> String:
	var rng := RandomNumberGenerator.new(); rng.seed = int(_t * 7.0)
	var out := ""
	var tag := false
	for ch in s:
		if ch == "[": tag = true
		if tag:
			out += ch
			if ch == "]": tag = false
			continue
		out += ("#%&?_/|~"[rng.randi() % 8] if ch != " " and rng.randf() < amt * 0.85 else ch)
	return out

func _gui_input(ev: InputEvent) -> void:
	if ev is InputEventMouseButton:
		if ev.pressed and ev.button_index == MOUSE_BUTTON_WHEEL_UP: wheel += 0.05
		elif ev.pressed and ev.button_index == MOUSE_BUTTON_WHEEL_DOWN: wheel -= 0.05
		elif ev.button_index == MOUSE_BUTTON_LEFT:
			if ev.pressed:
				if _wheel_rect.grow(30).has_point(ev.position): _drag = "wheel"
				elif _hiss_rect.grow(24).has_point(ev.position): _drag = "hiss"; _set_hiss(ev.position.x)
			else:
				_drag = ""
	elif ev is InputEventMouseMotion and _drag != "":
		if _drag == "wheel": wheel -= ev.relative.y * 0.004
		else: _set_hiss(ev.position.x)
	wheel = clampf(wheel, -1.2, 1.2)

func _set_hiss(x: float) -> void:
	hiss = clampf((x - _hiss_rect.position.x) / _hiss_rect.size.x, 0.0, 1.0)

func _draw() -> void:
	var P := Ink.PAPER; var K := Ink.INK; var R := Ink.RED
	draw_rect(Rect2(Vector2.ZERO, BASE), Color(K, 0.92))
	var f := Ink.font("bold")
	var ko := GameState.lang == "ko"
	# gauge
	var c := _gauge_c; var rad := 170.0
	draw_arc(c, rad, PI * 1.15, PI * 1.85, 64, Color(P, 0.5), 3.0)
	var tol := _tol()
	var g0 := PI * 1.5 - tol * 0.6; var g1 := PI * 1.5 + tol * 0.6
	draw_arc(c, rad - 12, g0, g1, 16, Color(0.55, 0.75, 0.5), 16.0)   # the green band (UI exception)
	for i in 15:
		var a := PI * 1.15 + (PI * 0.7) * i / 14.0
		draw_line(c + Vector2.from_angle(a) * (rad - 4), c + Vector2.from_angle(a) * (rad + 8), Color(P, 0.7), 2.0)
	var na := PI * 1.5 + _needle * 0.6
	draw_line(c, c + Vector2.from_angle(na) * (rad + 14), R if absf(_needle) >= tol else P, 3.0)
	draw_circle(c, 9, P)
	draw_string(f, c + Vector2(-90, 40), "흔들림 WOW" if ko else "WOW", HORIZONTAL_ALIGNMENT_CENTER, 180, 16, Color(P, 0.7))
	# speed wheel (knurled)
	var w := _wheel_rect
	draw_rect(w, Color(0.12, 0.11, 0.1))
	for i in 26:
		var y := fposmod(i * 10.0 + wheel * 160.0, w.size.y)
		draw_line(Vector2(w.position.x + 6, w.position.y + y), Vector2(w.end.x - 6, w.position.y + y), Color(P, 0.25 + 0.5 * sin(PI * y / w.size.y)), 2.0)
	draw_rect(w, P, false, 2.0)
	draw_string(f, Vector2(w.position.x - 20, w.end.y + 30), "속도 SPEED" if ko else "SPEED", HORIZONTAL_ALIGNMENT_CENTER, 130, 16, P)
	# hiss slider
	var h := _hiss_rect
	draw_line(Vector2(h.position.x, h.get_center().y), Vector2(h.end.x, h.get_center().y), Color(P, 0.6), 3.0)
	var hx := h.position.x + hiss * h.size.x
	draw_rect(Rect2(hx - 10, h.position.y, 20, h.size.y), P)
	draw_string(f, Vector2(h.position.x, h.position.y - 12), "잡음 줄이기 HISS" if ko else "HISS", HORIZONTAL_ALIGNMENT_LEFT, 260, 16, P)
	# clarity meter
	var m := Rect2(820, 300, 40, 260)
	draw_rect(m, Color(P, 0.15))
	var fh := m.size.y * _clarity / 100.0
	draw_rect(Rect2(m.position.x, m.end.y - fh, m.size.x, fh), P if _clarity > 70.0 else Color(P, 0.45))
	var ty := m.end.y - m.size.y * 0.7
	draw_line(Vector2(m.position.x - 8, ty), Vector2(m.end.x + 8, ty), R, 2.0)
	draw_string(f, Vector2(m.position.x - 45, m.end.y + 30), "선명도" if ko else "CLARITY", HORIZONTAL_ALIGNMENT_CENTER, 130, 16, P)
	# hold progress
	var hp := Rect2(330, 680, 400, 10)
	draw_rect(hp, Color(P, 0.15))
	draw_rect(Rect2(hp.position, Vector2(hp.size.x * clampf(_hold / HOLD, 0, 1), hp.size.y)), P)

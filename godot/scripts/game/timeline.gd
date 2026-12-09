extends Control
## P8 "Time and light": a strip of masking tape across the board is the night of Oct 26, 20:00 to 24:00 (t0..t1).
## Pick a card, then click the tape where it belongs (snaps to 5 minutes). A card sticks if it is within
## its window; otherwise it falls back and the producer says what's off. Some cards have to be worked out
## (Helen reaching the dock = potluck + drive). When every card is up, two questions settle claim C4.
## pz: {title_en/ko, intro:[say], t0, t1, cards:[{id, en, ko, lo, hi, miss:{say}}], questions:[{en, ko, options:[{en,ko,ok}], wrong:{say}}], solved:[say], hint:[say]}

var game: Node
var pz: Dictionary
var autopilot := false
const BASE := Vector2(1056, 792)
var _ink: Control
const X0 := 70.0
const X1 := 990.0
const AY := 300.0

var _cards := {}        # id -> {btn, data, placed, at}
var _sel := ""
var _busy := false
var _hint_i := 0
var _done := false
var _qbox: VBoxContainer
var _sub: Label           # the goal, or the source of the card under the mouse

func _ko() -> bool: return GameState.lang == "ko"
func _say(lines: Array) -> void: await game.call("run", lines)
func _x(h: float) -> float: return X0 + (h - float(pz["t0"])) / (float(pz["t1"]) - float(pz["t0"])) * (X1 - X0)
func _h(x: float) -> float: return float(pz["t0"]) + (x - X0) / (X1 - X0) * (float(pz["t1"]) - float(pz["t0"]))
func _hm(h: float) -> String:
	var m := int(round(h * 60.0)); return "%02d:%02d" % [m / 60, m % 60]

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bg := ColorRect.new(); bg.color = Color(0.05, 0.045, 0.04, 0.97); bg.size = BASE; bg.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(bg)
	if ResourceLoader.exists("res://assets/board/board_bg.png"):
		var cork := TextureRect.new(); cork.texture = load("res://assets/board/board_bg.png"); cork.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; cork.size = BASE
		cork.modulate = Color(1, 1, 1, 0.5); cork.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(cork)
	_ink = Control.new(); _ink.size = BASE; _ink.mouse_filter = Control.MOUSE_FILTER_IGNORE; _ink.draw.connect(_draw_ink); add_child(_ink)
	var head := Ink.label(Ink.t(pz, "title"), 18, "bold", Ink.RED); head.position = Vector2(28, 18); add_child(head)
	_sub = Ink.label("", 14, "ko" if _ko() else "body", Ink.PAPER)
	_sub.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; _sub.position = Vector2(28, 46); _sub.size = Vector2(1000, 44)
	add_child(_sub)
	_show_goal()
	var i := 0
	var order: Array = pz["cards"].duplicate(); order.shuffle()
	for cd in order:
		var b := Button.new(); b.text = Ink.t(cd)
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		b.custom_minimum_size = Vector2(232, 70); b.size = Vector2(232, 70)
		b.position = Vector2(34 + (i % 4) * 250, 470 + (i / 4) * 84)
		b.add_theme_font_override("font", Ink.font("ko" if _ko() else "type")); b.add_theme_font_size_override("font_size", 13)
		b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.95, 0.93, 0.86, 1), Color(Ink.INK, 0.6)))
		b.add_theme_stylebox_override("hover", Ink.panel_style(Color(1, 0.98, 0.92, 1), Ink.RED))
		b.add_theme_stylebox_override("pressed", Ink.panel_style(Color(1, 0.98, 0.92, 1), Ink.RED))
		b.add_theme_color_override("font_color", Ink.INK); b.add_theme_color_override("font_hover_color", Ink.INK)
		b.set_meta("home", b.position)
		b.pressed.connect(_pick.bind(cd["id"]))
		b.mouse_entered.connect(_show_src.bind(cd))
		b.mouse_exited.connect(_show_goal)
		add_child(b)
		_cards[cd["id"]] = {"btn": b, "data": cd, "placed": false, "at": 0.0}
		i += 1
	var hint := Button.new(); hint.text = "힌트" if _ko() else "HINT"
	hint.add_theme_font_override("font", Ink.font("bold")); hint.add_theme_font_size_override("font_size", 14)
	hint.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.95)))
	hint.add_theme_color_override("font_color", Ink.PAPER)
	hint.position = Vector2(940, 748); hint.pressed.connect(_on_hint); add_child(hint)
	_qbox = VBoxContainer.new(); _qbox.position = Vector2(140, 460); _qbox.size = Vector2(780, 260); _qbox.add_theme_constant_override("separation", 8)
	add_child(_qbox)
	modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.5)
	await tw.finished
	await _say(pz.get("intro", []))
	if autopilot:
		_auto()
	while not _all_placed():
		await get_tree().process_frame
	await get_tree().create_timer(0.6, false).timeout
	await _questions()
	await _say(pz.get("solved", []))
	var o := create_tween(); o.tween_property(self, "modulate:a", 0.0, 0.5)
	await o.finished

func _show_goal() -> void:
	_sub.text = str(game.call("goal_text", "p8"))
	_sub.add_theme_color_override("font_color", Ink.PAPER)

func _show_src(cd: Dictionary) -> void:
	var s := Ink.t(cd, "src")
	if s == "":
		return
	_sub.text = s
	_sub.add_theme_color_override("font_color", Color(1.0, 0.55, 0.5))

func _all_placed() -> bool:
	for k in _cards:
		if not _cards[k]["placed"]: return false
	return true

func _pick(id: String) -> void:
	if _busy or _cards[id]["placed"]: return
	_sel = id
	game.call("play_sfx", "paper", -12.0)
	for k in _cards:
		_cards[k]["btn"].modulate = Color(1, 1, 1, 1) if (k == id or _cards[k]["placed"]) else Color(1, 1, 1, 0.55)
	_ink.queue_redraw()

func _gui_input(ev: InputEvent) -> void:
	if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT and _sel != "" and not _busy:
		var p: Vector2 = ev.position
		if p.y > AY - 70 and p.y < AY + 70 and p.x >= X0 - 10 and p.x <= X1 + 10:
			var h := roundf(_h(clampf(p.x, X0, X1)) * 12.0) / 12.0
			_place(_sel, h)

func _place(id: String, h: float) -> void:
	_busy = true
	var c: Dictionary = _cards[id]
	var cd: Dictionary = c["data"]
	var b: Button = c["btn"]
	var n := 0
	for k in _cards:
		if _cards[k]["placed"]: n += 1
	var up := n % 2 == 0
	var to := Vector2(clampf(_x(h) - 70, 10, BASE.x - 150), AY - 150 if up else AY + 26)
	to.y += (n / 2 % 2) * (-36 if up else 36)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(b, "position", to, 0.25); tw.tween_property(b, "size", Vector2(140, 60), 0.25)
	await tw.finished
	if h >= float(cd["lo"]) - 0.001 and h <= float(cd["hi"]) + 0.001:
		c["placed"] = true; c["at"] = h
		b.disabled = true
		game.call("play_sfx", "duct_tape", -10.0)
		b.tooltip_text = _hm(h)
	else:
		game.call("play_sfx", "drawer_stuck", -8.0)
		await _say([cd["miss"]])
		var t2 := create_tween().set_parallel(true)
		t2.tween_property(b, "position", b.get_meta("home"), 0.3); t2.tween_property(b, "size", Vector2(232, 70), 0.3)
	_sel = ""
	for k in _cards:
		_cards[k]["btn"].modulate = Color.WHITE
	_busy = false
	_ink.queue_redraw()

func _questions() -> void:
	for q in pz["questions"]:
		var ql := Ink.label(Ink.t(q), 18, "type", Ink.PAPER); ql.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		ql.custom_minimum_size = Vector2(780, 0)
		var back := ColorRect.new(); back.color = Color(Ink.INK, 0.9); back.position = Vector2(120, 440); back.size = Vector2(820, 300)
		add_child(back); move_child(back, _qbox.get_index())
		_qbox.add_child(ql)
		var picked := [-1]
		var opts: Array = q["options"]
		if autopilot:
			for j in opts.size():
				if opts[j].get("ok", false): picked[0] = j
		while true:
			var btns: Array = []
			for j in opts.size():
				var b := Button.new(); b.text = "  " + Ink.t(opts[j]); b.alignment = HORIZONTAL_ALIGNMENT_LEFT
				b.add_theme_font_override("font", Ink.font("ko" if _ko() else "body")); b.add_theme_font_size_override("font_size", 16)
				b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.08, 0.07, 0.06, 1)))
				b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.16, 0.14, 0.12, 1), Ink.RED))
				b.add_theme_color_override("font_color", Ink.PAPER)
				b.pressed.connect(func(): picked[0] = j)
				_qbox.add_child(b); btns.append(b)
			while picked[0] < 0:
				await get_tree().process_frame
			for b in btns: b.queue_free()
			if opts[picked[0]].get("ok", false):
				game.call("play_sfx", "typewriter_ding", -8.0)
				break
			await _say([q["wrong"]])
			picked[0] = -1
		ql.queue_free(); back.queue_free()
		await get_tree().create_timer(0.3, false).timeout

func _on_hint() -> void:
	var h: Array = pz.get("hint", [])
	if h.is_empty() or _busy: return
	await _say([h[mini(_hint_i, h.size() - 1)]])
	_hint_i += 1

func _draw_ink() -> void:
	# the masking-tape strip with the hours on it
	_ink.draw_rect(Rect2(X0 - 30, AY - 22, X1 - X0 + 60, 44), Color(0.9, 0.86, 0.74))
	var t0 := float(pz["t0"]); var t1 := float(pz["t1"])
	var h := ceilf(t0 * 6.0) / 6.0
	while h <= t1 + 0.001:
		var x := _x(h); var major := absf(h * 2.0 - round(h * 2.0)) < 0.01
		_ink.draw_line(Vector2(x, AY - (16 if major else 8)), Vector2(x, AY + (16 if major else 8)), Ink.INK, 2.0 if major else 1.0)
		if major:
			_ink.draw_string(Ink.font("bold"), Vector2(x - 22, AY + 40), _hm(h), HORIZONTAL_ALIGNMENT_LEFT, -1, 15, Ink.PAPER)
		h += 1.0 / 6.0
	# placed cards: a red pin on the tape and a thread up to the card
	for k in _cards:
		var c: Dictionary = _cards[k]
		if c["placed"]:
			var x := _x(c["at"]); var b: Button = c["btn"]
			var top := b.position.y + b.size.y if b.position.y < AY else b.position.y
			_ink.draw_line(Vector2(x, AY), Vector2(b.position.x + 70, top), Ink.RED, 2.0)
			_ink.draw_circle(Vector2(x, AY), 6, Ink.RED)
	if _sel != "":
		var mp := get_local_mouse_position()
		if mp.y > AY - 70 and mp.y < AY + 70:
			var hh := roundf(_h(clampf(mp.x, X0, X1)) * 12.0) / 12.0
			_ink.draw_line(Vector2(_x(hh), AY - 30), Vector2(_x(hh), AY + 30), Ink.RED, 3.0)
			_ink.draw_string(Ink.font("bold"), Vector2(_x(hh) - 22, AY - 34), _hm(hh), HORIZONTAL_ALIGNMENT_LEFT, -1, 15, Ink.RED)

func _process(_d: float) -> void:
	if _sel != "" and _ink: _ink.queue_redraw()

func _auto() -> void:
	await get_tree().create_timer(1.0, false).timeout
	for k in _cards:
		var cd: Dictionary = _cards[k]["data"]
		_pick(k)
		await get_tree().create_timer(0.3, false).timeout
		_place(k, round((float(cd["lo"]) + float(cd["hi"])) * 0.5 * 12.0) / 12.0)
		while _busy: await get_tree().process_frame
		await get_tree().create_timer(0.3, false).timeout

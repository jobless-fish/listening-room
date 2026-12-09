extends Control
## Link puzzle (P10 "take care of it", P11 the road): questions on the left, each with empty pins;
## the evidence the player holds on the right as index cards. Click a card to pin it to the open question;
## when the pins are full the set is checked. Right: a red string and the question is answered.
## Wrong: the cards drop off and the producer says why not. Click a pinned card to take it back.
## pz: {title_en/ko, intro:[say], slots:[{prompt_en/ko, need:[ev | [ev, ev...]], optional, solved:[say]}], pool:[ev], wrong:{say}, hint:[say,say,say]}
## A need entry that is a list is met by any one of its cards (two cards can carry the same words).
## The screen says its goal (game.goal_text(pz.goal)), each question shows its empty pins, and the open
## question, the one the next card goes to, has a red edge.

var game: Node
var pz: Dictionary
var autopilot := false
const BASE := Vector2(1056, 792)
var _ink: Control

var _slots: Array = []        # [{box, pins:[ev], solved, data}]
var _cards := {}              # ev -> Button
var _busy := false
var _done := false
var _hint_i := 0
var _finish_btn: Button

func _ko() -> bool: return GameState.lang == "ko"
func _t(d: Dictionary, k: String) -> String: return str(d.get(k + ("_ko" if _ko() else "_en"), d.get(k + "_en", "")))
func _say(lines: Array) -> void: await game.call("run", lines)

func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bg := ColorRect.new(); bg.color = Color(0.05, 0.045, 0.04, 0.97); bg.size = BASE; bg.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(bg)
	var cork := TextureRect.new()
	if ResourceLoader.exists("res://assets/board/board_bg.png"):
		cork.texture = load("res://assets/board/board_bg.png"); cork.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; cork.size = BASE
		cork.modulate = Color(1, 1, 1, 0.55); cork.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(cork)
	_ink = Control.new(); _ink.size = BASE; _ink.mouse_filter = Control.MOUSE_FILTER_IGNORE; _ink.draw.connect(_draw_ink); add_child(_ink)
	var head := Ink.label(_t(pz, "title"), 18, "bold", Ink.RED); head.position = Vector2(28, 14); add_child(head)
	var goal := Ink.label(str(game.call("goal_text", str(pz.get("goal", "")))), 14, "ko" if _ko() else "body", Ink.PAPER)
	goal.position = Vector2(28, 40); goal.size = Vector2(1000, 20); add_child(goal)
	var y := 72.0
	for sd in pz["slots"]:
		var box := Panel.new(); box.position = Vector2(26, y); box.size = Vector2(470, 120)
		box.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.94, 0.91, 0.84, 1), Ink.INK))
		box.mouse_filter = Control.MOUSE_FILTER_IGNORE
		add_child(box)
		var pl := Ink.label((("(선택) " if _ko() else "(bonus) ") if sd.get("optional", false) else "") + _t(sd, "prompt"), 16, "type", Ink.INK)
		pl.position = Vector2(12, 8); pl.size = Vector2(446, 50); pl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		box.add_child(pl)
		for k in sd["need"].size():   # an empty pin for each card the question takes
			var ph := Panel.new(); ph.position = Vector2(10 + k * 156, 52); ph.size = Vector2(150, 60)
			var phs := Ink.panel_style(Color(Ink.INK, 0.06), Color(Ink.INK, 0.35)); ph.add_theme_stylebox_override("panel", phs)
			ph.mouse_filter = Control.MOUSE_FILTER_IGNORE
			var pn := Ink.label(("카드 %d" if _ko() else "card %d") % (k + 1), 13, "ko" if _ko() else "body", Color(Ink.INK, 0.35))
			pn.position = Vector2(10, 20); ph.add_child(pn)
			box.add_child(ph)
		_slots.append({"box": box, "pins": [], "solved": false, "data": sd, "y": y})
		y += 134.0
	# the cards: every pooled evidence the player holds
	var pool: Array = []
	for e in pz["pool"]:
		if GameState.has_evidence(StringName(e)):
			pool.append(e)
	pool.shuffle()
	var i := 0
	for e in pool:
		var b := Button.new()
		var ev: Array = game.data["evidence"].get(e, [e, e])
		b.text = str(ev[1] if _ko() else ev[0])
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		b.custom_minimum_size = Vector2(250, 84); b.size = Vector2(250, 84)
		b.position = _home(i)
		b.add_theme_font_override("font", Ink.font("ko" if _ko() else "type")); b.add_theme_font_size_override("font_size", 13)
		b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.95, 0.93, 0.86, 1), Color(Ink.INK, 0.6)))
		b.add_theme_stylebox_override("hover", Ink.panel_style(Color(1, 0.98, 0.92, 1), Ink.RED))
		b.add_theme_stylebox_override("pressed", Ink.panel_style(Color(1, 0.98, 0.92, 1), Ink.RED))
		b.add_theme_color_override("font_color", Ink.INK); b.add_theme_color_override("font_hover_color", Ink.INK)
		b.rotation_degrees = randf_range(-2.5, 2.5)
		# a strip of black tape across the top edge, the way Dana pinned things
		var tp := "res://assets/tapes/blacktape_%d.png" % (i % 4)
		if ResourceLoader.exists(tp):
			var st := TextureRect.new(); st.texture = load(tp); st.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			st.size = Vector2(70, 18); st.position = Vector2(90 + randf_range(-30, 30), -9); st.rotation_degrees = randf_range(-6, 6)
			st.mouse_filter = Control.MOUSE_FILTER_IGNORE; st.modulate = Color(1, 1, 1, 0.92)
			b.add_child(st)
		b.pressed.connect(_on_card.bind(e))
		b.set_meta("home", b.position)
		add_child(b); _cards[e] = b; i += 1
	var row := HBoxContainer.new(); row.position = Vector2(600, 748); row.add_theme_constant_override("separation", 10); add_child(row)
	for spec in [["HINT", "힌트", _on_hint]]:
		var hb := _button(spec[1] if _ko() else spec[0]); hb.pressed.connect(spec[2]); row.add_child(hb)
	_finish_btn = _button("다 됐다" if _ko() else "THAT'S ENOUGH"); _finish_btn.visible = false
	_finish_btn.pressed.connect(func(): _done = true); row.add_child(_finish_btn)
	_mark_open()
	modulate.a = 0.0
	var tw := create_tween(); tw.tween_property(self, "modulate:a", 1.0, 0.5)
	await tw.finished
	await _say(pz.get("intro", []))
	if autopilot:
		_auto()
	while not _done:
		await get_tree().process_frame
	await get_tree().create_timer(0.6, false).timeout
	var o := create_tween(); o.tween_property(self, "modulate:a", 0.0, 0.5)
	await o.finished

func _home(i: int) -> Vector2:
	return Vector2(540 + (i % 2) * 262, 72 + (i / 2) * 96)

func _button(t: String) -> Button:
	var b := Button.new(); b.text = t
	b.add_theme_font_override("font", Ink.font("bold")); b.add_theme_font_size_override("font_size", 14)
	b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.95)))
	b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
	b.add_theme_color_override("font_color", Ink.PAPER)
	return b

func _open_slot() -> Dictionary:
	for s in _slots:
		if not s["solved"]:
			return s
	return {}

func _on_card(e: String) -> void:
	if _busy:
		return
	# pinned already? take it back
	for s in _slots:
		if e in s["pins"] and not s["solved"]:
			s["pins"].erase(e); _layout(s); game.call("play_sfx", "paper", -10.0)
			return
		if e in s["pins"]:
			return
	var s: Dictionary = _open_slot()
	if s.is_empty():
		return
	s["pins"].append(e)
	game.call("play_sfx", "duct_tape", -12.0)
	_layout(s)
	var need: Array = s["data"]["need"]
	if s["pins"].size() >= need.size():
		_busy = true
		await get_tree().create_timer(0.5, false).timeout
		var ok := _matches(need, s["pins"])
		if ok:
			s["solved"] = true
			game.call("play_sfx", "typewriter_ding", -8.0)
			_ink.queue_redraw()
			await _say(s["data"].get("solved", []))
		else:
			await _say([pz["wrong"]])
			for p in s["pins"].duplicate():
				s["pins"].erase(p)
				var b: Button = _cards[p]
				create_tween().tween_property(b, "position", b.get_meta("home"), 0.3)
			_layout(s)
		_busy = false
		_check_done()

func _layout(s: Dictionary) -> void:
	var k := 0
	for p in s["pins"]:
		var b: Button = _cards[p]
		var to := Vector2(36 + k * 156, s["y"] + 52)
		var tw := create_tween().set_parallel(true)
		tw.tween_property(b, "position", to, 0.25); tw.tween_property(b, "size", Vector2(150, 64), 0.25)
		k += 1
	for e in _cards:
		var pinned := false
		for t in _slots:
			if e in t["pins"]: pinned = true
		if not pinned:
			create_tween().tween_property(_cards[e], "position", _cards[e].get_meta("home"), 0.25)
	_ink.queue_redraw()
	_mark_open()

## The question the next card goes to gets a red edge.
func _mark_open() -> void:
	var o := _open_slot()
	for s in _slots:
		var on: bool = not o.is_empty() and s["box"] == o["box"]
		s["box"].add_theme_stylebox_override("panel", Ink.panel_style(Color(0.94, 0.91, 0.84, 1), Ink.RED if on else Ink.INK))
		var st: StyleBoxFlat = s["box"].get_theme_stylebox("panel")
		st.set_border_width_all(3 if on else 1)

## True when every need entry is met by a different pinned card (a list entry by any one of its cards).
func _matches(need: Array, pins: Array) -> bool:
	var left := pins.duplicate()
	for n in need:
		var opts: Array = n if n is Array else [n]
		var hit := ""
		for o in opts:
			if o in left:
				hit = o; break
		if hit == "":
			return false
		left.erase(hit)
	return true

func _check_done() -> void:
	var req_left := 0; var opt_left := 0
	for s in _slots:
		if not s["solved"]:
			if s["data"].get("optional", false): opt_left += 1
			else: req_left += 1
	if req_left == 0:
		if opt_left == 0:
			_done = true
		else:
			_finish_btn.visible = true

func _on_hint() -> void:
	var h: Array = pz.get("hint", [])
	if h.is_empty(): return
	await _say([h[mini(_hint_i, h.size() - 1)]])
	_hint_i += 1

func _draw_ink() -> void:
	# red string from a solved question's pin to each of its cards
	for s in _slots:
		if s["solved"]:
			var a := Vector2(480, s["y"] + 20)
			_ink.draw_circle(a, 6, Ink.RED)
			for p in s["pins"]:
				var b: Button = _cards[p]
				_ink.draw_line(a, b.position + Vector2(75, 4), Ink.RED, 2.0)

func _auto() -> void:
	await get_tree().create_timer(1.0, false).timeout
	for s in _slots:
		if s["data"].get("optional", false) and not s["data"].get("auto", false):
			continue
		for nn in s["data"]["need"]:
			var n := ""
			for o in (nn if nn is Array else [nn]):
				if _cards.has(o) and n == "":
					n = o
			if n != "":
				while _busy: await get_tree().process_frame
				_on_card(n)
				await get_tree().create_timer(0.6, false).timeout
		while _busy: await get_tree().process_frame
	await get_tree().create_timer(0.5, false).timeout
	if not _done and _finish_btn.visible:
		_done = true

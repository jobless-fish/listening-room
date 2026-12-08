extends Control
## Dream 1, "The Tape Under the Water" (the dream after 3.6).
## A hub (black lake, a reel island, the tape across the water) with five stations, each a different way of listening:
##   reverse  - a rewind lever and a counter: read Rose's backwards line at 00:49, played back at exactly -1x
##   splice   - fill a gap in the reel with word strips; HER (KO: 그 애는/그 애를) is offered and is too long
##   breath   - a drowned clock that runs only while the mouse is held; stop at 23:40 or the lake takes it back
##   threads  - drag pins until no thread crosses another; it relaxes into a house with one lit window
##   windows  - lights-out on the house's reflection; only Lily's window may stay lit
## Each station's hint button walks through its "hints" tiers; once the last tier has been heard,
## a LET IT GO button appears that shows the answer and moves on, so no one is stuck in the dream.
## Each solved station opens a red lotus on the water there. Five, and Lily's door comes up out of the lake.

const BASE := Vector2(1056, 792)
const DIR := "res://assets/dream/"

var game: Node
var autopilot := false

var D: Dictionary            # data["dream"]
var L: Dictionary            # dream_layout.json
var solved := {}
var _panel: Control = null
var _buds := {}
var _hover: Label
var _done := false
var _open := ""
var _row: HBoxContainer      # the open station's buttons
var _hint_i := {}            # station -> hint tiers heard
var _hint_busy := false

func _ko() -> bool: return GameState.lang == "ko"
func _t(d: Dictionary) -> String: return str(d["ko"] if _ko() else d["en"])

func say(lines: Array) -> void:
	await game.call("run", lines)

# ================================================================== hub
func play() -> void:
	size = BASE
	mouse_filter = Control.MOUSE_FILTER_STOP
	D = game.data["dream"]
	L = JSON.parse_string(FileAccess.get_file_as_string("res://data/dream_layout.json"))
	var bg := TextureRect.new(); bg.texture = load(DIR + "hub.png")
	bg.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; bg.size = BASE; bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(bg)
	# the water breathes: a slow sheen line drifting down the lake
	var sheen := ColorRect.new(); sheen.color = Color(Ink.PAPER, 0.05); sheen.size = Vector2(BASE.x, 2); sheen.position.y = 260
	sheen.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(sheen)
	var tw := create_tween().set_loops(); tw.tween_property(sheen, "position:y", 780.0, 9.0); tw.tween_property(sheen, "position:y", 260.0, 0.0)
	for k in L["stations"]:
		var st: Dictionary = L["stations"][k]
		var p := Vector2(st["pos"][0], st["pos"][1])
		var bud := TextureRect.new(); bud.texture = load(DIR + "bud.png"); bud.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		bud.size = Vector2(92, 92); bud.position = p - Vector2(46, 70) + (Vector2(0, 120) if k == "windows" else Vector2.ZERO)
		bud.mouse_filter = Control.MOUSE_FILTER_IGNORE; bud.pivot_offset = Vector2(46, 72)
		add_child(bud); _buds[k] = bud
		var bob := create_tween().set_loops()
		bob.tween_property(bud, "position:y", bud.position.y - 3, 1.6 + randf()).set_trans(Tween.TRANS_SINE)
		bob.tween_property(bud, "position:y", bud.position.y, 1.6 + randf()).set_trans(Tween.TRANS_SINE)
		var hit := Control.new()
		var r := Rect2(p - Vector2(70, 60), Vector2(140, 110)) if k != "windows" else Rect2(Vector2(670, 110), Vector2(180, 240))
		hit.position = r.position; hit.size = r.size; hit.mouse_filter = Control.MOUSE_FILTER_STOP
		hit.mouse_entered.connect(func():
			if _panel == null:
				_hover.text = _t(st) if not solved.has(k) else "✿  " + _t(st)
				_hover.position = Vector2(clampf(r.get_center().x - 160, 10, BASE.x - 330), r.end.y + 4)
				_hover.visible = true
				game.call("play_sfx", "hover", -16.0))
		hit.mouse_exited.connect(func(): _hover.visible = false)
		hit.gui_input.connect(func(ev):
			if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT and _panel == null and not solved.has(k):
				_hover.visible = false
				open_station(k))
		add_child(hit)
	_hover = Ink.label("", 15, "type", Ink.PAPER); _hover.size = Vector2(320, 24)
	_hover.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; _hover.visible = false; add_child(_hover)
	var title := Ink.label(_t(D["title"]), 13, "bold", Ink.RED); title.position = Vector2(24, 16); add_child(title)
	modulate.a = 0.0
	var f := create_tween(); f.tween_property(self, "modulate:a", 1.0, 2.0)
	await f.finished
	await say(D["intro"])
	if autopilot:
		_autoplay()
	while solved.size() < 5:
		await get_tree().process_frame
	await get_tree().create_timer(1.0).timeout
	await _finale()
	var o := create_tween(); o.tween_property(self, "modulate:a", 0.0, 1.5)
	await o.finished

func open_station(k: String) -> void:
	_open = k
	game.call("play_sfx", "glitch_hd", -14.0)
	_panel = Control.new(); _panel.size = BASE; _panel.mouse_filter = Control.MOUSE_FILTER_STOP
	var shade := ColorRect.new(); shade.color = Color(Ink.INK, 0.96); shade.size = BASE; _panel.add_child(shade)
	add_child(_panel)
	_panel.modulate.a = 0.0
	create_tween().tween_property(_panel, "modulate:a", 1.0, 0.35)
	var sd: Dictionary = D["stations"][k]
	var head := Ink.label(_t(L["stations"][k]), 15, "bold", Ink.RED); head.position = Vector2(30, 18); _panel.add_child(head)
	# the buttons sit bottom right; the row is right-aligned so a third button (LET IT GO) still fits
	_row = HBoxContainer.new(); _row.position = Vector2(26, 744); _row.size = Vector2(1000, 40)
	_row.alignment = BoxContainer.ALIGNMENT_END
	_row.add_theme_constant_override("separation", 10); _panel.add_child(_row)
	_row.add_child(_button(_t(D["hint"]), _station_hint.bind(k)))
	_row.add_child(_button(_t(D["back"]), close_station))
	var w: Control = {"reverse": Reverse, "splice": Splice, "breath": Breath, "threads": Threads, "windows": Windows}[k].new()
	w.name = "station"
	w.set("dream", self); w.set("sd", sd); w.set("key", k)
	_panel.add_child(w)
	w.call("build")
	if _hint_i.get(k, 0) >= _hints(k).size():
		_add_let_go(k)
	say(sd["open"])

func _button(text: String, cb: Callable) -> Button:
	var b := Button.new(); b.text = text
	b.add_theme_font_override("font", Ink.font("bold")); b.add_theme_font_size_override("font_size", 14)
	b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.05, 0.045, 0.04, 0.9)))
	b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 0.95), Ink.PAPER))
	b.add_theme_color_override("font_color", Ink.PAPER)
	b.pressed.connect(cb)
	return b

func _hints(k: String) -> Array:
	var sd: Dictionary = D["stations"][k]
	return sd["hints"] if sd.has("hints") else [sd["hint"]]

## The hint button: each press gives the next tier (a tier is one step or a list of steps).
## After the last tier the button repeats it, and LET IT GO appears.
func _station_hint(k: String) -> void:
	if _hint_busy:
		return
	_hint_busy = true
	var hs := _hints(k)
	var i: int = _hint_i.get(k, 0)
	_hint_i[k] = i + 1
	var tier = hs[mini(i, hs.size() - 1)]
	await say(tier if tier is Array else [tier])
	_hint_busy = false
	if i + 1 >= hs.size() and _open == k:
		_add_let_go(k)

func _add_let_go(k: String) -> void:
	if _row == null or _row.has_node("let_go"):
		return
	var b := _button(_t(D.get("let_go", {"en": "LET IT GO", "ko": "흘려보내기"})), _let_go.bind(k))
	b.name = "let_go"
	_row.add_child(b); _row.move_child(b, 0)

func _let_go(k: String) -> void:
	if _panel == null or _open != k or solved.has(k):
		return
	var w := _panel.get_node_or_null("station")
	if w != null and not w.get("done"):
		w.call("reveal")

func close_station() -> void:
	if _panel == null:
		return
	var p := _panel; _panel = null; _open = ""; _row = null
	var tw := create_tween(); tw.tween_property(p, "modulate:a", 0.0, 0.3); tw.tween_callback(p.queue_free)

## Called by a station when it is solved.
func station_solved(k: String) -> void:
	if solved.has(k):
		return
	solved[k] = true
	game.call("play_sfx", "typewriter_ding", -6.0)
	await get_tree().create_timer(0.8).timeout
	await say(D["stations"][k]["solved"])
	close_station()
	await get_tree().create_timer(0.5).timeout
	_bloom(k)

func _bloom(k: String) -> void:
	var bud: TextureRect = _buds[k]
	game.call("play_sfx", "glitch_hd", -10.0)
	var tw := create_tween()
	tw.tween_property(bud, "scale", Vector2(1.3, 0.6), 0.15)
	tw.tween_callback(func(): bud.texture = load(DIR + "lotus.png"))
	tw.tween_property(bud, "scale", Vector2(1.25, 1.25), 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(bud, "scale", Vector2.ONE * 1.1, 0.4)

func _finale() -> void:
	await say(D["finale"])
	game.call("lightning", 1.0)
	# the lake parts: two black halves slide aside along the tape's middle, and the door comes up
	var door := TextureRect.new(); door.texture = load(DIR + "door.png"); door.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	door.size = Vector2(150, 260); door.position = Vector2(453, 800); door.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(door)
	var sign := Ink.label(_t(D["door"]) if _ko() else "", 14, "bold", Ink.PAPER); sign.position = Vector2(453, 780); sign.size = Vector2(150, 20)
	sign.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; add_child(sign)
	game.call("play_sfx", "click_water", -2.0)
	game.call("play_sfx", "whale", -4.0)
	var tw := create_tween().set_parallel(true)
	tw.tween_property(door, "position:y", 300.0, 4.0).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	tw.tween_property(sign, "position:y", 566.0, 4.0).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	await tw.finished
	var knocked := [false]
	door.gui_input.connect(func(ev):
		if ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT:
			knocked[0] = true)
	if autopilot:
		await get_tree().create_timer(1.0).timeout
		knocked[0] = true
	while not knocked[0]:
		await get_tree().process_frame
	game.call("play_sfx", "knock", 0.0)
	await say(D["knock"])

func _autoplay() -> void:
	for k in ["reverse", "splice", "breath", "threads", "windows"]:
		await get_tree().create_timer(0.8).timeout
		open_station(k)
		await get_tree().create_timer(2.5).timeout
		var w: Node = _panel.get_node("station")
		await w.call("auto")
		while not solved.has(k):
			await get_tree().process_frame
		while _panel != null:
			await get_tree().process_frame

# ================================================================== stations
## common: an ink-drawn panel; dream.station_solved(id) when done.
class Station extends Control:
	var dream: Node
	var sd: Dictionary
	var key := ""
	var done := false
	func _init() -> void:
		size = Vector2(1056, 792)
		mouse_filter = Control.MOUSE_FILTER_PASS
	func sfx(n: String, db := 0.0) -> void:
		dream.game.call("play_sfx", n, db)
	func lab(t: String, sz: int, pos: Vector2, col := Ink.PAPER, kind := "type") -> Label:
		var l := Ink.label(t, sz, kind, col); l.position = pos; add_child(l); return l
	func finish(k: String) -> void:
		if done:
			return
		done = true
		dream.station_solved(k)
	## LET IT GO: show the answer, then solve. Stations override this to play their answer out.
	func reveal() -> void:
		finish(key)

# ------------------------------------------------------------------ 1. reverse
class Reverse extends Station:
	const CLICK_AT := 49.0  # where the click and the water are on Dana's tape (slice01 hidden sound, 00:49)
	var speed := 0            # -2..2
	var counter := 130.0      # seconds on the tape
	var held := 0.0
	var _txt: Label
	var _ctr: Label
	var _btns: Array = []
	var _t := 0.0
	func build() -> void:
		_ctr = lab("02:10", 54, Vector2(436, 120), Ink.PAPER, "bold")
		_txt = lab("", 34, Vector2(80, 300), Ink.PAPER, "type"); _txt.size = Vector2(896, 60)
		_txt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		var names: Array = sd["ui"][GameState.lang]
		for i in 5:
			var b := Button.new(); b.text = names[i]; b.toggle_mode = true
			b.position = Vector2(170 + i * 146, 560); b.custom_minimum_size = Vector2(134, 48)
			b.add_theme_font_override("font", Ink.font("bold")); b.add_theme_font_size_override("font_size", 15)
			b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.08, 0.07, 0.06, 1), Color(Ink.PAPER, 0.4)))
			b.add_theme_stylebox_override("pressed", Ink.panel_style(Color(0.8, 0.08, 0.12, 1), Ink.PAPER))
			b.add_theme_stylebox_override("hover", Ink.panel_style(Color(0.14, 0.12, 0.1, 1), Ink.PAPER))
			b.add_theme_color_override("font_color", Ink.PAPER)
			b.pressed.connect(set_speed.bind(i - 2))
			add_child(b); _btns.append(b)
		set_speed(0)
	func set_speed(s: int) -> void:
		speed = s
		for i in 5:
			_btns[i].button_pressed = (i - 2 == s)
		sfx("deck_button", -6.0)
	func _process(delta: float) -> void:
		_t += delta
		if done:
			return
		counter = clampf(counter + delta * [-6.0, -1.0, 0.0, 1.0, 6.0][speed + 2], 0.0, 300.0)
		_ctr.text = "%02d:%02d" % [int(counter) / 60, int(counter) % 60]
		var phrase: String = sd["phrase"]
		var dist := absf(counter - CLICK_AT)
		var s := ""
		if speed == 0:
			s = "—   —   —"
		elif speed == -1:
			# readable only near 00:49; further away the letters drift apart into noise
			var k := clampf((dist - 2.0) / 14.0, 0.0, 1.0)
			for i in phrase.length():
				var ch := phrase[i]
				s += ch if (ch == " " or randf() > k) else String.chr(65 + randi() % 26)
		elif speed == 1:
			s = phrase.reverse() if dist < 16.0 else ""
		else:
			for i in phrase.length():
				if i % 2 == 0: s += (phrase.reverse() if speed > 0 else phrase)[i]
				else: s += " "
		_txt.text = s
		if speed == -1 and dist <= 2.0:
			held += delta
			if held > 1.4:
				finish("reverse")
		else:
			held = 0.0
		queue_redraw()
	func _draw() -> void:
		# the dock and the drops: falling up while the tape runs forward, down when it runs back
		var y0 := 470.0
		draw_rect(Rect2(260, y0, 540, 10), Ink.PAPER)
		for i in 6:
			draw_line(Vector2(290 + i * 96, y0 + 10), Vector2(290 + i * 96, y0 + 70), Color(Ink.PAPER, 0.7), 3.0)
		for i in 12:
			var x := 280 + i * 45.0
			var ph := fmod(_t * (0.4 + absf(speed) * 0.6) + i * 0.37, 1.0)
			var dirn := -1.0 if speed >= 0 else 1.0
			var y := y0 + (dirn * ph * 120.0 if dirn > 0 else -ph * 120.0) + (0.0 if dirn > 0 else 0.0)
			if speed == 0: y = y0 - 30.0 - (i % 3) * 14.0
			draw_circle(Vector2(x, y), 3.0, Color(Ink.PAPER, 0.8 - ph * 0.5))
		# the tape counter window
		draw_rect(Rect2(410, 110, 236, 80), Color(Ink.PAPER, 0.8), false, 2.0)
	func auto() -> void:
		set_speed(-2)
		while counter > CLICK_AT + 8.0:
			await get_tree().process_frame
		set_speed(-1)
	func reveal() -> void:
		counter = CLICK_AT + 1.0
		set_speed(-1)

# ------------------------------------------------------------------ 2. splice
class Splice extends Station:
	var strips: Array = []     # [word, len, Control]
	var line: Array = []       # words spliced in
	const GAP_X := 140.0
	const UNIT := 9.0
	var gap := 0.0
	var _says := {}
	var _words: Array = []     # [word, length], this language's strips
	var _target: Array = []
	var _decoys: Array = []    # the strips that say "her"
	func build() -> void:
		var ko := GameState.lang == "ko" and sd.has("words_ko")
		_words = sd["words_ko"] if ko else sd["words"]
		_target = sd["target_ko"] if ko else sd["target"]
		_decoys = sd.get("decoys_ko" if ko else "decoys", ["HER"])
		for w in _target:
			for s in _words:
				if s[0] == w: gap += s[1]
		var i := 0
		var order: Array = sd.get("order_ko" if ko else "order", [6, 2, 0, 5, 7, 3, 1, 4])
		for j in order:
			var s: Array = _words[j]
			var b := Button.new(); b.text = s[0]
			b.custom_minimum_size = Vector2(s[1] * UNIT, 40); b.size = b.custom_minimum_size
			b.position = Vector2(80 + (i % 4) * 230 + randf_range(-20, 20), 470 + (i / 4) * 110 + randf_range(-14, 14))
			b.rotation_degrees = randf_range(-6, 6)
			b.add_theme_font_override("font", Ink.font("type")); b.add_theme_font_size_override("font_size", 18)
			b.add_theme_stylebox_override("normal", Ink.panel_style(Color(0.94, 0.91, 0.85, 1), Ink.INK))
			b.add_theme_stylebox_override("hover", Ink.panel_style(Color(1, 0.97, 0.9, 1), Ink.RED))
			b.add_theme_color_override("font_color", Ink.INK)
			b.add_theme_color_override("font_hover_color", Ink.INK)
			b.pressed.connect(pick.bind(s[0], s[1], b))
			add_child(b); strips.append([s[0], s[1], b]); i += 1
		var c := Button.new(); c.text = "✂  " + ("다시 자르기" if GameState.lang == "ko" else "CUT IT ALL OUT")
		c.position = Vector2(GAP_X, 330); c.add_theme_font_override("font", Ink.font("bold")); c.add_theme_font_size_override("font_size", 14)
		c.add_theme_color_override("font_color", Ink.PAPER); c.flat = true
		c.pressed.connect(clear); add_child(c)
	func _used() -> float:
		var t := 0.0
		for w in line:
			t += w[1]
		return t
	func pick(word: String, ln: int, b: Button) -> void:
		if done:
			return
		if _used() + ln > gap + 0.1:
			sfx("drawer_stuck", -6.0)
			var tw := create_tween(); tw.tween_property(b, "position:x", b.position.x + 8, 0.05); tw.tween_property(b, "position:x", b.position.x, 0.08)
			# a "her" strip on the line (or in the hand) is why the sentence won't fit
			var her := word in _decoys
			for w in line:
				if w[0] in _decoys: her = true
			if her:
				dream.say([sd["her"]])
			elif not _says.has("long"):
				_says["long"] = true
				dream.say([sd["too_long"]])
			return
		sfx("duct_tape", -8.0)
		line.append([word, ln, b, b.position, b.rotation_degrees])
		var x := GAP_X + (_used() - ln) * UNIT
		var tw2 := create_tween().set_parallel(true)
		tw2.tween_property(b, "position", Vector2(x, 236), 0.25)
		tw2.tween_property(b, "rotation_degrees", 0.0, 0.25)
		b.disabled = true
		queue_redraw()
		if absf(_used() - gap) < 0.1:
			await get_tree().create_timer(0.4).timeout
			var words: Array = line.map(func(w): return w[0])
			if words == _target:
				finish("splice")
			else:
				await dream.say([sd["wrong_order"]])
				clear()
	func clear() -> void:
		for w in line:
			var b: Button = w[2]; b.disabled = false
			var tw := create_tween().set_parallel(true)
			tw.tween_property(b, "position", w[3], 0.3); tw.tween_property(b, "rotation_degrees", w[4], 0.3)
		line.clear()
		sfx("cloth", -10.0)
		queue_redraw()
	func _draw() -> void:
		# the reel's tape with its gap; the gap is the length of the sentence on the tape
		draw_rect(Rect2(0, 236, GAP_X, 40), Color(0.24, 0.21, 0.17))
		draw_rect(Rect2(GAP_X + gap * UNIT, 236, 1056 - GAP_X - gap * UNIT, 40), Color(0.24, 0.21, 0.17))
		draw_rect(Rect2(GAP_X, 236, gap * UNIT, 40), Color(Ink.PAPER, 0.85), false, 2.0)
		for k in 9:
			draw_line(Vector2(GAP_X + k * gap * UNIT / 8.0, 282), Vector2(GAP_X + k * gap * UNIT / 8.0, 290), Ink.PAPER, 1.0)
		draw_string(Ink.font("type"), Vector2(GAP_X, 320), "0:00", HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color(Ink.PAPER, 0.6))
		draw_string(Ink.font("type"), Vector2(GAP_X + gap * UNIT - 34, 320), "0:03", HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color(Ink.PAPER, 0.6))
		# the water the strips float on
		for k in 18:
			var y := 440.0 + k * 18
			draw_line(Vector2(40 + (k * 53) % 200, y), Vector2(600 + (k * 97) % 400, y), Color(Ink.PAPER, 0.12), 1.0)
	func auto() -> void:
		for w in _target:
			for s in strips:
				if s[0] == w:
					pick(s[0], s[1], s[2]); await get_tree().create_timer(0.5).timeout
					break
	func reveal() -> void:
		if not line.is_empty():
			clear()
			await get_tree().create_timer(0.4).timeout
		await auto()

# ------------------------------------------------------------------ 3. breath
class Breath extends Station:
	var minutes := 1150.0
	var air := 1.0
	var holding := false
	var _was := false
	var _t := 0.0
	var _hb := 0.0
	var _clock: Label
	func build() -> void:
		minutes = float(sd["start"])
		_clock = lab("", 30, Vector2(468, 640), Ink.PAPER, "bold")
		lab("PRESS AND HOLD" if GameState.lang != "ko" else "누르고 있기", 14, Vector2(470, 690), Color(Ink.PAPER, 0.6), "body")
	func _gui_input(ev: InputEvent) -> void:
		if ev is InputEventMouseButton and ev.button_index == MOUSE_BUTTON_LEFT:
			holding = ev.pressed and not done
			if holding:
				sfx("breath_in", -6.0)
	func _process(delta: float) -> void:
		_t += delta
		if done:
			queue_redraw(); return
		if holding and air > 0.0:
			# the clock runs fast, then drags in the last hour before 23:40 so a person can let go in time
			var need := float(sd["target"]) - minutes
			minutes += delta * (75.0 if need > 60.0 else lerpf(16.0, 75.0, clampf(need / 60.0, 0.0, 1.0)))
			air = maxf(0.0, air - delta / 3.2)
			_hb -= delta
			if _hb <= 0.0:
				sfx("heartbeat", -10.0 + (1.0 - air) * 8.0); _hb = 0.25 + air * 0.6
			if air <= 0.0:
				holding = false
				dream.say([sd["air"]])
		else:
			air = minf(1.0, air + delta / 1.4)
		if _was and not holding:
			sfx("breath_out", -8.0)
			if absf(minutes - float(sd["target"])) <= 10.0:
				finish("breath")
		_was = holding
		if minutes > float(sd["target"]) + 30.0:
			minutes = float(sd["start"]); holding = false; _was = false
			sfx("glass_break", -6.0)
			dream.say([sd["over"]])
		var m := int(minutes) % 1440
		_clock.text = "%02d:%02d" % [m / 60, m % 60]
		queue_redraw()
	func _draw() -> void:
		var c := Vector2(528, 360); var r := 190.0
		var sink := 1.0 if holding else 0.0
		# the clock face under rippling water
		draw_circle(c, r + 8, Color(0.1, 0.095, 0.09))
		draw_arc(c, r, 0, TAU, 96, Ink.PAPER, 3.0)
		for i in 12:
			var a := TAU * i / 12.0 - PI / 2
			draw_line(c + Vector2(cos(a), sin(a)) * (r - 18), c + Vector2(cos(a), sin(a)) * (r - 4), Ink.PAPER, 4.0 if i % 3 == 0 else 2.0)
		var hm := fmod(minutes, 720.0) / 720.0 * TAU - PI / 2
		var mm := fmod(minutes, 60.0) / 60.0 * TAU - PI / 2
		draw_line(c, c + Vector2(cos(hm), sin(hm)) * r * 0.5, Ink.PAPER, 7.0)
		draw_line(c, c + Vector2(cos(mm), sin(mm)) * r * 0.82, Ink.PAPER, 4.0)
		# the target, faint: twenty to midnight
		var tm := fmod(float(sd["target"]), 60.0) / 60.0 * TAU - PI / 2
		draw_arc(c, r * 0.9, tm - 0.12, tm + 0.12, 8, Color(Ink.RED, 0.6), 6.0)
		draw_circle(c, 8.0, Ink.PAPER)
		# water over it: ripple lines that thicken while I'm under
		for k in 14:
			var y := 160.0 + k * 30.0 + sin(_t * 1.3 + k) * 4.0
			var w := 1.0 + sink * 1.5
			draw_line(Vector2(240 + sin(_t + k) * 20, y), Vector2(816 + cos(_t + k) * 20, y + sin(_t * 0.7 + k) * 3), Color(Ink.PAPER, 0.08 + sink * 0.06), w)
		# breath: a column of bubbles that shrinks as the air runs out
		for i in int(air * 10):
			draw_circle(Vector2(860, 560 - i * 34 - fmod(_t * 20.0, 34.0) * float(holding)), 7.0 - i * 0.3, Color(Ink.PAPER, 0.75))
	func reveal() -> void:
		holding = false; _was = false
		minutes = float(sd["target"])
		var m := int(minutes) % 1440
		_clock.text = "%02d:%02d" % [m / 60, m % 60]
		finish("breath")
	func auto() -> void:
		# hold in bursts toward 23:40
		while not done:
			var need := float(sd["target"]) - minutes
			holding = true
			var hold_s := minf(2.6, need / 75.0 if need > 60.0 else need / 16.0)
			await get_tree().create_timer(hold_s).timeout
			holding = false
			await get_tree().create_timer(1.6).timeout

# ------------------------------------------------------------------ 4. threads
class Threads extends Station:
	var nodes: Array = []      # Vector2
	var edges := [[0, 1], [0, 2], [1, 2], [1, 3], [2, 4], [3, 4], [5, 1], [5, 2], [5, 3], [5, 4]]
	var home := [Vector2(528, 170), Vector2(380, 300), Vector2(676, 300), Vector2(380, 560), Vector2(676, 560), Vector2(528, 430)]
	var drag := -1
	var _settled := false
	func build() -> void:
		nodes = [Vector2(700, 560), Vector2(400, 250), Vector2(380, 560), Vector2(690, 230), Vector2(530, 180), Vector2(520, 600)]
		if not _tangled():
			nodes.reverse()
	func _seg_x(a: Vector2, b: Vector2, c: Vector2, d: Vector2) -> bool:
		var o := func(p: Vector2, q: Vector2, r: Vector2) -> float: return (q - p).cross(r - p)
		var d1: float = o.call(a, b, c); var d2: float = o.call(a, b, d); var d3: float = o.call(c, d, a); var d4: float = o.call(c, d, b)
		return (d1 * d2 < 0.0) and (d3 * d4 < 0.0)
	func _crossing(i: int) -> bool:
		var e1: Array = edges[i]
		for j in edges.size():
			var e2: Array = edges[j]
			if j == i or e1[0] in e2 or e1[1] in e2:
				continue
			if _seg_x(nodes[e1[0]], nodes[e1[1]], nodes[e2[0]], nodes[e2[1]]):
				return true
		return false
	func _tangled() -> bool:
		for i in edges.size():
			if _crossing(i):
				return true
		return false
	func _gui_input(ev: InputEvent) -> void:
		if done:
			return
		if ev is InputEventMouseButton and ev.button_index == MOUSE_BUTTON_LEFT:
			if ev.pressed:
				for i in nodes.size():
					if (nodes[i] as Vector2).distance_to(ev.position) < 22.0:
						drag = i; sfx("cloth", -14.0); break
			elif drag >= 0:
				drag = -1
				if not _tangled():
					_settle()
		elif ev is InputEventMouseMotion and drag >= 0:
			nodes[drag] = (ev.position as Vector2).clamp(Vector2(60, 90), Vector2(996, 700))
			queue_redraw()
	func _settle() -> void:
		done = true
		sfx("typewriter_ding", -8.0)
		var tw := create_tween().set_parallel(true)
		for i in nodes.size():
			tw.tween_method(func(v): nodes[i] = v; queue_redraw(), nodes[i], home[i], 1.2).set_trans(Tween.TRANS_SINE)
		await tw.finished
		_settled = true; queue_redraw()
		await get_tree().create_timer(0.6).timeout
		done = false
		finish("threads")
	func _draw() -> void:
		for i in edges.size():
			var e: Array = edges[i]
			var bad := _crossing(i) and not _settled
			draw_line(nodes[e[0]], nodes[e[1]], Color(Ink.RED, 0.9) if bad else Color(Ink.PAPER, 0.85), 3.0 if bad else 2.0, true)
		if _settled:
			var w := Rect2(home[5] - Vector2(40, 34), Vector2(80, 68))
			draw_rect(w, Ink.RED)
			draw_line(home[5] - Vector2(0, 34), home[5] + Vector2(0, 34), Ink.INK, 3.0)
			draw_line(home[5] - Vector2(40, 0), home[5] + Vector2(40, 0), Ink.INK, 3.0)
		for p in nodes:
			draw_circle(p, 13.0, Ink.INK); draw_circle(p, 10.0, Ink.PAPER); draw_circle(p, 4.0, Ink.INK)
	func auto() -> void:
		for i in nodes.size():
			var tw := create_tween(); tw.tween_method(func(v): nodes[i] = v; queue_redraw(), nodes[i], home[i] + Vector2(randf_range(-6, 6), randf_range(-6, 6)), 0.5)
			await tw.finished
		_settle()
	func reveal() -> void:
		drag = -1
		_settle()

# ------------------------------------------------------------------ 5. windows (lights out, on the reflection)
class Windows extends Station:
	var lit := []               # 3x3, row 0 = top floor of the house
	var _t := 0.0
	const HX := 528.0
	const HY := 250.0           # the shoreline
	func build() -> void:
		lit = []
		for r in 3:
			lit.append([false, false, false])
		lit[sd["target"][0]][sd["target"][1]] = true
		for p in [[1, 1], [0, 0], [2, 1]]:
			_press(p[0], p[1], false)
	func _press(r: int, c: int, check := true) -> void:
		for d in [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]:
			var rr: int = r + d[0]; var cc: int = c + d[1]
			if rr >= 0 and rr < 3 and cc >= 0 and cc < 3:
				lit[rr][cc] = not lit[rr][cc]
		queue_redraw()
		if check:
			sfx("deck_button", -8.0)
			var n := 0
			for rr in 3:
				for cc in 3:
					if lit[rr][cc]: n += 1
			if n == 1 and lit[sd["target"][0]][sd["target"][1]]:
				finish("windows")
	func _win_rect(r: int, c: int, reflected: bool) -> Rect2:
		var x := HX - 150 + c * 110
		var y := HY - 200 + r * 64 if not reflected else HY + 200 - r * 64 - 44
		return Rect2(x, y, 80, 44)
	func _gui_input(ev: InputEvent) -> void:
		if done or not (ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT):
			return
		for r in 3:
			for c in 3:
				if _win_rect(r, c, true).grow(8).has_point(ev.position):
					_press(r, c)
					return
	func _process(delta: float) -> void:
		_t += delta; queue_redraw()
	func _draw() -> void:
		# the house (dark, above the shore) and its reflection (the one you touch), broken by ripples
		var roof := PackedVector2Array([Vector2(HX - 210, HY - 222), Vector2(HX, HY - 330), Vector2(HX + 210, HY - 222)])
		draw_polyline(roof, Color(Ink.PAPER, 0.5), 2.0)
		draw_rect(Rect2(HX - 190, HY - 222, 380, 222), Color(Ink.PAPER, 0.5), false, 2.0)
		draw_line(Vector2(40, HY), Vector2(1016, HY), Color(Ink.PAPER, 0.6), 2.0)
		draw_rect(Rect2(HX - 190, HY, 380, 222), Color(Ink.PAPER, 0.25), false, 2.0)
		for r in 3:
			for c in 3:
				var on: bool = lit[r][c]
				var target: bool = r == sd["target"][0] and c == sd["target"][1]
				var col := (Ink.RED if (done and target) else Ink.PAPER)
				var up := _win_rect(r, c, false)
				draw_rect(up, Color(col, 0.55) if on else Color(0.1, 0.1, 0.1), true)
				draw_rect(up, Color(Ink.PAPER, 0.4), false, 1.0)
				var dn := _win_rect(r, c, true)
				var wob := sin(_t * 2.0 + r + c) * 3.0
				dn.position.x += wob
				draw_rect(dn, Color(col, 0.85) if on else Color(0.12, 0.11, 0.1), true)
				draw_rect(dn, Color(Ink.PAPER, 0.7), false, 2.0)
		for k in 12:
			var y := HY + 14 + k * 18.0
			draw_line(Vector2(HX - 230 + sin(_t + k) * 12, y), Vector2(HX + 230 + cos(_t * 0.8 + k) * 12, y), Color(Ink.INK, 0.6), 2.0)
	func auto() -> void:
		for p in [[2, 1], [0, 0], [1, 1]]:
			await get_tree().create_timer(0.6).timeout
			_press(p[0], p[1])
	func reveal() -> void:
		for r in 3:
			for c in 3:
				lit[r][c] = (r == sd["target"][0] and c == sd["target"][1])
		sfx("deck_button", -8.0)
		queue_redraw()
		finish("windows")

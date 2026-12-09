class_name Subs
extends Control
## Bottom subtitle panel. Plays the line's voice (pre-rendered babble), reveals the text in step with it,
## and waits for a click (or a short auto-advance after the voice ends).

signal advanced

var voice_index: Dictionary = {}
var _panel: PanelContainer
var _who: Label
var _text: RichTextLabel
var _prompt: Label
var _player: AudioStreamPlayer
var _tick: AudioStreamPlayer
var _waiting := false
var _skip := false
var auto_advance := true

const WHO := {"narr": "", "look": "", "dana": "DANA", "rose": "ROSE", "rose_ghost": "ROSE", "helen": "HELEN", "helen_muffled": "HELEN (through the door)", "pete": "PETE LUND", "lily_ghost": "LILY", "lily": "LILY", "jace": "JACE", "okafor": "MRS. OKAFOR", "depot": "BUS DEPOT", "richard": "RICHARD", "machine": "", "june": "JUNE KEMP", "beth": "BETH (on the phone)"}
const WHO_KO := {"dana": "다나", "rose": "로즈", "rose_ghost": "로즈", "helen": "헬렌", "helen_muffled": "헬렌 (문 너머)", "pete": "피트 룬드", "lily_ghost": "릴리", "lily": "릴리", "jace": "제이스", "okafor": "오카포 부인", "depot": "버스 회사", "richard": "리처드", "june": "준 켐프", "beth": "베스 (전화)"}

func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_panel = PanelContainer.new()
	_panel.add_theme_stylebox_override("panel", Ink.panel_style(Color(0.035, 0.03, 0.028, 0.82), Color(0, 0, 0, 0)))
	_panel.position = Vector2(88, 612)
	_panel.size = Vector2(880, 150)
	_panel.custom_minimum_size = Vector2(880, 0)
	_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_panel)
	var v := VBoxContainer.new()
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_panel.add_child(v)
	_who = Ink.label("", 15, "bold", Ink.RED)
	v.add_child(_who)
	_text = RichTextLabel.new()
	_text.bbcode_enabled = true
	_text.fit_content = true
	_text.scroll_active = false
	_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_text.custom_minimum_size = Vector2(850, 0)
	_text.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_text.add_theme_font_override("normal_font", Ink.font("body"))
	_text.add_theme_font_size_override("normal_font_size", FONT_SIZE)
	_text.add_theme_constant_override("line_separation", 5)
	_text.add_theme_color_override("default_color", Ink.PAPER)
	_text.install_effect(CensorEffect.new())
	v.add_child(_text)
	_prompt = Ink.label("▸", 18, "body", Ink.DIM)
	_prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	v.add_child(_prompt)
	_player = AudioStreamPlayer.new(); _player.bus = &"Voice"; add_child(_player)
	_tick = AudioStreamPlayer.new(); _tick.stream = load("res://audio/sfx/type.wav"); _tick.volume_db = -14.0; _tick.bus = &"Sfx"; add_child(_tick)
	_panel.visible = false

func is_open() -> bool:
	return _panel.visible

func hide_panel() -> void:
	_panel.visible = false

## line: {who, en, ko}. ghost_lead: seconds the text shows before the voice starts.
func say(line: Dictionary, ghost_lead := 0.0, top := false) -> void:
	var who: String = line.get("who", "narr")
	_panel.position.y = 40 if top else 612
	var name := ""
	if GameState.lang == "ko":
		name = WHO_KO.get(who, "")
	else:
		name = WHO.get(who, "")
	_who.text = name
	_who.visible = name != ""
	var txt := Ink.t(line)
	GameState.add_heard(line)
	var is_look := who == "look"
	var font := Ink.font("type" if is_look else "body")
	_text.add_theme_font_override("normal_font", font)
	_text.add_theme_color_override("default_color", Ink.DIM.lerp(Ink.PAPER, 0.6) if is_look else Ink.PAPER)
	var pages := layout(txt, font, FONT_SIZE)
	_panel.visible = true
	_panel.modulate.a = 0.0
	create_tween().tween_property(_panel, "modulate:a", 1.0, 0.18)
	var key: String = "%s|%s" % [who, line.get("en", "")]
	var vi: Dictionary = voice_index.get(key, {})
	var total := 0
	for pg in pages:
		total += _visible_len(pg)
	var reveal_all := maxf(0.6, total / 42.0)
	if not vi.is_empty():
		reveal_all = maxf(0.5, float(vi["dur"]) * 0.85)
	if ghost_lead > 0.0:
		# subtitles appear before the voice does
		reveal_all = minf(reveal_all, ghost_lead + 0.5)
	# each page speaks its own stretch of the line's voice, so turning a page sounds like the next words
	var dur: float = float(vi.get("dur", 0.0))
	var done_chars := 0
	for pi in pages.size():
		var last_page := pi == pages.size() - 1
		var seg_from := dur * float(done_chars) / float(maxi(1, total))
		done_chars += _visible_len(pages[pi])
		var seg_to := dur if last_page else dur * float(done_chars) / float(maxi(1, total))
		var voice_started := false
		_text.text = pages[pi]
		_text.visible_ratio = 0.0
		_panel.reset_size()
		_prompt.visible = false
		_skip = false
		var nchar := _text.get_total_character_count()
		var reveal := reveal_all * float(maxi(1, nchar)) / float(maxi(1, total))
		var t := 0.0
		var last_tick := 0
		while t < reveal and not _skip:
			await get_tree().process_frame
			t += get_process_delta_time()
			_text.visible_ratio = clampf(t / reveal, 0.0, 1.0)
			if not voice_started and not vi.is_empty() and (pi > 0 or t >= ghost_lead):
				_play_voice(vi, seg_from); voice_started = true
			_cut_voice(seg_to, last_page)
			var shown := int(_text.visible_ratio * nchar)
			if is_look and shown - last_tick >= 3:
				_tick.pitch_scale = randf_range(0.9, 1.15); _tick.play(); last_tick = shown
		_text.visible_ratio = 1.0
		if not voice_started and not vi.is_empty():
			_play_voice(vi, seg_from); voice_started = true
		_prompt.text = "▸" if pages.size() == 1 else "%d/%d  ▸" % [pi + 1, pages.size()]
		_prompt.visible = true
		_skip = false
		_waiting = true
		# a page that isn't the last waits for reading time; the last one also waits for the voice to end.
		# A line with no voice (what the producer sees) waits for reading time too, at a slow reader's pace.
		var wait_left := (1.4 if last_page else 1.0) + nchar / ((60.0 if not vi.is_empty() else 12.0) if last_page else 18.0)
		while _waiting:
			await get_tree().process_frame
			_cut_voice(seg_to, last_page)
			if auto_advance and GameState.auto_subs and (not last_page or not _player.playing):
				wait_left -= get_process_delta_time()
				if wait_left <= 0.0:
					break
			if _skip:
				break
		_waiting = false
		if not last_page:
			_player.stop()
	_player.stop()
	_panel.visible = false
	advanced.emit()

func _play_voice(vi: Dictionary, from: float) -> void:
	if _player.stream == null or _player.stream.resource_path != str(vi["file"]):
		_player.stream = load(vi["file"])
	_player.play(from)

## A page that isn't the last stops at the end of its own stretch of the voice.
func _cut_voice(seg_to: float, last_page: bool) -> void:
	if not last_page and _player.playing and _player.get_playback_position() >= seg_to:
		_player.stop()

# ------------------------------------------------------------------ layout
## Subtitles are laid out by hand so they read well: a sentence starts a new line rather than being
## split across one, short sentences share a line, a long sentence breaks after a comma before it
## breaks between words, and Korean never breaks inside a word. More than MAX_LINES lines become
## pages, each ending on a sentence where it can.
const FONT_SIZE := 21
const TEXT_W := 826.0
const MAX_LINES := 3
const _ABBR := ["Mr", "Mrs", "Ms", "Dr", "St", "Jr", "p.m", "a.m", "vs"]

static func layout(txt: String, font: Font, size := FONT_SIZE, width := TEXT_W, max_lines := MAX_LINES) -> PackedStringArray:
	var lines: Array[String] = []
	var ends: Array[bool] = []          # does this line end a sentence?
	for para in txt.split("\n"):
		var cur := ""
		for sen in _sentences(para.strip_edges()):
			var cand := sen if cur == "" else cur + " " + sen
			if _w(cand, font, size) <= width:
				cur = cand
				continue
			if cur != "":
				lines.append(cur); ends.append(true); cur = ""
			if _w(sen, font, size) <= width:
				cur = sen
				continue
			# a long sentence gets its own lines; the next sentence starts fresh below it
			var parts := _wrap_balanced(sen, font, size, width)
			for k in parts.size():
				lines.append(parts[k]); ends.append(k == parts.size() - 1)
		if cur != "":
			lines.append(cur); ends.append(true)
	var pages := PackedStringArray()
	var i := 0
	while i < lines.size():
		var left := lines.size() - i
		var take := left
		if left > max_lines:
			var n_pages := ceili(float(left) / max_lines)
			var target := ceili(float(left) / n_pages)
			# prefer a page that ends on a full sentence, close to an even split, and not a lone line
			take = target
			var best := 99.0
			for j in range(1, max_lines + 1):
				if not ends[i + j - 1]:
					continue
				var score := absf(j - target) + (1.5 if j == 1 else 0.0) + (1.0 if left - j == 1 else 0.0)
				if score < best or (score == best and j > take):
					best = score; take = j
		pages.append("\n".join(PackedStringArray(lines.slice(i, i + take))))
		i += take
	if pages.is_empty():
		pages.append(txt)
	return pages

static func _sentences(p: String) -> PackedStringArray:
	var out := PackedStringArray()
	var start := 0
	var n := p.length()
	var i := 0
	while i < n:
		var c := p[i]
		if c in ".?!…" and i + 1 < n:
			var j := i + 1
			while j < n and p[j] in "\"”’')]":
				j += 1
			if j < n and p[j] == " " and not _abbrev(p, i):
				out.append(p.substr(start, j - start))
				while j < n and p[j] == " ":
					j += 1
				start = j
				i = j
				continue
		i += 1
	if start < n:
		out.append(p.substr(start))
	return out

## true when the period at i closes an abbreviation or an initial (Mr. Voss, R. Marlow, p.m.), not a sentence
static func _abbrev(p: String, i: int) -> bool:
	if p[i] != ".":
		return false
	var k := i
	while k > 0 and p[k - 1] != " ":
		k -= 1
	var word := p.substr(k, i - k)
	if word.length() == 1 and word == word.to_upper() and word != word.to_lower():
		return true
	return word in _ABBR

## Wraps a long sentence into as few lines as fit, then narrows the measure as far as it can without
## adding a line, so the lines come out about even instead of one full line and a stub.
static func _wrap_balanced(sen: String, font: Font, size: int, width: float) -> PackedStringArray:
	var best := _wrap_sentence(sen, font, size, width)
	var lo := width * 0.45
	var hi := width
	for it in 9:
		var mid := (lo + hi) * 0.5
		var tryw := _wrap_sentence(sen, font, size, mid)
		var fits := tryw.size() <= best.size()
		for ln in tryw:
			if _w(ln, font, size) > mid:     # a single word wider than the measure
				fits = false
		if fits:
			best = tryw; hi = mid
		else:
			lo = mid
	return best

## Wraps one sentence that is wider than a line: fills each line with whole words, and when a line
## overflows, breaks after a comma (or ; : —) instead if that still leaves the line at least half full.
static func _wrap_sentence(sen: String, font: Font, size: int, width: float) -> PackedStringArray:
	var out := PackedStringArray()
	var cur: Array[String] = []
	for wd in sen.split(" "):
		cur.append(wd)
		while cur.size() > 1 and _w(" ".join(PackedStringArray(cur)), font, size) > width:
			var cut := cur.size() - 1                 # default: the new word moves down
			for k in range(cur.size() - 2, -1, -1):
				var head := " ".join(PackedStringArray(cur.slice(0, k + 1)))
				if _w(head, font, size) < width * 0.5:
					break
				if (cur[k].ends_with(",") or cur[k].ends_with(";") or cur[k].ends_with(":") or cur[k] == "—") and _w(head, font, size) <= width:
					cut = k + 1
					break
			out.append(" ".join(PackedStringArray(cur.slice(0, cut))))
			cur = cur.slice(cut)
	if not cur.is_empty():
		out.append(" ".join(PackedStringArray(cur)))
	return out

static var _TAG := RegEx.create_from_string("\\[/?[a-z]+[^\\]]*\\]")
static func _plain(s: String) -> String:
	return _TAG.sub(s, "", true)

static func _w(s: String, font: Font, size: int) -> float:
	return font.get_string_size(_plain(s), HORIZONTAL_ALIGNMENT_LEFT, -1, size).x

static func _visible_len(s: String) -> int:
	return _plain(s).replace("\n", "").length()

func click() -> void:
	_skip = true

## The click that moves the subtitles on is taken before any screen under them sees it: tape decks, puzzles
## and the night tape all stop the mouse, and a line said over them would otherwise only move on by itself.
func _input(ev: InputEvent) -> void:
	if not _panel.visible:
		return
	if ev is InputEventMouseButton and _over_open_button():
		return   # a click on an open notebook or menu is meant for its buttons, not to move the line on
	if (ev is InputEventMouseButton and ev.pressed and ev.button_index == MOUSE_BUTTON_LEFT) or ev.is_action_pressed("ui_accept"):
		_skip = true
		get_viewport().set_input_as_handled()

## True when the mouse is on a button of the notebook (open over a scene): its buttons and tabs must work
## while a line is on screen.
func _over_open_button() -> bool:
	var hov := get_viewport().gui_get_hovered_control()
	if hov == null or not hov is BaseButton:
		return false
	var n := get_parent()   # the game, a layer up
	while n != null and n.get("notebook") == null:
		n = n.get_parent()
	var nb = n.get("notebook") if n != null else null
	return nb is Control and (nb as Control).visible and (nb as Control).is_ancestor_of(hov)

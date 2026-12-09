extends Control
## The desk: Dana's cassette and her box of papers. UI is built in code to keep the scene files trivial.
## Layout (full resolution, under a light retro shader):
##   left  = the deck (counter, VU, transport, MARK), a fixed strip with what the tape is saying right now,
##           then Dana's typed transcript (a paper sheet): its lines come up as the tape reaches them,
##           and the line being played gets a faint red ground (its text never changes, so nothing jumps)
##   right = Dana's box: shut until the tape has been heard up to the gate, then her papers in a pile (pull one
##           out to read it); found contradictions pinned along the bottom; then the COMPARE strip (A, B, FLAG)
##   bottom = guide line (what to do now, with a HINT button) and the message line (what Dana/the narrator says)

const SLICE_PATH := "res://data/slice01.json"

## Emitted instead of the end overlay when the desk is embedded in the full game.
signal finished

var embedded := false
var game: Node = null   # the game, when embedded (files the papers in its notebook)

var _slice: Dictionary = {}
var _audio: AudioEvidence
var _docs: Array[DocEvidence] = []
var _deck: CassetteDeck
var _viewer: DocumentViewer
var _board: EvidenceBoard
var _message: Label
var _ui: Dictionary = {}
var _transcript_title: Label
var _transcript: RichTextLabel
## the words on the tape right now, damaged like the tape (kept out of the typed sheet so its lines never jump)
var _live: RichTextLabel
var _live_key := ""
var _current_doc := 0
var _guide: Label
var _hint_button: Button
var _hint_step := 0
var _hint_stage := ""
var _box_unlocked := false
## furthest point of the tape actually heard: the typed lines only come up once the tape gets there
var _heard := -1.0
## which seconds of the tape before the gate were actually played (fast-forwarding hears nothing):
## the box opens only once most of them have been
var _heard_secs: PackedByteArray = PackedByteArray()
const HEARD_SHARE := 0.85
const HEARD_KEY := "desk_ch1"
const BOX_FLAG := &"desk_box_open"
var _transcript_key := ""
var _glow_t := 0.0

func _ready() -> void:
	_fit()
	get_viewport().size_changed.connect(_fit)
	_slice = ContentLoader.load_slice(SLICE_PATH, GameState.lang)
	if _slice.is_empty():
		return
	_audio = _slice["audio"]
	_docs = _slice["docs"]
	_ui = _slice["ui"]
	_apply_theme()
	_build_ui()
	_say(str(_slice["intro"]))
	_raw = JSON.parse_string(FileAccess.get_file_as_string(SLICE_PATH))
	if not (_raw is Dictionary):
		_raw = {}
	_record("narr", "intro")
	_refresh_guide()
	GameState.language_changed.connect(_on_language_changed)
	GameState.flag_set.connect(func(_f): _refresh_guide())

## Inside a SubViewport the anchors have no parent Control, so size to the viewport ourselves.
func _fit() -> void:
	position = Vector2.ZERO
	size = get_viewport_rect().size

func _tr(key: String) -> String:
	return str(_ui.get(key, key))

## Swap every text on the desk to the new language without touching the tape or the board state.
func _on_language_changed() -> void:
	var fresh := ContentLoader.load_slice(SLICE_PATH, GameState.lang)
	if fresh.is_empty():
		return
	var was_intro := _message != null and _message.text == str(_slice["intro"])
	_slice = fresh
	_ui = fresh["ui"]
	var a: AudioEvidence = fresh["audio"]
	_audio.cues = a.cues
	_audio.hidden_sounds = a.hidden_sounds
	_docs = fresh["docs"]
	_transcript_title.text = _tr("transcript")
	_transcript_key = ""
	_live_key = ""
	_render_transcript()
	_hint_button.text = _tr("hint")
	_board.relocalize(_ui, fresh["contradictions"], fresh["evidence_titles"], _build_ref_text())
	_viewer.setup(_docs, _ui, fresh["evidence_titles"])
	_refresh_guide()
	if was_intro:
		_say(str(_slice["intro"]))

# ------------------------------------------------------------------ look
static func box(bg: Color, border := Color(0, 0, 0, 0), width := 0, margin := 3) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.set_border_width_all(width * 2)   # the desk is laid out at full resolution: every hairline and margin doubled
	s.set_content_margin_all(margin * 2)
	return s

func _apply_theme() -> void:
	var t := Theme.new()
	t.default_font = Ink.font("body")   # Courier Prime with the Korean font as fallback
	t.default_font_size = 20
	var faint := Color(Ink.PAPER, 0.22)
	# buttons: ink with a hairline; hover lifts; pressed turns to paper
	t.set_stylebox("normal", "Button", box(Color(0, 0, 0, 0), faint, 1, 3))
	t.set_stylebox("hover", "Button", box(Color(Ink.PAPER, 0.10), Color(Ink.PAPER, 0.7), 1, 3))
	t.set_stylebox("pressed", "Button", box(Ink.PAPER, Ink.PAPER, 1, 3))
	t.set_stylebox("disabled", "Button", box(Color(0, 0, 0, 0), Color(Ink.PAPER, 0.08), 1, 3))
	t.set_stylebox("focus", "Button", StyleBoxEmpty.new())
	t.set_color("font_color", "Button", Ink.PAPER)
	t.set_color("font_hover_color", "Button", Ink.PAPER)
	t.set_color("font_pressed_color", "Button", Ink.INK)
	t.set_color("font_hover_pressed_color", "Button", Ink.INK)
	t.set_color("font_disabled_color", "Button", Color(Ink.PAPER, 0.25))
	t.set_color("font_color", "Label", Color(Ink.PAPER, 0.85))
	t.set_color("default_color", "RichTextLabel", Ink.PAPER)
	# thin, quiet scrollbars
	var bar := StyleBoxFlat.new(); bar.bg_color = Color(0, 0, 0, 0); bar.content_margin_left = 4; bar.content_margin_right = 4
	var grab := box(Color(Ink.INK, 0.35)); grab.content_margin_left = 2; grab.content_margin_right = 2
	for sb in ["VScrollBar", "HScrollBar"]:
		t.set_stylebox("scroll", sb, bar)
		t.set_stylebox("grabber", sb, grab)
		t.set_stylebox("grabber_highlight", sb, grab)
		t.set_stylebox("grabber_pressed", sb, grab)
	# VU meter: a red hairline
	t.set_stylebox("background", "ProgressBar", box(Color(Ink.PAPER, 0.08), Color(0, 0, 0, 0), 0, 0))
	t.set_stylebox("fill", "ProgressBar", box(Ink.RED, Color(0, 0, 0, 0), 0, 0))
	t.set_constant("separation", "VBoxContainer", 6)
	t.set_constant("separation", "HBoxContainer", 6)
	theme = t

func _small_caps(text: String, col := Color(Ink.PAPER, 0.5)) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", 16)
	l.add_theme_color_override("font_color", col)
	return l

# ------------------------------------------------------------------ build
func _build_ui() -> void:
	var background := ColorRect.new()
	background.color = Ink.INK
	background.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(background)

	var margin := MarginContainer.new()
	margin.set_anchors_preset(Control.PRESET_FULL_RECT)
	for side in ["margin_left", "margin_right", "margin_top", "margin_bottom"]:
		margin.add_theme_constant_override(side, 16)
	add_child(margin)

	var root := VBoxContainer.new()
	root.add_theme_constant_override("separation", 12)
	margin.add_child(root)

	var main_row := HBoxContainer.new()
	main_row.size_flags_vertical = Control.SIZE_EXPAND_FILL
	main_row.add_theme_constant_override("separation", 20)
	root.add_child(main_row)

	# ---- left column: deck + transcript
	var left := VBoxContainer.new()
	left.custom_minimum_size = Vector2(356, 0)
	left.add_theme_constant_override("separation", 10)
	main_row.add_child(left)

	_deck = CassetteDeck.new()
	left.add_child(_deck)
	_deck.setup(_audio)

	# what the tape is saying right now: a fixed three-line strip, so nothing around it moves while it plays
	var live_box := PanelContainer.new()
	live_box.add_theme_stylebox_override("panel", box(Color(Ink.PAPER, 0.05), Color(Ink.PAPER, 0.12), 1, 4))
	left.add_child(live_box)
	_live = RichTextLabel.new()
	_live.bbcode_enabled = true
	_live.install_effect(CensorEffect.new())
	_live.scroll_active = false
	_live.fit_content = false
	_live.clip_contents = true
	_live.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_live.custom_minimum_size = Vector2(0, 62)   # three lines: the longest cue fits
	_live.add_theme_color_override("default_color", Color(Ink.PAPER, 0.9))
	_live.add_theme_font_size_override("normal_font_size", 15)
	_live.add_theme_constant_override("line_separation", 0)
	live_box.add_child(_live)

	var sheet := PanelContainer.new()
	sheet.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sheet.add_theme_stylebox_override("panel", box(Color(Ink.PAPER, 0.92), Color(0, 0, 0, 0), 0, 6))
	left.add_child(sheet)
	var sheet_col := VBoxContainer.new()
	sheet.add_child(sheet_col)
	_transcript_title = _small_caps(_tr("transcript"), Color(Ink.INK, 0.55))
	sheet_col.add_child(_transcript_title)
	_transcript = RichTextLabel.new()
	_transcript.bbcode_enabled = true
	_transcript.install_effect(CensorEffect.new())
	_transcript.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_transcript.scroll_active = true
	_transcript.scroll_following = true
	_transcript.add_theme_color_override("default_color", Ink.INK)
	_transcript.add_theme_font_override("normal_font", Ink.font("type"))
	_transcript.add_theme_font_size_override("normal_font_size", 18)
	_transcript.add_theme_constant_override("line_separation", 2)
	sheet_col.add_child(_transcript)
	_render_transcript()

	# ---- right column: Dana's box / her papers on the desk, then the compare strip
	var right := VBoxContainer.new()
	right.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	right.add_theme_constant_override("separation", 10)
	main_row.add_child(right)

	var desk_top := PanelContainer.new()
	desk_top.size_flags_vertical = Control.SIZE_EXPAND_FILL
	desk_top.add_theme_stylebox_override("panel", box(Color(0.13, 0.12, 0.11), Color(Ink.PAPER, 0.10), 1, 4))   # the desk top the papers lie on
	right.add_child(desk_top)
	_viewer = DocumentViewer.new()
	_viewer.size_flags_vertical = Control.SIZE_EXPAND_FILL
	desk_top.add_child(_viewer)
	_viewer.setup(_docs, _ui, _slice["evidence_titles"])

	_board = EvidenceBoard.new()
	_board.ui = _ui
	_board.contradictions = _slice["contradictions"]
	_board.evidence_titles = _slice["evidence_titles"]
	_board.ref_text = _build_ref_text()
	_board.visible = false   # comes up with the papers
	_board.locked = true
	_board.show_cards = false   # found things are pinned on the desk instead
	right.add_child(_board)

	# ---- bottom: what to do now + what was said
	var rule := ColorRect.new(); rule.color = Color(Ink.PAPER, 0.15); rule.custom_minimum_size = Vector2(0, 2)
	root.add_child(rule)
	var guide_row := HBoxContainer.new()
	root.add_child(guide_row)
	_guide = Label.new()
	_guide.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_guide.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_guide.add_theme_color_override("font_color", Color(Ink.PAPER, 0.6))
	_guide.add_theme_font_size_override("font_size", 18)
	guide_row.add_child(_guide)
	_hint_button = Button.new()
	_hint_button.text = _tr("hint")
	_hint_button.custom_minimum_size = Vector2(88, 0)
	_hint_button.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_hint_button.pressed.connect(_on_hint)
	guide_row.add_child(_hint_button)

	_message = Label.new()
	_message.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_message.custom_minimum_size = Vector2(0, 52)
	_message.add_theme_color_override("font_color", Ink.PAPER)
	root.add_child(_message)

	_wire()
	_heard_secs = GameState.tape_heard.get(HEARD_KEY, PackedByteArray())
	if GameState.has_flag(_audio.gate_flag) or GameState.has_flag(BOX_FLAG):
		_open_box(false)

func _wire() -> void:
	_deck.mark_pressed.connect(_on_mark)
	_deck.position_changed.connect(_on_position)
	_deck.gate_hit.connect(_on_gate)
	_deck.tape_finished.connect(_on_tape_finished)
	_viewer.field_selected.connect(_board.select_ref)
	_viewer.box_clicked.connect(func(): _say(_tr("box_shut") if not _gate_reached else _tr("box_skipped")))
	_viewer.paper_changed.connect(func(i: int): if i >= 0: _current_doc = i)
	_board.selection_changed.connect(_viewer.set_selected)
	_board.contradiction_flagged.connect(_on_contradiction)
	_board.message.connect(_say)

# ------------------------------------------------------------------ guide + hints
func _stage() -> String:
	if GameState.has_flag(_audio.gate_flag):
		return "finish"
	if _box_unlocked:
		return "box"
	return "listen"

func _refresh_guide() -> void:
	if _guide == null:
		return
	_refresh_hints()
	var st := _stage()
	if st != _hint_stage:
		_hint_stage = st
		_hint_step = 0
	_guide.text = "▸ " + _tr("guide_" + st)
	_hint_button.disabled = st == "finish"

func _on_hint() -> void:
	var list: Array = _ui.get("hints_" + _stage(), [])
	if list.is_empty():
		return
	_say(str(list[mini(_hint_step, list.size() - 1)]))
	_hint_step += 1

var _gate_reached := false

func _on_gate() -> void:
	_gate_reached = true
	if _box_unlocked:
		return
	if _heard_share() < HEARD_SHARE:
		_say(_tr("box_skipped"))
		return
	_open_box(true)
	_say(str(_slice["gate_message"]))
	_record("narr", "gate_message")

func _open_box(animated: bool) -> void:
	_box_unlocked = true
	GameState.set_flag(BOX_FLAG)
	if _raw is Dictionary and game:
		for d in _raw.get("docs", []):
			game.add_material("paper", str(d["id"]))
	_board.locked = false
	_board.visible = true
	_viewer.unlock(animated)
	_refresh_guide()

## Share of the seconds before the gate that were played (not wound past).
func _heard_share() -> float:
	if _heard_secs.is_empty():
		return 0.0
	var n := 0
	for v in _heard_secs:
		n += v
	return float(n) / _heard_secs.size()

## Once the box is open, the lines that belong to a question still open get a faint red margin,
## and their folder tabs a faint red label. Nothing is lit before the tape asks for the papers.
func _open_refs() -> Array:
	var refs: Array = []
	if not _box_unlocked and not GameState.has_flag(_audio.gate_flag):
		return refs
	for c in _board.contradictions:
		if c.id in _board._flagged:
			continue
		if not GameState.has_flag(_audio.gate_flag) and not c.required:
			continue
		refs.append(c.field_a); refs.append(c.field_b)
	return refs

func _refresh_hints() -> void:
	if _viewer == null or _board == null:
		return
	_viewer.set_hints(_open_refs())

func _process(delta: float) -> void:
	if _deck == null:
		return
	_render_transcript()
	_glow_t += delta
	var pulse := 0.5 + 0.5 * sin(_glow_t * 3.2)
	# MARK breathes red while the tape runs over something Dana didn't type
	var near := false
	if _deck.mode == CassetteDeck.Mode.PLAYING:
		for hs in _audio.hidden_sounds:
			if not hs.known and not GameState.has_evidence(hs.evidence_id) \
					and _deck.position_s > hs.time - 6.0 and _deck.position_s < hs.time + hs.window + 1.5:
				near = true
	if _deck.mark_button:
		var sb := _deck.mark_button.get_theme_stylebox("normal") as StyleBoxFlat
		if sb:
			sb.bg_color = Color(Ink.RED, 0.10 + 0.22 * pulse) if near else Color(0, 0, 0, 0)
	# FLAG breathes once two lines are picked
	var fb: Button = _board._flag_button
	if fb:
		fb.modulate.a = (0.7 + 0.3 * pulse) if not fb.disabled else 1.0

# ------------------------------------------------------------------ papers
## Pull a paper out of the pile (the autopilot and tests use this; a player clicks the paper).
func _viewer_show(doc: DocEvidence) -> void:
	var i := _docs.find(doc)
	if i >= 0:
		_current_doc = i
	_viewer.show_doc(doc)
	_viewer.hint_refs = _open_refs()
	_viewer.set_selected(_board._current_refs())

func _viewer_show_index(i: int) -> void:
	if i >= 0 and i < _docs.size():
		_viewer_show(_docs[i])

# ------------------------------------------------------------------ tape
func _on_position(t: float) -> void:
	if _deck.mode == CassetteDeck.Mode.PLAYING:
		_heard = maxf(_heard, t)
		_mark_heard(t)
	_render_transcript()

# ------------------------------------------------------------------ the notebook's record
## The slice file in both languages, for the notebook's record (the desk itself only loads one language).
var _raw = {}

func _record(who: String, key: String) -> void:
	if _raw is Dictionary and _raw.has(key):
		GameState.add_heard({"who": who, "en": str(_raw[key]), "ko": str(_raw.get(key + "_ko", _raw[key]))})

## The transcript lines the tape has played past go into the notebook's record.
func _record_transcript(t: float) -> void:
	if not (_raw is Dictionary):
		return
	for line in _raw.get("transcript", []):
		var p := str(line.get("time", "99:99")).split(":")
		if p.size() == 2 and int(p[0]) * 60 + int(p[1]) <= t + 0.5:
			GameState.add_heard({"who": "machine", "en": str(line["text"]), "ko": str(line.get("text_ko", line["text"]))})

func _record_raw(list_key: String, match_key: String, match_val, text_key: String, who: String) -> void:
	if not (_raw is Dictionary):
		return
	var src = _raw.get(list_key, [])
	if list_key == "hidden_sounds":
		src = _raw.get("audio", {}).get("hidden_sounds", [])
	for it in src:
		if str(it.get(match_key, "")) == str(match_val):
			GameState.add_heard({"who": who, "en": str(it[text_key]), "ko": str(it.get(text_key + "_ko", it[text_key]))})

func _mark_heard(t: float) -> void:
	_record_transcript(t)
	if _heard_secs.is_empty():
		_heard_secs.resize(maxi(int(ceil(_audio.gate_time)), 1))
		_heard_secs.fill(0)
	var i := int(t)
	if i >= 0 and i < _heard_secs.size() and _heard_secs[i] == 0:
		_heard_secs[i] = 1
		GameState.tape_heard[HEARD_KEY] = _heard_secs

func _on_mark(t: float) -> void:
	for hs in _audio.hidden_sounds:
		if absf(t - hs.time) <= hs.window:
			_say(hs.found_text)
			_record_raw("hidden_sounds", "time", hs.time, "found_text", "look")
			if not hs.known:
				GameState.add_evidence(hs.evidence_id)
				_viewer.pin_tape(str(hs.evidence_id), hs.time)
			return
	_say(_tr("marked") % CassetteDeck._format_time(t))

func _on_contradiction(c: Contradiction) -> void:
	_viewer.pin_pair(c.field_a, c.field_b)
	_say(c.resolution_text)
	_record_raw("contradictions", "id", c.id, "resolution_text", "narr")
	_refresh_guide()
	_refresh_hints()
	# the tape was held at the gate; once the gate opens it picks up by itself, no second PLAY needed
	if _audio.gate_flag != &"" and GameState.has_flag(_audio.gate_flag) and _deck.mode != CassetteDeck.Mode.PLAYING \
			and _deck.position_s >= _audio.gate_time - 0.1:
		await get_tree().create_timer(2.2, false).timeout
		if is_inside_tree() and _deck.mode != CassetteDeck.Mode.PLAYING:
			_deck._play()

func _on_tape_finished() -> void:
	if not GameState.has_flag(_audio.gate_flag):
		return
	_show_ending()

func _show_ending() -> void:
	if embedded:
		finished.emit()
		return
	var ending: Dictionary = _slice["ending"]
	var overlay := ColorRect.new()
	overlay.color = Color(0, 0, 0, 0.92)
	overlay.set_anchors_preset(Control.PRESET_FULL_RECT)
	overlay.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(overlay)

	var label := Label.new()
	label.text = "%s\n\n%s" % [str(ending.get("title", "")), str(ending.get("text", ""))]
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	label.set_anchors_preset(Control.PRESET_FULL_RECT)
	overlay.add_child(label)

func _say(text: String) -> void:
	if _message:
		_message.text = text

static func _secs(stamp: String) -> float:
	var p := stamp.split(":")
	return float(p[0]) * 60.0 + float(p[1]) if p.size() == 2 else 0.0

## Dana's typed lines, revealed as the tape reaches them. The typed text never changes: the line under the
## head only gets a faint red ground, so nothing re-wraps. What the tape is actually saying (damaged like the
## tape) goes to the fixed strip under the deck instead.
func _render_transcript() -> void:
	if _transcript == null:
		return
	var entries: Array = _slice["transcript"]
	var t := _deck.position_s if _deck else 0.0
	var playing := _deck != null and _deck.mode == CassetteDeck.Mode.PLAYING
	var cur := -1
	for i in entries.size():
		if _secs(str(entries[i].get("time", ""))) <= minf(t, _heard) + 0.05:
			cur = i
	_render_live(t, playing)
	var n := _revealed(entries)
	var key := "%d|%d|%s" % [n, cur, playing]
	if key == _transcript_key:
		return
	_transcript_key = key
	var lines := PackedStringArray()
	for i in n:
		var e: Dictionary = entries[i]
		var txt := str(e.get("text", ""))
		var stamp := "[color=#0e0d0b80]%s[/color]" % str(e.get("time", ""))
		if i == cur:
			lines.append("[bgcolor=%s]%s  %s[/bgcolor]" % ["#cc141f30" if playing else "#cc141f18", stamp, txt])
		else:
			lines.append("%s  %s" % [stamp, txt])
	if n < entries.size():
		lines.append("[color=%s]· · ·[/color]" % ("#cc141fa0" if playing else "#0e0d0b55"))   # same marks either way: only the ink changes
	_transcript.text = "\n".join(lines)

func _render_live(t: float, playing: bool) -> void:
	if _live == null:
		return
	var said := ""
	var glitch := 0.0
	if playing:
		for cue in _audio.cues:
			if t >= cue.start and t < cue.end:
				said = cue.text
				glitch = cue.glitch
	var key := "%s|%d" % [said, int(t * 8.0) if glitch > 0.0 else 0]
	if key == _live_key:
		return
	_live_key = key
	if said == "":
		_live.text = "[color=#efe9d833]%s[/color]" % ("▸" if playing else "")
		return
	var head := "[color=#cc141fcc]▸[/color] "
	_live.text = head + SubtitleBar.fade_text(said, glitch, t)

func _revealed(entries: Array) -> int:
	var n := 0
	for e in entries:
		if _secs(str(e.get("time", ""))) <= _heard + 0.05:
			n += 1
	return n

func _short_title(doc: DocEvidence) -> String:
	if doc.tab_label != "":
		return doc.tab_label
	return doc.title

func _build_ref_text() -> Dictionary:
	var result := {}
	for doc in _docs:
		for block in doc.blocks:
			var field := str(block.get("field", ""))
			if field != "":
				result["%s:%s" % [doc.id, field]] = str(block.get("text", ""))
	return result

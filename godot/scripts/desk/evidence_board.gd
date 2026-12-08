class_name EvidenceBoard
extends VBoxContainer
## Minimal board: pick two passages, press FLAG. If they match a Contradiction, it is recorded
## and its evidence is granted. Collected evidence shows as cards unless the owner pins it
## somewhere nicer (show_cards = false; the desk pins it on the papers).

signal selection_changed(refs: Array)
signal contradiction_flagged(contradiction: Contradiction)
signal message(text: String)

var contradictions: Array[Contradiction] = []
var evidence_titles: Dictionary = {}
## "<doc>:<field>" -> short display text (set by the desk)
var ref_text: Dictionary = {}
## UI strings for the current language (set by the desk)
var ui: Dictionary = {}
## while locked nothing can be picked or flagged (the desk keeps it locked until the tape is heard)
var locked := false
var show_cards := true
var _header: Label
var _flag_button: Button
var _slot_rows: Array[Label] = []
var _ev_header: Label

var _slot_a: String = ""
var _slot_b: String = ""
var _flagged: Array[StringName] = []
var _slots_label: Label
var _cards: VBoxContainer

func _ready() -> void:
	add_theme_constant_override("separation", 6)
	_header = _caps(_tr("compare"))
	add_child(_header)

	# kept for callers that read the plain text of both slots
	_slots_label = Label.new()
	_slots_label.visible = false
	add_child(_slots_label)

	for i in 2:
		var row := Label.new()
		row.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		row.add_theme_font_size_override("font_size", 18)
		add_child(row)
		_slot_rows.append(row)

	_flag_button = Button.new()
	_flag_button.text = _tr("flag")
	_flag_button.custom_minimum_size = Vector2(0, 36)
	_flag_button.pressed.connect(_on_flag)
	add_child(_flag_button)

	_ev_header = _caps(_tr("evidence"))
	_ev_header.visible = false
	add_child(_ev_header)
	_cards = VBoxContainer.new()
	_cards.add_theme_constant_override("separation", 2)
	add_child(_cards)

	GameState.evidence_added.connect(_on_evidence_added)
	_refresh_slots()

func _tr(key: String) -> String:
	return str(ui.get(key, key))

## Called by the desk when the language changes; keeps the selection and what was flagged.
func relocalize(new_ui: Dictionary, new_contradictions: Array[Contradiction], titles: Dictionary, refs: Dictionary) -> void:
	ui = new_ui
	contradictions = new_contradictions
	evidence_titles = titles
	ref_text = refs
	_header.text = _tr("compare")
	_ev_header.text = _tr("evidence")
	_flag_button.text = _tr("flag")
	_refresh_slots()
	var shown: Array = []
	for card in _cards.get_children():
		shown.append(card.get_meta("id"))
		card.queue_free()
	for id in shown:
		_on_evidence_added(id)

func select_ref(ref: String) -> void:
	if locked:
		return
	if _slot_a != "" and _slot_b != "":
		_slot_a = ref
		_slot_b = ""
	elif _slot_a == "":
		_slot_a = ref
	elif ref == _slot_a:
		_slot_a = ""
	else:
		_slot_b = ref
	_refresh_slots()
	selection_changed.emit(_current_refs())

func _current_refs() -> Array:
	var refs: Array = []
	if _slot_a != "":
		refs.append(_slot_a)
	if _slot_b != "":
		refs.append(_slot_b)
	return refs

func _slot_text(ref: String) -> String:
	if ref == "":
		return _tr("empty")
	return "\"%s\"" % str(ref_text.get(ref, ref))

static func _caps(text: String) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", 16)
	l.add_theme_color_override("font_color", Color(0.937, 0.914, 0.847, 0.5))
	return l

func _refresh_slots() -> void:
	_slots_label.text = "A: %s\nB: %s" % [_slot_text(_slot_a), _slot_text(_slot_b)]
	if _slot_rows.is_empty():
		return
	var refs := [_slot_a, _slot_b]
	for i in 2:
		var row := _slot_rows[i]
		var tag: String = "AB"[i]
		var sb := StyleBoxFlat.new()
		sb.set_content_margin_all(6)
		sb.border_width_left = 4
		if refs[i] != "":
			row.text = "%s  %s" % [tag, str(ref_text.get(refs[i], refs[i]))]
			sb.bg_color = Color(0.937, 0.914, 0.847)
			sb.border_color = Color(0.80, 0.08, 0.12)
			row.add_theme_color_override("font_color", Color(0.055, 0.05, 0.045))
		else:
			# the empty slot says what to do next
			var waiting: bool = i == 0 or refs[0] != ""
			row.text = "%s  %s" % [tag, _tr("pick_a" if i == 0 else "pick_b")]
			sb.bg_color = Color(0, 0, 0, 0)
			sb.border_color = Color(0.937, 0.914, 0.847, 0.5 if waiting else 0.15)
			row.add_theme_color_override("font_color", Color(0.937, 0.914, 0.847, 0.55 if waiting else 0.2))
		row.add_theme_stylebox_override("normal", sb)
	if _flag_button:
		_flag_button.disabled = _slot_a == "" or _slot_b == ""

func _on_flag() -> void:
	if locked:
		message.emit(_tr("box_shut"))
		return
	if _slot_a == "" or _slot_b == "":
		message.emit(_tr("select_two"))
		return
	for c in contradictions:
		if c.matches(_slot_a, _slot_b):
			if c.id in _flagged:
				message.emit(_tr("already"))
				return
			_flagged.append(c.id)
			for g in c.grants:
				GameState.add_evidence(g)
			GameState.set_flag(c.flag)
			_slot_a = ""
			_slot_b = ""
			_refresh_slots()
			selection_changed.emit([])
			contradiction_flagged.emit(c)
			return
	message.emit(_tr("no_match"))

func _on_evidence_added(id: StringName) -> void:
	if not show_cards:
		return
	var card := Label.new()
	card.text = "* %s" % str(evidence_titles.get(str(id), str(id)))
	card.set_meta("id", id)
	_ev_header.visible = true
	card.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	card.add_theme_font_size_override("font_size", 16)
	card.add_theme_color_override("font_color", Color(0.937, 0.914, 0.847, 0.7))
	_cards.add_child(card)

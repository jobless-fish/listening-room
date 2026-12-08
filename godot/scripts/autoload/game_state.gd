extends Node
## Global state: collected evidence ids, story flags, held items, notebook claims, language.

signal evidence_added(id: StringName)
signal flag_set(flag: StringName)
signal items_changed
signal claims_changed
signal language_changed

var evidence: Array[StringName] = []
var flags: Dictionary = {}
var items: Array[String] = []
var claims: Array = []          # [id, en, ko]
var lang: String = "ko"         # "ko" or "en"
var objective: String = ""
var hint_level: Dictionary = {}  # objective id -> hints shown
var tape_heard: Dictionary = {}  # desk tape -> PackedByteArray: which seconds were played (leaving the desk keeps them)

func add_evidence(id: StringName) -> void:
	if id == &"" or id in evidence:
		return
	evidence.append(id)
	evidence_added.emit(id)

func has_evidence(id: StringName) -> bool:
	return id in evidence

func set_flag(flag: StringName) -> void:
	if flag == &"":
		return
	flags[flag] = true
	flag_set.emit(flag)

func has_flag(flag: StringName) -> bool:
	if flag == &"":
		return false
	return flags.has(flag)

func give(item: String) -> void:
	if not item in items:
		items.append(item)
		items_changed.emit()

func take(item: String) -> void:
	items.erase(item)
	items_changed.emit()

func add_claim(c: Array) -> void:
	for x in claims:
		if x[0] == c[0]:
			return
	claims.append(c)
	claims_changed.emit()

func toggle_lang() -> void:
	lang = "en" if lang == "ko" else "ko"
	language_changed.emit()

var use_mode := false      ## true while a player's click runs a hotspot
var using_item := ""       ## the item held on the cursor for that click

## "flag", "!flag", "item:x", "ev:x" (evidence held), each negatable with "!"; several joined with "&".
func check(cond: String) -> bool:
	if cond == "":
		return true
	for part in cond.split("&"):
		var p := part.strip_edges()
		var neg := p.begins_with("!")
		if neg:
			p = p.substr(1)
		var ok := false
		if p.begins_with("item:"):
			# a player's click only "uses" an item they picked up from the inventory; elsewhere (and for
			# "!item:x") it means owning it
			ok = (using_item == p.substr(5)) if (use_mode and not neg) else (p.substr(5) in items)
		elif p.begins_with("ev:"):
			ok = has_evidence(StringName(p.substr(3)))
		else:
			ok = has_flag(StringName(p))
		if ok == neg:
			return false
	return true

func reset() -> void:
	evidence.clear()
	flags.clear()
	items.clear()
	claims.clear()
	hint_level.clear()
	tape_heard.clear()
	objective = ""

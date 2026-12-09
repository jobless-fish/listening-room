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
var lang: String = "en"         # "en" (default) or "ko"; chosen on the title screen only
var objective: String = ""
var hint_level: Dictionary = {}  # objective id -> hints shown
var tape_heard: Dictionary = {}  # desk tape -> PackedByteArray: which seconds were played (leaving the desk keeps them)
## The notebook's record: every line heard once, in order: {ch, who, en, ko}
var heard: Array = []
var _heard_keys: Dictionary = {}
## Papers, documents and tapes seen, for the notebook's "material" page: {kind, id, en, ko}
var material: Array = []

signal heard_added
signal settings_changed

# ------------------------------------------------------------------ settings and progress (user://)
## Settings survive a restart: language, fullscreen, four volumes (0..1).
## Progress is a chapter checkpoint: the furthest chapter begun, and the one to continue from; plus at most
## one save made from the Esc menu (the slot), which a later chapter start replaces.
## Test runs (--autopilot) neither read nor write either file.
const SETTINGS_PATH := "user://settings.cfg"
const SAVE_PATH := "user://save.cfg"
const VOLUME_BUSES := {"master": ["Master"], "music": ["Music"], "voice": ["Voice", "TapeVoice"], "sfx": ["Sfx", "Amb"]}
const BUS_BASE_DB := {"Amb": -13.0}   # room tone sits under everything (game.gd)
## the flag that marks the start of each chapter, in order
const CHAPTER_FLAGS := {&"prologue": 0, &"prologue_done": 1, &"ch2_begun": 2, &"ch3_started": 3, &"ch4_started": 4, &"ch5_started": 5}

var volume := {"master": 1.0, "music": 1.0, "voice": 1.0, "sfx": 1.0}
var fullscreen := false
var calm := false      ## reduce flashing: soft lightning, gentler glitches, no exposure flicker
var auto_subs := true  ## subtitles move on by themselves once read; off = they wait for a click
var reached := -1      ## furthest chapter begun (-1: never played)
var last_chapter := -1 ## the chapter "continue" starts
var finished := false  ## an ending has been seen
var _slot: Dictionary = {}   ## the Esc-menu save (game.gd fills it): GameState snapshot + room and screen state
var _persist := true

func _ready() -> void:
	_persist = not ("--autopilot" in OS.get_cmdline_user_args())
	if _persist:
		_load_settings()
		_load_progress()
	else:
		# the test runs check Korean first (pass --lang=en to start in English)
		lang = "en" if "--lang=en" in OS.get_cmdline_user_args() else "ko"
	_apply_window()

func _load_settings() -> void:
	var c := ConfigFile.new()
	if c.load(SETTINGS_PATH) != OK:
		return
	lang = str(c.get_value("game", "lang", lang))
	if not lang in ["ko", "en"]:
		lang = "en"
	fullscreen = bool(c.get_value("game", "fullscreen", fullscreen))
	calm = bool(c.get_value("game", "calm", calm))
	auto_subs = bool(c.get_value("game", "auto_subs", auto_subs))
	for k in volume:
		volume[k] = clampf(float(c.get_value("volume", k, volume[k])), 0.0, 1.0)

func save_settings() -> void:
	settings_changed.emit()
	if not _persist:
		return
	var c := ConfigFile.new()
	c.set_value("game", "lang", lang)
	c.set_value("game", "fullscreen", fullscreen)
	c.set_value("game", "calm", calm)
	c.set_value("game", "auto_subs", auto_subs)
	for k in volume:
		c.set_value("volume", k, volume[k])
	c.save(SETTINGS_PATH)

func _load_progress() -> void:
	var c := ConfigFile.new()
	if c.load(SAVE_PATH) != OK:
		return
	reached = int(c.get_value("progress", "reached", -1))
	last_chapter = int(c.get_value("progress", "last", -1))
	finished = bool(c.get_value("progress", "finished", false))
	var sl = c.get_value("slot", "state", {})
	_slot = sl if sl is Dictionary else {}

func _save_progress() -> void:
	if not _persist:
		return
	var c := ConfigFile.new()
	c.set_value("progress", "reached", reached)
	c.set_value("progress", "last", last_chapter)
	c.set_value("progress", "finished", finished)
	if not _slot.is_empty():
		c.set_value("slot", "state", _slot)
	c.save(SAVE_PATH)

## A chapter has begun: it becomes the checkpoint, and is newer than any save made before it.
func _checkpoint(ch: int) -> void:
	last_chapter = ch
	reached = maxi(reached, ch)
	_slot = {}
	_save_progress()

## The Esc-menu save. CONTINUE opens it until a later chapter start replaces it.
func write_slot(d: Dictionary) -> void:
	_slot = d.duplicate(true)
	last_chapter = chapter()
	reached = maxi(reached, last_chapter)
	_save_progress()

func read_slot() -> Dictionary:
	return _slot.duplicate(true)

func has_slot() -> bool:
	return not _slot.is_empty()

## Everything about the case so far, as plain values (a save).
func snapshot() -> Dictionary:
	var ev: Array = []
	for e in evidence: ev.append(str(e))
	var fl: Array = []
	for f in flags: fl.append(str(f))
	return {"evidence": ev, "flags": fl, "items": Array(items), "claims": claims.duplicate(true), "objective": objective,
		"hint_level": hint_level.duplicate(true), "tape_heard": tape_heard.duplicate(true), "heard": heard.duplicate(true),
		"material": material.duplicate(true)}

## Puts a snapshot back (flags are set directly, so no chapter checkpoint fires).
func restore(d: Dictionary) -> void:
	reset()
	for e in d.get("evidence", []): evidence.append(StringName(str(e)))
	for f in d.get("flags", []): flags[StringName(str(f))] = true
	for it in d.get("items", []): items.append(str(it))
	claims = (d.get("claims", []) as Array).duplicate(true)
	objective = str(d.get("objective", ""))
	hint_level = (d.get("hint_level", {}) as Dictionary).duplicate(true)
	tape_heard = (d.get("tape_heard", {}) as Dictionary).duplicate(true)
	for h in d.get("heard", []):
		heard.append(h)
		_heard_keys[str(h.get("who", "")) + "|" + str(h.get("en", "")) + "|" + str(h.get("ko", ""))] = true
	material = (d.get("material", []) as Array).duplicate(true)
	items_changed.emit()
	claims_changed.emit()

func mark_finished() -> void:
	finished = true
	reached = 5
	_save_progress()

## Chapter select offers chapters already begun (all of them in editor/debug builds, for testing).
func chapter_open(ch: int) -> bool:
	return OS.is_debug_build() or finished or ch <= reached

func set_volume(key: String, v: float) -> void:
	volume[key] = clampf(v, 0.0, 1.0)
	apply_audio()

func apply_audio() -> void:
	for k in VOLUME_BUSES:
		for bus in VOLUME_BUSES[k]:
			var i := AudioServer.get_bus_index(bus)
			if i == -1:
				continue
			var v: float = volume[k]
			AudioServer.set_bus_mute(i, v <= 0.001)
			AudioServer.set_bus_volume_db(i, float(BUS_BASE_DB.get(bus, 0.0)) + linear_to_db(maxf(v, 0.001)))

func set_fullscreen(on: bool) -> void:
	fullscreen = on
	_apply_window()
	save_settings()

## Back to the title: the game scene is freed and built again, at the end of this frame.
## Not reload_current_scene(): that takes the scene out of the tree first and frees it later, and in
## between a scene still running (a subtitle, a puzzle) resumes once with no tree under it. That is a
## script error, and a run from the editor stops on it, which looks like the game froze.
## Freed at once, the scene's waiting functions are dropped with it instead.
func restart_scene() -> void:
	_swap_scene.call_deferred()

func _swap_scene() -> void:
	var tree := get_tree()
	var old := tree.current_scene
	if old == null:
		return
	var path := old.scene_file_path
	old.free()
	var fresh: Node = (load(path) as PackedScene).instantiate()
	tree.root.add_child(fresh)
	tree.current_scene = fresh

func toggle_fullscreen() -> void:
	set_fullscreen(get_window().mode != Window.MODE_FULLSCREEN)

func _apply_window() -> void:
	var w := get_window()
	if fullscreen and w.mode != Window.MODE_FULLSCREEN:
		w.mode = Window.MODE_FULLSCREEN
	elif not fullscreen and w.mode == Window.MODE_FULLSCREEN:
		w.mode = Window.MODE_WINDOWED

## The chapter a line belongs to (0 = the prologue).
func chapter() -> int:
	for pair in [[&"ch5_started", 5], [&"ch4_started", 4], [&"ch3_started", 3], [&"ch2_begun", 2]]:
		if has_flag(pair[0]):
			return pair[1]
	if has_flag(&"prologue") and not has_flag(&"prologue_done"):
		return 0
	return 1

func add_heard(line: Dictionary) -> void:
	var en := str(line.get("en", ""))
	var ko := str(line.get("ko", en))
	if en == "" and ko == "":
		return
	var key := str(line.get("who", "")) + "|" + en + "|" + ko
	if _heard_keys.has(key):
		return
	_heard_keys[key] = true
	heard.append({"ch": chapter(), "who": str(line.get("who", "")), "en": en, "ko": ko})
	heard_added.emit()

func add_material(kind: String, id: String, en: String, ko: String, extra: Dictionary = {}) -> void:
	for m in material:
		if m["kind"] == kind and m["id"] == id:
			return
	material.append({"kind": kind, "id": id, "en": en, "ko": ko, "data": extra})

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
	var fresh := not flags.has(flag)
	flags[flag] = true
	if fresh and CHAPTER_FLAGS.has(flag):
		_checkpoint(CHAPTER_FLAGS[flag])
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
	save_settings()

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
	heard.clear()
	_heard_keys.clear()
	material.clear()
	objective = ""

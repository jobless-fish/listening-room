extends SceneTree
## Headless: settings and chapter checkpoints survive a "restart" (a fresh GameState reading the same files).
## Run: godot --headless --path . -s tests/save_test.gd   (writes, then removes, user://settings.cfg and save.cfg)

const GS := preload("res://scripts/autoload/game_state.gd")
var fails := 0

func check(ok: bool, what: String) -> void:
	print(("PASS  " if ok else "FAIL  ") + what)
	fails += int(not ok)

func _init() -> void:
	for p in [GS.SETTINGS_PATH, GS.SAVE_PATH]:
		if FileAccess.file_exists(p):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(p))
	var a: Node = GS.new()
	a._persist = true
	check(a.last_chapter == -1 and a.reached == -1 and not a.finished, "a fresh install has no progress")
	check(a.lang == "en", "a fresh install starts in English")
	a.lang = "ko"
	a.volume["music"] = 0.4
	a.auto_subs = false
	a.save_settings()
	a.set_flag(&"prologue")
	a.set_flag(&"prologue_done")
	a.set_flag(&"ch2_begun")
	a.set_flag(&"ch3_started")
	check(a.last_chapter == 3 and a.reached == 3, "chapter flags move the checkpoint (last %d, reached %d)" % [a.last_chapter, a.reached])
	a.reset()
	a.set_flag(&"prologue")
	check(a.last_chapter == 0 and a.reached == 3, "a new game moves 'continue' back but keeps the furthest chapter")
	a.set_flag(&"prologue_done")
	var b: Node = GS.new()
	b._load_settings()
	b._load_progress()
	check(b.lang == "ko" and absf(float(b.volume["music"]) - 0.4) < 0.001 and not b.auto_subs, "settings are read back (lang %s, music %.2f, auto-advance %s)" % [b.lang, b.volume["music"], b.auto_subs])
	check(b.last_chapter == 1 and b.reached == 3 and not b.finished, "progress is read back (last %d, reached %d)" % [b.last_chapter, b.reached])
	b._persist = true
	b.mark_finished()
	var c: Node = GS.new()
	c._load_progress()
	check(c.finished and c.reached == 5 and c.chapter_open(5), "finishing opens every chapter")
	# the Esc-menu save: written mid-chapter, read back whole, replaced by the next chapter start
	c._persist = true
	c.reset()
	c.set_flag(&"ch2_begun")
	check(not c.has_slot(), "no save before one is made")
	c.add_evidence(&"ev_x")
	c.flags[&"door_open"] = true
	c.give("desk_key")
	c.objective = "obj_test"
	c.hint_level["obj_test"] = 2
	c.write_slot({"gs": c.snapshot(), "room": "study", "slots": ["desk_key", "", "", ""]})
	var d: Node = GS.new()
	d._load_progress()
	var sl: Dictionary = d.read_slot()
	check(d.has_slot() and str(sl.get("room", "")) == "study" and d.last_chapter == 2, "the save is read back (room %s, chapter %d)" % [sl.get("room", ""), d.last_chapter])
	d.restore(sl.get("gs", {}))
	check(d.evidence.has(&"ev_x") and d.flags.has(&"door_open") and d.flags.has(&"ch2_begun") and d.items.has("desk_key") \
		and d.objective == "obj_test" and int(d.hint_level.get("obj_test", 0)) == 2, "the case is put back as it was saved")
	check(d.last_chapter == 2, "putting a save back is not a chapter start (last %d)" % d.last_chapter)
	d._persist = true
	d.set_flag(&"ch3_started")
	var e: Node = GS.new()
	e._load_progress()
	check(not e.has_slot() and e.last_chapter == 3, "a later chapter start replaces the save (last %d)" % e.last_chapter)
	for p in [GS.SETTINGS_PATH, GS.SAVE_PATH]:
		DirAccess.remove_absolute(ProjectSettings.globalize_path(p))
	for n in [a, b, c, d, e]:
		n.free()
	print("RESULT: %d failure(s)" % fails)
	quit()

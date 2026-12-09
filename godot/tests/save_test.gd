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
	a.lang = "en"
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
	check(b.lang == "en" and absf(float(b.volume["music"]) - 0.4) < 0.001 and not b.auto_subs, "settings are read back (lang %s, music %.2f, auto-advance %s)" % [b.lang, b.volume["music"], b.auto_subs])
	check(b.last_chapter == 1 and b.reached == 3 and not b.finished, "progress is read back (last %d, reached %d)" % [b.last_chapter, b.reached])
	b._persist = true
	b.mark_finished()
	var c: Node = GS.new()
	c._load_progress()
	check(c.finished and c.reached == 5 and c.chapter_open(5), "finishing opens every chapter")
	for p in [GS.SETTINGS_PATH, GS.SAVE_PATH]:
		DirAccess.remove_absolute(ProjectSettings.globalize_path(p))
	for n in [a, b, c]:
		n.free()
	print("RESULT: %d failure(s)" % fails)
	quit()

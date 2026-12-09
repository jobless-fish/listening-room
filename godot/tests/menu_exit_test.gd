extends SceneTree
## The real game scene, no autopilot: leave the title into a chapter, then Esc menu -> MAIN MENU (twice).
## The title must come back and take input, and the house must keep running (not paused, frames moving).
## Run: xvfb-run -a godot --path . --rendering-driver opengl3 -s tests/menu_exit_test.gd [-- --via=notebook]

var fails := 0

## Counts script errors (a run from the editor stops on each one; that is what a player sees as a freeze).
class ErrCount extends Logger:
	var script_errors := 0
	var lines: PackedStringArray = []
	var _m := Mutex.new()
	func _log_error(function: String, file: String, line: int, code: String, rationale: String, _editor_notify: bool, error_type: int, _bt: Array[ScriptBacktrace]) -> void:
		if error_type == ERROR_TYPE_SCRIPT:
			_m.lock()
			script_errors += 1
			lines.append("%s:%d %s %s" % [file, line, function, rationale if rationale != "" else code])
			_m.unlock()
	func _log_message(_message: String, _error: bool) -> void:
		pass

var errs := ErrCount.new()

func check(ok: bool, what: String) -> void:
	print(("PASS  " if ok else "FAIL  ") + what)
	fails += int(not ok)

func _initialize() -> void:
	OS.add_logger(errs)
	root.get_node("GameState").set_meta("warned", true)   # skip the content notice
	change_scene_to_file("res://scenes/game.tscn")
	_run.call_deferred()

func _title_of(game: Node) -> Control:
	for c in game.over.get_children():
		if c.get_script() == game.TITLE:
			return c
	return null

func _wait(sec: float) -> void:
	await create_timer(sec, true).timeout

func _wait_title(game: Node, limit: float) -> Control:
	var t := 0.0
	while t < limit:
		var ti := _title_of(game)
		if ti and ti.get("_ready_for_input"):
			return ti
		await _wait(0.25)
		t += 0.25
	return null

func _click_at(pos: Vector2) -> void:
	for down in [true, false]:
		var m := InputEventMouseButton.new()
		m.button_index = MOUSE_BUTTON_LEFT
		m.pressed = down
		m.position = pos
		m.global_position = pos
		Input.parse_input_event(m)
		await process_frame
		await process_frame

## The menu's MAIN MENU button, clicked with the mouse like a player would.
func _click_main_menu(p: Node) -> bool:
	var box: Control = p.get("_box")
	for b in box.get_children():
		if b is Button and not b.is_queued_for_deletion() and (str(b.text).begins_with("메인") or str(b.text).begins_with("MAIN")):
			await _click_at(b.get_global_rect().get_center())
			return true
	return false

func _run() -> void:
	await process_frame
	await process_frame
	var rounds := int(_arg("rounds", "2"))
	var chs := _arg("ch", "ch2").split(",")
	var wait := float(_arg("wait", "14"))
	for r in rounds:
		var game: Node = current_scene
		var ti := await _wait_title(game, 25.0)
		check(ti != null, "[%d] the title comes up and takes input" % r)
		if ti == null:
			return _end()
		if r > 0:
			check(ti.modulate.a > 0.9 and not game.black.visible, "[%d] the title is visible" % r)
		var ch: String = chs[r % chs.size()]
		ti.call("_leave", ch)
		await _wait(wait)
		var steps := _arg("step", "").split(";", false)
		if r < steps.size():
			var st = JSON.parse_string(steps[r])
			print("[%d] running step %s" % [r, steps[r]])
			game.run([st])   # not awaited: the menu is opened while it is on screen
			await _wait(float(_arg("stepwait", "6")))
		check(not game.in_title, "[%d] %s has started (room %s, busy %s)" % [r, ch, game.current_room, game.busy])
		if "--via=notebook" in OS.get_cmdline_user_args():
			game.toggle_notebook()
			await _wait(0.5)
			var nbb: Button = game.notebook._buttons["menu"]
			print("[%d] notebook visible %s, MENU button %s at %s, visible %s" % [r, game.notebook.visible, nbb.text, nbb.get_global_rect(), nbb.is_visible_in_tree()])
			var mm := InputEventMouseMotion.new(); mm.position = nbb.get_global_rect().get_center(); mm.global_position = mm.position
			Input.parse_input_event(mm)
			await process_frame
			await process_frame
			var hov := root.gui_get_hovered_control()
			print("[%d] under the mouse: %s" % [r, hov.get_path() if hov else "nothing"])
			await _click_at(nbb.get_global_rect().get_center())
		else:
			var esc := InputEventKey.new(); esc.keycode = KEY_ESCAPE; esc.pressed = true
			Input.parse_input_event(esc)
		await _wait(0.5)
		var p: Node = game.get("_pause")
		check(p != null and is_instance_valid(p) and paused, "[%d] the Esc menu is open and the game paused" % r)
		if p == null or not is_instance_valid(p):
			return _end()
		check(await _click_main_menu(p), "[%d] MAIN MENU clicked once" % r)
		await _wait(0.3)
		check(is_instance_valid(p) and str(p.get("_armed")) == "title", "[%d] the first click asks again" % r)
		check(await _click_main_menu(p), "[%d] MAIN MENU clicked twice" % r)
		var f0 := Engine.get_process_frames()
		await _wait(1.0)
		check(Engine.get_process_frames() - f0 > 10, "[%d] frames keep coming after MAIN MENU (%d)" % [r, Engine.get_process_frames() - f0])
		var g2: Node = current_scene
		check(g2 != null and g2 != game, "[%d] the game scene was rebuilt" % r)
		check(not paused, "[%d] the tree is not paused" % r)
		if g2 == null or g2 == game:
			var shot0 := _arg("shot", "")
			if shot0 != "":
				root.get_texture().get_image().save_png(shot0)
			return _end()
	var g3: Node = current_scene
	var t3 := await _wait_title(g3, 25.0)
	check(t3 != null, "the title comes back after the last exit")
	var shot := _arg("shot", "")
	if shot != "":
		root.get_texture().get_image().save_png(shot)
	if t3:
		# with the mouse, like a player: SETTINGS opens, Esc closes it, BEGIN leaves the title
		await _wait(1.5)
		var bset := _title_button(t3, "settings")
		check(bset != null, "the title has a SETTINGS button")
		if bset:
			await _click_at(bset.get_global_rect().get_center())
			await _wait(0.8)
			check(t3.get("_panel") != null, "a mouse click on SETTINGS opens it after coming back")
			var esc := InputEventKey.new(); esc.keycode = KEY_ESCAPE; esc.pressed = true
			Input.parse_input_event(esc)
			await _wait(0.8)
		var bnew := _title_button(t3, "new")
		if bnew:
			await _click_at(bnew.get_global_rect().get_center())
			if t3.get("_armed_new"):
				await _wait(0.3)
				bnew = _title_button(t3, "new")
				await _click_at(bnew.get_global_rect().get_center())
		await _wait(6.0)
		check(not g3.in_title, "a mouse click on BEGIN starts a new game from the title that came back")
	_end()

func _title_button(t: Control, key: String) -> Button:
	var items: Array = t.call("_items", "main")
	var keys := items.map(func(it): return it[0])
	var i := keys.find(key)
	var menu: Control = t.get("_menu")
	var live := menu.get_children().filter(func(c): return c is Button and not c.is_queued_for_deletion())
	return live[i] if i >= 0 and i < live.size() else null

func _arg(k: String, d: String) -> String:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--%s=" % k):
			return a.substr(k.length() + 3)
	return d

func _end() -> void:
	check(errs.script_errors == 0, "no script errors on the way (%d)" % errs.script_errors)
	for l in errs.lines.slice(0, 5):
		print("    ", l)
	print("RESULT: %d failure(s)" % fails)
	quit()

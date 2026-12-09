extends Node
## Plays the build from start to end with no input, for recordings and end-to-end checks.
## Run:  godot --path . --write-movie out.avi -- --autopilot
## Skips voice lines after a short read so a recording stays watchable.

var game: Node
var log_lines: PackedStringArray = []

var shot_dir := ""
var _fails := 0

func _ready() -> void:
	await get_tree().process_frame
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--shots="):
			shot_dir = a.substr(8)
	if shot_dir != "":
		_shooter()
	_skipper()
	await _play()

func _skipper() -> void:
	# advance subtitles and cards a beat after they finish revealing
	while true:
		await get_tree().create_timer(0.25).timeout
		if game.subs.is_open():
			await get_tree().create_timer(2.2).timeout
			game.subs.click()
		elif game.waiting_click:
			await get_tree().create_timer(2.5).timeout
			if game.waiting_click:
				game.auto_click()

func _shooter() -> void:
	var i := 0
	while true:
		await get_tree().create_timer(2.0).timeout
		var img := get_viewport().get_texture().get_image()
		if not "--full" in OS.get_cmdline_user_args():
			img.resize(528, 396)
		img.save_png("%s/s%04d.png" % [shot_dir, i])
		i += 1

func _note(s: String) -> void:
	print("[autopilot] ", s)

func _click(hid: String) -> void:
	_note("click " + hid + " in " + game.current_room)
	await _idle()
	await game.click_hotspot(hid)
	await get_tree().create_timer(0.4).timeout

## Use an item the way a player has to: pick it up from the inventory, then click the hotspot.
func _use(it: String, hid: String) -> void:
	_note("use " + it + " on " + hid + " in " + game.current_room)
	await _idle()
	for h in game.room_view.room.get("hotspots", []):
		if h["id"] == hid:
			game.hold_item(it)
			await get_tree().create_timer(0.5).timeout
			await game._on_click(h)
			await get_tree().create_timer(0.4).timeout
			return
	push_error("autopilot: no hotspot " + hid)

func _idle() -> void:
	while game.busy:
		await get_tree().process_frame

func _play() -> void:
	if "--title" in OS.get_cmdline_user_args():
		await _title_check()
		return
	var t0 := Time.get_ticks_msec()
	GameState.set_flag(&"_autopilot")   # lets the dream play itself
	if "--hotbar" in OS.get_cmdline_user_args():
		await _hotbar_check()
		return
	if "--desk" in OS.get_cmdline_user_args():   # only chapter 1's desk, in Korean then English
		for f in ["door_opened", "note_read", "answering_machine_seen"]:
			GameState.set_flag(StringName(f))
		await game.change_room("living")
		game.open_desk()
		while game.desk_node == null:
			await get_tree().process_frame
		await get_tree().create_timer(1.5).timeout
		var desk: Control = game.desk_node
		_check(desk._viewer.locked and not desk._board.visible, "desk: box shut, compare strip hidden at the start")
		if shot_dir != "":
			get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_shut.png")
		await _desk_flow(desk)
		GameState.toggle_lang()
		await get_tree().create_timer(0.6).timeout
		var v = desk._viewer
		await _mouse_click(_desk_point(v, 1, v._nat(1) * Vector2(0.5, 0.3)))
		await get_tree().create_timer(0.6).timeout
		_mouse_move(_desk_point(v, 1, (v._fields["d_story_1991:found_dawn"]["rect"] as Rect2).get_center()))
		await get_tree().create_timer(0.3).timeout
		_check(v._open == 1 and v._pins.size() == 2, "desk: language switch keeps the open paper and the pins")
		if shot_dir != "":
			get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_en.png")
		_note("caption (EN): " + v._caption.text)
		_note("desk check done, %d failed" % _fails)
		get_tree().quit()
		return
	if "--board" in OS.get_cmdline_user_args():
		await game.start_ch3()
		await _idle()
		for e in game.data["evidence"]:
			GameState.add_evidence(StringName(e))
		GameState.add_claim(["K1", "The forgery was made Oct 24: typed on Richard's Royal, copied at Mill Street Copy, 4:12 PM.", "위조는 10월 24일에 만들어졌다: 리처드의 로열 타자기로 치고, 오후 4:12 밀 스트리트 복사점에서 복사했다."])
		GameState.add_claim(["Q3", "Who typed it?", "누가 타자를 쳤나?"])
		GameState.add_claim(["Q4", "Did Richard know what he was signing?", "리처드는 자기가 무엇에 서명하는지 알았을까?"])
		GameState.set_flag(&"verified_C3")
		game.toggle_notebook()
		await get_tree().create_timer(1.0).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/board_en.png")
		GameState.toggle_lang()
		await get_tree().create_timer(0.6).timeout
		var c: Control = game.notebook._cards["ev_forgery"]
		game.notebook._hover(c, "ev_forgery", true)
		await get_tree().create_timer(0.6).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/board_ko.png")
		game.toggle_notebook()
		await get_tree().create_timer(0.5).timeout
		# item pick-up: hold the pole, hover a hotspot, try it on the wrong thing
		GameState.give("pole")
		await get_tree().create_timer(0.6).timeout
		game.hold_item("pole")
		var r: Rect2 = game.room_view.hotspot_rect("bookshelf")
		game.cursor.call("glide_to", r.get_center())
		for h in game.room_view.room["hotspots"]:
			if h["id"] == "bookshelf":
				game._on_hover(h, r)
				await get_tree().create_timer(0.8).timeout
				get_viewport().get_texture().get_image().save_png(shot_dir + "/item_hover.png")
				game._on_click(h)
		await get_tree().create_timer(1.2).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/item_wrong.png")
		_note("held after wrong use: " + game.held_item)
		get_tree().quit()
		return
	if "--from=dream" in OS.get_cmdline_user_args():
		GameState.set_flag(&"_autopilot")
		await game.start_dream()
		_note("dream done")
		get_tree().quit()
		return
	if "--from=ch3" in OS.get_cmdline_user_args():
		await game.start_ch3()
		await _ch3()
		await _ch4()
		await _ch5()
		return
	if "--from=ch4" in OS.get_cmdline_user_args():
		GameState.set_flag(&"_autopilot")
		await game.start_ch4()
		await _ch4()
		if "--route=alt" in OS.get_cmdline_user_args():   # the alternate order only checks chapter 4
			_note("alt route done: k2_arrival=%s k4_bus=%s ch4_done=%s" % [GameState.has_flag(&"k2_arrival"), GameState.has_flag(&"k4_bus"), GameState.has_flag(&"ch4_done")])
			get_tree().quit()
			return
		await _ch5()
		return
	if "--from=ch5" in OS.get_cmdline_user_args():
		GameState.set_flag(&"_autopilot")
		await game.start_ch5()
		await _ch5()
		return
	if "--from=ch2" in OS.get_cmdline_user_args():
		for f in ["door_opened", "note_read", "ch1_done", "answering_machine_seen"]:
			GameState.set_flag(StringName(f))
		await game.change_room("hall")
		await _ch2(t0)
		return
	game.call("start")
	await get_tree().create_timer(1.0).timeout
	# wait through opening (card + three narration lines)
	while game.current_room != "ext" or game.subs.is_open() or game.black.visible:
		await get_tree().process_frame
	await get_tree().create_timer(1.5).timeout
	await _click("mailbox")
	await _click("door_front")         # locked: Beth left the key under the mat
	await _click("mat")
	await _click("door_front")         # still locked: owning the key isn't using it
	await _use("house_key", "door_front")
	await _click("door_front")         # now it is open: step in
	await _click("photo_family")
	await _click("answering_machine")
	await _click("stairs")
	await _click("door_living")
	await _click("coffee_table_desk")
	# desk: play, mark the hidden sound, flag the contradiction, let the tape finish
	game.click_hotspot("coffee_table_desk")
	while game.desk_node == null:
		await get_tree().process_frame
	await get_tree().create_timer(1.5).timeout
	var desk: Control = game.desk_node
	_note("desk open")
	await _desk_flow(desk)
	desk._deck.position_s = 76.0
	desk._deck._player.play(76.0)
	desk._deck.mode = 1
	_note("waiting for tape end")
	while game.desk_node != null:
		await get_tree().process_frame
	await _idle()
	# chapter 1 ends in the living room; chapter 2 begins on the stairs
	while game.current_room != "living" or game.subs.is_open() or game.busy:
		await get_tree().process_frame
	await get_tree().create_timer(1.0).timeout
	await _click("door_hall")
	await _ch2(t0)

func _ch2(t0: int) -> void:
	await _click("stairs")
	await _click("door_rose")
	await _click("calendar")
	await _click("desk_drawer")
	await _click("closet")            # locked: owning the key isn't using it
	await _use("brass_key", "closet")
	await _click("back")
	await _click("closet_hall")
	await _click("door_rose")
	await _use("pole", "closet")
	await _click("closet")
	await _click("chest_cedar")
	# the tin gives Rose's recorder; it is restored on Dana's deck downstairs: carry it there and use it
	await _click("tin_sewing")
	await _click("down")
	await _click("back")
	await _click("stairs_down")
	await _click("door_living")
	_note("use recorder on coffee_table_desk in " + game.current_room)
	await _idle()
	for h in game.room_view.room.get("hotspots", []):
		if h["id"] == "coffee_table_desk":
			game.hold_item("recorder")
			await get_tree().create_timer(0.5).timeout
			game._on_click(h)
	var restore: Control = null
	while restore == null:
		await get_tree().process_frame
		for c in game.over.get_children():
			if c.get_script() == game.RESTORE:
				restore = c
	restore.set("autopilot", true)
	_note("restore puzzle")
	while is_instance_valid(restore) and restore.is_inside_tree():
		await get_tree().process_frame
	await _idle()
	_note("rose spoke")
	await _ch2_end()
	await _ch3()
	_note("dream done")
	await _ch4()
	await _ch5()
	_note("done in %d s" % ((Time.get_ticks_msec() - t0) / 1000))
	await get_tree().create_timer(9.0).timeout
	get_tree().quit()

## 2.6-2.8: the phone bill, Pete's card, the call, the study door.
func _find_overlay(script: Script) -> Control:
	while true:
		await get_tree().process_frame
		for c in game.over.get_children():
			if c.get_script() == script:
				return c
	return null

func _ch2_end() -> void:
	await _click("door_hall")          # Rose spoke at Dana's deck, in the living room
	game.click_hotspot("console_drawer")
	var bill: Control = await _find_overlay(game.BILL)
	while bill.get("_rows").is_empty() or bill.get("_busy"):
		await get_tree().process_frame
	await get_tree().create_timer(1.5).timeout
	_note("bill: wrong pair, then the bus call, then C1 x 19:10")
	for pair in [["C1", 0], ["C1", 2], ["C1", 3]]:
		if bill.get("_claim") != pair[0]:
			bill.call("pick_claim", pair[0])
		await get_tree().create_timer(0.8).timeout
		bill.call("pick_row", pair[1])
		await get_tree().create_timer(0.8).timeout
		bill.call("_on_check")
		await get_tree().process_frame
		while is_instance_valid(bill) and bill.get("_busy"):
			await get_tree().process_frame
		await get_tree().create_timer(0.6).timeout
		if not is_instance_valid(bill) or GameState.has_flag(&"c1_verified"):
			break
	while is_instance_valid(bill) and bill.is_inside_tree():
		await get_tree().process_frame
	await _idle()
	await _click("door_living")
	await _click("coffee_table_desk")
	await _click("door_hall")
	var ph: Dictionary = {}
	for h in game.room_view.room.get("hotspots", []):
		if h["id"] == "phone_hall": ph = h
	game.hold_item("pete_card")
	game._on_click(ph)
	var call: Control = await _find_overlay(game.CALL)
	call.set("autopilot", true)
	_note("calling Pete")
	while is_instance_valid(call) and call.is_inside_tree():
		await get_tree().process_frame
	await _idle()
	await get_tree().create_timer(1.0).timeout
	_note("study door")
	await _click("door_study")


## 3.1-3.6: the cabinet and P6, the typewriter and P7, the kitchen drawer, Dana's tab, the ending.
func _ch3() -> void:
	while game.current_room != "study" or game.black.visible:
		await get_tree().process_frame
	await _idle()
	await get_tree().create_timer(1.0).timeout
	await _click("cabinet_medical")    # opens the folders; the comparison needs Pete's copy laid next to them
	_note("use forged_copy on cabinet_medical")
	await _idle()
	for h in game.room_view.room.get("hotspots", []):
		if h["id"] == "cabinet_medical":
			game.hold_item("forged_copy")
			await get_tree().create_timer(0.5).timeout
			game._on_click(h)
	var fg: Control = await _find_overlay(game.FORGERY)
	while fg.get("_views").is_empty():
		await get_tree().process_frame
	await get_tree().create_timer(1.5).timeout
	_note("P6: one wrong link, then A1, A2, A3")
	for step in [["d_forged:patient", "d_genuine:date", "link"], ["d_forged:visit_date", "d_clinic_closing:closing_date", "link"],
			["d_forged:signature", "d_genuine:signature", "link"], ["d_forged:copy_border", "", "inspect"]]:
		while is_instance_valid(fg) and fg.get("_busy"):
			await get_tree().process_frame
		if not is_instance_valid(fg):
			break
		fg.call("pick", step[0]); await get_tree().create_timer(0.7).timeout
		if step[1] != "":
			fg.call("pick", step[1]); await get_tree().create_timer(0.7).timeout
		fg.call("_on_link" if step[2] == "link" else "_on_inspect")
		await get_tree().create_timer(0.5).timeout
	while is_instance_valid(fg) and fg.is_inside_tree():
		await get_tree().process_frame
	await _idle()
	_note("P7: the typewriter")
	game.click_hotspot("typewriter")
	var tw: Control = await _find_overlay(game.TYPEWRITER)
	while is_instance_valid(tw) and tw.is_inside_tree():
		await get_tree().process_frame
	await _idle()
	await _click("back")
	await _click("door_living")
	await _click("door_kitchen")
	await _click("pill_bottle")
	await _click("kitchen_drawer")
	await _click("back")
	await _click("coffee_table_desk")
	await _click("door_hall")
	await _click("door_study")
	_note("3.6")
	await _click("typewriter")

func _ch4() -> void:
	await _idle()
	if "--route=alt" in OS.get_cmdline_user_args():
		await _ch4_alt()
		return
	_note("ch4: Lily's room")
	await _click("door_lily")
	await _click("shelf_sketchbooks")
	await _click("walkman")
	await _click("back")
	await _click("stairs_down")
	await _click("front_door")
	_note("ch4: the dock")
	await _click("path_outbuildings")
	await _click("reeds")
	await _click("door_boathouse")
	await _click("jacket")
	await _click("tacklebox")
	await _click("almanac")
	await _click("back")
	await _click("back")
	await _click("door_front")
	_note("ch4: the machine, P10")
	await _click("answering_machine")
	await _click("door_living")
	_note("ch4: Dana tape 2, P8, the end")
	await _click("coffee_table_desk")
	_note("ch4 done, now in " + game.current_room)

## The other order (--from=ch4 --route=alt): Dana's second tape, then the boathouse, then Lily's Walkman last.
## P8 has to open at the Walkman, and P10 at the machine has to close the chapter.
func _ch4_alt() -> void:
	_note("ch4 alt: Dana tape 2 first")
	await _click("stairs_down")
	await _click("door_living")
	await _click("coffee_table_desk")
	await _click("door_hall")
	_note("ch4 alt: the boathouse")
	await _click("front_door")
	await _click("path_outbuildings")
	await _click("door_boathouse")
	await _click("jacket")
	await _click("tacklebox")
	await _click("almanac")
	_note("ch4 alt: boathouse done, p9_done=%s k2_arrival=%s" % [GameState.has_flag(&"p9_done"), GameState.has_flag(&"k2_arrival")])
	await _click("back")
	await _click("back")
	await _click("door_front")
	_note("ch4 alt: Lily's Walkman last")
	await _click("stairs")
	await _click("door_lily")
	await _click("shelf_sketchbooks")
	await _click("walkman")
	_note("ch4 alt: after the Walkman, k2_arrival=%s" % GameState.has_flag(&"k2_arrival"))
	await _click("back")
	await _click("stairs_down")
	_note("ch4 alt: the machine, P10")
	await _click("answering_machine")
	_note("ch4 done, now in " + game.current_room)

func _ch5() -> void:
	await _idle()
	_note("ch5: the drawer")
	await _use("desk_key", "drawer_locked")
	await _click("back")
	await _click("door_living")
	_note("ch5: Dana's box, P11, dusk, P12")
	await _click("coffee_table_desk")
	_note("ch5: interview done, flags admission=%s early=%s" % [GameState.has_flag(&"admission_clip"), GameState.has_flag(&"interview_early")])
	await _click("back")
	await _click("door_living")
	_note("ch5: P13 and the end")
	await _click("coffee_table_desk")

## Title screen: wait out the notice, then force two lamp events (the second brings the ghost and the sting)
## and shoot the glitch as it tracks the sound.
func _title_check() -> void:
	GameState.set_meta("warned", true)
	game.show_title()
	var t: Control = null
	while t == null:
		await get_tree().process_frame
		for c in game.over.get_children():
			if c.get_script() == game.TITLE:
				t = c
	await get_tree().create_timer(6.0).timeout
	t.set("_next_event", 999.0)
	t.call("_event")
	await get_tree().create_timer(3.5).timeout
	t.set("_next_event", 999.0)
	t.call("_event")
	var marks := [0.3, 0.5, 0.75, 1.0, 1.5, 2.3, 3.5]
	var last := 0.0
	for m in marks:
		await get_tree().create_timer(m - last).timeout
		last = m
		if shot_dir != "":
			get_viewport().get_texture().get_image().save_png("%s/title_%02d.png" % [shot_dir, int(m * 10)])
	_note("title events done")
	t.call("_leave", "new")
	await get_tree().create_timer(3.0).timeout
	_note("title left")
	get_tree().quit()

## --hotbar: the item bar alone. Four numbered slots centred at the bottom; keys 1-4 pick up / put away;
## a click right on the icon (not only its border) picks the item up and never reaches the room behind;
## a thing keeps its slot when another is used up.
func _hotbar_check() -> void:
	var fails := 0
	for f in ["door_opened", "note_read", "ch1_done"]:
		GameState.set_flag(StringName(f))
	game.busy = false
	game.nb_button.visible = true
	game.inv_box.visible = true
	await game.change_room("hall")
	await _idle()
	for it in ["house_key", "pole", "recorder"]:
		GameState.give(it)
	await get_tree().create_timer(0.8).timeout
	var bar: HBoxContainer = game.inv_box
	var r := bar.get_global_rect()
	var ok: bool = bar.get_child_count() == 4 and absf(r.get_center().x - game.BASE.x / 2.0) < 2.0 and r.end.y <= game.BASE.y
	_note("%s bar: 4 slots, centred at the bottom (%s)" % ["PASS" if ok else "FAIL", r]); fails += int(not ok)
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/hotbar_idle.png")
	# number keys (5 is not a slot: nothing happens)
	for step in [[KEY_2, "pole"], [KEY_2, ""], [KEY_3, "recorder"], [KEY_5, "recorder"], [KEY_1, "house_key"]]:
		_press(step[0])
		await get_tree().process_frame
		ok = game.held_item == step[1]
		_note("%s key %s -> held '%s'" % ["PASS" if ok else "FAIL", OS.get_keycode_string(step[0]), game.held_item]); fails += int(not ok)
	if shot_dir != "":
		await get_tree().create_timer(0.3).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/hotbar_held.png")
	game.drop_item()
	await get_tree().process_frame
	# a click dead centre on the icon of slot 2, then again
	var room_before: String = game.current_room
	var c: Vector2 = (bar.get_child(1) as Control).get_global_rect().get_center()
	await _mouse_click(c)
	ok = game.held_item == "pole" and game.current_room == room_before and not game.busy
	_note("%s click on the icon centre picks it up (held '%s', room %s)" % ["PASS" if ok else "FAIL", game.held_item, game.current_room]); fails += int(not ok)
	await _mouse_click(c)
	ok = game.held_item == ""
	_note("%s second click puts it away" % ("PASS" if ok else "FAIL")); fails += int(not ok)
	# a thing used up leaves its slot empty; the others keep their numbers
	GameState.take("pole")
	await get_tree().process_frame
	_press(KEY_2)
	await get_tree().process_frame
	ok = game.held_item == "" and bar.get_child_count() == 4
	_note("%s after the pole is used: slot 2 empty, key 2 does nothing" % ("PASS" if ok else "FAIL")); fails += int(not ok)
	_press(KEY_3)
	await get_tree().process_frame
	ok = game.held_item == "recorder"
	_note("%s key 3 is still the recorder" % ("PASS" if ok else "FAIL")); fails += int(not ok)
	game.drop_item()
	GameState.give("pete_card")
	await get_tree().process_frame
	_press(KEY_2)
	await get_tree().process_frame
	ok = game.held_item == "pete_card"
	_note("%s a new thing takes the free slot 2" % ("PASS" if ok else "FAIL")); fails += int(not ok)
	game.drop_item()
	# the way back is a labelled tab in the corner, clear of the hotbar and the notebook button
	await game.change_room("study")
	await _idle()
	await get_tree().create_timer(0.6).timeout
	var tabs: Array = game.room_view.tab_root.get_children()
	var tab_r: Rect2 = (tabs[0] as Control).get_global_rect() if tabs.size() == 1 else Rect2()
	ok = tabs.size() == 1 and tab_r.size.x > 0 and not tab_r.intersects(bar.get_global_rect()) and not tab_r.intersects(game.nb_button.get_global_rect())
	_note("%s the way back is one tab in the corner (%s), clear of the hotbar and notebook" % ["PASS" if ok else "FAIL", tab_r]); fails += int(not ok)
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/exit_tab.png")
	await _mouse_click((bar.get_child(3) as Control).get_global_rect().get_center())
	await get_tree().create_timer(0.5).timeout
	ok = game.current_room == "study"
	_note("%s a click on an empty hotbar slot does not leave the room" % ("PASS" if ok else "FAIL")); fails += int(not ok)
	await _mouse_click(tab_r.get_center())
	var waited := 0.0
	while game.current_room == "study" and waited < 4.0:
		await get_tree().process_frame
		waited += get_process_delta_time()
	await _idle()
	ok = game.current_room == "hall"
	_note("%s the tab leads back (now in %s)" % ["PASS" if ok else "FAIL", game.current_room]); fails += int(not ok)
	# a line said over a screen that stops the mouse (a tape deck, a puzzle) still moves on with a click
	var cover := Control.new()
	cover.size = game.BASE
	cover.mouse_filter = Control.MOUSE_FILTER_STOP
	game.over.add_child(cover)
	var said := [false]
	var talk := func():
		await game.subs.say({"who": "narr", "en": "A test line, long enough that it would take a few seconds to move on by itself.", "ko": "혼자서 넘어가려면 몇 초는 걸릴 만큼 긴 시험용 대사. 클릭하면 바로 넘어가야 한다."})
		said[0] = true
	talk.call()
	await get_tree().create_timer(0.3).timeout
	await _mouse_click(Vector2(528, 300))   # shows the whole line
	await get_tree().create_timer(0.2).timeout
	await _mouse_click(Vector2(528, 300))   # moves on
	await get_tree().create_timer(0.2).timeout
	ok = said[0]
	_note("%s a click moves a line on over a screen that stops the mouse" % ("PASS" if ok else "FAIL")); fails += int(not ok)
	cover.queue_free()
	_note("HOTBAR RESULT: %d failure(s)" % fails)
	get_tree().quit(1 if fails > 0 else 0)

func _press(key: Key) -> void:
	var k := InputEventKey.new(); k.keycode = key; k.physical_keycode = key; k.pressed = true
	get_viewport().push_input(k)
	var up: InputEventKey = k.duplicate(); up.pressed = false
	get_viewport().push_input(up)

## Chapter 1's desk: listen, mark the hidden sound, open Dana's box at 01:00, pull papers, flag the contradiction.
func _desk_flow(desk: Control) -> void:
	desk._deck._play()
	await get_tree().create_timer(5.0).timeout
	if shot_dir != "":
		desk._deck.position_s = 18.0
		desk._deck._player.play(18.0)
		await get_tree().create_timer(2.0).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_live.png")
		desk._deck.position_s = 29.0
		desk._deck._player.play(29.0)
		await get_tree().create_timer(2.0).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_door.png")
		desk._deck.position_s = 47.5
		desk._deck._player.play(47.5)
		await get_tree().create_timer(1.6).timeout
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_mark.png")
	desk._deck.position_s = 49.0
	desk._deck._player.play(49.0)
	await get_tree().create_timer(0.5).timeout
	desk._on_mark(49.5)
	await get_tree().create_timer(3.0).timeout
	# the box stays shut until the tape is heard: the autopilot jumped around, so it counts as having listened
	_check(desk._viewer.locked, "desk: Dana's box is shut while the tape is still playing")
	for i in desk._heard_secs.size():
		desk._heard_secs[i] = 1
	desk._deck.position_s = 56.0
	desk._deck._player.play(56.0)
	desk._deck.mode = 1
	while desk._deck.mode == 1:
		await get_tree().process_frame
	_note("tape stopped at the gate at %.1f" % desk._deck.position_s)
	_check(desk._box_unlocked and not desk._viewer.locked, "desk: the box opens at 01:00 after listening")
	await get_tree().create_timer(1.6).timeout
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_box.png")
	# pull the 1991 story out of the pile with the mouse and pick its line
	var v = desk._viewer
	await _mouse_click(_desk_point(v, 1, v._nat(1) * Vector2(0.5, 0.3)))
	await get_tree().create_timer(0.6).timeout
	_check(v._open == 1, "desk: a click on a paper in the pile pulls it out")
	var dawn: Vector2 = _desk_point(v, 1, (v._fields["d_story_1991:found_dawn"]["rect"] as Rect2).get_center())
	_mouse_move(dawn)
	await get_tree().create_timer(0.3).timeout
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_paper.png")
	_note("caption under the paper: " + v._caption.text)
	await _mouse_click(dawn)
	_check("d_story_1991:found_dawn" in desk._board._current_refs(), "desk: a click on the line picks it")
	# put it back by clicking the desk beside it, then pull the blotter
	await _mouse_click(v.get_global_transform_with_canvas() * Vector2(6, 6))
	await get_tree().create_timer(0.5).timeout
	_check(v._open == -1, "desk: a click beside the paper puts it back")
	await _mouse_click(_desk_point(v, 2, v._nat(2) * Vector2(0.5, 0.2)))
	await get_tree().create_timer(0.6).timeout
	_check(v._open == 2, "desk: the blotter comes out")
	await _mouse_click(_desk_point(v, 2, (v._fields["d_blotter:call_2340"]["rect"] as Rect2).get_center()))
	_check("d_blotter:call_2340" in desk._board._current_refs(), "desk: the blotter line is picked")
	desk._board._on_flag()
	await get_tree().create_timer(0.9).timeout
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_stamp.png")
	await get_tree().create_timer(2.4).timeout
	_check(v._pins.size() == 2, "desk: the hidden sound and the contradiction are pinned")
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_found.png")
	var pj: int = v._pins.size() - 1
	_mouse_move(v.get_global_transform_with_canvas() * (v._pin_slots()[pj] as Rect2).get_center())
	await get_tree().create_timer(0.4).timeout
	_check(v._caption_box.visible == (GameState.lang == "ko"), "desk: pointing at the pinned pair translates its two lines (Korean only)")
	_note("pinned pair caption: " + v._caption.text.replace("\n", " / "))
	if shot_dir != "":
		get_viewport().get_texture().get_image().save_png(shot_dir + "/desk_found_hover.png")
	_mouse_move(Vector2(200, 700))
	if "--human" in OS.get_cmdline_user_args():
		_note("after the flag the deck is %s" % ("PLAYING by itself" if desk._deck.mode == 1 else "still stopped"))

func _check(ok: bool, what: String) -> void:
	_note("%s %s" % ["PASS" if ok else "FAIL", what])
	_fails += int(not ok)

## A point on a desk paper (picture pixels) in viewport coordinates, wherever the paper lies now.
func _desk_point(v, i: int, img: Vector2) -> Vector2:
	var p: Array = v._pose(i)
	var local: Vector2 = p[0] + ((img - v._nat(i) / 2.0) * float(p[1])).rotated(float(p[2]))
	return v.get_global_transform_with_canvas() * local

func _mouse_move(at: Vector2) -> void:
	var mm := InputEventMouseMotion.new()
	mm.position = at; mm.global_position = at
	get_viewport().push_input(mm)

func _mouse_click(at: Vector2) -> void:
	for pressed in [true, false]:
		var mb := InputEventMouseButton.new()
		mb.button_index = MOUSE_BUTTON_LEFT; mb.pressed = pressed; mb.position = at; mb.global_position = at
		get_viewport().push_input(mb)
		await get_tree().process_frame

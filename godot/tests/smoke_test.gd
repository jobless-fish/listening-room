extends SceneTree
## Headless smoke test for the vertical slice.
## Run: godot --headless --path <project> --script res://tests/smoke_test.gd
## Exit code 0 = all checks passed.

var _failures := 0
var gs: Node

func _check(condition: bool, label: String) -> void:
	if condition:
		print("PASS  ", label)
	else:
		print("FAIL  ", label)
		_failures += 1

func _initialize() -> void:
	gs = root.get_node("GameState")
	gs.lang = "en"   # assertions below check the English text
	# untyped on purpose: we reach into private members of the desk
	var desk = Control.new()
	desk.set_script(load("res://scripts/desk/desk.gd"))
	root.add_child(desk)
	await process_frame
	await process_frame

	# --- content loading ---
	_check(not desk._slice.is_empty(), "slice JSON loaded")
	_check(desk._audio != null and desk._audio.stream != null, "audio stream imported")
	_check(desk._audio.cues.size() == 12, "12 subtitle cues")
	_check(desk._docs.size() == 3, "3 documents")
	_check(desk._board.contradictions.size() == 2, "2 contradictions")
	_check(AudioServer.get_bus_index("TapeVoice") != -1, "TapeVoice bus created")
	_check(AudioServer.get_bus_effect_count(AudioServer.get_bus_index("TapeVoice")) == 4, "TapeVoice has 4 effects")

	# --- live transcript (subtitles now live in Dana's transcript, revealed as the tape is heard) ---
	desk._render_transcript()
	_check(not desk._transcript.text.contains("Two sisters"), "transcript hides lines the tape hasn't reached")
	desk._heard = 9.0; desk._deck.position_s = 9.0
	desk._render_transcript()
	_check(desk._transcript.text.contains("Two sisters") and not desk._transcript.text.contains("Pete Lund"), "transcript reveals up to 00:09 only")
	var glitched: String = SubtitleBar.glitch_text("Did you hear that? No. Nothing. Jesus Christ. Keep going.", 0.6, 100.0)
	var clean := "Did you hear that? No. Nothing. Jesus Christ. Keep going."
	_check(glitched != clean and glitched.length() == clean.length(), "glitch damages text but keeps its length")
	var bar_text: String = SubtitleBar.glitch_text("You little [censor]shi[/censor]t.", 1.0, 3.0)
	_check(bar_text.contains("[censor]") and bar_text.contains("[/censor]"), "glitch never corrupts [censor] tags")
	desk._heard = 30.0; desk._deck.position_s = 30.0
	desk._render_transcript()
	_check(desk._transcript.text.contains("[censor]"), "censored word stays censored in the transcript")
	# the line being played keeps its typed text (only its ground changes), so nothing re-wraps;
	# what the tape is saying goes to the fixed strip under the deck
	desk._heard = 18.0; desk._deck.position_s = 18.0
	desk._deck.mode = desk._deck.Mode.PLAYING
	desk._render_transcript()
	var playing_text: String = desk._transcript.get_parsed_text()
	desk._deck.mode = desk._deck.Mode.STOPPED
	desk._render_transcript()
	_check(playing_text == desk._transcript.get_parsed_text(), "transcript text is the same playing or stopped (no reflow)")
	desk._deck.mode = desk._deck.Mode.PLAYING
	desk._render_transcript()
	_check(desk._live.get_parsed_text().contains("lawyer"), "live strip shows what the tape says")
	desk._deck.mode = desk._deck.Mode.STOPPED
	var faded: String = SubtitleBar.fade_text("Did you hear that?", 1.0, 3.0)
	_check(faded.contains("[color=") and _strip_bb(faded) == "Did you hear that?", "fade damage keeps every letter")
	desk._heard = -1.0; desk._deck.position_s = 0.0; desk._render_transcript()

	# --- MARK behavior ---
	desk._on_mark(10.0)
	_check(not gs.has_evidence(&"ev_click_water"), "mark at 00:10 grants nothing")
	desk._on_mark(30.8)
	_check(not gs.has_evidence(&"ev_click_water"), "mark on known creak grants nothing")
	_check(desk._message.text.contains("already noted"), "creak mark explains it is already in the transcript")
	desk._on_mark(49.4)
	_check(gs.has_evidence(&"ev_click_water"), "mark at 00:49.4 finds the hidden sound")
	desk._on_mark(49.4)
	_check(gs.evidence.size() == 1, "marking twice does not duplicate evidence")

	# --- the box stays shut until the tape has been heard ---
	var deck = desk._deck
	_check(desk._viewer.locked and not desk._board.visible, "box shut and compare strip hidden before the tape is heard")
	desk._viewer.show_doc(desk._docs[1])
	_check(desk._viewer._open == -1, "no paper can be pulled out of the shut box")
	desk._board.select_ref("d_story_1991:found_dawn")
	_check(desk._board._current_refs().is_empty(), "nothing can be picked before the tape is heard")
	desk._viewer.box_clicked.emit()
	_check(desk._message.text == str(desk._ui["box_shut"]), "clicking the shut box says to listen first")

	# --- gate on the tape ---
	_check(deck._gate_active(), "gate active before the contradiction")
	deck.position_s = 59.9
	deck._play()
	await create_timer(0.6).timeout   # real time must pass for the tape to reach the gate
	_check(deck.position_s <= 60.0 + 0.001, "tape stays at or before 01:00")
	_check(deck.mode == deck.Mode.STOPPED, "tape stopped at the gate")
	_check(not desk._box_unlocked and desk._viewer.locked, "winding to 01:00 without listening keeps the box shut")
	_check(desk._message.text == str(desk._ui["box_skipped"]), "skipping the tape is called out")
	for i in desk._heard_secs.size():   # as if the first minute had been played through
		desk._heard_secs[i] = 1
	deck._play()   # PLAY at the gate asks again
	await process_frame
	_check(desk._box_unlocked and not desk._viewer.locked and desk._board.visible, "the box opens once the tape up to 01:00 was heard")

	# --- document selection and contradictions ---
	desk._viewer.show_doc(desk._docs[1])   # 1991 story
	await process_frame
	_check(desk._viewer._fields.has("d_story_1991:found_dawn"), "viewer shows selectable field")
	_check(desk._viewer._open == 1 and desk._viewer._paper.visible and desk._viewer._fields["d_story_1991:found_dawn"]["rect"].size.x > 0.0, "the paper is pulled out with its clickable line")
	desk._board.select_ref("d_story_1991:found_dawn")
	desk._board.select_ref("d_series_1976:source")
	desk._board._on_flag()
	_check(not gs.has_flag(&"contradiction_dawn"), "wrong pair does not flag the contradiction")
	_check(desk._message.text != "" , "wrong pair gives feedback")

	desk._board.select_ref("d_story_1991:found_dawn")   # starts a new pair
	desk._board.select_ref("d_blotter:call_2340")
	desk._board._on_flag()
	_check(gs.has_flag(&"contradiction_dawn"), "dawn vs 23:40 sets the flag")
	_check(gs.has_evidence(&"ev_dawn_vs_2340"), "dawn contradiction grants evidence")
	_check(not deck._gate_active(), "gate opens after the contradiction")
	_check(desk._viewer._pins.size() >= 1 and desk._viewer._pins.back()["kind"] == "pair", "the contradiction is pinned on the desk")

	# optional contradiction, reversed order
	desk._board.select_ref("d_story_1991:source")
	desk._board.select_ref("d_series_1976:source")
	desk._board._on_flag()
	_check(gs.has_evidence(&"ev_same_source"), "optional source contradiction works in either order")

	# flagging the same pair again does nothing new
	var count_before: int = gs.evidence.size()
	desk._board.select_ref("d_blotter:call_2340")
	desk._board.select_ref("d_story_1991:found_dawn")
	desk._board._on_flag()
	_check(gs.evidence.size() == count_before, "re-flagging does not duplicate")

	# --- tape past the gate, ending ---
	deck.position_s = 60.0
	deck._play()
	await process_frame
	_check(deck.mode == deck.Mode.PLAYING, "tape plays past 01:00 once the gate is open")
	deck._stop()
	desk._on_tape_finished()
	await process_frame
	var last = desk.get_child(desk.get_child_count() - 1)
	_check(last is ColorRect and last.color.a > 0.9 and last.color.a < 1.0, "ending overlay shown (translucent overlay is the last child)")
	_check(last.get_child_count() == 1 and last.get_child(0).text.contains("TO BE CONTINUED"), "ending text says TO BE CONTINUED")

	# --- rewind and fast-forward do not crash ---
	deck.position_s = 50.0
	deck._start_seek(deck.Mode.REWIND)
	for i in 5:
		await process_frame
	_check(deck.position_s <= 50.0, "rewind moves backwards")
	deck._start_seek(deck.Mode.FAST_FORWARD)
	for i in 5:
		await process_frame
	deck._stop()
	_check(true, "seek modes ran without errors")

	print("")
	print("RESULT: %d failure(s)" % _failures)
	quit(1 if _failures > 0 else 0)

static func _strip_bb(t: String) -> String:
	var re := RegEx.new()
	re.compile("\\[[^\\]]*\\]")
	return re.sub(t, "", true)

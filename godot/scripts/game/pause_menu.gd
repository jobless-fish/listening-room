extends CanvasLayer
## Esc during play: the house stops (the whole tree pauses; this layer and the cursor keep running).
## Resume, save, settings, back to the main menu, quit. Leaving asks once more, and says what "continue" will open.

const SETTINGS := preload("res://scripts/game/settings_panel.gd")
const BASE := Vector2(1056, 792)

var game: Node
var _box: VBoxContainer
var _title: Label
var _note: Label
var _settings: Control
var _armed := ""   # "title" or "quit" after the first click
var _saved := ""   # "ok" or "no" after a save was tried, until the menu is left

func _ko() -> bool:
	return GameState.lang == "ko"

func _ready() -> void:
	layer = 60
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().paused = true
	var dim := ColorRect.new()
	dim.color = Color(Ink.INK, 0.86)
	dim.size = BASE
	dim.mouse_filter = Control.MOUSE_FILTER_STOP
	add_child(dim)
	_title = Ink.label("", 30, "type", Ink.PAPER)
	_title.position = Vector2(96, 190)
	add_child(_title)
	var rule := ColorRect.new(); rule.color = Ink.RED; rule.size = Vector2(46, 2); rule.position = Vector2(98, 236)
	add_child(rule)
	_box = VBoxContainer.new()
	_box.position = Vector2(92, 262)
	_box.size = Vector2(520, 220)
	_box.add_theme_constant_override("separation", 8)
	add_child(_box)
	_note = Ink.label("", 13, "body", Color(Ink.PAPER, 0.45))
	_note.position = Vector2(98, 500)
	_note.size = Vector2(800, 60)
	_note.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	add_child(_note)
	GameState.language_changed.connect(_build)
	_build()

func _chapter_name(ch: int) -> String:
	var ko := _ko()
	if ch <= 0:
		return "프롤로그" if ko else "the prologue"
	return ("%d장" % ch) if ko else ("chapter %d" % ch)

func _build() -> void:
	var ko := _ko()
	_title.text = "일시 정지" if ko else "PAUSED"
	for c in _box.get_children():
		c.queue_free()
	var save_txt := "저장" if ko else "SAVE"
	if _saved == "ok":
		save_txt = "저장  —  저장했다" if ko else "SAVE  —  saved"
	var items := [["resume", "계속하기" if ko else "RESUME"],
			["save", save_txt],
			["settings", "설정" if ko else "SETTINGS"],
			["title", ("메인 메뉴로  —  한 번 더 누르면 나갑니다" if _armed == "title" else "메인 메뉴로") if ko else ("MAIN MENU  —  click again to leave" if _armed == "title" else "MAIN MENU")],
			["quit", ("끝내기  —  한 번 더 누르면 종료합니다" if _armed == "quit" else "끝내기") if ko else ("QUIT  —  click again to quit" if _armed == "quit" else "QUIT")]]
	for it in items:
		var b := Button.new()
		b.text = it[1]
		b.flat = true
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		b.focus_mode = Control.FOCUS_NONE
		b.add_theme_font_override("font", Ink.font("bold"))
		b.add_theme_font_size_override("font_size", 20)
		var dim_it: bool = it[0] == "save" and game != null and not game.call("can_save")
		b.add_theme_color_override("font_color", Ink.RED if _armed == it[0] else Color(Ink.PAPER, 0.3 if dim_it else 0.6))
		b.add_theme_color_override("font_hover_color", Ink.RED if _armed == it[0] else Ink.PAPER)
		b.add_theme_color_override("font_pressed_color", Ink.RED)
		for st in ["normal", "hover", "pressed", "focus"]:
			b.add_theme_stylebox_override(st, StyleBoxEmpty.new())
		b.pressed.connect(_on_item.bind(it[0]))
		_box.add_child(b)
	var ch := GameState.chapter()
	if _saved == "no" or (_saved == "" and game != null and not game.call("can_save")):
		_note.text = "지금은 저장할 수 없다. 장면이나 퍼즐이 끝나고 방을 둘러볼 수 있을 때 저장할 수 있다." if ko \
			else "You can't save right now. Save once the scene or puzzle is over and you can look around a room."
	elif _armed == "title" and _saved != "ok":
		if GameState.has_slot():
			_note.text = "저장하지 않은 진행은 사라진다. 메인 메뉴의 '이어하기'는 마지막으로 저장한 곳에서 시작한다." if ko \
				else "Anything you haven't saved is lost. CONTINUE on the main menu opens your last save."
		else:
			_note.text = ("저장하지 않은 진행은 사라진다. 메인 메뉴의 '이어하기'는 %s 처음부터 시작한다." % _chapter_name(ch)) if ko \
				else ("Anything you haven't saved is lost. CONTINUE on the main menu starts %s from its beginning." % _chapter_name(ch))
	else:
		_note.text = "'저장'은 지금 있는 곳을 그대로 저장한다. 각 장이 시작될 때도 저절로 저장된다. 메인 메뉴의 '이어하기'는 가장 최근 저장을 연다." if ko \
			else "SAVE keeps the place you're in. Each chapter also saves when it begins. CONTINUE on the main menu opens the most recent save."

func _on_item(k: String) -> void:
	if game:
		game.call("play_sfx", "deck_button", -6.0)
	match k:
		"resume":
			close()
		"save":
			_armed = ""
			_saved = "ok" if (game != null and game.call("save_game")) else "no"
			_build()
		"settings":
			_armed = ""
			_open_settings()
		"title", "quit":
			if _armed != k:
				_armed = k
				_build()
				return
			get_tree().paused = false
			if k == "quit":
				get_tree().quit()
			elif game:
				game.call("to_title")

func _open_settings() -> void:
	_box.visible = false
	_note.visible = false
	_settings = Control.new()
	_settings.set_script(SETTINGS)
	_settings.set("game", game)
	_settings.position = Vector2(92, 262)
	add_child(_settings)
	_settings.connect("closed", func():
		_settings.queue_free()
		_settings = null
		_box.visible = true
		_note.visible = true
		_build())

func close() -> void:
	get_tree().paused = false
	queue_free()

func _unhandled_input(ev: InputEvent) -> void:
	if _settings:
		return   # the panel handles its own Esc
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_ESCAPE:
		get_viewport().set_input_as_handled()
		close()

extends Control
## Credits and licences, from the title screen. Scrolls with the wheel; Esc or the back button closes it.
## The full licence texts (Godot and its parts, the fonts) ship beside the game in LICENSES.txt.

signal closed

const SIZE := Vector2(960, 672)
const SFX_AUTHORS := "dragon-studio, universfield, gautawa, u_39xav15uou, samc44, floraphonic, virtual_vibes, sdanezis, freesound_community, yoo_game_art"

var game: Node

## [heading, body] pairs, Korean and English
static func sections(ko: bool) -> Array:
	if ko:
		return [
			["더 리스닝 룸", "THE LISTENING ROOM  ·  버전 1.0"],
			["만든 사람", "jobless-fish  ·  기획, 이야기, 연출"],
			["원작", "고전 소설 「장화홍련전」을 1990년대 미국을 배경으로 다시 썼습니다. 등장인물과 사건은 모두 허구입니다."],
			["음악", "「The Lakehouse at Midnight」  ·  jobless-fish (Suno로 제작)"],
			["효과음", "Pixabay (Pixabay 콘텐츠 라이선스): " + SFX_AUTHORS + ".\n목소리, 빗소리와 집 안 소리, 테이프 잡음 대부분은 게임 안에서 직접 합성했습니다."],
			["글꼴", "Courier Prime  ·  Alan Dague-Greene (SIL Open Font License 1.1)\n나눔고딕코딩  ·  NAVER (SIL Open Font License 1.1)\nSpecial Elite  ·  Astigmatic (Apache License 2.0)"],
			["엔진", "Godot Engine (MIT 라이선스)\n© 2014-present Godot Engine contributors. © 2007-2014 Juan Linietsky, Ariel Manzur.\nGodot과 그 구성 요소, 글꼴의 라이선스 전문은 게임 폴더의 LICENSES.txt에 있습니다."],
			["AI 사용 고지", "이 게임의 코드, 글, 그림은 AI(Anthropic의 Claude)의 도움을 받아 만들었고, 음악은 Suno로 만들었습니다."],
			["고마운 분들", "끝까지 들어 준 당신에게."],
		]
	return [
		["THE LISTENING ROOM", "Version 1.0"],
		["MADE BY", "jobless-fish  ·  design, story, direction"],
		["SOURCE", "A retelling of the Korean classic tale \"Janghwa Hongryeon jeon\" (Rose and Lily), moved to 1990s America. All characters and events are fictional."],
		["MUSIC", "\"The Lakehouse at Midnight\"  ·  jobless-fish (made with Suno)"],
		["SOUND EFFECTS", "Pixabay (Pixabay Content License): " + SFX_AUTHORS + ".\nMost voices, rain and room tone, and tape noise are synthesised by the game itself."],
		["FONTS", "Courier Prime  ·  Alan Dague-Greene (SIL Open Font License 1.1)\nNanum Gothic Coding  ·  NAVER (SIL Open Font License 1.1)\nSpecial Elite  ·  Astigmatic (Apache License 2.0)"],
		["ENGINE", "Godot Engine (MIT License)\n© 2014-present Godot Engine contributors. © 2007-2014 Juan Linietsky, Ariel Manzur.\nThe full licence texts for Godot, its components and the fonts are in LICENSES.txt in the game folder."],
		["AI DISCLOSURE", "The code, writing and art of this game were made with the help of AI (Anthropic's Claude); the music was made with Suno."],
		["THANKS", "To you, for listening to the end."],
	]

var _scroll: ScrollContainer
var _list: VBoxContainer
var _back: Button

func _ready() -> void:
	size = SIZE
	mouse_filter = Control.MOUSE_FILTER_STOP
	var bg := Panel.new()
	bg.size = SIZE
	bg.add_theme_stylebox_override("panel", Ink.panel_style(Color(Ink.INK, 0.97)))
	add_child(bg)
	_scroll = ScrollContainer.new()
	_scroll.position = Vector2(40, 30)
	_scroll.size = SIZE - Vector2(80, 100)
	_scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	add_child(_scroll)
	_list = VBoxContainer.new()
	_list.custom_minimum_size = Vector2(SIZE.x - 100, 0)
	_list.add_theme_constant_override("separation", 6)
	_scroll.add_child(_list)
	_back = Button.new()
	_back.position = Vector2(36, SIZE.y - 56)
	_back.size = Vector2(300, 32)
	_back.flat = true
	_back.alignment = HORIZONTAL_ALIGNMENT_LEFT
	_back.focus_mode = Control.FOCUS_NONE
	_back.add_theme_font_override("font", Ink.font("bold"))
	_back.add_theme_font_size_override("font_size", 16)
	_back.add_theme_color_override("font_color", Color(Ink.PAPER, 0.6))
	_back.add_theme_color_override("font_hover_color", Ink.PAPER)
	for st in ["normal", "hover", "pressed", "focus"]:
		_back.add_theme_stylebox_override(st, StyleBoxEmpty.new())
	_back.pressed.connect(func():
		if game:
			game.call("play_sfx", "deck_button", -6.0)
		closed.emit())
	add_child(_back)
	GameState.language_changed.connect(_fill)
	_fill()

func _fill() -> void:
	var ko := GameState.lang == "ko"
	for c in _list.get_children():
		c.queue_free()
	var first := true
	for s in sections(ko):
		var h := Ink.label(s[0], 26 if first else 15, "type" if first else "bold", Ink.PAPER if first else Ink.RED)
		_list.add_child(h)
		var b := Ink.label("", 15, "body", Color(Ink.PAPER, 0.82))
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		b.custom_minimum_size = Vector2(SIZE.x - 110, 0)
		b.text = Ink.keep_words(s[1]) if ko else s[1]
		_list.add_child(b)
		var gap := Control.new(); gap.custom_minimum_size = Vector2(0, 12)
		_list.add_child(gap)
		first = false
	_back.text = "←  돌아가기" if ko else "←  BACK"

func _unhandled_input(ev: InputEvent) -> void:
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_ESCAPE:
		get_viewport().set_input_as_handled()
		closed.emit()

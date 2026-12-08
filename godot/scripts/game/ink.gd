class_name Ink
extends RefCounted
## Palette and fonts shared by the game UI.

const INK := Color(0.055, 0.05, 0.045)
const PAPER := Color(0.937, 0.914, 0.847)
const RED := Color(0.80, 0.08, 0.12)
const DIM := Color(0.62, 0.60, 0.55)

static var _fonts: Dictionary = {}

static func font(kind: String = "body") -> Font:
	if _fonts.has(kind):
		return _fonts[kind]
	var ko: FontFile = load("res://fonts/NanumGothicCoding.ttf")
	var path: String = {"body": "res://fonts/CourierPrime.ttf", "bold": "res://fonts/CourierPrime-Bold.ttf",
		"type": "res://fonts/SpecialElite.ttf", "ko": "res://fonts/NanumGothicCoding.ttf"}[kind]
	var f: FontFile = load(path).duplicate()
	if kind != "ko":
		f.fallbacks = [ko]
	_fonts[kind] = f
	return f

static func label(text: String, size: int, kind := "body", col := PAPER) -> Label:
	var l := Label.new()
	l.text = keep_words(text)
	l.add_theme_font_override("font", font(kind))
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", col)
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return l

static func panel_style(bg := Color(0.055, 0.05, 0.045, 0.88), border := Color(0.937, 0.914, 0.847, 0.35)) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.set_border_width_all(1)
	s.set_content_margin_all(14)
	return s

static func t(d: Dictionary, key := "") -> String:
	# picks the "en"/"ko" (or "<key>_en"/"<key>_ko") string for the current language
	var k := (key + "_" if key != "" else "") + GameState.lang
	var fallback := (key + "_" if key != "" else "") + "en"
	var s := str(d.get(k, d.get(fallback, "")))
	return keep_words(s) if GameState.lang == "ko" else s

## Korean wraps between any two syllables by default, so a word can be cut in half at the end of a
## line. A WORD JOINER (U+2060, invisible) between the syllables of each word makes the text wrap
## only at spaces. Idempotent; leaves text without Hangul untouched.
const WJ := "\u2060"
static func keep_words(s: String) -> String:
	var n := s.length()
	if n < 2:
		return s
	var out := PackedStringArray()
	var prev_h := false
	for i in n:
		var c := s.unicode_at(i)
		var h := c >= 0xAC00 and c <= 0xD7A3
		if h and prev_h:
			out.append(WJ)
		out.append(s[i])
		prev_h = h
	return "".join(out)

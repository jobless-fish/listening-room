@tool
class_name CensorEffect
extends RichTextEffect
## [censor]...[/censor]: masks a swear's middle letters with a flickering mosaic + glitch.
## Write the keep-first-and-last rule into the text itself: 씨[censor]발새[/censor]끼, f[censor]ucki[/censor]ng.
## The voice generator bleeps the same spans (audio/voice/babble.py).

var bbcode := "censor"

const BLOCKS := ["█", "▓", "▒", "#", "%", "@"]
const RATE := 14.0          # mosaic changes per second
const JITTER := 1.6         # px

var _ts: TextServer

func _process_custom_fx(char_fx: CharFXTransform) -> bool:
	if _ts == null:
		_ts = TextServerManager.get_primary_interface()
	var tick := int(char_fx.elapsed_time * RATE)
	var h := hash(Vector2i(char_fx.relative_index, tick))
	# mosaic glyph: first block char the font actually has
	var pick: String = BLOCKS[abs(h) % BLOCKS.size()]
	var gi := _ts.font_get_glyph_index(char_fx.font, 1, pick.unicode_at(0), 0)
	if gi == 0:
		gi = _ts.font_get_glyph_index(char_fx.font, 1, "#".unicode_at(0), 0)
	char_fx.glyph_index = gi
	# glitch: small jitter, occasional horizontal tear, colour split between bone and blood
	var r := float(abs(h) % 1000) / 1000.0
	char_fx.offset = Vector2((r - 0.5) * 2.0 * JITTER, (fmod(r * 7.0, 1.0) - 0.5) * 2.0 * JITTER)
	if r > 0.92:
		char_fx.offset.x += 4.0
	char_fx.color = Color(0.94, 0.91, 0.85) if r < 0.7 else Color(0.80, 0.08, 0.12)
	return true

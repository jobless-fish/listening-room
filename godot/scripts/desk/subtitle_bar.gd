class_name SubtitleBar
extends PanelContainer
## Shows the current cue. The text glitches in step with the audio's damage,
## but the amount is capped so the meaning always survives.

const GLITCH_CHARS := "#%&?_/\\|*~"
const MAX_CHAR_CHANCE := 0.35

var _label: RichTextLabel

func _ready() -> void:
	custom_minimum_size = Vector2(0, 60)
	_label = RichTextLabel.new()
	_label.bbcode_enabled = true
	_label.fit_content = true
	_label.scroll_active = false
	_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_label.install_effect(CensorEffect.new())   # [censor]...[/censor] in cue text
	add_child(_label)

func clear() -> void:
	if _label:
		_label.text = ""

func update_for(evidence: AudioEvidence, t: float) -> void:
	if evidence == null or _label == null:
		return
	for cue in evidence.cues:
		if t >= cue.start and t < cue.end:
			_label.text = _glitch(cue.text, cue.glitch, t)
			return
	_label.text = ""

func _glitch(text: String, amount: float, t: float) -> String:
	return glitch_text(text, amount, t)

## Like glitch_text, but damaged letters only fade instead of turning into other characters: every letter keeps
## its width, so a line shown in a fixed box never re-wraps while it plays (Korean and English alike).
static func fade_text(text: String, amount: float, t: float, faded := "#efe9d838") -> String:
	if amount <= 0.0:
		return text
	var rng := RandomNumberGenerator.new()
	rng.seed = int(t * 8.0) + 1
	var out := ""
	var in_tag := false
	for ch in text:
		if ch == "[":
			in_tag = true
		if in_tag:
			out += ch
			if ch == "]":
				in_tag = false
			continue
		if ch != " " and rng.randf() < amount * MAX_CHAR_CHANCE:
			out += "[color=%s]%s[/color]" % [faded, ch]
		else:
			out += ch
	return out

static func glitch_text(text: String, amount: float, t: float) -> String:
	if amount <= 0.0:
		return text
	var rng := RandomNumberGenerator.new()
	rng.seed = int(t * 8.0) + 1   # changes ~8 times per second, stable in between
	var out := ""
	var in_tag := false
	for ch in text:
		# never corrupt BBCode tags such as [censor]
		if ch == "[":
			in_tag = true
		if in_tag:
			out += ch
			if ch == "]":
				in_tag = false
			continue
		if ch != " " and rng.randf() < amount * MAX_CHAR_CHANCE:
			out += GLITCH_CHARS[rng.randi() % GLITCH_CHARS.length()]
		else:
			out += ch
	return out

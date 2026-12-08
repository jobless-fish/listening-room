class_name ContentLoader
extends RefCounted
## Turns a JSON content file into the Resource objects the game uses.
## Adding a puzzle means editing the JSON, not the scripts.

static func load_slice(path: String, lang: String = "en") -> Dictionary:
	if not FileAccess.file_exists(path):
		push_error("ContentLoader: file not found: %s" % path)
		return {}
	var parsed = JSON.parse_string(FileAccess.get_file_as_string(path))
	if typeof(parsed) != TYPE_DICTIONARY:
		push_error("ContentLoader: cannot parse JSON: %s" % path)
		return {}
	var data: Dictionary = parsed
	if lang != "en":
		data = _localize(data, lang)
	var ui: Dictionary = data.get("ui", {})
	return {
		"ui": ui.get(lang, ui.get("en", {})),
		"intro": str(data.get("intro", "")),
		"gate_message": str(data.get("gate_message", "")),
		"transcript": data.get("transcript", []),
		"evidence_titles": data.get("evidence_titles", {}),
		"ending": data.get("ending", {}),
		"audio": _build_audio(data.get("audio", {})),
		"docs": _build_docs(data.get("docs", [])),
		"contradictions": _build_contradictions(data.get("contradictions", [])),
	}

static func _build_audio(d: Dictionary) -> AudioEvidence:
	var ev := AudioEvidence.new()
	ev.id = StringName(str(d.get("id", "")))
	ev.gate_time = float(d.get("gate_time", -1.0))
	ev.gate_flag = StringName(str(d.get("gate_flag", "")))

	var stream_path := str(d.get("stream", ""))
	if stream_path != "" and ResourceLoader.exists(stream_path):
		ev.stream = load(stream_path)
	else:
		push_warning("ContentLoader: audio stream not found (open the project in the editor once so it imports): %s" % stream_path)

	for c in d.get("cues", []):
		var cue := Cue.new()
		cue.start = float(c.get("start", 0.0))
		cue.end = float(c.get("end", 0.0))
		cue.text = str(c.get("text", ""))
		cue.glitch = float(c.get("glitch", 0.0))
		ev.cues.append(cue)

	for h in d.get("hidden_sounds", []):
		var hs := HiddenSound.new()
		hs.time = float(h.get("time", 0.0))
		hs.window = float(h.get("window", 1.0))
		hs.label = str(h.get("label", ""))
		hs.evidence_id = StringName(str(h.get("evidence_id", "")))
		hs.known = bool(h.get("known", false))
		hs.found_text = str(h.get("found_text", ""))
		ev.hidden_sounds.append(hs)
	return ev

static func _build_docs(list: Array) -> Array[DocEvidence]:
	var docs: Array[DocEvidence] = []
	for d in list:
		var doc := DocEvidence.new()
		doc.id = StringName(str(d.get("id", "")))
		doc.tab_label = str(d.get("tab_label", ""))
		doc.title = str(d.get("title", ""))
		doc.subtitle = str(d.get("subtitle", ""))
		for b in d.get("blocks", []):
			doc.blocks.append(b)
		docs.append(doc)
	return docs

static func _build_contradictions(list: Array) -> Array[Contradiction]:
	var result: Array[Contradiction] = []
	for d in list:
		var c := Contradiction.new()
		c.id = StringName(str(d.get("id", "")))
		c.field_a = str(d.get("field_a", ""))
		c.field_b = str(d.get("field_b", ""))
		c.resolution_text = str(d.get("resolution_text", ""))
		c.flag = StringName(str(d.get("flag", "")))
		c.required = bool(d.get("required", false))
		for g in d.get("grants", []):
			c.grants.append(StringName(str(g)))
		result.append(c)
	return result

## Replaces every "<key>" with "<key>_<lang>" where that translation exists (deep, on a copy).
## Whole objects such as "ending_ko" or "evidence_titles_ko" replace their English counterparts too.
static func _localize(v, lang: String):
	if typeof(v) == TYPE_ARRAY:
		var out: Array = []
		for x in v:
			out.append(_localize(x, lang))
		return out
	if typeof(v) != TYPE_DICTIONARY:
		return v
	var d: Dictionary = v
	var out := {}
	var suffix := "_" + lang
	for k in d:
		if str(k).ends_with(suffix):
			continue
		var tk := str(k) + suffix
		var val = _localize(d[tk] if d.has(tk) else d[k], lang)
		if lang == "ko" and typeof(val) == TYPE_STRING:
			val = Ink.keep_words(val)
		out[k] = val
	return out

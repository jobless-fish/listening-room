extends Node2D
## Drawn ink cursor: a small dot that opens into a ring over things to look at,
## and an arrow over ways out. glide_to() lets the autopilot move it for recordings.

var mode := "idle"
var held: Texture2D = null   ## an item picked up from the inventory rides on the cursor
var _ring := 0.0
var _t := 0.0
var _glide := false
var _target := Vector2.ZERO

func _process(delta: float) -> void:
	_t += delta
	if _glide:
		position = position.lerp(_target, clampf(delta * 6.0, 0.0, 1.0))
	else:
		position = get_viewport().get_mouse_position()
	var want := 1.0 if mode != "idle" else 0.0
	_ring = lerpf(_ring, want, clampf(delta * 10.0, 0.0, 1.0))
	queue_redraw()

func glide_to(p: Vector2) -> void:
	_glide = true
	_target = p

func _draw() -> void:
	var paper := Color(0.94, 0.92, 0.86)
	var ink := Color(0.05, 0.05, 0.045)
	if held != null:
		var sz := Vector2(52, 52) * minf(1.0, float(held.get_width()) / held.get_height()) if held.get_width() < held.get_height() else Vector2(52, 52 * float(held.get_height()) / held.get_width())
		draw_rect(Rect2(Vector2(12, 12), sz + Vector2(8, 8)), Color(paper, 0.92))
		draw_texture_rect(held, Rect2(Vector2(16, 16), sz), false)
		draw_rect(Rect2(Vector2(12, 12), sz + Vector2(8, 8)), Color(0.8, 0.08, 0.12), false, 2.0)
	draw_circle(Vector2.ZERO, 4.5, ink)
	draw_circle(Vector2.ZERO, 3.0, paper)
	if _ring > 0.02:
		var r := 10.0 + 6.0 * _ring + sin(_t * 5.0) * 1.2
		if mode == "go" or mode == "back":
			var dir := Vector2(0, -1) if mode == "go" else Vector2(0, 1)
			var pts := PackedVector2Array([dir * (r + 6), dir.rotated(2.4) * r, dir.rotated(-2.4) * r])
			draw_colored_polygon(pts, Color(paper, 0.9 * _ring))
			draw_polyline(PackedVector2Array([pts[0], pts[1], pts[2], pts[0]]), Color(ink, _ring), 1.5)
		else:
			draw_arc(Vector2.ZERO, r + 1.5, 0, TAU, 40, Color(ink, 0.8 * _ring), 4.0)
			draw_arc(Vector2.ZERO, r, 0, TAU, 40, Color(paper, _ring), 2.0)

extends TextureRect
## The magnifier. Shows the doc under the cursor at `zoom`x, centered on the cursor.

const LENS := preload("res://shaders/lens.gdshader")
var zoom := 2.4
var radius := 92.0
var _atlas := AtlasTexture.new()

func _ready() -> void:
	size = Vector2(radius, radius) * 2
	expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	stretch_mode = TextureRect.STRETCH_SCALE
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	var m := ShaderMaterial.new(); m.shader = LENS; material = m
	texture = _atlas
	visible = false
	z_index = 20

## views: DocView controls the lens can look at. `pos` = mouse position in this lens's parent space.
func follow(views: Array, mouse_global: Vector2) -> void:
	for v in views:
		var r := Rect2(v.global_position, v.size)
		if r.has_point(mouse_global):
			var d: Vector2 = (mouse_global - v.global_position) / v.k          # doc px under the cursor
			var half: float = radius / zoom / v.k                                 # doc px half-width shown
			_atlas.atlas = v.tex
			_atlas.region = Rect2(d - Vector2(half, half), Vector2(half, half) * 2)
			global_position = mouse_global - size / 2
			visible = true
			return
	visible = false

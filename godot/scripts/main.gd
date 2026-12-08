extends Node
## Builds the low-resolution viewport with the retro shader, and puts the Desk inside it.
## Window is 960x720; stretch_shrink 2 renders the desk at 480x360.

const STRETCH_SHRINK := 2
const DESK_SCRIPT := preload("res://scripts/desk/desk.gd")
const RETRO_SHADER := preload("res://shaders/retro.gdshader")

func _ready() -> void:
	var container := SubViewportContainer.new()
	container.stretch = true
	container.stretch_shrink = STRETCH_SHRINK
	container.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	container.set_anchors_preset(Control.PRESET_FULL_RECT)

	var mat := ShaderMaterial.new()
	mat.shader = RETRO_SHADER
	container.material = mat
	add_child(container)

	var viewport := SubViewport.new()
	viewport.handle_input_locally = true
	container.add_child(viewport)

	var desk := Control.new()
	desk.set_script(DESK_SCRIPT)
	viewport.add_child(desk)

class_name Contradiction
extends Resource
## Two field references that conflict. Order does not matter.

@export var id: StringName = &""
@export var field_a: String = ""
@export var field_b: String = ""
@export var resolution_text: String = ""
@export var grants: Array[StringName] = []
@export var flag: StringName = &""
@export var required: bool = false

func matches(a: String, b: String) -> bool:
	return (a == field_a and b == field_b) or (a == field_b and b == field_a)

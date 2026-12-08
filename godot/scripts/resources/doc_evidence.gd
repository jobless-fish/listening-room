class_name DocEvidence
extends Resource
## A paper document. `blocks` is a list of dictionaries:
##   { "text": String, "field": String (optional) }
## A block with a "field" id can be selected by the player.
## Field reference format everywhere else: "<doc id>:<field id>".

@export var id: StringName = &""
@export var tab_label: String = ""
@export var title: String = ""
@export var subtitle: String = ""
@export var blocks: Array[Dictionary] = []

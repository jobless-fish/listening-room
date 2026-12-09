extends SceneTree
## Writes LICENSES.txt for the release folder: Godot's licence, every third-party part of the engine,
## the fonts' licences and the sound-effect licence. Run from godot/:
##   godot --headless --path . -s tools/licenses.gd -- <output path>

func _init() -> void:
	var args := OS.get_cmdline_user_args()
	var out_path: String = args[0] if args.size() > 0 else "LICENSES.txt"
	var t := PackedStringArray()
	t.append("THE LISTENING ROOM — third-party licences")
	t.append("=========================================\n")
	t.append("This game was made with the Godot Engine. Its licence and those of the parts it contains follow,")
	t.append("then the licences of the fonts and the sound effects used by the game.\n")
	t.append("\n######## Godot Engine ########\n")
	t.append(Engine.get_license_text())
	t.append("\n######## Third-party components of Godot Engine ########\n")
	for info in Engine.get_copyright_info():
		t.append("- " + str(info["name"]))
		for part in info["parts"]:
			for c in part["copyright"]:
				t.append("    Copyright " + str(c))
			t.append("    License: " + str(part["license"]))
	t.append("\n######## Licence texts referenced above ########\n")
	var lic: Dictionary = Engine.get_license_info()
	for k in lic.keys():
		t.append("---- " + str(k) + " ----\n")
		t.append(str(lic[k]) + "\n")
	for f in [["Courier Prime (SIL Open Font License 1.1)", "res://fonts/OFL_courierprime.txt"],
			["Nanum Gothic Coding (SIL Open Font License 1.1)", "res://fonts/OFL_nanum.txt"],
			["Special Elite (Apache License 2.0)", "res://fonts/LICENSE_specialelite.txt"]]:
		t.append("\n######## Font: " + f[0] + " ########\n")
		t.append(FileAccess.get_file_as_string(f[1]))
	t.append("\n######## Sound effects ########\n")
	t.append("Sound effects by dragon-studio, universfield, gautawa, u_39xav15uou, samc44, floraphonic, virtual_vibes,")
	t.append("sdanezis, freesound_community and yoo_game_art, from Pixabay, used under the Pixabay Content License")
	t.append("(https://pixabay.com/service/license-summary/). The sounds are part of this game and may not be")
	t.append("extracted and redistributed on their own.")
	t.append("\n######## Music ########\n")
	t.append("\"The Lakehouse at Midnight\" by jobless-fish, made with Suno. All rights reserved.")
	var fa := FileAccess.open(out_path, FileAccess.WRITE)
	fa.store_string("\n".join(t) + "\n")
	fa.close()
	print("wrote ", out_path)
	quit()

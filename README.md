# THE LISTENING ROOM

A Godot 4.7 noir adventure (1999, a 1991 case). Ink-and-paper art, one accent colour per scene.

## Open the game
1. Install **Godot 4.7** (standard, not .NET). The project files are saved by 4.7.2. Another version rewrites the
   `.import` files on first open; git then shows them as local changes and `git pull` can refuse to run.
2. In the Project Manager, **Import** `godot/project.godot`.
3. The first open re-imports all art and audio (a minute or two). Then press **F5**.

Window size is 1056x792. Language toggles between Korean and English on the title screen.

## Export (Windows)
Project > Export > "Windows Desktop". It writes `TheListeningRoom.exe` and `TheListeningRoom.pck`;
keep the two files side by side. (Export templates for 4.7.2 must be installed.)

## Layout
| folder | what |
|---|---|
| `godot/` | the Godot project: scripts, data (`data/*.json`), imported art and audio, tests |
| `godot/tests/` | `smoke_test.gd` (headless checks), `autopilot.gd` (plays the game start to end) |
| `godot/tools/` | content and audio builders (Python) |
| `art/` | art sources and the Python/SVG scripts that draw them; `godot/tools/import_art.py` copies them into the project |
| `audio/voice/` | the voice synthesiser (`babble.py`) used by `godot/tools/make_audio.py` |
| `audio_src/`, `audio_src_backup/` | untouched source recordings that processed sounds are built from |
| `script/`, `script_ko/`, `*.md` | story, design and clue documents |

## Tests
```
godot --headless --path godot -s tests/smoke_test.gd
godot --path godot -- --autopilot --full          # plays chapters 1-5
```

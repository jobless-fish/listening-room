# THE LISTENING ROOM — complete build 1.0

Godot **4.7** (GL Compatibility). Open this folder in Godot (Project Manager → Import → `project.godot`), wait for the first import, press **F5**.

## What is playable
Title screen (the house with one red window; the sisters appear only in the lake's reflection), then all of
Chapter 1 (arrival → the key under the mat → use it on the front door → hall → living room → Dana's tape and papers at the desk) and all of Chapter 2
(upstairs → Rose's room → closet key → window pole → attic → sewing tin (Rose's recorder) → use the recorder on Dana's deck in the living room → restore tape R3 → the ghost tape →
P5 the phone bill in the hall console → Pete Lund's card in Dana's box → the call to Pete on the hall phone →
the study door opens → end of Chapter 2), and all of Chapter 3 "The Frame" (the study → the MEDICAL drawer → use Pete's copy on it →
P6 the forgery table: link fields across the forged copy, the 1989 genuine letter and the clinic-closing clipping,
inspect the copy border under the lens → P7 the Royal typewriter: type a test sentence and match the worn e, the
high r and the clipped g → the kitchen junk drawer receipt → Dana's lawyer letter → the typewriter types by itself),
then the dream "The Tape Under the Water": a black lake with five listening puzzles (rewind to 00:49 at -1x,
splice words into a gap of the right length, hold your breath to stop a drowned clock at 23:40, untangle threads into
a house, lights-out on the house's reflection); five red lotuses raise Lily's door out of the water.
then Chapter 4 "Lily and the Water" (Lily's room → the sketchbook and the Walkman ghost tape → out the front door to the dock
at night → the boathouse: the jacket (key, bus ticket), the tackle box (R2, Rose's own tape of Oct 18), the almanac → the hall
answering machine → P10 link "take care of it" → Dana's tape 2 → P8 the timeline: place six times on the tape axis and answer
two questions → the nightmare with the MISSING poster), and Chapter 5 "The Hearing" (the locked drawer with Jace's key →
Dana's box, second layer → P11 link "the road" → dusk, Helen at the door → P12 the interview: openness 0–4, three layers,
missteps, the admission clip → P13 the broadcast edit: six segments, 24 minutes, name the driver or not → Thursday on air →
one of three endings (FULL TRUTH, THE TIDY STORY, THE VOICES) → a week later, the last tape → credits).
Chapter select on the title screen starts at Chapter 2, Chapter 3, the dream, Chapter 4 or Chapter 5.
Title and end cards play "The Lakehouse at Midnight" (Suno, by the project owner).
Korean and English subtitles (**L** switches). Voices are the procedural whisper-babble; censored words bleep and the subtitle glitches.

## Controls
- Mouse: look / use / go (the cursor ring opens over things; an arrow means a way out). Click to advance subtitles.
- Items (bottom right): click one to pick it up — it rides on the cursor and the label reads "item → thing"; click where to use it.
  Right-click or Esc puts it away. Clicking the right thing while simply carrying the item also works.
- **N** or **Tab**: the case board (objective note, pinned evidence photos, claims joined by red string, open questions, hints).
- **L**: 한국어 / English.  **F11**: fullscreen.
- Tape restore (P4): mouse wheel or drag the SPEED wheel to chase the wobble; drag HISS until clarity is over the red line; hold the needle in the green for 8 s.

## Motion (all procedural)
Four parallax ink layers per room follow the mouse, with a slow camera breath and a push-in on entering. Rain, dust in the light,
cold breath in the upstairs rooms. Film grain, gate weave, exposure flicker and vignette on everything (`shaders/post.gdshader`).
Rooms change through an ink-bleed wipe. Close-ups and documents fly in; chapter cards push in with a tape glitch.
The ghost tape: the room goes black, pale fog creeps in from the edges, the haunt images tear in line by line, subtitles arrive before the voice.

## Rebuild the content
Run from this folder:
```
python3 -I tools/build_content.py        # data/game.json (rooms, hotspots, lines, sequences)
python3 -I tools/import_art.py           # assets/ from ../art
python3 -I tools/make_audio.py           # audio/ voices, ambience, sfx, Dana's tape
node ../art/export_hotspots.js data/hotspots.json ../art/scenes/s0*/ ../art/scenes/s1*/
```

## Automated checks
- `godot --headless --path . --script res://tests/smoke_test.gd` (desk slice logic).
- `godot --path . -- --autopilot` plays the whole build with no input (`--from=ch2` starts upstairs); add `--write-movie out.avi` to record.
  `--from=ch3|dream|ch4|ch5` starts later; `--ending=tidy` / `--ending=voices` makes the broadcast edit pick a half story.

---

# Janghwa (working title): Godot vertical slice skeleton

Godot **4.7** (first built on 4.4), GL Compatibility renderer. Implements the slice in `../vertical-slice.md`: a desk with a cassette deck, Dana's typed transcript, three documents, and a minimal evidence board.

## Status

**Verified headlessly with Godot 4.4.1, and again with 4.7.2:** the project imports cleanly (all `class_name` scripts register, the WAV imports), the main scene boots with no script errors or warnings, and `tests/smoke_test.gd` passes (33 checks, 0 failures).

**Not verified:** anything that needs a real window or sound card. That means how the retro shader looks (headless mode does not compile it), whether the audio actually sounds right, the visual layout and text sizes at 480x360, mouse hover and click feel, and rewind/fast-forward audio quality. Play it once and check the list under "First things to verify".

### Run the tests

```
godot --headless --path <this folder> --script res://tests/smoke_test.gd
```

Exit code 0 means every check passed. It covers: content loading, the TapeVoice bus, subtitle glitching, MARK on hidden sound / decoy / empty time, the tape gate, contradiction flagging (wrong pair, right pair, reversed order, duplicates), the ending overlay, and rewind/fast-forward not crashing.

## Run

1. Open this folder in Godot 4.7 (Project Manager -> Import -> `project.godot`).
2. Wait for the first import. This lets Godot register the `class_name` scripts and import `audio/dana_tape_01.wav`.
3. Press F5.

If you see "Identifier not declared" for classes like `Cue` or `CassetteDeck`, use Project -> Reload Current Project once.

## How to play the slice

1. PLAY the tape. Read the typed transcript while it runs.
2. Find the sound that is **not** in the transcript (about 00:49). Rewind, listen again, press MARK on it.
3. Open the three documents. Click two passages that conflict (A and B), then FLAG CONTRADICTION. The required pair is the dawn story and the sheriff's log.
4. The tape now plays past 01:00. Let it finish for the end card.

## Layout

```
project.godot          autoloads: GameState, AudioSetup
scenes/main.tscn       one Node with scripts/main.gd
scripts/main.gd        low-res SubViewport + retro shader, hosts the desk
scripts/desk/          desk.gd (UI built in code), cassette_deck, subtitle_bar,
                       document_viewer, evidence_board
scripts/resources/     Cue, HiddenSound, AudioEvidence, DocEvidence, Contradiction
scripts/content_loader.gd   JSON -> Resources
scripts/autoload/      game_state.gd, audio_setup.gd (builds the TapeVoice bus)
shaders/retro.gdshader dither, banding, scanlines, grain
data/slice01.json      ALL slice content (cues, docs, contradictions)
audio/dana_tape_01.wav PLACEHOLDER tone and noise (regenerate with tools/)
tools/make_placeholder_tape.py
```

## Adding a puzzle

Edit `data/slice01.json`: add a doc with `field` blocks, add a `contradictions` entry that references them (`"<doc id>:<field id>"`), and add titles to `evidence_titles`. No script changes needed.

## Known limits

- Placeholder audio has no real voice; the glitching subtitles carry the meaning.
- REW and FF step through short high-pitched snippets (Godot cannot play audio backwards).
- The document viewer shows each paper as a typeset picture (`art/docs/make_docs_desk.py`) with clickable lines; in Korean a translation card sits beside it.
- No save, no menu, no settings. By design for the slice.

## First things to verify

1. The tape plays, the counter moves, and the VU needle reacts.
2. MARK at about 00:49 grants the evidence card; MARK on the door at about 00:30 says it is already in the transcript.
3. The tape stops at 01:00 with the gate message until the dawn contradiction is flagged.
4. The retro shader renders on the container (if not, remove the material in `main.gd` and add the shader to a full-screen `ColorRect` with `hint_screen_texture`).

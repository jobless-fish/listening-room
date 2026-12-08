# Vertical Slice Design (Godot 4)

Covers P1 (cassette tutorial) and P2 (document compare) from `clue-map.md`. Playtime target: 15 to 20 minutes.

## Purpose

Answer one question as cheaply as possible: **is "listen, compare, flag the contradiction" fun on its own?**
Everything not needed for that answer is out.

## Key decision: a desk scene, not the 3D house

| | Desk scene (recommended) | 3D house |
|---|---|---|
| Tests the core loop | Yes | Yes, but buried under exploration work |
| Cost | Low | High (modeling, movement, collisions) |
| Reusable later | Cassette deck, viewer, board | Same, plus rooms |

The slice is a 2D desk viewed through a low-resolution, dithered "PS1" filter. The 3D house comes only after this proves out.

## In scope

- Cassette deck with Play, Stop, Rewind, Fast-forward, Mark, and a tape counter
- Distorted audio fragments with synchronized, glitching subtitles
- Dana's typed transcript (paper)
- Three paper documents with selectable fields
- A minimal evidence board: link two fields and flag a contradiction
- One ending beat that points toward the next chapter

## Out of scope

3D rooms, inventory, chase or threats, saves, settings beyond volume, the second sister, interviews, the publish/edit step, and menus beyond Start.

## Slice script

| Step | Player does | System responds |
|---|---|---|
| 1 | Starts at the desk. Dana's cassette and a box of papers are on it | Short voice-over line (distorted) sets the case |
| 2 | Inserts the cassette, presses Play | Dana's narration plays. Subtitles appear |
| 3 | Reads Dana's typed transcript while listening | Transcript lines are timestamped |
| 4 | Notices a sound not in the transcript | **Hidden sound** at about 1:42: a small click and faint water |
| 5 | Rewinds, plays again, presses Mark on the hidden sound | Accepted if within the time window. A card is added to the board |
| 6 | Opens the box. Reads the 1976 series, the 1991 story, and the sheriff's blotter | Fields highlight on hover |
| 7 | Links "found at dawn" (1991 story) with "call logged 23:40" (blotter) and flags the contradiction | Resolution text appears, an evidence card is added |
| 8 | Optional: links the matching "family friend" source lines in both articles | Bonus card |
| 9 | Plays the last minute of Dana's tape | She says she stopped here and there is "something in the house". The hidden sound repeats, closer. End card |

**Decoy:** a door creak that *is* listed in the transcript. It teaches that the transcript can be trusted for what it lists, not for what it omits.

## Audio approach (distorted fragments)

- Voice is never intelligible alone. Words come in broken pieces; **subtitles carry the meaning**, and they glitch (dropped letters, repeated words) in sync.
- Build the distortion in the engine so any placeholder voice works the same way later.

Godot 4 audio bus chain for "tape voice": `AudioEffectLowPassFilter` (muffle) -> `AudioEffectDistortion` (bit-crush style) -> `AudioEffectPitchShift` (slight wow/flutter, modulated by a script) -> `AudioEffectReverb` (small room).

Notes:
- Godot cannot play audio backwards with a negative pitch. Fake rewind by seeking back in small steps on a timer and playing short, high-pitched snippets.
- Use `AudioStreamPlayer.seek()` for scrubbing and `get_playback_position()` for the counter.
- Use `AudioServer.get_bus_peak_volume_left_db()` to drive a VU needle.
- Placeholder voices: record yourself, or use any temporary placeholder; casting and the art/audio sourcing decision stay open, including any disclosure requirements.

## Data schemas (Godot `Resource` scripts)

```
AudioEvidence
  id: StringName
  stream: AudioStream
  cues: Array[Cue]               # Cue { start, end, text, glitch: float }
  hidden_sounds: Array[HiddenSound]   # HiddenSound { time, window, label, evidence_id }

DocEvidence
  id: StringName
  texture: Texture2D
  fields: Array[DocField]        # DocField { id, rect: Rect2, text }

Contradiction
  field_a: StringName
  field_b: StringName
  resolution_text: String
  grants: Array[StringName]      # evidence ids / flags
  required: bool                 # true for the dawn-vs-23:40 contradiction
```

Content is data. Adding a puzzle means adding resources, not code.

## Node / scene structure

```
Main (Node)
├─ GameState (autoload)          # found evidence, flags, verified keys K1..K4
├─ Desk (Control)                # the desk scene
│  ├─ CassetteDeck               # buttons, counter, VU needle, Mark
│  ├─ SubtitleBar                # reads cues, applies glitch
│  ├─ DocumentStack              # box contents
│  ├─ DocumentViewer             # shows one doc, field hover and click
│  └─ EvidenceBoard              # cards, link tool, contradiction check
├─ AudioBus layout               # TapeVoice bus + effects
└─ PostFX (SubViewport + shader) # low-res, dither, tape grain, scanlines
```

Signals: `mark_pressed(time)`, `field_selected(doc, field)`, `link_made(a, b)`, `evidence_added(id)`, `contradiction_flagged(id)`.

## Look

- Render the desk into a low-resolution SubViewport (about 320x240), scale up with nearest-neighbor.
- Add an ordered-dither shader, slight color banding, scanline overlay, and tape grain.
- Keep it cheap: this filter will later apply to the 3D house unchanged.

## Build order and estimate

Estimates are my own guess for one developer and will vary with Godot experience.

| Step | What | Hours |
|---|---|---|
| 1 | Project setup, resources, GameState | 3 |
| 2 | Cassette deck: play/stop/seek/counter/rewind fake | 8 |
| 3 | Subtitle bar with glitch and tape-voice bus | 5 |
| 4 | Hidden sound mark and acceptance window | 3 |
| 5 | Document viewer with hoverable fields | 5 |
| 6 | Evidence board: link and flag | 5 |
| 7 | Post-processing look | 4 |
| 8 | Content authoring (tape script, 3 documents, resolutions) | 6 |
| 9 | Playtest and fixes | 6 |
| | **Total** | **about 45** |

Build and test in this order; do not start step N+1 until step N is playable.

## Playtest plan

Five testers who have not seen the project. Watch silently, then ask.

Measure:
- Do they find the hidden sound without a hint? (target: at least 3 of 5)
- Do they understand Mark within 2 minutes?
- Can they flag the main contradiction? (target: at least 3 of 5)
- Total time (target: 15 to 20 minutes)
- Would they want to continue? (target: at least 3 of 5)
- Where did they first get confused or bored?

These targets are my own thresholds for a go/no-go, not market data.

## Go / change / drop

- **Go:** targets met. Start the 3D house and chapter 2.
- **Change:** the loop works but one mechanic confuses. Fix and retest.
- **Drop or rethink:** most testers find the loop tedious. Reconsider the core before spending more.

## Side benefit

A 20 to 30 second clip (cassette, glitching subtitles, the hidden sound) is also the first devlog and launch material. Record it during step 9.

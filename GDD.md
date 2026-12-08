# Project GDD (v2): Working title TBD (in-game series title: THE LISTENING ROOM)

Status: v2, synced to the full script in `script/`. Decisions marked **[decided]** came from the developer. Items marked [default] are my assumptions and can change. Facts and the timeline live in `script/00_bible.md`; the clue structure is indexed in `clue-map.md`; the scene-by-scene art order is `art-brief.md`; the playable slice is specified in `vertical-slice.md` and built in `godot/`.

## One-liner
Friday, November 12, 1999. An independent radio documentary producer is given a closed lake house for a weekend. In October 1991 two stepsisters drowned there, and everyone who dug into it has quit. The sisters survive only in recordings, asking to be heard, but their testimony is true in feeling and wrong in detail. The producer must check every claim against paper, then confront the stepmother and decide what goes on the air.

## Decisions
| Item | Decision |
|---|---|
| Player role | **Journalist [decided]**: an unnamed independent radio documentary producer, first person, no pronouns |
| Era | **Present 1999, case 1991 [decided]**: analog evidence only, before AI and smartphones |
| Tone | **Quiet, chilling mystery [decided]**: dread and sorrow over jump scares; no gore |
| Stepmother | **A person with motive [decided]**: Helen Hale protects her son Jace (hit-and-run on County Road 9) and distrusts journalists after the 1976 press campaign against her (one layer only) |
| Motive | **B + one layer of C [decided]** |
| Voice | **Distorted fragments with glitching subtitles [decided]**; subtitles carry the meaning |
| Setting | Closed lake house, northern lake region, late autumn [default, now used in the script] |
| Engine | Godot 4.4, GL Compatibility [default] |
| Scope | One house and its grounds, 5 chapters, 13 puzzles, about 2.5 to 3 hours [default] |
| Platform | PC, itch.io [default] |
| Room presentation | **2.5D illustrated [decided]**: layered parallax scenes with clickable hotspots |
| Rating and tone | **Overseas 17+ / ESRB M [decided]**: written for a near-adult who has seen everything; strong language, plain adult sexuality, concrete violence and aftermath; never AO/adults-only. |
| Portraits of the living | **Noir mask [decided]**: pure ink/paper, one hard key light, colour only in the irises (`art/portraits_v3/`) |
| Text language | Game text in English; Korean reading copy in `script_ko/` |

## Pillars
1. **Listen, then verify**: testimony is emotional and unreliable. Ghost audio can never be proof; putting it on the air costs the ending.
2. **Fabricated evidence was the original crime**: the player learns to tell real records from staged ones.
3. **Recorded media is the interface**: cassettes, answering-machine tapes, phone bills, photocopies, a typewriter, your own recordings.
4. **Small and finished**: one location, one story, a satisfying end.

## What a journalist can and cannot do
- No arrests, no warrants. Everything comes from: the owner's permission (the house key from Richard's niece Beth), interviews, public records, old media, and what the house holds.
- The ghosts need someone willing to listen, not someone with authority (as in the original tale).
- The danger is emotional cost and the temptation to write the ending before reading the file.

## Core loop
Listen to a tape or find an object -> a claim appears in the notebook -> cross-reference with documents and records on the evidence board -> flag the contradiction or verify the claim -> unlock the next place. Chapter 5 turns the loop outward: interview the person, then edit what goes on air.

## Structure (from the script)
| Ch | Title | Puzzles | Beat |
|---|---|---|---|
| 1 | Tape Zero | P1, P2 | Arrive, hear Dana's tape, find what her transcript left out, find the "dawn" vs 23:40 contradiction |
| 2 | Rose | P3, P4, P5 | Find Rose's hidden recorder, restore her warped tape (R3), hear the first ghost fragments, check the phone bill, phone Pete Lund |
| 3 | The Frame | P6, P7 | Prove the clinic record is a forgery and was typed on the study typewriter |
| 4 | Lily and the Water | P9, P10, P8 | Lily's Walkman, the boathouse, Rose's hidden tape R2, "take care of it" resolved, the timeline of the dock |
| 5 | The Hearing | P11, P12, P13 | The road and Jace, Helen's interview, the broadcast edit and the ending |

## Systems
- **Cassette deck**: PLAY, STOP, REW, FF, MARK; scrub and mark timestamps; SPEED and HISS controls appear for the restoration puzzle (P4); becomes a two-deck editor for the broadcast (P13).
- **Evidence board**: select passages in documents and tapes, flag contradictions, link items. A required contradiction can gate the tape.
- **Notebook**: claims C1 to C7 are entered automatically when a ghost speaks and resolve as verified, false, or accepted.
- **Search scenes**: examine objects in rooms (P3, P9). No inventory beyond a few held items.
- **Interview board** (P12): evidence in a respectful order raises Helen's openness (0 to 4); a Layer-3 item presented too early is a misstep; openness 4 yields an admission clip.
- **Broadcast edit** (P13): choose up to 6 of 8 segments (24 of 26 minutes); verified facts are K1 to K4.
- **Hints**: three tiers (nudge, clue, solution), free, no score.
- No combat, no chase, no jump scares.

## Key facts and endings
- **K1** forgery. **K2** Helen arrived after and waited. **K3** Jace and the road. **K4** "take care of it" meant the bus.
- **Full truth**: S1, S2, S5, plus S3 or S4, and no S7. **"The Tidy Story"**: key facts missing. **"The Voices"**: unverifiable ghost audio aired. A final prompt asks whether to name Jace on air.
- Details: `clue-map.md` and `script/05_chapter5_the_interview_and_endings.md`.

## The stepmother
- Her son Jace killed a cyclist (Walter Kemp); Rose saw it and threatened to go to the sheriff; Helen forged a record to discredit Rose; the night Rose was to leave, both sisters drowned; Helen arrived after, waited nearly two hours, and chose to protect her living son.
- C layer: in 1976 Pete Lund's series insinuated she killed her first husband; she was cleared on page nine. She learned that a journalist writes the ending before reading the file.
- The interview is the climax: she is a person defending a decision, not a monster. Her line about journalists is answered by the player's last choice.
- Avoid the 2003 film's twist and imagery.

## Art and sound
- Sound is the main horror channel: room tone, tape noise, silence; music only at chapter ends. Ghosts have no bodies; they exist as speed warble, rising hiss, a second voice under the first, and a breath-fog filter.
- Look: lo-fi 1990s video/tape grain with dither and scanlines over illustrated scenes. The slice uses a 2D desk scene at 480x360 upscaled with a shader.
- **Room presentation [decided]: 2.5D illustrated.** Each space is a hand-illustrated scene split into 3 to 5 depth layers (background, midground, foreground, props). Layers shift slightly with the mouse (parallax) and with light/fog overlays; objects are clickable hotspots. No free-roaming 3D, no character models (the ghosts and Jace are never seen, Helen appears only as a silhouette/voice in the study).
- Godot implementation: one scene per space, `Sprite2D`/`TextureRect` layers with a small parallax script, hotspot `Area2D`s with hover outlines, the retro shader on the final composite. The desk scene stays 2D UI.
- **Scene count (about 11):** exterior approach, hall, living room, upstairs landing, Rose's room, attic, Lily's room, study, garage, boathouse (with dock), desk (shared). Night/day variants are done with color grading and overlays, not repainting, except the study (day and night) and the dock (night).
- Art cost is the main schedule risk: about 11 scenes x 4 layers plus 25 to 30 object close-ups and about 15 paper documents (documents can be typeset in code with a paper texture, not illustrated).

## Scope lock
- Must-have: the 13 puzzles, cassette deck, evidence board, notebook, interview, broadcast edit, three endings as scripted.
- Cut first (in order): P9's garage decoy, P7's copy-shop receipt, P11's bonus links, segment S8, the attic search detail in P3.
- Not doing: combat, open world, full voice acting for every line, a second location.

## Status
- Script: complete first draft (English in `script/`, Korean in `script_ko/`). Not yet read aloud or playtested.
- Godot slice (chapter 1 desk scene): logic verified headlessly (33 checks). Shader look, audio feel, layout, and click feel unverified until run on a real machine.

## Open decisions
1. ~~Motive~~ (decided) 2. ~~Era~~ (decided) 3. ~~Voice approach~~ (decided)
4. ~~Presentation of rooms~~ (decided: 2.5D illustrated)
5. Art path (hand-made or commissioned) and AI disclosure rules for anything generated
6. Weekly hours and release window
7. Final game title (THE LISTENING ROOM is the in-game series name)
8. Music: the Walkman placeholder songs need licensed or original replacements

## Legal
Source: the original tale only (see `source-notes.md`). Avoid the 2003 film and the 2009 US remake: plot twists, imagery, titles.

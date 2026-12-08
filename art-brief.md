# Art Order Sheet (scene by scene)

For: 2.5D illustrated rooms (decided). Source of what is clickable and what changes: `script/01`–`05`. Hotspot ids here are proposals for the code; the script's EXAMINE text is the content. Nothing here is drawn yet.

## 0. Style direction (collected from the references you sent; supersedes section 1 "Look" and "Palette" where they differ)

Common traits in all references so far: high-contrast ink on white or black, no painterly colour, one accent colour at most (the accent may change per character or scene, not fixed to yellow), faces and eyes carry the horror, and the unease comes from small wrongness rather than gore.

Three stylistic families have appeared. They can coexist only if each has a fixed job:

| Family | References | Traits | Proposed job |
|---|---|---|---|
| A. Spot-black graphic ink (Sin City style) | hall test, Sin City, the comic stair page | solid black shapes, hard white cuts, one accent colour, heavy lines | **Rooms and scenes** (`art/test/scn_hall_ink_preview.png`) |
| B. Stipple and dither (1-bit) | stippled portraits, green 1-bit face | points instead of tone, close-up faces, optional one-colour tint | **Photos, newspaper and ID images, evidence-board portraits** (`art/test/face_rose_dither.png`) |
| C. Fine-line horror manga | long-haired girl with pinned faces, fish-hat girl, wide-eyed close-up, bowl-head man, sweating man | thin clean contour, fine hatching, large reflective eyes, halftone clothing, one surreal image per page | **Chapter cards, ending cards, notebook illustrations (Lily's sketches)** |

### Family D: silhouette with eyes (added from the latest references)

References: faceless pure-black head-and-shoulder silhouettes with only the eyes (and sometimes teeth or one pinned face) showing; a red flat-colour poster with halftone dots; a solid orange field with a black silhouette.

Traits: the whole head is one flat black shape; only the eyes are white with a pupil; background is a single flat colour or white; no shading, no contour lines inside the shape; at most one other detail (a smile, a collar, one lock of hair).

**This is the answer to "how do we show the ghosts":** Rose, Lily and Jace are drawn **only** as family D silhouettes. This respects the rule "never seen" (no face, no body detail), it is cheap to produce, and it is scarier than a drawn face. Use cases: evidence-board portrait slots for the unverified ghost claims, notebook icons for C1-C7, chapter cards, the end of the broadcast, and the figure that appears **only** as breath-fog/recording-only presence. In rooms they still never appear.

| Character | Silhouette cue | Eye cue |
|---|---|---|
| Rose | bob haircut, headphones around neck | wide, one brow raised (eyes slightly asymmetric) |
| Lily | long straight hair, hood-down raincoat collar | eyes looking down and away |
| Jace | cap-less short hair, canvas jacket collar | **no eyes at all** (pure silhouette) |
| Helen | hair in a bun, high collar | eyes half-lidded, never meets the viewer |

Poster treatment (red, halftone) is reserved for **chapter and ending cards**, one accent colour per card.

### Refinements from the latest 20 references (Sin City and related)

The bulk of these confirm family A as the main language for rooms. They add six concrete techniques; each should be added to the scene scripts as a reusable helper in `art/lib/ink.py` (not done yet):

1. **Cast-shadow stripes.** Light through blinds, banisters, or window mullions becomes hard parallel white/black bands across floor and furniture (the stair, blind, and cell-bars references). Use it in the hall (already), study, Rose's room, Lily's room, and the dock.
2. **High-angle composition.** Looking down on a room from a ceiling corner makes the floor a graphic plane for shadow bands. Use for two or three key beats (the study interview at night, the boathouse after P9, the hall at the answering machine), not for all rooms.
3. **Solid black as the main shape, white only where light lands.** Rooms are mostly black with a few lit planes. Details exist only inside the light; the rest is silhouette. This is the biggest gap in the current renders (too many grey outlines, not enough black mass).
4. **Dense pen grid for architecture.** Tiled walls and floors drawn as a fine, obsessive grid in perspective (tile subway reference, bookshelf reference). Use for the boathouse (planks), the kitchen drawer room, and the attic.
5. **One-colour monochrome posters.** Red or orange flat fields with black silhouettes and rough halftone (the red staircase poster). Already planned for chapter and ending cards.
6. **Four-tone pixel palette for dialogue portraits.** A 4-colour 1-bit-style portrait (dark navy, green, tan, black) with a text box, as in the game-boy style reference. Proposed use: the **interview scene (P12)**, where Helen's reactions need a face-like indicator without ever showing her face: use the silhouette-with-eyes (family D) rendered in this 4-tone palette with her eyes changing between openness levels.

**Glitch/chromatic aberration** (the RGB-split noisy mannequin head) is a *screen effect*, not an illustration style: use it as a shader overlay on ghost audio moments (tape speed warble, SPEED/HISS puzzle). It belongs in the Godot shader, not in the art.

**Hierarchy decision (proposed):** Family A for rooms; D for ghosts and pinned portraits; B for in-world photographs; C for cards; the four-tone portrait for the interview; glitch as a shader. Anything not on this list is out of style.

Rules that apply to all families:
- Ghosts and Jace are never shown as figures in rooms. Faces appear only as in-world images (photos, sketches, ID, press prints).
- Surreal manga-style images (a face pinned to a body, objects for heads) are allowed **only** on chapter and ending cards, never inside a playable room, so the rooms stay plausible.
- The references are used for traits (line, eyes, hatching), not copied. No image is traced.
- Accent colour per scene or card is chosen individually; one accent per image.

**Honest limit:** this is code-drawn art (vector lines, filters, dithering). Family A and B can be produced convincingly. Family C (clean manga line with expressive eyes and hand-built hatching) is the hardest to reach by code and will likely need a human pass or a different tool.

### Rating line: overseas 17+ / ESRB M (decided; raised twice)
Audience: someone a step from adulthood who has seen everything. Target ESRB M / PEGI 18; never AO / adults-only. Korean domestic ratings are not the reference.

| Allowed | Not allowed |
|---|---|
| Violence and death shown: the hit-and-run aftermath, blood on the grille, bodies in the reeds, in Sin City ink (black/accent blood, shapes not anatomy) | Lingering anatomical gore, torture framing |
| Blood as the accent colour wherever the scene earns it, spatter and pooling included | Blood on the ghosts' own silhouettes (they stay clean; it is their eyes that accuse) |
| Adult sexuality: affairs stated plainly, adult partial nudity (bare back, slip, shoulders, a motel bed), smoke, drink, pills | Explicit sex acts, genitals, sexual violence |
| Strong profanity, cruelty, threats; Helen genuinely frightening | Self-harm or suicide method detail |
| | **Any sexual or suggestive content involving Rose, Lily, Jace, or anyone who is or looks under 18. The sisters appear only through grief, menace, evidence and death.** |

### Family N: noir mask (portraits of the living, decided)
Replaces the v2 stipple portraits for in-world photos. Rule set, so the uncanny look reads as intended and not as a mistake:
1. Pure ink and paper only. No grey, no dither on the face.
2. One hard key light from the left. The shadow side of each face drops into black (how much varies per face; that is fine).
3. A thin, almost continuous paper rim on the shadow side of the head and shoulders.
4. Clothing is a solid black mass; only its hottest highlights (collar, bow, lapel) break through as ragged paper shapes. No added fold strokes (diagonal and vertical stroke versions were tried and rejected).
5. **Colour only in the irises.** The eye in shadow still shows its white and its colour. Every living person gets one iris colour: Rose red, Lily blue, Helen yellow, Dana orange, Pete green, Walter blue, Richard grey-blue.
6. Exception: the family photo (1984) is backlit; the children are pure silhouettes with no eyes and no colour.
7. Pairing with Family D: the dead are black silhouettes with only eyes; the living are black masks with only coloured eyes. In this game, the eyes are the only part of a person you can trust.

## 1. Global rules

**Look.** A 1999 amateur feel: soft film grain, slightly desaturated, cold daylight, tungsten lamps, no clean digital edges. The final composite goes through the game's retro shader (dither, scanlines, grain) at 480x360, so fine detail below about 2 px at that size is lost. Paint big shapes, strong light, readable silhouettes. Hotspot objects must read clearly at 480x360.

**Mood.** Quiet and cold. Rooms feel recently abandoned, not ruined: dust, closed shutters, one dead plant, clean rectangles where things were removed. No blood, no bodies, no figures, no faces. Ghosts and Jace are never drawn. Helen appears only as a seated silhouette or partial figure (hands, coat, back) in the study.

**Palette.** Dominant: grey-blue daylight, muted brown wood, institutional green and mustard for paper and fabrics. One warm accent per scene (lamp, brass, a yellow raincoat). Night scenes: deep blue-black with one tungsten pool. Red is reserved for the answering-machine light and the ON AIR sign.

**Technical spec.**
| Item | Value |
|---|---|
| View size in game | 960x720 (4:3) |
| Scene canvas per layer | 2112x1584 px (view at 2x, plus 10% margin for parallax travel) |
| Deliverable format | PNG with alpha, one file per layer, named `scn_<id>_<layer>.png` |
| Layers per scene | 3 to 5: `bg` (walls, window light), `mid` (furniture), `fg` (foreground frame, dark edge objects), `props` (clickable objects drawn separately where they change state) |
| Parallax | bg 0.0, mid 0.02, props 0.02, fg 0.05 of mouse offset; max shift about 24 px |
| Hotspot art | Each clickable object must be separable (its own layer or a clean mask) so hover outlines work |
| Overlays (done in engine, not painted) | dust motes, window light shafts, breath-fog on ghost moments, vignette, color grade for day/dusk/night |
| Close-ups | 1024x768 px, single layer, shown over the scene with a dim backdrop |
| Documents | Not illustrated. Typeset in code with a paper texture (see section 5) |

**Variants policy.** Prefer one painting + engine color grading. Paint a separate version only where marked **[repaint]**.

**Open item.** Art path (hand-drawn, commissioned, or any generation tool) and AI disclosure are undecided. This sheet is tool-neutral.

## 2. Scene sheets

Priority: **A** = needed for the vertical slice / Chapter 1, **B** = Chapters 2 to 3, **C** = Chapters 4 to 5.

### S01 Exterior: the approach (A)
- **Chapters:** 1 (arrival), 4 (path to garage and boathouse), 5 (dusk, headlights), epilogue.
- **View:** the house front from the gravel drive, late autumn, bare trees, grey sky, the lake a pale strip behind the house.
- **Layers:** bg (sky, lake, tree line) / mid (house front, shuttered windows, porch) / props (front door, welcome mat, mailbox) / fg (hanging branches, drive gravel edge).
- **Hotspots:** `door_front` (key, WELCOME mat: ch1 EXAMINE), `path_outbuildings` (leads to garage and boathouse, locked until Chapter 4), `window_study` (dark; lit in Chapter 5).
- **Variants:** day grey (ch1), **dusk with a headlight glow overlay** (ch5), **epilogue [repaint the porch only]**: bright flat daylight, Beth on the porch closing shutters (small figure, back turned).
- **Mood:** the dread is the hush. Nothing moves except branches.

### S02 Hall (A)
- **Chapters:** 1, 2 (console, phone), 4 (answering machine), recurring.
- **View:** the entry hall looking toward the stairs; doorway to the living room on one side, study door on the other.
- **Layers:** bg (wall, stairs, hall window) / mid (side table, console table, stairs) / props (answering machine, coat hooks with yellow raincoat and gray overcoat, family photograph, console drawer, rotary desk phone) / fg (door frame, coat shadow).
- **Hotspots:** `answering_machine` (ch1 flavor; ch4 P10), `coat_hooks`, `photo_family` (ch1: two girls on a dock and a boy apart), `stairs` (third step creaks; go to S04), `console_drawer` (ch2 P5, sticks; opens to bill), `phone_hall` (ch2: Pete Lund call), `door_living`, `door_study`.
- **Variants:** machine unplugged (ch1 to 3), **machine plugged in with a small red light [repaint props only]** (ch4), console drawer closed/open, day and night grade.
- **Details to include:** the clean circle on the wall behind the empty coat hook; a label "DO NOT ERASE. B." on the machine base (also shown as a close-up).

### S03 Living room and desk (A)
- **Chapters:** 1 (the desk scene lives here), 4 (R2 playback), 5 (broadcast edit at the desk).
- **View (room):** a shut-up living room, sheets over two chairs, a coffee table with a banker's box and a portable cassette deck.
- **Layers:** bg (walls, shuttered window) / mid (sofa, sheeted chairs) / props (coffee table, banker's box, deck, Dana's note) / fg (lamp edge, curtain).
- **Hotspots:** `coffee_table_desk` (opens the **desk scene**, the 2D UI already built in `godot/`), `door_hall`.
- **Variants:** day (ch1), night with one lamp lit (ch5 broadcast edit).
- **Desk scene:** a close-up of the table surface (deck, transcript, documents, board) is separate UI; the existing slice uses a plain background. Optional: a painted desk-surface texture, 1920x1080-equivalent at the slice's layout.

### S04 Upstairs landing (B)
- **Chapters:** 2, 4.
- **View:** a narrow landing with three doors; a strip of cold light under the bare door at the end.
- **Layers:** bg (wall, window at the stair top) / mid (three doors, a hall closet door) / props (paper sign on Lily's door, closet) / fg (banister).
- **Hotspots:** `door_lily` (sign **LILY: KNOCK**, opens after the player knocks, ch4), `door_rose` (the bare door at the end, ch2), `closet_hall` (holds the **window pole**, P3), `stairs_down`.
- **Variants:** day grey; a **cold-air overlay** (breath fog) near Rose's door in ch2.
- **Detail:** the paper sign is curled with age and taped at eye level.

### S05 Rose's room (B)
- **Chapters:** 2 (P3), reference in 3 and 4.
- **View:** a student's room, stripped bed, desk under a window that looks over the dock and boathouse.
- **Layers:** bg (wall, window with lake view) / mid (bed, desk, shelf) / props (cork board, wall calendar, desk drawer, closet door, window) / fg (door edge).
- **Hotspots:** `corkboard` (J-214 syllabus, "Monday"), `calendar` (Oct 18 circled red, Oct 23 star, Oct 25 pencil "hide it"), `desk_drawer` (TAPES arrow label tag; brass key), `closet` (locked until the brass key; opens to hatch and string), `window` (dock and boathouse in view), `shelf_rectangle` (dust-free rectangle).
- **Variants:** closet closed/open **[repaint props]**; hatch lowered by the pole **[repaint props]**; day grey.
- **Detail:** drawers look searched and put back wrong; a Polaroid of a mixing board on the cork board.

### S06 Attic (B)
- **Chapters:** 2 (P3 payoff).
- **View:** under the roof, lit by one small dormer window and the hatch opening below the player.
- **Layers:** bg (rafters, dormer) / mid (stored furniture) / props (cedar chest, hat box, round sewing tin) / fg (hatch edge, cobwebs).
- **Hotspots:** `chest_cedar` (decoy: baby clothes), `hatbox` (decoy: veteran's cap), `tin_sewing` (initials **A.M.** scratched into the lid: recorder, tape, rubber band, index card).
- **Variants:** tin closed/open **[repaint props]**.

### S07 Lily's room (C)
- **Chapters:** 4.
- **View:** a neat room, window onto the lake, sketchbook shelf, Walkman on the nightstand.
- **Layers:** bg (wall, window) / mid (bed, shelf) / props (sketchbooks, Walkman, door sign inside) / fg (curtain).
- **Hotspots:** `sketchbooks` (Oct 19 sketch of a car with a crumpled front end: **close-up C09**), `walkman` (tape **LILY: SUMMER MIX**; starts the Walkman audio, ch4), `window` (lake and dock), `door_exit`.
- **Variants:** day grey only. Cold-air overlay while the Walkman plays.
- **Mood:** the warmest room in the house in feeling, still cold in temperature.

### S08 Study (B, with night variant in C)
- **Chapters:** 3 (day), 5 (opened drawer in morning, interview at night).
- **View:** the warmest room (east window), heavy oak desk, typewriter under a cloth, filing cabinet, Richard's chair.
- **Layers:** bg (wall, east window) / mid (desk, cabinet, chair) / props (Royal typewriter, cabinet drawers MEDICAL TAXES HOUSE, locked desk drawer, calendar October 1991) / fg (lampshade, door frame).
- **Hotspots:** `typewriter` (P7), `cabinet_medical` (ch3: ROSE folder with genuine letter and clipping), `drawer_locked` (opens in ch5 with the brass key), `calendar_study`, `chair_richard`.
- **Variants:** **day (ch3) [repaint]**; **night with one desk lamp [repaint lighting layer]** for the interview, including **Helen seated in Richard's chair as a back/silhouette overlay (not a face)**; drawer open (ch5 morning) **[repaint props]**.
- **Detail:** the typewriter cloth lifted for P7; the east window light is the brightest thing in the game.

### S09 Garage (C)
- **Chapters:** 4 (P9, decoy).
- **View:** empty concrete bay with an oil stain, a tool rack.
- **Layers:** bg (wall, door gap light) / mid (tool rack, workbench) / props (spare key ring on a hook) / fg (door edge).
- **Hotspots:** `keyring_spare` (decoy), `stain_floor`, `tools`.
- **Variants:** none. *(First cut if behind.)*

### S10 Boathouse and dock (C)
- **Chapters:** 4 (P9, R2, P8), 5 (mood), the sisters' death is **never shown**.
- **Interior view:** two slips, one empty, one with an upturned rowboat, a bench, a wall phone, a hook by the door.
- **Layers:** bg (rafters, water glints through slats) / mid (slips, bench) / props (canvas jacket on the hook, tackle box, almanac page pinned high, wall phone) / fg (rope coils, door frame).
- **Hotspots:** `jacket_jace` (pockets: key ring with brass key, car keys, bus stub; **close-up C06**), `tacklebox` (bottom compartment **ROSE: DON'T TOUCH**, micro-cassette **Oct 18**; **close-up C07**), `almanac_beam` (needs the bench; P9), `phone_boathouse` (frayed cord), `door_dock`.
- **Dock view (night, one shot):** the dock under a moon, empty water, the boathouse wall. Used as a background for the timeline moment in P8 and for the final cut; no figures. **[repaint]** day and **night** versions.
- **Variants:** day grey (default), dock night; jacket hook empty after pickup **[repaint props]**.
- **Mood:** the coldest, wettest place. The water must look still and ordinary.

### S11 Kitchen drawer (B) (a vignette, not a full scene)
- **Chapters:** 3 (P7 extra find).
- **View:** a single drawer pulled open, kitchen light, utensils.
- **Hotspots:** `receipt_copy` (Mill Street Copy receipt, Oct 24, 4:12 PM).
- **One layer plus a clean drawer-open prop.** No full kitchen is needed.

## 3. Close-ups (single images, 1024x768)

| ID | Subject | From | Notes |
|---|---|---|---|
| C01 | Brass key in the front door, WELCOME mat | S01 | Cold, close |
| C02 | Answering machine with the label "DO NOT ERASE. B." | S02 | Cord coiled; second version with red light for ch4 |
| C03 | Family photograph: two girls with fishing rods, a boy apart | S02 | The boy is turned away, face not readable |
| C04 | Coat hooks: yellow raincoat, gray overcoat, empty hook and clean circle | S02 | |
| C05 | Wall calendar, October 1991 | S05 | Red circle on 18, star on 23, pencil "hide it" on 25 |
| C06 | Jace's jacket pockets: key ring, car keys, folded bus stub | S10 | Brass key clearly readable |
| C07 | Tackle box compartment with micro-cassette labeled "Oct 18" | S10 | Under a rubber worm |
| C08 | Sewing tin open: silver micro-cassette recorder, rubber band, index card | S06 | |
| C09 | Lily's Oct 19 sketch: a car by the boathouse, crumpled front, one dark headlight | S07 | Pencil, in her hand; note "Jace's car? Ask him." |
| C10 | Walkman with cassette "LILY: SUMMER MIX" | S07 | |
| C11 | Cassette deck, banker's box, Dana's note | S03 | Matches the slice |
| C12 | Typewriter under a lifted cloth, sheet in the roller | S08 | Close enough for the P7 magnifier (see section 5) |
| C13 | Cassettes: TAPE 1 (Oct '96), TAPE 2: OKAFOR (Apr '97), R3, R2, Walkman | UI | One shared sprite sheet of five labeled cassettes |
| C14 | Opened study drawer: receipts, letter opener, clipping, ribbon envelope | S08 | |
| C15 | Ticket stub detail | S10 | Redundant with document d_bus_stub; build only if time |

## 4. Priority and schedule

| Tier | Scenes | Close-ups | Counts |
|---|---|---|---|
| **A (slice, Ch1)** | S01, S02, S03 | C01–C04, C11, C13 | 3 scenes x 4 layers, 6 close-ups |
| **B (Ch2–3)** | S04, S05, S06, S08 (day), S11 | C05, C08, C12 | 5 scenes, 3 close-ups |
| **C (Ch4–5)** | S07, S09, S10 (+ dock night), S08 night, S01 dusk/epilogue | C06, C07, C09, C10, C14 | 4 scenes plus repaint variants, 5 close-ups |

Totals: 11 scenes (about 40 to 45 layers), about 13 to 15 close-ups, about 10 repainted variants (mostly props or lighting layers).

**Cut first if behind:** S09 garage (use a text-only decoy), S11 (make it a close-up only), C15, the S01 epilogue repaint, the dock night repaint.

## 5. Documents (typeset in code, not illustrated)

Fifteen paper documents are set in code with a paper texture, fonts, and stamps. They need a small **texture kit**, not scene art:
- 3 paper textures: newsprint (clippings), typewritten bond (forged and genuine letters), thermal/receipt paper.
- Fonts: a typewriter face, a newspaper serif, a handwriting face (Rose, Lily, Dana's note).
- Stamps and overlays: photocopy border (the forgery tell), coffee ring, fold lines, rubber band shadow.
- The ids and fields are listed in `script/06_appendix.md` section B.

For P7 the typewriter magnifier needs two samples (the forged record and the player's test sheet) with the worn **e**, jumping **r**, and broken **g**. Generate those from a real typewriter-style font with the three defects added in code, so they match exactly.

## 6. Audio-visual pairs (so scenes support the sound)

- Each scene has a room-tone loop (list in `script/06_appendix.md` section A). Paint with the sound in mind: the hall has a ticking clock, the study has a radiator, the boathouse has water.
- Ghost fragments trigger an engine overlay: breath fog and a faint chromatic edge. Do **not** paint apparitions into any scene.

## 7. Questions for you

1. **Who draws?** Hand-drawn by you, commissioned, or generated. This sets timeline and credits.
2. **Time budget.** About 40 to 45 layers and 15 close-ups is the main schedule risk. Weekly hours and release window are still open.
3. **Style reference.** Pick one: (a) soft painted gouache with film grain, (b) pencil and wash illustrations, (c) photo-collage (photographed rooms, painted over). Option (c) is the cheapest and fits the 1990s tape/photocopy feel, but needs access to real rooms.

## Family H: haunt (mood references, `art/refs/mood/`)

Second visual register, used only where the tapes break through: voice/glitch moments, nightmares, the drowning, and endings. Rooms and documents stay in the plain noir register.

| Reference | What we take | Use |
|---|---|---|
| blinds_stripes_figure, blinds_hand_peek | Form drawn only by stripe light bending over the body; black ground | Helen (adult, clothed) in her room; the listener's hand at the blinds |
| contour_lines_figure (Finlay) | A blank figure carved out of concentric contour lines, two dot eyes | "The voice in the tape": an absent presence |
| face_rising_water | Threshold photo face, mouth a black hole, broken black water | Drowning card / full-truth ending |
| girl_on_tiles, crowd_bodies_lineart | Bodies laid out on a tilted floor, spot-black tiles; aftermath, not violence | Reeds-at-dawn aftermath, Walter in the ditch (wide shot only) |
| hands_grabbing | Many hands reaching from the dark | ONLY as silencing: hands over mouth/eyes/ears, on clothes or shoulders. Never on chest, hips or legs; never on Rose, Lily or anyone under 18 or reading as under 18 |
| mask_scream, roaches_face, decayed_head, grotesque_face_closeup, anatomy_xray_girl | Body horror in hatch and stipple | DECIDED (a+b): allowed for the dead (drowned sisters as aftermath, Walter, Frank Hale) AND in nightmares / voice-glitch moments. Still: no sexualisation, no nudity, no lingering wound close-ups for their own sake |

Rules: one accent colour as everywhere; no sexualisation; body horror is never mixed with nudity.

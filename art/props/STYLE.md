# Props / objects: style note (v2)

References: `art/refs/objects/`. Generator: `art/props/stencil.py` (engine) and `art/props/props_v2.py` (geometry).
Outputs: `art/props/v2/<name>.png` (transparent) and `<name>_paper.png` (paper preview). Contact sheet: `art/props/contact_v2.png`.
The v1 prototype (`photocopy.py`, `prop_*.png`, `contact.png`) is kept for comparison only.

## Two treatments

**P1, stencil black (default).** Screenprint look: keys_stencil, knives_warhol, handset_hanging, phone_rotary, vinyl_record, screw_stencil.
- The object is a solid black mass. Only a few hard-edged paper shapes describe the form: specular streaks, rim lines, the lit plane of a white part.
- Parts that overlap are separated by a thin paper gap behind the nearer edge, as in the keys reference.
- Metal and chrome are black with sharp white streaks (strip-light reflections). They are never paper-white with a grey outline: that is the v1 failure where chrome vanished into the paper.
- White materials (labels, paper, beige plastic, dial cards) are paper. They go black only on the shadow side and keep a black keyline.
- Edges are torn and dry: noise-displaced threshold, dry-brush streaks running along the form, pinholes in the black, a few specks. No grey, no gradients.
- An optional narrow stipple band can carry a mid-tone on large lit planes (tools_stipple). Use it sparingly, as on the phone's top.

**P2, pen and hatch.** For objects seen in lit or paper contexts (desk-lamp close-ups, documents, the notebook): radio_pen_hatch, sketch_sheet_pen.
- Confident contour lines, heavier on the silhouette. Hatching follows the form (local object axes), with cross-hatch in the shadows only.
- Solid black is kept for the deepest pockets. Most of the object stays paper.

bootprint (smeared evidence print) and the car brush sketches set tone only: gestural confidence and one wash of colour. They are not a prop treatment.

## Rules
- Two tones: ink `#0d0c0b` and paper `#f3efe3` (same as `art/cards/cardlib.py` INK/PAPER).
- **At most one accent colour per object, and only when it carries story weight.** Current uses:
  - amber `#c47018`: the prescription vial (planted bottle)
  - red `#c8141e`: the push pin (evidence board) and the answering machine's message light
  Accent replaces the mid-tone only. Highlights stay paper and the deepest shadow stays ink.
- The object fills 70–85% of the frame (the generator autoframes at 80%). The long side is 1024 px.
- Deliver a transparent-background PNG plus a `_paper.png` preview on paper grain.
- No brand logos or real trademarks. Labels use invented or generic text only (e.g. "MILL ST. PHARMACY", "KENTUCKY STRAIGHT BOURBON"). Never name a real maker.
- Thumbnail test: the object must read instantly at 128 px. If it doesn't, simplify the pose before adding detail.
- One light from the upper left plus a back rim light, the same for every prop so a set reads as one print run.

## Adding a prop
Write an SDF plus material function in `props_v2.py` and register it with `@prop("name")`. Then run
`python3 -I art/props/props_v2.py name` and rebuild the sheet with `--contact`.
Material keys: `alb`, `kind` (0 matte / 1 metal), `acc`, `mark` (printed ink/paper), `gloss`, `shine`, `front`.
Use `style="P2"` in the returned dict for pen-hatch.

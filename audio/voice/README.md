# Whisper-babble voices

Unintelligible, English-sounding speech that sits between a whisper and a low murmur. Made entirely in code (noise and faint vocal-cord pulses through vowel filters), so there is nothing to license.

- `babble.py`: generator. `python3 -I babble.py` rebuilds `demo/` and `bank/`.
- `demo/ALL_listen.wav`: every character in a row (producer M, Rose F, Pete M, Lily F, Dana F, Okafor F, Helen F).
- `bank/<who>_00..15.wav`: 16 single syllables per character.

## The dial that matters
`PRESET[who]["v"]` (voicing): 0.0 = pure whisper, 1.0 = soft voice. 0.15 to 0.35 is the "between whisper and speaking quietly" zone. Lily is lowest (0.16), Helen highest (0.36).
Other dials: `f0` (pitch), `fs` (vocal-tract size: higher = smaller, younger), `rate` (syllables per second), `breath` (air noise), `rasp` (gravel, Pete).

## Two ways to use it in Godot
1. **Pre-rendered per line (recommended).** A build script reads the dialogue table, calls `babble.line(who, text)` for each line and writes `voice/<line_id>.ogg`. Same text always gives the same sound (seeded by the text), the length follows the word count, and pauses follow the punctuation. Godot plays the file when the line starts and stops it when the player skips.
2. **Syllable bank (fallback, smaller).** While the text types out, play a random syllable from the bank every 2 to 3 letters, with `pitch_scale` randomised by ±4 %. Cheaper, but sounds more like a "talking blip" than speech.

```gdscript
# option 2, inside the typewriter loop
var bank: Array[AudioStream] = []   # preload bank/<who>_*.wav
var letters := 0
func _on_letter_typed(ch: String) -> void:
    if ch == " " or ch in ".,!?": return
    letters += 1
    if letters % 3 == 0:
        $Voice.stream = bank.pick_random()
        $Voice.pitch_scale = randf_range(0.96, 1.04)
        $Voice.play()
```

## Speed and bleeps (v2)
- `SPEED` (top of `babble.py`) is the global tempo; 2.15 = about twice the first v2 demo.
- Swears marked `[censor]...[/censor]` in the dialogue text are replaced by a 1 kHz broadcast bleep covering the whole word (`BLEEP_HZ`, `BLEEP_LV`). The same markup drives the subtitle mosaic/glitch effect in Godot (`godot/scripts/fx/censor_effect.gd`).

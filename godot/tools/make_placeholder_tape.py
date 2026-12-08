#!/usr/bin/env python3
"""Generate a PLACEHOLDER tape (speech-like bursts, hiss, a creak, a click and water).

It reads cue timings from data/slice01.json so the audio lines up with the subtitles.
Replace audio/dana_tape_01.wav with real recordings later; the game does not change.

Usage: python3 tools/make_placeholder_tape.py
"""
import json
import math
import random
import wave
from array import array
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "slice01.json"
OUT = ROOT / "audio" / "dana_tape_01.wav"
RATE = 8000
LENGTH_S = 150
random.seed(1991)


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    cues = [(c["start"], c["end"]) for c in data["audio"]["cues"]]
    creak = next(h["time"] for h in data["audio"]["hidden_sounds"] if h.get("known"))
    hidden = next(h["time"] for h in data["audio"]["hidden_sounds"] if not h.get("known"))

    n = RATE * LENGTH_S
    samples = array("h", [0] * n)
    water_state = 0.0

    for i in range(n):
        t = i / RATE
        value = random.gauss(0.0, 0.012)  # tape hiss

        # speech-like bursts inside cue ranges
        for start, end in cues:
            if start <= t < end:
                syllable = max(0.0, math.sin(2 * math.pi * 3.6 * (t - start))) ** 2
                pitch = 120 + 25 * math.sin(2 * math.pi * 0.7 * t)
                voiced = (
                    math.sin(2 * math.pi * pitch * t)
                    + 0.5 * math.sin(2 * math.pi * pitch * 2 * t)
                    + 0.3 * math.sin(2 * math.pi * pitch * 3 * t)
                )
                value += 0.16 * syllable * voiced + 0.02 * syllable * random.gauss(0, 1)
                break

        # decoy: door creak (frequency sweep)
        if creak <= t < creak + 0.7:
            k = (t - creak) / 0.7
            freq = 220 - 120 * k
            value += 0.18 * math.sin(2 * math.pi * freq * t) * (1 - k) + 0.05 * random.gauss(0, 1)

        # hidden: a small click, then water
        if hidden - 0.05 <= t < hidden - 0.047:
            value += 0.9
        if hidden <= t < hidden + 2.0:
            k = (t - hidden) / 2.0
            water_state = 0.92 * water_state + 0.08 * random.gauss(0, 1)
            value += 0.5 * water_state * (1 - k) * (0.6 + 0.4 * math.sin(2 * math.pi * 3 * t))

        samples[i] = int(max(-1.0, min(1.0, value)) * 30000)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(samples.tobytes())
    print(f"wrote {OUT} ({LENGTH_S}s, {RATE} Hz)")


if __name__ == "__main__":
    main()

"""Glitch sting, analog: a tape catching in the capstan rather than a chiptune burst.
A short pitch dive (the tape slowing), magnetic dropout crackle and a breath of band-limited hiss."""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from make_audio import SR, t, noise, lpf, hpf, bpf, norm, reverb, save, env, click, OUT

def glitch(seed=7):
    r = np.random.default_rng(seed)
    d = 0.6; n = int(d * SR); x = np.zeros(n); tt = t(d)
    # tape drag: a low hum whose pitch sags, soft harmonics only (no square edges)
    f = 220 * np.exp(-tt * 2.6) + 55
    ph = 2 * math.pi * np.cumsum(f) / SR
    drag = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) * np.exp(-tt / 0.28) * 0.6
    x += drag
    # dropouts: the signal stutters on and off in a few uneven gates
    gate = np.ones(n)
    for _ in range(5):
        a = int(r.uniform(0.05, 0.5) * SR); b = a + int(r.uniform(0.01, 0.035) * SR)
        gate[a:b] = 0.08
    gate = lpf(gate, 120)
    x *= gate
    # magnetic crackle: soft clicks through a low-pass
    for _ in range(9):
        c = click(r.uniform(0.004, 0.012), r.uniform(1200, 2600), r.uniform(0.2, 0.6), int(r.integers(1000)))
        i = int(r.uniform(0.0, 0.55) * SR); j = min(n, i + len(c)); x[i:j] += lpf(c, 3000)[: j - i]
    # a breath of hiss, banded like a cassette
    x += bpf(noise(d, seed + 1), 2200, 1.2) * np.exp(-tt / 0.18) * 0.25
    x = lpf(x, 5200)
    x = reverb(x, 0.35, 0.18)
    x *= env(len(x), 0.004, 0.12)
    return norm(x, 0.55)

if __name__ == "__main__":
    save(os.path.join(OUT, "sfx", "glitch.wav"), glitch())
    print("glitch.wav")

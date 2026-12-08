"""Title-screen ghost sting, built from virtual_vibes 'digital error sfx' (audio_src/).
Mixed into the scene rather than dropped on top: the piercing top is shelved off, the tape wobbles a little,
a low thump marks the moment the lamp dies, and a short room tail lets it sit in the rain.
Writes audio/sfx/title_glitch.ogg (the ghost sting), title_flicker.ogg (the lamp cutting out)
and title_leave.ogg (the lamp going out for good when a game starts), all stereo."""
import os, sys, math, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from make_audio import lpf, hpf, ROOT

SRC = os.path.join(ROOT, "..", "audio_src", "virtual_vibes-digital-error-sfx-400943.mp3")
SR = 44100

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
SRCX = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)

def shelf(ch):
    # keep the digital bite, lose the needle: everything above ~5.5 kHz about 7 dB down, nothing under 90 Hz
    hi = hpf(ch, 5500)
    return hpf(ch - hi * 0.55, 90)

def make(name, start, end, fade_from, thump=0.55, room=0.6, peak=0.85):
    x = SRCX[int(start * SR): int(end * SR)]
    n = len(x); tt = np.arange(n) / SR
    # tape wow: a slow wobble in playback speed (fractional delay of a few ms)
    d = 0.0035 * SR * (0.5 + 0.5 * np.sin(2 * math.pi * 0.9 * tt)) + 0.0012 * SR * np.sin(2 * math.pi * 6.3 * tt)
    idx = np.clip(np.arange(n) - d, 0, n - 1)
    y = np.stack([np.interp(idx, np.arange(n), shelf(x[:, c])) for c in range(2)], 1)
    # envelope: in fast, the tail eased down so it hands back to the rain
    env = np.ones(n)
    a = int(0.004 * SR); env[:a] = np.linspace(0, 1, a)
    f0 = int(fade_from * SR); env[f0:] = np.linspace(1, 0, n - f0) ** 1.6
    y *= env[:, None]
    # the lamp dying: a low thump under the first stutter
    th = np.sin(2 * math.pi * 46 * tt) * np.exp(-tt / 0.35) + lpf(np.random.default_rng(5).standard_normal(n), 180) * np.exp(-tt / 0.18) * 0.5
    y += (th * thump)[:, None]
    # a small room: two early reflections and a short diffuse tail
    L = int(1.2 * SR); ir_t = np.arange(L) / SR
    tail = np.random.default_rng(9).standard_normal((L, 2)) * np.exp(-ir_t / 0.25)[:, None] * 0.018
    tail[int(0.031 * SR), 0] += 0.35; tail[int(0.047 * SR), 1] += 0.35
    out = np.zeros((n + L, 2))
    for c in range(2):
        wet = np.fft.irfft(np.fft.rfft(y[:, c], n + L) * np.fft.rfft(tail[:, c], n + L), n + L)
        out[:n, c] += y[:, c]
        out[:, c] += lpf(wet, 4000) * room
    out /= np.abs(out).max() + 1e-9
    out *= peak
    path = os.path.join(ROOT, "audio", "sfx", name + ".ogg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "6", path],
                   input=out.astype(np.float32).tobytes(), check=True)
    print("wrote", path, "%.2f s" % (len(out) / SR))

make("title_glitch", 0.0, 3.55, 2.4)                       # stutter, held burst, crackle: the ghost in the water
make("title_flicker", 0.0, 0.62, 0.42, thump=0.45, room=0.7) # just the stutter: the lamp cutting out
make("title_leave", 0.80, 1.45, 0.25, thump=0.7, room=0.8)   # one burst and a thump: the lamp going out for good

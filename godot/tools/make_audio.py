# Renders every voice line, both tapes, ambience loops and sound effects for the playable build.
# All procedural (numpy). Run from godot/:  python3 -I tools/make_audio.py [--voices] [--sfx] [--tapes]
import sys, os, json, zlib, math, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "..", "audio", "voice"))
import babble
SR = babble.SR
OUT = os.path.join(ROOT, "audio")
rng0 = np.random.default_rng(7)

def save(path, s, sr=SR):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    a = (np.clip(s, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.tobytes())

def t(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.005, r=0.05):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, min(na, n)); e[-min(nr, n):] *= np.linspace(1, 0, min(nr, n)); return e
def noise(d, seed=None):
    r = np.random.default_rng(seed) if seed is not None else rng0
    return r.standard_normal(int(d * SR))
def lp(x, fc):  # one-pole low-pass
    a = math.exp(-2 * math.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def lpf(x, fc):  # fast FFT brickwall-ish low-pass with soft edge
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / fc) ** 4); return np.fft.irfft(X, len(x))
def hpf(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= (f / fc) ** 4 / (1 + (f / fc) ** 4); return np.fft.irfft(X, len(x))
def bpf(x, fc, q=4):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (q * (f / fc - fc / np.maximum(f, 1))) ** 2); return np.fft.irfft(X, len(x))
def mix(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n)
    for x in xs: o[: len(x)] += x
    return o
def norm(x, peak=0.8): return x / (np.abs(x).max() + 1e-9) * peak
def reverb(x, dec=0.5, wet=0.35, seed=3):
    L = int(dec * SR * 2); ir = np.random.default_rng(seed).standard_normal(L) * np.exp(-np.arange(L) / (dec * SR / 3))
    ir = lpf(ir, 3500); y = np.convolve(x, ir)[: len(x) + L // 2] * 0.02
    out = np.zeros(len(y)); out[: len(x)] += x * (1 - wet); out += y * wet / (np.abs(y).max() + 1e-9) * np.abs(x).max()
    return out
def loopify(x, fade=0.5):  # crossfade end into start for seamless loop
    n = int(fade * SR); y = x[:-n].copy(); y[:n] = y[:n] * np.linspace(0, 1, n) + x[-n:] * np.linspace(1, 0, n); return y
def place(buf, x, at):
    i = int(at * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i]

# ------------------------------------------------------------------ voices
VOICE_MAP = {"narr": "producer", "producer": "producer", "dana": "dana", "rose": "rose", "rose_ghost": "rose", "helen_muffled": "helen", "helen": "helen", "pete": "pete",
             "lily_ghost": "lily", "lily": "lily", "jace": "producer", "okafor": "okafor", "depot": "okafor", "richard": "pete", "machine": "dana", "june": "dana", "beth": "okafor"}
def render_voice(who, text):
    base = VOICE_MAP[who]
    s = babble.line(base, text)
    if who == "helen_muffled":           # through a door, onto a micro-cassette
        s = lpf(s, 900) * 1.6; s = reverb(s, 0.35, 0.3)
    if who in ("rose_ghost", "lily_ghost"):              # from inside empty tape: hiss-wrapped, slow shimmer, room that isn't there
        tt = np.arange(len(s)) / SR
        s = s * (0.75 + 0.25 * np.sin(2 * math.pi * 0.7 * tt))
        s = reverb(s, 1.2, 0.5, seed=11)
        s = s + hpf(noise(len(s) / SR + 0.01, 5), 3000)[:len(s)] * 0.025
    if who in ("pete", "richard", "depot", "june", "machine", "beth"):                    # long-distance line: telephone band, a slow wow, a little line noise
        tt = np.arange(len(s)) / SR
        s = hpf(lpf(s, 3200), 320) * 1.8
        s = s * (0.85 + 0.15 * np.sin(2 * math.pi * 0.45 * tt))
        s = s + bpf(noise(len(s) / SR + 0.01, 21), 1200, 0.7)[:len(s)] * 0.012
    if who in ("rose", "jace"):                 # whispering into a micro-cassette held to a door
        s = bpf(s, 1500, 0.8) * 1.2 + hpf(noise(len(s) / SR + 0.01, 9), 2500)[:len(s)] * 0.02
    return norm(s, 0.75).astype(np.float32)

def collect_lines(game):
    lines = []; seen = set()
    def add(who, en):
        if who in ("look",) or who not in VOICE_MAP or not en: return
        if (who, en) in seen: return
        seen.add((who, en)); lines.append((who, en))
    def walk(o):
        if isinstance(o, dict):
            if "who" in o and "en" in o and isinstance(o["en"], str): add(o["who"], o["en"])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for k in ("rooms", "sequences", "tapes", "bills", "calls", "links", "timelines", "interview", "broadcast", "puzzles", "dream"):
        walk(game.get(k, {}))
    for c in game.get("calls", {}).values():   # the producer asks each question out loud
        for o in c["options"]: add("narr", o["en"])
        add("narr", c["hangup_en"])
    return lines

def do_voices():
    game = json.load(open(os.path.join(ROOT, "data", "game.json")))
    idx = {}
    for who, en in collect_lines(game):
        key = f"{who}|{en}"; fn = "v_%08x.wav" % zlib.crc32(key.encode())
        p = os.path.join(OUT, "voice", fn)
        if not os.path.exists(p):
            s = render_voice(who, en); save(p, s)
        with wave.open(p) as w: d = w.getnframes() / w.getframerate()
        idx[key] = {"file": "res://audio/voice/" + fn, "dur": round(d, 3)}
        print(f"{d:5.2f}s {who}: {en[:50]}")
    json.dump(idx, open(os.path.join(ROOT, "data", "voice_index.json"), "w"), ensure_ascii=False, indent=0)

# ------------------------------------------------------------------ sfx
def click(d=0.03, f=2500, lvl=1.0, seed=1):
    x = noise(d, seed) * np.exp(-t(d) / 0.004); return bpf(x, f, 1.5) * lvl
def thud(f=70, d=0.35, lvl=1.0):
    tt = t(d); return np.sin(2 * math.pi * f * tt * (1 - 0.3 * tt)) * np.exp(-tt / 0.08) * lvl + lpf(noise(d, 2), 300) * np.exp(-tt / 0.03) * 0.5 * lvl
def creak(d=0.9, f0=180, seed=4):
    tt = t(d); r = np.random.default_rng(seed)
    f = f0 * (1 + 0.35 * np.sin(2 * math.pi * 0.9 * tt) + 0.05 * r.standard_normal(len(tt)).cumsum() / 300)
    ph = np.cumsum(f) / SR; pulses = (np.sin(2 * math.pi * ph) > 0.97).astype(float)
    x = bpf(pulses * 2 + noise(d, seed) * 0.05, 900, 1.2) + bpf(pulses, 2300, 3) * 0.6
    return x * env(len(tt), 0.05, 0.25)
_LAKE = None
def _lake():
    """Recorded water (lib/freesound_community-sea-wave-34088), low-passed to a lake's size. Cached."""
    global _LAKE
    if _LAKE is None:
        import subprocess
        src = os.path.join(ROOT, "audio", "lib", "freesound_community-sea-wave-34088.mp3")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        _LAKE = np.frombuffer(raw, np.float32).astype(float)
    return _LAKE
def water(d=1.2, seed=6):
    """Water lapping at a dock: grains of a real water recording, each shaped like a small slap and
    banded to a different size of wave, over a low wash. No tones, so nothing chirps."""
    lake = _lake(); r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n)
    def grain(length):
        i = int(r.uniform(0.5, len(lake) / SR - length - 0.5) * SR); return lake[i:i + int(length * SR)].copy()
    wash = grain(d); wash = hpf(lpf(wash, 900), 90); wash /= np.abs(wash).max() + 1e-9
    x += wash * 0.35
    t0 = r.uniform(0.0, 0.08)
    while t0 < d - 0.15:
        L = r.uniform(0.18, 0.42); g = grain(L); m = len(g); gt = np.arange(m) / SR
        fc = r.uniform(500, 1300)
        g = bpf(g, fc, 0.9); g /= np.abs(g).max() + 1e-9
        g *= np.minimum(1, gt / 0.012) * np.exp(-gt / (L * 0.35))
        place(x, g * r.uniform(0.45, 0.9), t0)
        t0 += r.uniform(0.22, 0.5)
    x = lpf(x, 2600)
    return x / (np.abs(x).max() + 1e-9) * 0.6 * env(n, 0.03, 0.35)
def steps(n=4, gap=0.42, wood=True, seed=8):
    out = np.zeros(int((n * gap + 0.4) * SR)); r = np.random.default_rng(seed)
    for i in range(n):
        s = mix(thud(r.uniform(85, 110), 0.25, 0.7), click(0.02, 1800, 0.25, seed + i))
        place(out, s, i * gap + r.uniform(-0.03, 0.03))
    return out
def tone_hum(d, f=60):
    tt = t(d); return (np.sin(2 * math.pi * f * tt) + 0.4 * np.sin(2 * math.pi * 2 * f * tt) + 0.2 * np.sin(2 * math.pi * 3 * f * tt))
def wind(d, seed=12, lvl=1.0):
    n = noise(d, seed); tt = t(d)
    g = 0.55 + 0.45 * np.sin(2 * math.pi * 0.07 * tt + 1) * np.sin(2 * math.pi * 0.13 * tt)
    a = bpf(n, 420, 1.5) * g + bpf(noise(d, seed + 1), 900, 3) * (g ** 3) * 0.6
    return a * lvl
def rain(d, seed=20):
    x = hpf(noise(d, seed), 1500) * 0.25; r = np.random.default_rng(seed)
    for _ in range(int(d * 60)):
        place(x, click(0.015, r.uniform(2000, 6000), r.uniform(0.1, 0.5), int(r.integers(1e6))), r.uniform(0, d - 0.03))
    return x + lpf(noise(d, seed + 3), 300) * 0.3
def clock_ticks(d, period=1.0):
    x = np.zeros(int(d * SR))
    for i in range(int(d / period)): place(x, click(0.02, 3200 if i % 2 else 2600, 0.35, 30 + i % 2), i * period + 0.2)
    return x

def do_sfx():
    S = os.path.join(OUT, "sfx"); A = os.path.join(OUT, "amb")
    D = 24.0
    save(f"{A}/rain.wav", norm(loopify(rain(D + .5) + wind(D + .5, lvl=0.8)), 0.5))
    save(f"{A}/house.wav", norm(loopify(wind(D + .5, 14, 0.25) + clock_ticks(D + .5) + tone_hum(D + .5) * 0.02), 0.35))
    up = wind(D + .5, 16, 0.3); r = np.random.default_rng(3)
    for k in range(5): place(up, creak(r.uniform(0.6, 1.2), r.uniform(120, 220), k) * 0.25, r.uniform(1, D - 2))
    save(f"{A}/house_upstairs.wav", norm(loopify(up + tone_hum(D + .5, 50) * 0.015), 0.35))
    at = wind(D + .5, 18, 0.7)
    for k in range(7): place(at, creak(r.uniform(0.5, 1.5), r.uniform(90, 160), 40 + k) * 0.35, r.uniform(1, D - 2))
    save(f"{A}/attic.wav", norm(loopify(at), 0.4))
    save(f"{A}/wind.wav", norm(loopify(wind(D + .5, 22)), 0.45))
    tt = t(D + .5); motor = np.sin(2 * math.pi * 47 * tt) * 0.4 + bpf(noise(D + .5, 50), 2500, 2) * 0.05
    save(f"{A}/motor.wav", norm(loopify(motor), 0.12))
    save(f"{A}/hiss.wav", norm(loopify(hpf(noise(D + .5, 51), 1800)), 0.5))
    # one-shots
    sh = {}
    sh["key_lock"] = np.concatenate([click(.03, 3000, .6, 1), np.zeros(int(.18 * SR)), mix(click(.04, 2200, 1, 2), thud(220, .12, .3))])
    d0 = creak(1.1, 140, 5) * 0.8; place(d0, thud(70, .4, .6), 0.95); sh["door_open"] = d0
    sh["creak"] = creak(0.8, 200, 9)
    lk = np.zeros(int(.6 * SR))
    for k in range(4): place(lk, mix(click(.03, 1800, .8, 60 + k), thud(160, .06, .3)), k * 0.09)
    sh["locked"] = lk
    dr = lpf(noise(.5, 70), 900) * env(int(.5 * SR), .02, .2) * 0.8; place(dr, thud(120, .2, .6), .45); sh["drawer"] = dr
    ds = lpf(noise(.25, 71), 700) * 0.8; ds = np.concatenate([ds, thud(140, .15, .7)]); sh["drawer_stuck"] = ds
    kn = np.zeros(int(1.0 * SR))
    for k, tm in enumerate([0, .22, .6]): place(kn, mix(thud(180, .18, 1), click(.02, 1400, .4, 80 + k)), tm)
    sh["knock"] = kn
    sh["stairs"] = steps(6, 0.34)
    sh["footsteps"] = steps(4, 0.45)
    lad = steps(5, 0.3); place(lad, creak(.6, 260, 12) * .5, .2); sh["ladder"] = lad
    ht = creak(.7, 160, 13); place(ht, thud(60, .5, 1.0), .6); place(ht, lpf(noise(1.2, 90), 600) * .3 * env(int(1.2 * SR), .3, .6), .7); sh["hatch"] = ht
    sh["chest"] = np.concatenate([creak(.7, 120, 14) * .7, thud(90, .3, .8)])
    sh["box"] = lpf(noise(.4, 91), 1500) * env(int(.4 * SR), .01, .3) * .6
    tn = np.zeros(int(.9 * SR)); tt2 = t(.6)
    ring = sum(np.sin(2 * math.pi * f * tt2) * np.exp(-tt2 / 0.15) * a for f, a in [(1830, .5), (2720, .3), (4100, .2)])
    place(tn, mix(ring * .5, click(.02, 3000, .7, 92)), 0); place(tn, click(.03, 2500, .5, 93), .5); sh["tin"] = tn
    sh["phone_lift"] = np.concatenate([click(.04, 1500, .8, 94), np.zeros(int(.1 * SR)),
                                       (np.sin(2 * math.pi * 350 * t(1.2)) + np.sin(2 * math.pi * 440 * t(1.2))) * 0.12 * env(int(1.2 * SR), .01, .2)])
    cd = thud(55, .5, 1.2); cd[: int(.05 * SR)] += click(.05, 1200, .5, 95)[: int(.05 * SR)]
    sh["car_door"] = cd
    gr = np.zeros(int(1.6 * SR))
    for k in range(3):
        s = bpf(noise(.35, 100 + k), 2500, .8) * env(int(.35 * SR), .03, .2) * .6; place(gr, s, k * .5)
    sh["gravel"] = gr
    sh["wind"] = norm(wind(3.0, 30) * env(int(3 * SR), 1.0, 1.5), .6)
    sh["counter_tick"] = np.concatenate([click(.02, 2000, .6, 101), np.zeros(int(.25 * SR)), click(.02, 2100, .6, 102), np.zeros(int(.25 * SR)), click(.02, 2000, .6, 103)])
    sh["click_far"] = lpf(click(.04, 2500, 1, 104), 1500) * .5
    sh["click_water"] = np.concatenate([click(.04, 2800, 1, 105), np.zeros(int(.25 * SR)), water(1.4)])
    tt3 = t(1.6); boom = np.sin(2 * math.pi * 42 * tt3) * np.exp(-tt3 / 0.5) + lpf(noise(1.6, 106), 200) * np.exp(-tt3 / 0.3) * .6
    sh["card"] = norm(boom, .9)
    g = np.zeros(int(.5 * SR)); r = np.random.default_rng(107)
    for k in range(14):
        seg = noise(r.uniform(.01, .04), 200 + k) if r.random() < .5 else np.sign(np.sin(2 * math.pi * r.uniform(80, 900) * t(r.uniform(.01, .04))))
        place(g, seg * r.uniform(.3, 1), r.uniform(0, .45))
    sh["glitch"] = norm(g, .7)
    tt4 = t(2.2); sting = (hpf(noise(2.2, 108), 2000) * np.exp(-tt4 / .4) * .5 + np.sin(2 * math.pi * 55 * tt4) * np.exp(-tt4 / .8)
                           + bpf(noise(2.2, 109), 600, 6) * np.exp(-tt4 / .9) * .8)
    sh["flash"] = norm(reverb(sting, .8, .4), .9)
    sh["type"] = click(.02, 2600, .5, 110)
    sh["paper"] = hpf(noise(.35, 111), 1500) * env(int(.35 * SR), .02, .25) * .4
    pk = click(.03, 1800, .6, 112); sh["pickup"] = np.concatenate([pk, np.zeros(int(.06 * SR)), thud(300, .1, .3)])
    sh["hover"] = click(.012, 4000, .25, 113)
    sh["deck_button"] = np.concatenate([click(.02, 1500, 1, 114), thud(200, .06, .4)])
    sh["heartbeat"] = np.concatenate([thud(48, .25, 1), np.zeros(int(.12 * SR)), thud(44, .3, .8), np.zeros(int(.5 * SR))])
    sh["breath_cold"] = bpf(noise(1.4, 115), 700, 1) * env(int(1.4 * SR), .4, .8) * .4
    # telephone: rotary dial (7 digits of pulses), US ringback, pickup and hang-up clicks, ice in a glass
    dl = np.zeros(int(6.0 * SR)); at = 0.0; r = np.random.default_rng(116)
    for digit in [5, 5, 5, 0, 1, 4, 7]:
        n = digit or 10
        place(dl, creak(0.25, 300, 117 + n) * 0.15, at)
        at += 0.3
        for k in range(n): place(dl, click(.012, 1700, .7, 120 + k), at + k * 0.1)
        at += n * 0.1 + 0.35
    sh["dial"] = dl[: int((at + 0.2) * SR)]
    rb = np.zeros(int(6.0 * SR)); tt5 = t(2.0)
    tone = (np.sin(2 * math.pi * 440 * tt5) + np.sin(2 * math.pi * 480 * tt5)) * 0.15 * env(len(tt5), .02, .05)
    place(rb, tone, 0.0); place(rb, tone, 4.0)
    sh["ringback"] = rb
    sh["pickup_line"] = mix(click(.03, 1200, .8, 130), lpf(noise(.3, 131), 2500) * env(int(.3 * SR), .01, .2) * .15)
    hu = np.concatenate([click(.04, 900, 1, 132), np.zeros(int(.6 * SR)),
                         (np.sin(2 * math.pi * 350 * t(2.0)) + np.sin(2 * math.pi * 440 * t(2.0))) * 0.1 * env(int(2.0 * SR), .01, .3)])
    sh["hangup"] = hu
    ic = np.zeros(int(1.2 * SR))
    for k in range(4):
        tt6 = t(.25); f = r.uniform(2400, 4200)
        place(ic, np.sin(2 * math.pi * f * tt6) * np.exp(-tt6 / .03) * r.uniform(.3, .7) + click(.01, 5000, .3, 140 + k)[:len(tt6)].sum() * 0, r.uniform(0, .5))
    ic = bpf(ic, 2500, 0.6) * 1.2 + lpf(noise(1.2, 141), 3000) * env(int(1.2 * SR), .05, .5) * 0.03
    sh["ice"] = ic
    # ch3: the Royal
    def strike(seed, lvl=1.0):
        return mix(click(.018, r.uniform(1800, 2600), lvl, seed), thud(r.uniform(160, 220), .07, .5 * lvl))
    sh["type_key"] = strike(150)
    sh["typewriter_ding"] = np.sin(2 * math.pi * 2350 * t(1.4)) * np.exp(-t(1.4) / .35) * .6 + np.sin(2 * math.pi * 4700 * t(1.4)) * np.exp(-t(1.4) / .2) * .15
    cr_ = lpf(noise(.5, 152), 1800) * env(int(.5 * SR), .02, .1) * .5; place(cr_, strike(153, 1.2), .46); sh["carriage_return"] = cr_
    sh["cloth"] = hpf(noise(.9, 154), 900) * env(int(.9 * SR), .15, .5) * .35
    sl = hpf(noise(1.6, 155), 700) * env(int(1.6 * SR), .3, 1.0) * .4; place(sl, thud(90, .3, .4), 1.3); sh["cloth_slide"] = sl
    for k, v in sh.items(): save(f"{S}/{k}.wav", norm(np.asarray(v, float), 0.8 if k not in ("hover", "type") else 0.5))
    print("sfx", len(sh))

# ------------------------------------------------------------------ tapes
def rec(rel, t0=0.0, t1=None):
    """A recording from the repo (godot/<rel>), mono at SR, optionally cut to [t0, t1) seconds."""
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, rel), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    return x[int(t0 * SR): (int(t1 * SR) if t1 is not None else None)]

def tape_degrade(x, seed=0, wow=0.004, flutter=0.0015, band=(220, 3400), drive=1.8, room=0.15):
    """Make a clean sound sound like it was caught on Dana's cassette: speed wobble (wow and flutter),
    the narrow band of a cheap deck, soft saturation, a couple of brief dropouts and a little room."""
    r = np.random.default_rng(seed); n = len(x); tt = np.arange(n) / SR
    speed = 1 + wow * np.sin(2 * math.pi * 0.55 * tt + r.uniform(0, 6)) + flutter * np.sin(2 * math.pi * 7.3 * tt + r.uniform(0, 6))
    pos = np.clip(np.cumsum(speed) - speed[0], 0, n - 1)
    y = np.interp(pos, np.arange(n), x)
    y = lpf(hpf(y, band[0]), band[1])
    y = np.tanh(drive * y / (np.abs(y).max() + 1e-9)) / math.tanh(drive)
    dips = np.ones(n)
    for _ in range(max(1, int(n / SR))):
        c = int(r.uniform(0.1, 0.9) * n); w = int(r.uniform(0.02, 0.05) * SR)
        a, b = max(0, c - w), min(n, c + w); dips[a:b] *= 1 - r.uniform(0.25, 0.5) * np.hanning(b - a)
    y = y * dips
    return reverb(y, 0.3, room, seed=seed + 1)[:n] if room > 0 else y

def tape_door():
    """A door in the house swings and bangs shut, heard through Dana's recorder: the creak (user recording,
    sfx/creak.ogg, 1.0-2.9 s) runs into the slam (user recording, sfx/door_slam.ogg), a room away."""
    cr = rec("audio/sfx/creak.ogg", 1.0, 2.9); cr = cr * env(len(cr), 0.15, 0.06) / (np.abs(cr).max() + 1e-9)
    sl = rec("audio/sfx/door_slam.ogg", 0.03); sl = lpf(sl, 2600) / (np.abs(sl).max() + 1e-9)
    out = np.zeros(len(cr) + len(sl)); place(out, cr * 0.55, 0.0); place(out, sl * 0.9, len(cr) / SR - 0.04)
    return norm(tape_degrade(out, 31), 0.42)

# The first tape (slice01.json, tape_dana_01): the cues there say when each line starts; these say where the
# sounds sit. Keep them in step with slice01.json (hidden_sounds, gate_time) and the transcript stamps.
TAPE1_LEN = 82.0
TAPE1_DOOR = 29.0        # [a door creaks, then bangs shut] (in the transcript; the slam lands at about 30.9)
TAPE1_CLICK = 49.5       # the recorder click and water Dana didn't type (MARK finds it)
TAPE1_LATE = 71.0        # the click and water again, closer, with a pen tapping under it

def do_tapes():
    sl = json.load(open(os.path.join(ROOT, "data", "slice01.json")))
    cues = sl["audio"]["cues"]; L = TAPE1_LEN
    tape = hpf(noise(L, 300), 1500) * 0.03 + np.sin(2 * math.pi * 47 * t(L)) * 0.004
    for c in cues:
        v = babble.line("dana", c["text"])
        v = bpf(v, 1700, 0.6) * 0.9
        maxn = int((c["end"] - c["start"] + 0.5) * SR); v = v[:maxn] * env(min(len(v), maxn), .01, .15)
        place(tape, v * 0.6, c["start"] + 0.15)
    place(tape, tape_door(), TAPE1_DOOR)                                                   # decoy: in the transcript
    hid = np.concatenate([click(.04, 2800, .5, 78), np.zeros(int(.25 * SR)), water(1.2, 79) * .4])
    place(tape, norm(tape_degrade(hid, 78, room=0.08), 0.32), TAPE1_CLICK)                 # hidden
    late = np.concatenate([click(.04, 2800, .8, 80), np.zeros(int(.2 * SR)), water(1.6, 81) * .7])
    place(tape, norm(tape_degrade(late, 80, room=0.08), 0.5), TAPE1_LATE)
    pen = np.zeros(int(8.0 * SR))
    for k in range(18): place(pen, click(.015, 1900, .25, 90 + k % 3), k * 0.42)          # pen tapping under it
    place(tape, norm(tape_degrade(pen, 90, room=0.05), 0.2), TAPE1_LATE + 1.0)
    save(os.path.join(OUT, "dana_tape_01.wav"), norm(tape, 0.8))
    print("dana tape", L)

if __name__ == "__main__":
    a = set(sys.argv[1:]) or {"--voices", "--sfx", "--tapes"}
    if "--sfx" in a: do_sfx()
    if "--tapes" in a: do_tapes()
    if "--voices" in a: do_voices()

"""Original soundtrack + SFX for the NISC x HackFest 2026 promo (48 s, 120 BPM)."""
import numpy as np
from scipy.signal import butter, sosfilt
import wave, sys

SR = 44100
DUR = 48.0
N = int(SR * DUR)
BEAT = 0.5
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, fc, order=2): return sosfilt(butter(order, fc / (SR / 2), 'low', output='sos'), x)
def hp(x, fc, order=2): return sosfilt(butter(order, fc / (SR / 2), 'high', output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band', output='sos'), x)
def env(n, a, d, sus=0.0, rel=None):
    e = np.ones(n) * sus
    na, nd = int(a * SR), int(d * SR)
    na = min(na, n); e[:na] = np.linspace(0, 1, na)
    nd = min(nd, n - na)
    if nd > 0: e[na:na + nd] = np.linspace(1, sus, nd)
    return e
def note(m): return 440.0 * 2 ** ((m - 69) / 12)
def saw(f, t): return 2 * ((f * t) % 1) - 1

music = np.zeros((N, 2))
sfx = np.zeros((N, 2))
def add(buf, x, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N: return
    x = x[:N - i]
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(x), 0] += x * gain * l * 1.414
    buf[i:i + len(x), 1] += x * gain * r * 1.414

# ---------- drums ----------
def kick():
    t = t_(0.45); f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7) + 0.3 * np.exp(-t * 300) * rng.uniform(-1, 1, len(t))
def clap():
    t = t_(0.3); n = rng.uniform(-1, 1, len(t))
    e = np.exp(-t * 18) + 0.6 * (np.exp(-np.maximum(t - .01, 0) * 60) * (t > .01))
    return bp(n, 900, 5000) * e * 0.9
def hat(open_=False):
    t = t_(0.25 if open_ else 0.06); n = rng.uniform(-1, 1, len(t))
    return hp(n, 7000) * np.exp(-t * (12 if open_ else 70))
K, C, H, HO = kick(), clap(), hat(), hat(True)

kick_times = []
def section_full(s, e, half=False):
    b = s
    while b < e - 1e-6:
        k = int(round((b - s) / BEAT))
        if not half or k % 2 == 0:
            add(music, K, b, .95); kick_times.append(b)
        if k % 2 == 1: add(music, C, b, .55, .1)
        add(music, H, b + BEAT / 2, .22, -.3)
        add(music, H, b + BEAT / 4, .10, .3); add(music, H, b + 3 * BEAT / 4, .10, .3)
        if k % 4 == 3: add(music, HO, b + BEAT / 2, .18, -.2)
        b += BEAT

section_full(4, 32)
# 32–36 lighter: hats + clap only first bar, then build
b = 32.0
while b < 36 - 1e-6:
    k = int(round((b - 32) / BEAT))
    add(music, H, b + BEAT / 2, .2, -.3)
    if k % 2 == 1: add(music, C, b, .45)
    b += BEAT
# snare roll build 34–36
for i in range(16):
    tt = 34 + i * (2 / 16); add(music, C, tt, .15 + .35 * i / 16)
section_full(36, 42)
section_full(42, 47, half=True)

# ---------- harmony: Am F C G ----------
CHORDS = [[57, 60, 64], [53, 57, 60], [48, 55, 60], [55, 59, 62]]  # A3 C4 E4 | F | C | G
ROOTS = [45, 41, 48, 43]
def chord_at(tm): return int((tm // 2) % 4)

# pad (whole track)
tt = np.arange(N) / SR
pad = np.zeros(N)
for bar in range(24):
    s, e = bar * 2.0, bar * 2.0 + 2.0
    i0, i1 = int(s * SR), int(e * SR)
    seg = tt[i0:i1]
    c = CHORDS[bar % 4]
    x = sum(saw(note(m) * (1 + d), seg) for m in c for d in (-0.004, 0.004))
    pad[i0:i1] = x / 6
cut = np.interp(tt, [0, 3.9, 4, 32, 34, 36, 42, 48], [500, 2500, 1800, 1800, 900, 2200, 1500, 600])
# time-varying lowpass approximated by blending two filters
pad = lp(pad, 700) * (1 - (cut - 500) / 2000).clip(0, 1) + lp(pad, 2600) * ((cut - 500) / 2000).clip(0, 1)
padenv = np.interp(tt, [0, 1, 46, 48], [0, 1, 1, 0])

# bass 8ths (4–32, 36–47)
bass = np.zeros(N)
for s0, e0 in [(4, 32), (36, 42), (42, 47)]:
    b = s0
    while b < e0 - 1e-6:
        r = ROOTS[chord_at(b)]
        seg = t_(BEAT / 2 * 0.9)
        f = note(r - 12 + (12 if int(b * 4) % 4 == 3 else 0))
        x = (saw(f, seg) + 0.5 * np.sin(2 * np.pi * f * seg)) * env(len(seg), .005, .2, .5)
        add_i = int(b * SR); bass[add_i:add_i + len(seg)] += x[:max(0, N - add_i)]
        b += BEAT / 2
bass = lp(bass, 420)

# arp 16ths (8–32, 36–46)
arp = np.zeros(N)
for s0, e0 in [(8, 32), (36, 46)]:
    b = s0; k = 0
    while b < e0 - 1e-6:
        c = CHORDS[chord_at(b)]
        m = [c[0] + 12, c[1] + 12, c[2] + 12, c[1] + 24][k % 4]
        seg = t_(0.12); f = note(m)
        x = (np.sign(np.sin(2 * np.pi * f * seg)) * .5 + saw(f * 1.003, seg) * .5) * np.exp(-seg * 22)
        i = int(b * SR); arp[i:i + len(seg)] += x[:max(0, N - i)]
        b += BEAT / 4; k += 1
arp = lp(arp, 3200)
# simple echo
d = int(SR * 0.375)
arp_e = arp.copy(); arp_e[d:] += 0.35 * arp[:-d]; arp_e[2 * d:] += 0.15 * arp[:-2 * d]

# sidechain pump
sc = np.ones(N)
for kt in kick_times:
    i = int(kt * SR); n = int(.3 * SR)
    sc[i:i + n] = np.minimum(sc[i:i + n], 1 - 0.65 * np.exp(-np.arange(min(n, N - i)) / SR * 12))
music[:, 0] += (pad * .28 * padenv + bass * .42) * sc + arp_e * .13
music[:, 1] += (pad * .28 * padenv + bass * .42) * sc + np.roll(arp_e, int(SR * .012)) * .13

# ---------- SFX ----------
def whoosh(d=0.45, rev=False):
    t = t_(d); n = rng.uniform(-1, 1, len(t))
    f = np.linspace(300, 6000, len(t)) if not rev else np.linspace(6000, 300, len(t))
    out = np.zeros_like(n); chunk = 512
    for i in range(0, len(n), chunk):
        fc = f[min(i, len(f) - 1)]
        out[i:i + chunk] = bp(n[max(0, i - 2048):i + chunk], fc * .7, min(fc * 1.4, 20000))[-len(n[i:i + chunk]):]
    e = np.sin(np.pi * np.linspace(0, 1, len(t))) ** 2
    return out * e
def impact():
    t = t_(1.6); f = 30 + 70 * np.exp(-t * 9)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    crash = hp(rng.uniform(-1, 1, len(t)), 4000) * np.exp(-t * 3.5) * .35
    hit = lp(rng.uniform(-1, 1, len(t)), 1500) * np.exp(-t * 25) * .8
    return boom + crash + hit
def riser(d):
    t = t_(d); n = rng.uniform(-1, 1, len(t))
    tone = sum(np.sin(2 * np.pi * np.cumsum(np.linspace(200, 1600, len(t)) * k) / SR) for k in (1, 1.5))
    return (hp(n, 1500) * .5 + tone * .25) * (t / d) ** 2
def pop(f=900):
    t = t_(0.12); ff = f * (1 + 1.5 * np.exp(-t * 60))
    return np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-t * 30)
def tick():
    t = t_(0.03); return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 200)
def key():
    t = t_(0.04); return bp(rng.uniform(-1, 1, len(t)), 1500, 6000) * np.exp(-t * 150)
def glitch(d=0.3):
    t = t_(d); x = np.sign(np.sin(2 * np.pi * 180 * t * (1 + 3 * (rng.random(len(t)) > .97))))
    x *= (np.floor(t * 40) % 2); return lp(x, 4000) * np.exp(-t * 6) * .6
def thud():
    t = t_(0.5); return np.sin(2 * np.pi * np.cumsum(60 + 90 * np.exp(-t * 20)) / SR) * np.exp(-t * 9)
def click():
    t = t_(0.05); return hp(rng.uniform(-1, 1, len(t)), 2000) * np.exp(-t * 120) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90) * .5

# intro: riser, typing
add(sfx, riser(3.9), 0.1, .5)
TERM = ['> nepalgunj.init()', '> loading hackathon...', '> status: FIRST TIME IN NEPALGUNJ']
for st, line in zip([0.35, 0.95, 1.5], TERM):
    for i, ch in enumerate(line):
        tm = st + i / 38
        if tm < 2.0 and ch != ' ': add(sfx, key(), tm, .25, rng.uniform(-.4, .4))
add(sfx, glitch(.35), 1.95, .5); add(sfx, impact(), 2.0, .45)
# cuts
CUTS = [4, 8, 12, 16, 22, 26, 32, 36, 42]
for c in CUTS: add(sfx, whoosh(.45), c - .4, .35, rng.uniform(-.5, .5))
for c in [4.0, 16.0, 32.4, 36.5, 42.0]: add(sfx, impact(), c, .75 if c in (4.0, 36.5) else .5)
add(sfx, glitch(.25), 4.0, .4)
# counter ticks 8.3–9.7
last = -1
for i in range(int(SR * 1.5)):
    tm = 8.3 + i / SR; x = min(1, max(0, (tm - 8.3) / 1.4)); v = round((1 - (1 - x) ** 3) * 36)
    if v != last: add(sfx, tick(), tm, .35); last = v
add(sfx, pop(600), 9.75, .5)
# word slides
for i, tm in enumerate([12.0, 12.8, 13.6]): add(sfx, whoosh(.3), tm - .15, .4, [-.6, .6, -.6][i]); add(sfx, thud(), tm + .15, .45)
# tracks
for i in range(6): add(sfx, pop(700 + 90 * i), 16.9 + .6 * i, .45, [-.4, .4][i % 2])
# who
add(sfx, whoosh(.3), 22.55, .3, -.5); add(sfx, whoosh(.3), 23.05, .3, .5)
for i in range(4): add(sfx, pop(900 + 120 * i), 23.9 + .2 * i, .35)
# calendar drop + pin
add(sfx, thud(), 26.45, .6); add(sfx, whoosh(.4, True), 28.1, .3); add(sfx, thud(), 28.8, .5); add(sfx, pop(1200), 28.85, .3)
# showcase
add(sfx, pop(1000), 32.1, .4); add(sfx, glitch(.2), 33.5, .3)
add(sfx, riser(2.0), 34.0, .45)
# registration typing + click
for i in range(len('hackfest.cyberiumtech.com.np/register')):
    add(sfx, key(), 38.1 + i / 24, .22, rng.uniform(-.3, .3))
add(sfx, click(), 40.4, .7); add(sfx, pop(1400), 40.45, .35)
# outro
add(sfx, pop(800), 43.7, .4); add(sfx, impact(), 47.0, .25)

# ---------- master ----------
fade = np.interp(tt, [0, 0.05, 46.8, 48], [0, 1, 1, 0])[:, None]
mix = (music * .75 + sfx * .8) * fade
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
out = sys.argv[1] if len(sys.argv) > 1 else 'soundtrack.wav'
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', out)

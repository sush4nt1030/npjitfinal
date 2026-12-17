"""Original chiptune soundtrack + 8-bit SFX + voice track for the NISC x HackFest 2026 story reel (54 s, 120 BPM)."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly

SR = 44100; DUR = 54.0; N = int(SR * DUR); BEAT = 0.5
rng = np.random.default_rng(21)
def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, fc): return sosfilt(butter(2, fc / (SR / 2), 'low', output='sos'), x)
def hp(x, fc): return sosfilt(butter(2, fc / (SR / 2), 'high', output='sos'), x)
def mf(m): return 440.0 * 2 ** ((m - 69) / 12)
def sq(f, t, duty=.5): return np.where((f * t) % 1 < duty, 1.0, -1.0)
def tri(f, t): return 2 * np.abs(2 * ((f * t) % 1) - 1) - 1
def adsr(n, a=.005, d=.08, s=.6, r=.05):
    e = np.full(n, s); na = max(1, int(a * SR)); nd = int(d * SR); nr = int(r * SR)
    e[:na] = np.linspace(0, 1, na); e[na:na + nd] = np.linspace(1, s, len(e[na:na + nd]))
    if nr < n: e[-nr:] *= np.linspace(1, 0, nr)
    return e
music = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def add(buf, x, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    x = x[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(x), 0] += x * g * l * 1.414; buf[i:i + len(x), 1] += x * g * r * 1.414

# ---------- instruments ----------
def kick():
    t = t_(.35); f = 50 + 140 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def snare():
    t = t_(.22); n = rng.uniform(-1, 1, len(t))
    # crushed noise = 8-bit flavour
    n = np.round(n * 6) / 6
    return hp(n, 1200) * np.exp(-t * 16) + .3 * sq(190, t) * np.exp(-t * 30)
def hat(): t = t_(.05); return hp(np.sign(rng.uniform(-1, 1, len(t))), 8000) * np.exp(-t * 80)
def lead(m, d, duty=.25, vib=True):
    t = t_(d); f = mf(m) * (1 + (.006 * np.sin(2 * np.pi * 6 * t) * (t > .12) if vib else 0))
    ph = np.cumsum(f) / SR; x = np.where(ph % 1 < duty, 1., -1.)
    return lp(x, 6000) * adsr(len(t), .004, .06, .7, .04)
def bass(m, d): t = t_(d); return tri(mf(m), t) * adsr(len(t), .003, .05, .85, .03)
def pulse(m, d, duty=.125): t = t_(d); return sq(mf(m), t, duty) * adsr(len(t), .002, .05, .3, .02)
K, S, H = kick(), snare(), hat()

CH = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])]  # Am F C G
def chord_at(tm): return CH[int((tm // 2) % 4)]

# ---------- sections ----------
def arp(s, e, g=.10, oct_=12, step=.125):
    tm = s; i = 0
    while tm < e - 1e-6:
        root, notes = chord_at(tm); m = notes[i % 3] + oct_ + (12 if i % 6 == 5 else 0)
        add(music, pulse(m, step * .9), tm, g, .35 if i % 2 else -.35); tm += step; i += 1
def bassline(s, e, g=.32, pat=(0, 0, 12, 0, 7, 0, 12, 7)):
    tm = s; i = 0
    while tm < e - 1e-6:
        root, _ = chord_at(tm); add(music, bass(root - 12 + pat[i % len(pat)], .23), tm, g); tm += .25; i += 1
def drums(s, e, kick_every=1, snare_on=True, hats=True):
    tm = s; k = 0
    while tm < e - 1e-6:
        if k % kick_every == 0: add(music, K, tm, .9)
        if snare_on and k % 2 == 1: add(music, S, tm, .45, .1)
        if hats: add(music, H, tm + .25, .16, -.3); add(music, H, tm + .125, .07, .3); add(music, H, tm + .375, .07, .3)
        tm += BEAT; k += 1
# melody (A minor) – 8 beats per phrase, 16th grid
MEL = [(0, 69, .5), (.5, 72, .5), (1, 76, .75), (2, 74, .25), (2.25, 72, .25), (2.5, 74, .5), (3, 72, .5), (3.5, 69, .5),
       (4, 77, .5), (4.5, 76, .5), (5, 72, .75), (6, 74, .5), (6.5, 76, .5), (7, 79, 1.0)]
MEL2 = [(0, 81, .5), (.5, 79, .5), (1, 76, .75), (2, 79, .25), (2.25, 81, .25), (2.5, 84, .5), (3, 81, .5), (3.5, 79, .5),
        (4, 77, .5), (4.5, 76, .5), (5, 74, .5), (5.5, 72, .5), (6, 71, .5), (6.5, 72, .5), (7, 76, 1.0)]
def melody(s, e, g=.12, alt=False):
    tm = s; ph = 0
    while tm < e - 1e-6:
        for b, m, d in (MEL2 if (alt and ph % 2) else MEL):
            at = tm + b * BEAT
            if at < e: add(music, lead(m, d * BEAT * .92), at, g, .1)
        tm += 8 * BEAT; ph += 1

# 0–10: night + question (soft)
arp(0, 10, .06, 12, .25)
for tm in np.arange(0, 10, 2.0):
    root, notes = chord_at(tm)
    for m in notes:
        t = t_(2.0); add(music, lp(tri(mf(m), t) * .5 + sq(mf(m), t, .5) * .15, 1500) * adsr(len(t), .3, .5, .7, .4), tm, .07)
bassline(5, 10, .22, (0, 0, 0, 0, 0, 0, 0, 0))
for tm in np.arange(5, 10, 1.0): add(music, K, tm, .5)
# 10–12.5: build
arp(10, 12.3, .10, 24, .0625)
t = t_(2.3); nz = hp(rng.uniform(-1, 1, len(t)), 2000) * (t / 2.3) ** 2
add(music, nz, 10, .25)
for i in range(16): add(music, S, 10.3 + i * (1.9 / 16), .12 + .3 * i / 16)
# 12.5–43: main loop
drums(12.5, 43); bassline(12.5, 43); arp(12.5, 43, .07, 24, .125)
melody(14.5, 22.5, .11); melody(23.5, 29.5, .10, alt=True); melody(33.5, 38.5, .10); melody(38.5, 42.5, .10, alt=True)
# lighter under track list & ticket voice (melody gaps leave room)
# 43–47.5: game screen — bass + arp only, then snare roll and drop
arp(43, 45.2, .08, 24, .125); bassline(43, 45.2, .25, (0, 12) * 4)
for i in range(8): add(music, S, 44.5 + i * .085, .15 + .04 * i)
drums(45.5, 47.5); bassline(45.5, 47.5)
# 47.5–54: finale
drums(47.5, 51.5); bassline(47.5, 51.5); arp(47.5, 51.5, .07, 24, .125); melody(47.5, 51.5, .11, alt=True)
for m in [57, 64, 69, 72, 76]:
    t = t_(3.0); add(music, (sq(mf(m), t, .25) * .5 + tri(mf(m), t)) * np.exp(-t * 1.3), 51.5, .07)
add(music, K, 51.5, 1.0)

# ---------- SFX ----------
def whoosh(d=.5):
    t = t_(d); n = rng.uniform(-1, 1, len(t)); out = np.zeros_like(n); seg = 512
    for i in range(0, len(n), seg):
        fc = 400 + 6000 * np.sin(np.pi * i / len(n)) ** 2; out[i:i + seg] = sosfilt(butter(2, [fc * .6 / (SR / 2), min(fc * 1.4, 20000) / (SR / 2)], 'band', output='sos'), n[i:i + seg])
    return out * np.sin(np.pi * t / d) ** 2 * 1.6
def blip(m=84, d=.07): t = t_(d); return sq(mf(m), t, .5) * np.exp(-t * 25)
def coin(): return np.concatenate([blip(83, .07) * .8, sq(mf(88), t_(.3), .5) * np.exp(-t_(.3) * 9)])
def powerup():
    t = t_(.6); f = mf(60) * 2 ** (np.floor(t * 30) / 12 * 1.0); return np.where((np.cumsum(f) / SR) % 1 < .5, 1., -1.) * np.exp(-t * 2.5)
def jump(): t = t_(.18); f = 300 + 900 * t / .18; return np.where((np.cumsum(f) / SR) % 1 < .25, 1., -1.) * np.exp(-t * 10)
def boing(): t = t_(.4); f = 180 + 260 * np.exp(-t * 8) * np.cos(t * 50); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)
def impact():
    t = t_(1.0); f = 40 + 80 * np.exp(-t * 18); b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.5)
    n = np.round(rng.uniform(-1, 1, len(t)) * 4) / 4; return b + lp(n, 3000) * np.exp(-t * 9) * .6
def tick(): t = t_(.025); return sq(2000, t) * np.exp(-t * 200)
def click(): t = t_(.05); return (sq(1200, t) + rng.uniform(-1, 1, len(t))) * np.exp(-t * 120) * .6
def thud(): t = t_(.5); f = 60 + 90 * np.exp(-t * 25); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + lp(rng.uniform(-1, 1, len(t)), 900) * np.exp(-t * 25)
def sparkle():
    out = np.zeros(int(SR * 1.2))
    for i, m in enumerate([88, 91, 95, 100, 96, 103]):
        b = blip(m, .12) * (1 - i / 8); j = int(i * .08 * SR); out[j:j + len(b)] += b
    return out

CUTS = [5, 10, 12.5, 18.5, 23.5, 29.5, 33.5, 38.5, 43, 47.5]
for c in CUTS: add(sfx, whoosh(.55), c - .3, .35)
# S1
add(sfx, blip(76), .4, .25, -.4); add(sfx, blip(79), .7, .25, .4); add(sfx, blip(72, .1), 1.0, .3)
add(sfx, powerup(), 2.85, .32); add(sfx, coin(), 3.0, .22)
# S2
add(sfx, boing(), 5.05, .5); add(sfx, blip(70, .1), 5.6, .3); add(sfx, blip(74, .1), 7.4, .3)
# S3
add(sfx, impact(), 10.25, .45); add(sfx, impact(), 10.95, .55)
# S4
add(sfx, impact(), 12.5, .9); add(sfx, blip(81), 13.6, .3); add(sfx, thud(), 14.0, .6)
add(sfx, coin(), 15.9, .35); add(sfx, blip(79), 16.8, .25)
# S5
for i in range(36): add(sfx, tick(), 18.8 + 1.6 * (1 - (1 - (i + 1) / 36) ** (1 / 3)), .25)
add(sfx, coin(), 20.4, .3)
for i in range(4): add(sfx, jump(), 20.6 + i * .2, .22, -.5 + i / 3)
add(sfx, coin(), 22.1, .25); add(sfx, coin(), 22.4, .25)
# S6
for i, tt in enumerate([23.9, 24.5, 25.3, 26.2, 26.8, 27.5]): add(sfx, blip(72 + [0, 3, 5, 7, 10, 12][i], .09), tt, .3, -.3 if i % 2 == 0 else .3)
add(sfx, thud(), 28.3, .5)
# S7
for i, tt in enumerate([29.8, 30.5, 31.2, 32.0]): add(sfx, blip(76 + i * 4, .12), tt, .3)
add(sfx, coin(), 32.0, .25)
# S8
add(sfx, whoosh(.6), 33.45, .3); add(sfx, thud(), 34.2, .45); add(sfx, thud(), 35.8, .4); add(sfx, boing(), 36.6, .35)
# S9
add(sfx, blip(84, .09), 38.6, .3)
for i in range(38): add(sfx, tick(), 39.6 + i / 32, .14)
add(sfx, coin(), 40.6, .25)
# S10
for tt in np.arange(43.0, 44.3, .25): add(sfx, blip(96, .04), tt, .1)
add(sfx, blip(84, .12), 44.2, .3); add(sfx, click(), 45.15, .7); add(sfx, impact(), 45.45, .7)
for i in range(37): add(sfx, tick(), 45.8 + i / 40, .12)
add(sfx, powerup(), 46.3, .3)
# S11
add(sfx, impact(), 47.6, .6); add(sfx, sparkle(), 47.7, .3); add(sfx, coin(), 48.4, .3); add(sfx, blip(88, .1), 49.0, .25)
add(sfx, sparkle(), 50.4, .3)

mix = music * .8 + sfx * .9
mix[-int(SR * 1.5):] *= np.linspace(1, 0, int(SR * 1.5))[:, None]
mix = np.tanh(mix * 1.1) * .9
sf.write('music.wav', mix.astype(np.float32), SR)

# ---------- voice track ----------
STARTS = [0.3, 5.15, 10.15, 12.65, 18.65, 23.65, 29.65, 33.15, 38.65, 43.15, 47.65]
voice = np.zeros(N)
for i, st in enumerate(STARTS):
    a, vsr = sf.read(f'vo_en/l{i:02d}.wav', dtype='float32')
    a = resample_poly(a, SR, vsr); j = int(st * SR); voice[j:j + len(a)] += a[:N - j]
sf.write('voice.wav', voice.astype(np.float32), SR)
print('ok')

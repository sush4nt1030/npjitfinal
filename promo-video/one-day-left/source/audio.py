"""Original tech-house soundtrack + SFX + voice bed for the HackFest 2026 '1 day left' video (40 s, 120 BPM, F# minor)."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly

SR = 44100; DUR = 40.0; N = int(SR * DUR); BEAT = .5; BAR = 2.0
rng = np.random.default_rng(11)
def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, fc, o=2): return sosfilt(butter(o, min(fc, 20000) / (SR / 2), 'low', output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc / (SR / 2), 'high', output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a / (SR / 2), b / (SR / 2)], 'band', output='sos'), x)
def mf(m): return 440 * 2 ** ((m - 69) / 12)
def saw(f, t): return 2 * ((f * t) % 1) - 1
L = np.zeros((N, 2))
buses = {k: np.zeros((N, 2)) for k in ['drums', 'bass', 'synth', 'sfx']}
def add(bus, x, at, g=1., pan=0.):
    i = int(at * SR)
    if i >= N: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    buses[bus][i:i + len(x), 0] += x * g * l; buses[bus][i:i + len(x), 1] += x * g * r

# ---------------- drums ----------------
def kick():
    t = t_(.5); f = 48 + 160 * np.exp(-t * 32); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6.5)
    return np.tanh(x * 1.6) + .4 * hp(rng.uniform(-1, 1, len(t)), 3000) * np.exp(-t * 250)
def clap():
    t = t_(.35); n = rng.uniform(-1, 1, len(t)); e = np.zeros(len(t))
    for d in (0, .011, .022): e += (t >= d) * np.exp(-np.maximum(t - d, 0) * (90 if d < .02 else 14))
    return bp(n, 900, 6000) * e * .7
def hat(op=False):
    t = t_(.3 if op else .06); n = rng.uniform(-1, 1, len(t)); return hp(n, 8000, 4) * np.exp(-t * (11 if op else 75))
def tick(): t = t_(.03); return bp(rng.uniform(-1, 1, len(t)), 2500, 9000) * np.exp(-t * 180) + .5 * np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 300)
K, C, H, HO = kick(), clap(), hat(), hat(True)
def four(s, e, kick_on=True, clap_on=True, hats=True, ghost=True):
    b = s; k = 0
    while b < e - 1e-6:
        if kick_on: add('drums', K, b, .95)
        if clap_on and k % 2 == 1: add('drums', C, b, .55, .05)
        if hats:
            add('drums', HO, b + .25, .22, .25)
            add('drums', H, b + .125, .07, -.3); add('drums', H, b + .375, .09, -.3)
        if ghost and k % 8 == 7: add('drums', C, b + .375, .18, -.2)
        b += BEAT; k += 1
KICKS = []
def kick_times(s, e): KICKS.extend(np.arange(s, e - 1e-6, BEAT).tolist())

# ---------------- harmony ----------------
CH = [(42, [54, 57, 61, 66]), (38, [50, 54, 57, 62]), (45, [57, 61, 64, 69]), (40, [52, 56, 59, 64])]
def chord(tm): return CH[int((tm // BAR) % 4)]
def supersaw(m, d, voices=7, det=.18):
    t = t_(d); x = np.zeros(len(t))
    for v in range(voices):
        cents = (v - (voices - 1) / 2) / ((voices - 1) / 2) * det * 100
        x += saw(mf(m) * 2 ** (cents / 1200), t + rng.uniform(0, 1 / mf(m)))
    return x / voices
def stab(m_list, d=.22, fc=4500):
    x = sum(supersaw(m, d) for m in m_list) / len(m_list); t = t_(d)
    return lp(x, fc) * np.exp(-t * 9)
def pad(m_list, d, fc=1800):
    x = sum(supersaw(m, d, 5, .25) for m in m_list) / len(m_list); t = t_(d)
    a = np.minimum(1, t / .4) * np.minimum(1, (d - t) / .3); return lp(x, fc) * a
def subbass(m, d):
    t = t_(d); x = np.sin(2 * np.pi * mf(m) * t) + .25 * np.tanh(3 * np.sin(2 * np.pi * mf(m) * t))
    return x * np.minimum(1, t / .005) * np.exp(-t * 3) * np.minimum(1, (d - t) / .01)
def pluck(m, d=.18):
    t = t_(d); x = saw(mf(m), t) * .6 + np.sign(np.sin(2 * np.pi * mf(m) * t)) * .2
    bright = lp(x, 7000); dark = lp(x, 1800); w = np.exp(-t * 30)
    return (bright * w + dark * (1 - w)) * np.exp(-t * 14)

def offbass(s, e, g=.55):
    b = s
    while b < e - 1e-6:
        root, _ = chord(b); add('bass', subbass(root, .22), b + .25, g); b += BEAT
def stabs(s, e, g=.16, pattern=(0, .75, 1.5)):
    b = s
    while b < e - 1e-6:
        _, ns = chord(b)
        for o in pattern:
            if b + o < e: add('synth', stab(ns[:3]), b + o, g, .2 if o else -.2)
        b += BAR
def arp(s, e, g=.07):
    b = s; i = 0
    while b < e - 1e-6:
        _, ns = chord(b); m = ns[[0, 1, 2, 3, 2, 1, 3, 2][i % 8]] + 12
        add('synth', pluck(m), b, g, .4 if i % 2 else -.4); b += .125; i += 1
def pads(s, e, g=.09, fc=1800):
    b = s
    while b < e - 1e-6:
        _, ns = chord(b); add('synth', pad(ns, BAR + .05, fc), b, g); b += BAR

# ---------------- FX ----------------
def riser(d):
    t = t_(d); n = rng.uniform(-1, 1, len(t)); out = np.zeros(len(t)); seg = 1024
    for i in range(0, len(t), seg):
        fc = 300 + 9000 * (i / len(t)) ** 2; out[i:i + seg] = bp(n[i:i + seg], fc * .7, min(fc * 1.3, 20000))
    sw = np.sin(2 * np.pi * np.cumsum(200 + 1400 * (t / d) ** 2) / SR) * .25
    return (out * 1.4 + sw) * (t / d) ** 2
def impact():
    t = t_(2.5); f = 35 + 70 * np.exp(-t * 12); boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.8)
    n = rng.uniform(-1, 1, len(t)); crash = hp(n, 3000) * np.exp(-t * 2.2) * .35
    return np.tanh(boom * 1.5) + crash
def whoosh(d=.45):
    t = t_(d); n = rng.uniform(-1, 1, len(t)); out = np.zeros(len(t)); seg = 512
    for i in range(0, len(t), seg):
        fc = 500 + 7000 * np.sin(np.pi * i / len(t)) ** 2; out[i:i + seg] = bp(n[i:i + seg], fc * .6, min(fc * 1.5, 20000))
    return out * np.sin(np.pi * t / d) ** 2 * 1.8
def hit(): t = t_(.35); return np.tanh(3 * np.sin(2 * np.pi * np.cumsum(90 + 300 * np.exp(-t * 40)) / SR) * np.exp(-t * 12)) + hp(rng.uniform(-1, 1, len(t)), 5000) * np.exp(-t * 30) * .5
def blip(f=1800, d=.06): t = t_(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * 50)
def typing(s, e, cps):
    for i in range(int((e - s) * cps)): add('sfx', tick(), s + i / cps + rng.uniform(0, .01), .15, rng.uniform(-.3, .3))
def revcym(d=1.5): t = t_(d); x = hp(rng.uniform(-1, 1, len(t)), 4000) * np.exp(-(d - t) * 2.5); return x * (t / d)

# ================= ARRANGEMENT =================
# 0–4 intro: drone + clock ticks + riser
t = t_(4.0); drone = lp(saw(mf(30), t) + saw(mf(30) * 1.005, t), 400) * np.minimum(1, t / 1.5) * .5
add('bass', drone, 0, .5)
for s in np.arange(0, 4, .5): add('drums', K, s, .35 if s >= 2 else 0); add('sfx', tick(), s + .02, .5)
for s in np.arange(.3, 1.6, .06): add('sfx', tick(), s, .12)
add('sfx', impact(), 1.6, .55); add('sfx', hit(), 1.6, .5)
add('sfx', hit(), 2.1, .35)
add('sfx', riser(1.9), 2.1, .32); add('sfx', revcym(1.0), 3.0, .4)
pads(0, 4, .06, 900)
# 4–18 main groove
add('sfx', impact(), 4.0, .7)
four(4, 18); offbass(4, 18); stabs(4, 12); arp(8, 18); pads(12, 18, .06)
for tt in [12.9, 13.5, 14.1, 14.9, 15.6, 16.2]: add('sfx', hit(), tt, .3); add('sfx', blip(2400), tt, .15)
add('sfx', whoosh(), 7.75, .4); add('sfx', whoosh(), 11.75, .4)
# 18–22 filtered breakdown
four(18, 22, kick_on=False, clap_on=True, ghost=False); pads(18, 22, .11, 1200); arp(18, 22, .05)
add('sfx', whoosh(.5), 17.75, .45); add('sfx', hit(), 18.0, .4); add('sfx', hit(), 18.6, .4)
for i in range(4): add('sfx', blip(1200 + i * 300, .08), 20.0 + i * .15, .25)
add('sfx', riser(1.8), 20.2, .25)
# 22–30 groove again
add('sfx', impact(), 22.0, .45)
four(22, 30); offbass(22, 30); stabs(22, 30, .13); arp(22, 30, .06)
typing(23.5, 24.6, 30)
add('sfx', whoosh(), 25.75, .4); add('sfx', hit(), 27.85, .35)
# 28.5–30 build + snare roll
for i in range(24): add('drums', C, 28.0 + i * (2.0 / 24), .1 + .35 * i / 24)
add('sfx', riser(2.0), 28.0, .35); add('sfx', revcym(1.2), 28.8, .4)
# 30–36 big drop
add('sfx', impact(), 30.0, .8)
four(30, 36); offbass(30, 36, .6); stabs(30, 36, .18, (0, .5, .75, 1.5)); arp(30, 36, .07); pads(30, 36, .07, 2500)
add('sfx', hit(), 30.45, .4); add('sfx', whoosh(.4), 30.8, .4); add('sfx', hit(), 31.4, .3)
typing(32.8, 34.0, 30)
add('sfx', whoosh(), 35.75, .45)
# 36–40 outro
add('sfx', impact(), 36.0, .75)
_, ns = chord(36.0)
add('synth', pad(ns + [ns[0] + 12], 4.0, 3000), 36.0, .14)
add('bass', subbass(42, 3.0) * 1.0, 36.0, .6)
add('sfx', hit(), 36.5, .4); add('sfx', blip(2000), 37.5, .2)

# sidechain pump from kicks on bass + synth
pump = np.ones(N)
for k in np.arange(4, 36, BEAT):
    if 18 <= k < 22: continue
    i = int(k * SR); n = int(.4 * SR); seg = pump[i:i + n]; seg *= 1 - .75 * np.exp(-np.arange(len(seg)) / SR * 9)
for b in ('bass', 'synth'): buses[b] *= pump[:, None]
# breakdown lowpass on synth bus 18–22
i0, i1 = int(18 * SR), int(22 * SR)
for c in range(2): buses['synth'][i0:i1, c] = lp(buses['synth'][i0:i1, c], 900)

mix = buses['drums'] * .7 + buses['bass'] * .8 + buses['synth'] * 20 + buses['sfx'] * .85
mix = hp(mix.T, 25).T
mix[-int(SR * 1.0):] *= np.linspace(1, 0, int(SR * 1.0))[:, None]
mix = np.tanh(mix * 1.2) * .85
sf.write('music.wav', mix.astype(np.float32), SR)

# ---------------- voice bed ----------------
CUTS = [0, 4, 8, 12, 18, 22, 26, 30, 36]
voice = np.zeros(N)
for i, c in enumerate(CUTS):
    a, vsr = sf.read(f'vo/l{i:02d}.wav', dtype='float32'); a = resample_poly(a, SR, vsr)
    j = int((c + .15) * SR); voice[j:j + len(a)] += a[:N - j]
sf.write('voice.wav', voice.astype(np.float32), SR)
print('ok')

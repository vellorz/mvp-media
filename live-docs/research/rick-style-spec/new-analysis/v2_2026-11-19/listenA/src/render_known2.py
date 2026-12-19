# Route 2: extra known items that CONTAIN the classes not tested before. All synthetic (written here) except the bank
# bell (earshot bank fit/bell/small_bell). Synthetic stand-ins are weaker evidence than real instruments [uncertain].
import os, sys, json, wave
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.signal import butter, sosfilt
import render_known as rk          # re-renders the round-1 layers deterministically (same seeds)
SR, N, B, S16 = rk.SR, rk.N, rk.B, rk.S16
T, put, mtof, MEL, CH, bars = rk.T, rk.put, rk.mtof, rk.MEL, rk.CH, rk.bars
rng = np.random.default_rng(23)
OUT = rk.OUT
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype='band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, btype='low', fs=SR, output='sos'), x)
def saw_bl(f, n, det=0.0, vib=0.0):
    t = np.arange(n) / SR; fr = f * (1 + det) * (1 + vib * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6)))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return sum(np.sin(k * ph) / k for k in range(1, max(2, int(10000 / f))))
for k in ['clap', 'piano', 'strings', 'brass', 'flute', 'choir', 'egtr', 'bell']: T[k] = np.zeros(N)
for bi in range(bars):
    t0 = bi * 4 * B; root, tri = CH[bi % 4]
    # clap: 4 noise bursts 9 ms apart (800-5000 Hz) + short tail, beats 2 and 4
    for k in (1, 3):
        n = int(0.2 * SR); x = np.zeros(n)
        for j in range(4):
            i = int(j * 0.009 * SR); m = n - i; x[i:] += rng.normal(0, 1, m) * np.exp(-np.arange(m) / SR * (180 if j < 3 else 25))
        put('clap', t0 + k * B, bp(x, 800, 5000), 0.6)
    # piano-like: additive inharmonic partials, per-partial decay, hammer thump; chord on 1 and 3, melody 8ths
    def piano(m, dur=0.9):
        n = int(dur * SR); t = np.arange(n) / SR; f = mtof(m)
        x = sum((1 / k ** 1.2) * np.sin(2 * np.pi * f * k * np.sqrt(1 + 0.0004 * k * k) * t) * np.exp(-t * (1.2 + 0.9 * k)) for k in range(1, 9))
        x += 0.15 * lp(rng.normal(0, 1, n), 800) * np.exp(-t * 60)
        return x * np.minimum(1, t / 0.002)
    for off in (0, 2):
        for m in tri[:3]: put('piano', t0 + off * B, piano(m - 12), 0.25)
    for k, m in enumerate(MEL[(bi + 2) % 4]):
        if m: put('piano', t0 + k * 2 * S16, piano(m, 0.5), 0.35)
    # string pad: 3 detuned bandlimited saws per chord note, low-passed, slow attack, vibrato, whole bar
    n = int(4 * B * SR); t = np.arange(n) / SR
    s = sum(saw_bl(mtof(m), n, d, 0.005) for m in tri[:3] for d in (-0.003, 0.0, 0.003))
    put('strings', t0, lp(s, 2500) * np.minimum(1, t / 0.35) * np.minimum(1, (4 * B - t) / 0.15), 0.08)
    # brass-like stabs: saw chord, brightness envelope (crossfade 600 Hz -> 3 kHz low-pass), offbeats
    for off in (0.5, 1.5, 2.5, 3.0):
        n = int(0.3 * SR); t = np.arange(n) / SR
        s = sum(saw_bl(mtof(m), n, d) for m in tri[:3] for d in (-0.002, 0.002))
        e = np.minimum(1, t / 0.04) * np.exp(-t * 4)
        y = lp(s, 600) * (1 - e) + lp(s, 3000) * e
        put('brass', t0 + off * B, y * np.minimum(1, t / 0.03) * np.minimum(1, (0.3 - t) / 0.03), 0.12)
    # flute-like: sine + weak 2nd/3rd harmonic + breath noise band-passed around f, vibrato, soft attack
    for k, m in enumerate(MEL[(bi + 1) % 4]):
        if not m: continue
        n = int(0.45 * SR); t = np.arange(n) / SR; f = mtof(m + 12)
        ph = 2 * np.pi * np.cumsum(f * (1 + 0.006 * np.sin(2 * np.pi * 5 * t))) / SR
        x = np.sin(ph) + 0.12 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph) + 0.25 * bp(rng.normal(0, 1, n), f * 0.7, min(f * 1.6, 20000))
        put('flute', t0 + k * 2 * S16, x * np.minimum(1, t / 0.06) * np.minimum(1, (0.45 - t) / 0.05), 0.4)
    # choir-like: saw source through 'ah' formants (700, 1220, 2600 Hz), 3 voices per note, slow attack, vibrato
    n = int(4 * B * SR); t = np.arange(n) / SR
    src = sum(saw_bl(mtof(m), n, d, 0.008) for m in tri[:3] for d in (-0.004, 0.0, 0.004))
    v = bp(src, 600, 800) * 1.0 + bp(src, 1100, 1350) * 0.5 + bp(src, 2400, 2800) * 0.25
    put('choir', t0, v * np.minimum(1, t / 0.4) * np.minimum(1, (4 * B - t) / 0.2), 0.12)
    # electric-guitar-like: plucked power chords (root + fifth + octave), hard clipped, low-passed, 8ths
    for k in range(8):
        n = int(0.25 * SR)
        x = sum(rk.pluck(m, 0.25, bright=0.9, decay=0.996) for m in (root + 12, root + 19, root + 24))
        put('egtr', t0 + k * 2 * S16, lp(np.tanh(6 * x), 4000), 0.3)
# bank bell on beats 1 and 3
bell = rk.bank('fit/bell/small_bell')
for bi in range(bars):
    for off in (0, 2): put('bell', bi * 4 * B + off * B, bell, 0.6)
W = dict(rk.W, clap=0.5, piano=0.8, strings=1.0, brass=0.9, flute=0.7, choir=1.0, egtr=0.6, bell=0.6)
QK = ['kick', 'snare', 'hat', 'bass', 'pluck', 'mallet', 'piano', 'pad', 'lead', 'strings', 'brass', 'flute', 'eguitar', 'choir']
LT = dict(rk.LAYER_TRUTH, clap='snare', piano='piano', strings='strings', brass='brass', flute='flute', choir='choir', egtr='eguitar', bell='mallet')
# ambiguous families per layer -> truth None (not scored) for that question when the layer is present
AMB = {'strings': ['pad'], 'brass': ['lead'], 'flute': ['lead'], 'piano': ['mallet', 'pluck'], 'choir': ['pad'],
       'egtr': ['pluck', 'lead'], 'bell': []}
items = {
 'X_clap': ['clap'], 'X_piano': ['piano'], 'X_strings': ['strings'], 'X_brass': ['brass'], 'X_flute': ['flute'],
 'X_choir': ['choir'], 'X_egtr': ['egtr'], 'B_bell': ['bell'],
 'piano_kick_hat_bass': ['piano', 'kick', 'hat', 'bass'], 'strings_kick_bass': ['strings', 'kick', 'bass'],
 'brass_kit_bass': ['brass', 'kick', 'hat', 'snare', 'bass'], 'flute_hat_pad': ['flute', 'hat', 'pad'],
 'choir_pad_bass': ['choir', 'pad', 'bass'], 'egtr_kit_bass': ['egtr', 'kick', 'snare', 'hat', 'bass'],
 'clap_kick_hat': ['clap', 'kick', 'hat'], 'bell_plk_bass': ['bell', 'plk', 'bass'], 'piano_strings': ['piano', 'strings'],
}
meta = {}
old = json.load(open(f'{OUT}/items.json'))
for name, m in old.items():
    tr = dict(m['truth']); tr['piano'] = False
    meta[name] = dict(m, truth=tr)
seg = [(2.0, 22.0), (22.0, 42.0)]
for ii, (name, lay) in enumerate(items.items()):
    a, b = seg[ii % 2]
    x = sum(T[l] * W[l] for l in lay); x = np.tanh(x * 0.9) / 0.9; x = x[int(a * SR):int(b * SR)]
    x = x / np.abs(x).max() * 0.7
    y = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(f'{OUT}/{name}.wav', 'wb') as fh: fh.setnchannels(1); fh.setsampwidth(2); fh.setframerate(SR); fh.writeframes(y.tobytes())
    present = {LT[l] for l in lay}
    tr = {q: (q in present) for q in QK}
    for l in lay:
        for q in AMB.get(l, []):
            if q not in {LT[x] for x in lay if x not in AMB or q not in AMB[x]}: tr[q] = None
    meta[name] = dict(layers=lay, segment_s=[a, b], truth=tr, source='synthetic layers written in render_known2.py [uncertain]' if name != 'B_bell' else 'earshot bank fit/bell/small_bell')
json.dump(meta, open(f'{OUT}/items2.json', 'w'), indent=1)
print('ok', len(meta))

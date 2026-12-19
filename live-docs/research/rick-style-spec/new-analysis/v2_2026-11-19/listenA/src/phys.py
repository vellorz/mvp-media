# Route 2 B: physical SFX classes from measurements (rules fixed in route2_forms.py)
import numpy as np
import route2_forms as F

def measure(x, sr):
    x = np.asarray(x, np.float64)
    nfft = 2048; hop = int(round(0.010 * sr))
    if len(x) < nfft: x = np.pad(x, (0, nfft - len(x)))
    win = np.hanning(nfft)
    nfr = 1 + (len(x) - nfft) // hop
    fr = np.lib.stride_tricks.sliding_window_view(x, nfft)[::hop][:nfr]
    lev = 10 * np.log10(np.mean(fr ** 2, 1) + 1e-20)
    P = np.abs(np.fft.rfft(fr * win, axis=1)) ** 2
    f = np.fft.rfftfreq(nfft, 1 / sr)
    sel = (f >= 100) & (f <= min(16000, sr / 2 - 1))
    Ps = P[:, sel] + 1e-20; fs = f[sel]
    flat = np.exp(np.mean(np.log(Ps), 1)) / np.mean(Ps, 1)
    cent = (Ps * fs).sum(1) / Ps.sum(1)
    dom = fs[np.argmax(Ps, 1)]
    pk = int(np.argmax(lev)); L = lev[pk]
    act = np.where(lev >= L - 20)[0]; a0, a1 = act[0], act[-1]
    dur_active = (a1 - a0 + 1) * 10.0
    decay = (a1 - pk) * 10.0
    attack = (pk - a0) * 10.0
    flatness = float(np.median(flat[a0:a1 + 1]))
    # ring: longest run of frames >= L-30, flat < 0.2, dominant peak within 3 % of previous frame's
    best = run = 0
    for i in range(len(lev)):
        ok = lev[i] >= L - 30 and flat[i] < 0.2
        if ok and run > 0 and abs(dom[i] / dom[i - 1] - 1) <= 0.03: run += 1
        elif ok: run = 1
        else: run = 0
        best = max(best, run)
    ring = best * 10.0
    span = cent[a0:a1 + 1]; q = max(1, len(span) // 4)
    octave = float(abs(np.log2(np.median(span[-q:]) / np.median(span[:q]))))
    return dict(dur_active_ms=dur_active, decay_ms=decay, attack_ms=attack, flatness=round(flatness, 3),
                ring_ms=ring, octave_move=round(octave, 2))

def classify(m):
    if m['ring_ms'] >= F.RING_MS: return 'tonal'
    if m['dur_active_ms'] >= F.SWEEP_MS and m['flatness'] >= F.SWEEP_FLAT and (m['octave_move'] >= F.OCTAVE or m['attack_ms'] >= F.SWELL_ATTACK_MS):
        return 'sweep'
    if m['decay_ms'] < F.SHORT_MS: return 'short'
    return 'unclassified'

def truth(sound_id):
    p = sound_id.split('/')
    cat = 'fit/' + p[1] if p[0] == 'fit' else p[0]
    for k, v in F.PHYS_MAP.items():
        if cat in v: return k
    return None

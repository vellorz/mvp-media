#!/usr/bin/env python
"""measure.py <wav> --json out.json   (measurer A: Demucs route)

Separation (htdemucs: drums/bass/other/vocals) is cached per input.
TEMPO : drums+bass -> onset envelope (20 kHz, hop 100 = 5.0 ms) -> two estimator
        families (ACF comb with interpolation, DFT/tempogram-magnitude harmonic comb),
        combined score, plus window stability (12 s windows every 4 s, +-6 % search).
KEY   : bass+other only. Signature = best diatonic 7-pitch-class set on chroma.
        Tonic (relative pair) = vote of musical evidence: bass pc weight, bass pc weight on
        strong beats, tonic-vs-relative triad chord durations (diatonic chord labelling),
        first sustained chord, last sustained chord.
"""
import argparse, json, os
import numpy as np
import soundfile as sf
import scipy.signal as ss

HERE = os.path.dirname(os.path.abspath(__file__))
PCN = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
MAJ = [0, 2, 4, 5, 7, 9, 11]
ENV_SR, ENV_HOP = 20000, 100          # 5.0 ms


# ------------------------------------------------------------------ separation
def separate(wav, name, cache):
    d = os.path.join(cache, name)
    names = ['drums', 'bass', 'other', 'vocals']
    if all(os.path.exists(os.path.join(d, n + '.wav')) for n in names):
        return {n: d + '/' + n + '.wav' for n in names}
    os.makedirs(d, exist_ok=True)
    import torch, librosa
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
    torch.set_num_threads(2)
    x, sr = sf.read(wav, always_2d=True, dtype='float32')
    x = x.T
    if x.shape[0] == 1:
        x = np.repeat(x, 2, 0)
    x = x[:2]
    if sr != 44100:
        x = librosa.resample(x, orig_sr=sr, target_sr=44100)
    model = get_model('htdemucs'); model.eval()
    t = torch.from_numpy(np.ascontiguousarray(x))
    ref = t.mean(0)
    t = (t - ref.mean()) / (ref.std() + 1e-8)
    with torch.no_grad():
        out = apply_model(model, t[None], split=True, overlap=0.25, device='cpu', num_workers=0, progress=False)[0]
    out = out * (ref.std() + 1e-8) + ref.mean()
    for i, n in enumerate(model.sources):
        sf.write(os.path.join(d, n + '.wav'), out[i].numpy().T, 44100, subtype='FLOAT')
    return {n: d + '/' + n + '.wav' for n in names}


def load_mono(p, sr):
    import librosa
    x, s = sf.read(p, always_2d=True, dtype='float32')
    x = x.mean(1)
    return librosa.resample(x, orig_sr=s, target_sr=sr) if s != sr else x


# ------------------------------------------------------------------ tempo
def onset_env(x):
    import librosa
    S = np.abs(librosa.stft(x, n_fft=1024, hop_length=ENV_HOP, win_length=1024, center=True)) ** 2
    M = librosa.filters.mel(sr=ENV_SR, n_fft=1024, n_mels=64, fmin=30, fmax=9500)
    P = M @ S
    L = np.log1p(1e3 * P / (np.max(P) + 1e-12))
    d = np.maximum(0, np.diff(L, axis=1, prepend=L[:, :1]))
    env = d.mean(0)
    loc = ss.convolve(env, np.ones(200) / 200, mode='same')   # 1 s mean
    return np.maximum(env - loc, 0)


GRID = np.arange(60.0, 180.0 + 1e-9, 0.05)
FR = ENV_SR / ENV_HOP   # 200 Hz


def acf_comb(env, grid=GRID, K=4):
    e = env - env.mean()
    n = len(e)
    nf = 1 << (2 * n - 1).bit_length()
    F = np.fft.rfft(e, nf)
    a = np.fft.irfft(F * np.conj(F), nf)[:n]
    a = a / np.arange(n, 0, -1)        # unbiased
    a = a / (a[0] + 1e-12)
    sc = np.zeros(len(grid))
    for k in range(1, K + 1):
        lag = k * 60.0 / grid * FR
        ok = lag < n - 2
        i0 = np.floor(lag[ok]).astype(int); fr = lag[ok] - i0
        sc[ok] += (a[i0] * (1 - fr) + a[i0 + 1] * fr) / np.sqrt(k)
    return np.maximum(sc, 0)


def dft_comb(env, grid=GRID, K=4):
    """Fourier-tempogram magnitude (8 s Hann windows, hop 2 s, exact-frequency DFT), harmonic sum f..4f."""
    W = int(8 * FR); hop = int(2 * FR)
    if len(env) < W:
        W = len(env); hop = W
    win = np.hanning(W)
    ks = np.arange(1, K + 1)
    tt = np.arange(W) / FR
    fall = ((grid / 60.0)[:, None] * ks[None, :]).ravel()
    E = np.exp(-2j * np.pi * fall[:, None] * tt[None, :])
    acc = np.zeros(len(fall)); cnt = 0
    for s in range(0, len(env) - W + 1, hop):
        seg = env[s:s + W]; seg = (seg - seg.mean()) * win
        acc += np.abs(E @ seg); cnt += 1
    acc = (acc / max(cnt, 1)).reshape(len(grid), K)
    return (acc / np.sqrt(ks)[None, :]).sum(1)


def norm(s):
    s = s - np.median(s)
    return np.maximum(s, 0) / (s.max() + 1e-12)


def peaks(sc):
    idx, _ = ss.find_peaks(sc, distance=40)        # >= 2 BPM apart
    return idx[np.argsort(-sc[idx])]


def refine(sc, grid, i):
    if 0 < i < len(sc) - 1:
        a, b, c = sc[i - 1], sc[i], sc[i + 1]
        den = a - 2 * b + c
        if den < 0:
            return grid[i] + 0.5 * (a - c) / den * (grid[1] - grid[0])
    return grid[i]


def tempo_analysis(drums, bass):
    env = onset_env(drums + bass)
    sA = acf_comb(env); sB = dft_comb(env)
    comb = np.sqrt(norm(sA) * norm(sB))
    tA, tB = refine(sA, GRID, int(np.argmax(sA))), refine(sB, GRID, int(np.argmax(sB)))
    pk = peaks(comb)
    best = comb[pk[0]]
    T = refine(comb, GRID, pk[0])
    cands = [{'bpm': round(float(refine(comb, GRID, i)), 2), 'strength': round(float(comb[i] / best), 3),
              'ratio': round(float(refine(comb, GRID, i) / T), 3)} for i in pk[1:] if comb[i] >= 0.85 * best]
    weaker = [{'bpm': round(float(refine(comb, GRID, i)), 2), 'strength': round(float(comb[i] / best), 3),
               'ratio': round(float(refine(comb, GRID, i) / T), 3)} for i in pk[1:6] if comb[i] < 0.85 * best]
    Wn, Hn = int(12 * FR), int(4 * FR)
    hits, wins = [], []
    g = np.arange(T * 0.94, T * 1.06 + 1e-9, 0.05)
    for s in range(0, len(env) - Wn + 1, Hn):
        seg = env[s:s + Wn]
        w = np.sqrt(norm(acf_comb(seg, g)) * norm(dft_comb(seg, g)))
        if w.max() <= 0:
            wins.append(None); hits.append(False); continue
        tw = refine(w, g, int(np.argmax(w)))
        wins.append(round(float(tw), 2)); hits.append(abs(tw / T - 1) <= 0.015)
    frac = float(np.mean(hits)) if hits else 0.0
    r = tA / tB
    fam_agree = abs(r - 1) <= 0.015 or abs(r - 2) <= 0.03 or abs(r - 0.5) <= 0.015
    return {'tempo_bpm': round(float(T), 1), 'tempo_bpm_2dp': round(float(T), 2),
            'family_ACF_comb_bpm': round(float(tA), 2), 'family_DFT_comb_bpm': round(float(tB), 2),
            'families_agree': bool(fam_agree),
            'other_candidates': cands, 'weaker_peaks_info': weaker,
            'stable': bool(frac >= 0.75), 'stable_fraction': round(frac, 3), 'window_tempos': wins}, env


# ------------------------------------------------------------------ key
def chroma_of(x, sr, hop, tuning, fmin_note, octs, bpo=36):
    import librosa
    C = np.abs(librosa.cqt(x, sr=sr, hop_length=hop, fmin=librosa.note_to_hz(fmin_note), n_bins=octs * bpo,
                           bins_per_octave=bpo, tuning=tuning))
    nb = octs * 12
    Cp = np.pad(C, ((1, 1), (0, 0)))
    ch = np.zeros((12, C.shape[1]))
    for s in range(nb):               # semitone s: bins 3s-1, 3s, 3s+1
        ch[s % 12] += Cp[3 * s:3 * s + 3].max(0) ** 2
    return ch


def key_analysis(bass, other, env, T, sr=22050):
    import librosa
    hop = 512
    tuning = float(librosa.estimate_tuning(y=other + bass, sr=sr, bins_per_octave=36))
    if abs(tuning) > 0.5: tuning = 0.0
    chB = chroma_of(bass, sr, hop, tuning, 'C1', 4)       # C1..B4
    chO = chroma_of(other, sr, hop, tuning, 'C2', 5)      # C2..B6

    def nrm(c):
        e = c.sum(0)
        return c / (e + 1e-9), e
    nB, eB = nrm(chB); nO, eO = nrm(chO)
    wB = np.sqrt(eB / (eB.max() + 1e-12)); wO = np.sqrt(eO / (eO.max() + 1e-12))
    chB_w = nB * wB; chO_w = nO * wO
    ch = chB_w + chO_w
    prof = ch.sum(1); prof = prof / prof.sum()
    sig = np.array([prof[[(t + m) % 12 for m in MAJ]].sum() for t in range(12)])
    order = np.argsort(-sig)
    ts = int(order[0]); margin = float(sig[order[0]] - sig[order[1]])
    maj_t, min_t = ts, (ts + 9) % 12
    scale = [(ts + m) % 12 for m in MAJ]

    frame_t = np.arange(ch.shape[1]) * hop / sr
    beat = 60.0 / T
    nseg = int(np.floor(frame_t[-1] / beat))
    segs = []
    for b in range(nseg):
        m = (frame_t >= b * beat) & (frame_t < (b + 1) * beat)
        if m.sum() >= 2: segs.append((b, m))
    triads = [[scale[d], scale[(d + 2) % 7], scale[(d + 4) % 7]] for d in range(7)]
    tot_mean = ch.sum(0).mean()
    chords = []
    for b, m in segs:
        c = ch[:, m].sum(1); bc = chB_w[:, m].sum(1)
        if c.sum() < 0.05 * tot_mean * m.sum():
            continue                                        # silence
        sc_ = [(c[tr[0]] + 0.8 * c[tr[1]] + 0.8 * c[tr[2]]) / (c.sum() + 1e-9) + 0.5 * bc[tr[0]] / (bc.sum() + 1e-9)
               for tr in triads]
        chords.append((b, int(np.argmax(sc_))))
    deg_dur = np.zeros(7)
    for b, d in chords: deg_dur[d] += 1
    deg_dur = deg_dur / max(deg_dur.sum(), 1)
    ev = {}
    bp = chB_w.sum(1); bp = bp / bp.sum()
    ev['bass_pc_weight'] = (float(bp[maj_t]), float(bp[min_t]))
    # strong beats: bar phase = beat index mod 4 with highest onset energy (4/4 assumed) [uncertain for non-4/4]
    et = np.arange(len(env)) * ENV_HOP / ENV_SR
    bi = np.array([b for b, m in segs])
    if len(bi) >= 8:
        bstr = np.array([env[(et >= b * beat) & (et < b * beat + 0.08)].sum() for b in bi])
        ph = int(np.argmax([bstr[p::4].sum() for p in range(4)]))
    else:
        ph = 0
    sbp = np.zeros(12)
    for b, m in segs:
        if b % 4 == ph: sbp += chB_w[:, m].sum(1)
    sbp = sbp / (sbp.sum() + 1e-9)
    ev['bass_pc_strong_beats'] = (float(sbp[maj_t]), float(sbp[min_t]))
    ev['chord_duration_I_vs_vi'] = (float(deg_dur[0]), float(deg_dur[5]))

    # runs of equal chord labels
    runs = []
    for b, d in chords:
        if runs and runs[-1][0] == d and runs[-1][2] == b - 1: runs[-1][1] += 1; runs[-1][2] = b
        else: runs.append([d, 1, b])
    med = float(np.median([r[1] for r in runs])) if runs else 1.0
    # first chord = chord of the first run (start of the music / loop); counted if it lasts >= half a typical chord
    fc = runs[0][0] if runs and runs[0][1] >= 0.5 * med else None
    # last chord = final run; counted only if it is a complete chord (>= typical run length), i.e. not a cut-off fragment
    lc = runs[-1][0] if runs and runs[-1][1] >= med else None
    ev['first_chord_degree'] = fc
    ev['last_chord_degree_if_complete'] = lc
    ev['median_chord_run_beats'] = med
    land = np.zeros(7)
    for a, bb in zip(chords[:-1], chords[1:]):
        if a[1] != bb[1]: land[bb[1]] += 1
    ev['chord_arrivals_I_vs_vi'] = (float(land[0]), float(land[5]))

    def v(a, b):
        return 0.0 if a + b <= 0 else float((a - b) / (a + b))
    votes = {'bass_pc_weight': v(*ev['bass_pc_weight']), 'bass_pc_strong_beats': v(*ev['bass_pc_strong_beats']),
             'chord_duration': v(*ev['chord_duration_I_vs_vi']), 'chord_arrivals': v(*ev['chord_arrivals_I_vs_vi']),
             'first_chord': 1.0 if fc == 0 else (-1.0 if fc == 5 else 0.0),
             'last_chord': 1.0 if lc == 0 else (-1.0 if lc == 5 else 0.0)}
    wts = {'bass_pc_weight': 1.0, 'bass_pc_strong_beats': 1.5, 'chord_duration': 1.0, 'chord_arrivals': 0.5,
           'first_chord': 1.5, 'last_chord': 1.0}
    tot = sum(votes[k] * wts[k] for k in votes)
    major = tot > 0
    tonic = maj_t if major else min_t
    return {'key_signature': f'{PCN[maj_t]} major / {PCN[min_t]} minor', 'tonic': PCN[tonic],
            'mode': 'major' if major else 'minor',
            'signature_margin': round(margin, 4), 'tuning_cents': round(100 * tuning, 1),
            'vote_total': round(float(tot), 3), 'votes': {k: round(x, 3) for k, x in votes.items()},
            'evidence': {k: ([round(z, 4) for z in x] if isinstance(x, tuple) else x) for k, x in ev.items()},
            'bar_phase_beat_index': ph, 'chroma_profile': [round(float(p), 4) for p in prof]}


# ------------------------------------------------------------------ main
def measure(wav, name=None, cache=os.path.join(HERE, 'cache')):
    if name is None:
        p = os.path.abspath(wav)
        name = os.path.splitext(os.path.basename(p))[0]
        if name == 'original': name = os.path.basename(os.path.dirname(os.path.dirname(p)))
    st = separate(wav, name, cache)
    dr, ba = load_mono(st['drums'], ENV_SR), load_mono(st['bass'], ENV_SR)
    n = min(len(dr), len(ba))
    t, env = tempo_analysis(dr[:n], ba[:n])
    ba2, ot2 = load_mono(st['bass'], 22050), load_mono(st['other'], 22050)
    n = min(len(ba2), len(ot2))
    k = key_analysis(ba2[:n], ot2[:n], env, t['tempo_bpm_2dp'])
    return {'file': os.path.basename(wav), **t, **k}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('wav'); ap.add_argument('--json', required=True)
    ap.add_argument('--name'); ap.add_argument('--cache', default=os.path.join(HERE, 'cache'))
    a = ap.parse_args()
    r = measure(a.wav, a.name, a.cache)
    json.dump(r, open(a.json, 'w'), indent=1)
    print(json.dumps({k: r[k] for k in ('file', 'tempo_bpm', 'family_ACF_comb_bpm', 'family_DFT_comb_bpm', 'stable',
                                         'key_signature', 'tonic', 'mode', 'vote_total')}))

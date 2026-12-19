# Route 2 A: instrument questions from Demucs stems (rules in route2_forms.py). Usable on known items and real stems.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfiltfilt
import engine
from earshot import vocab
import route2_forms as F
SR = 44100
QS = ['kick', 'snare', 'hat', 'bass', 'pluck', 'mallet', 'piano', 'pad', 'lead', 'strings', 'brass', 'flute', 'eguitar', 'choir']
GROUPS = ['drums_any', 'bass_any', 'struck_any', 'sustained_any', 'melodic_any']

def rms(a): return float(np.sqrt(np.mean(np.square(a))) + 1e-12)
def db(a): return 20 * np.log10(a)
def band(x, lo, hi):
    if lo and hi: sos = butter(4, [lo, hi], btype='band', fs=SR, output='sos')
    elif lo: sos = butter(4, lo, btype='high', fs=SR, output='sos')
    else: sos = butter(4, hi, btype='low', fs=SR, output='sos')
    return sosfiltfilt(sos, x)
def load(d, s):
    x, sr = sf.read(os.path.join(d, s + '.wav'), always_2d=True); assert sr == SR; return x.mean(1)

def event_times(x, mix_rms):
    fl, hop = int(0.010 * SR), int(0.005 * SR)
    n = 1 + max(0, (len(x) - fl) // hop)
    fr = np.lib.stride_tricks.sliding_window_view(x, fl)[::hop][:n]
    L = db(np.sqrt(np.mean(fr ** 2, 1)) + 1e-12) - db(mix_rms)
    w = 10  # 50 ms in frames
    ev = []
    for i in range(w, len(L) - 1):
        if L[i] < F.EV_LEVEL_DB: continue
        if L[i] < L[max(0, i - w):i + w + 1].max(): continue
        if L[i] - L[i - w:i].min() >= F.EV_RISE_DB:
            if not ev or (i * hop / SR) - ev[-1] > 0.05: ev.append(i * hop / SR)
    return np.array(ev)

def norm_file(d, s):
    f = os.path.join(d, s + '_n.wav')
    if not os.path.exists(f):
        y = load(d, s); sf.write(f, (y / (np.abs(y).max() + 1e-12) * 0.5).astype(np.float32), SR, subtype='FLOAT')
    return f

def analyse(d):
    mix = load(d, 'mix'); dur = len(mix) / SR
    st = {s: load(d, s) for s in ['drums', 'bass', 'other', 'vocals', 'guitar', 'piano']}
    wins = engine.windows(dur)
    spans = [('whole', 0.0, dur)] + [(f'w{i}', a, b) for i, (a, b) in enumerate(wins)]
    out = {'duration': round(dur, 3), 'windows': [[round(a, 2), round(b, 2)] for a, b in wins], 'spans': {}}
    # drum events on full stem
    dband = {q: band(st['drums'], *F.DRUM[q]['band']) for q in F.DRUM}
    bass30 = band(st['bass'], 30, 250)
    # CLAP z per stem per span
    phr = sorted({F.MELODIC[q]['clap'] for q in F.MELODIC})
    Z = {}
    for s in ['other', 'guitar', 'piano', 'vocals']:
        f = norm_file(d, s)
        Ew = vocab._norm(vocab.embed_spans([(f, a, b) for a, b in wins])) if len(wins) > 1 or True else None
        Eh = vocab.embed_file(f)
        zh = engine.clap_scores(Eh, phr)[0]; zw = engine.clap_scores(Ew, phr)
        Z[s] = {'whole': dict(zip(phr, zh))}
        for i in range(len(wins)): Z[s][f'w{i}'] = dict(zip(phr, zw[i]))
    for name, a, b in spans:
        i0, i1 = int(a * SR), int(b * SR); span = b - a
        mr = rms(mix[i0:i1])
        rel = {s: round(db(rms(y[i0:i1]) / mr), 1) for s, y in st.items()}
        r = {'rel_db': rel, 'q': {}}
        for q in F.DRUM:
            ev = event_times(dband[q][i0:i1], mr)
            rate = len(ev) / span
            r['q'][q] = dict(yes=bool(rel['drums'] >= F.DRUMS_STEM_MIN_REL_DB and rate >= F.DRUM[q]['min_rate']),
                             rate=round(rate, 2))
        bseg = st['bass'][i0:i1]
        share = float(np.sum(bass30[i0:i1] ** 2) / (np.sum(bseg ** 2) + 1e-12))
        y4 = librosa.resample(bseg.astype(np.float32), orig_sr=SR, target_sr=4000)
        f0, vf, vp = librosa.pyin(y4, fmin=30, fmax=250, sr=4000, frame_length=1024, hop_length=256)
        fr = librosa.feature.rms(y=y4, frame_length=1024, hop_length=256, center=True)[0][:len(vf)]
        act = db(fr + 1e-12) >= db(fr.max() + 1e-12) - 30
        voiced = float(np.mean(vf[act])) if act.any() else 0.0
        r['q']['bass'] = dict(yes=bool(rel['bass'] >= F.BASS_MIN_REL_DB and share >= F.BASS_BAND_SHARE and voiced >= F.BASS_VOICED_SHARE),
                              band_share=round(share, 3), voiced_share=round(voiced, 3))
        for q, m in F.MELODIC.items():
            gate = m.get('min_rel_db', F.STEM_MIN_REL_DB)
            per = {s: dict(z=round(Z[s][name][m['clap']], 2), rel_db=rel[s]) for s in m['stems']}
            yes = any(v['z'] >= F.CLAP_Z and v['rel_db'] >= gate for v in per.values())
            r['q'][q] = dict(yes=bool(yes), stems=per)
        y = {q: r['q'][q]['yes'] for q in QS}
        struck = y['pluck'] or y['mallet'] or y['piano']
        sus = any(y[q] for q in ['pad', 'lead', 'strings', 'brass', 'flute', 'choir'])
        r['groups'] = dict(drums_any=bool(rel['drums'] >= F.DRUMS_STEM_MIN_REL_DB and (y['kick'] or y['snare'] or y['hat'])),
                           bass_any=y['bass'], struck_any=struck, sustained_any=sus, melodic_any=struck or sus)
        out['spans'][name] = r
    return out

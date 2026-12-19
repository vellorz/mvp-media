import os, sys, hashlib, json
sys.path.insert(0, os.path.dirname(__file__))
import engine
import numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfiltfilt
from earshot import audio, vocab
from questions_r2 import R2, CLAP_Z, SILENT_REL_DB
from questions import ORDER
CACHE = '/root/work/v2/listenA/parts'
os.makedirs(CACHE, exist_ok=True)
SR = 48000

def band(x, lo, hi):
    if lo and hi: sos = butter(4, [lo, hi], btype='band', fs=SR, output='sos')
    elif lo: sos = butter(4, lo, btype='high', fs=SR, output='sos')
    else: sos = butter(4, hi, btype='low', fs=SR, output='sos')
    return sosfiltfilt(sos, x)

def rms(a): return float(np.sqrt(np.mean(a ** 2)) + 1e-15)

def parts(path):
    key = hashlib.sha1(path.encode()).hexdigest()[:12]
    x = audio.load(path, mono=True).astype(np.float64)
    need = sorted({(d['part'], d['band']) for d in R2.values()}, key=str)
    files = {}
    hp = None
    for k in need:
        f = f'{CACHE}/{key}_{k[0]}_{k[1][0]}_{k[1][1]}.wav'
        if not os.path.exists(f) or not os.path.exists(f + '.gain.json'):
            if hp is None:
                D = librosa.stft(x, n_fft=2048, hop_length=512)
                H, P = librosa.decompose.hpss(D, margin=1.0)
                hp = {'H': librosa.istft(H, hop_length=512, length=len(x)), 'P': librosa.istft(P, hop_length=512, length=len(x))}
            y = band(hp[k[0]], *k[1]); g = 0.5 / (np.abs(y).max() + 1e-12)
            sf.write(f, (y * g).astype(np.float32), SR, subtype='FLOAT')
            json.dump({'gain': float(g)}, open(f + '.gain.json', 'w'))
        files[k] = (f, json.load(open(f + '.gain.json'))['gain'])
    return x, files

def instruments_r2(path):
    x, files = parts(path)
    dur = len(x) / SR
    wins = engine.windows(dur)
    res = {'duration': round(dur, 3), 'windows': [[round(a, 2), round(b, 2)] for a, b in wins], 'q': {}}
    for q in ORDER:
        d = R2[q]; f, g = files[(d['part'], d['band'])]
        y = audio.load(f, mono=True).astype(np.float64) / g
        rel = [20 * np.log10(rms(y[int(a * SR):int(b * SR)]) / rms(x[int(a * SR):int(b * SR)])) for a, b in wins]
        rel_whole = 20 * np.log10(rms(y) / rms(x))
        Ew = vocab._norm(vocab.embed_spans([(f, a, b) for a, b in wins]))
        Eh = vocab.embed_file(f)
        zw = [r[0] for r in engine.clap_scores(Ew, [d['clap']])]
        zh = engine.clap_scores(Eh, [d['clap']])[0][0]
        yw = [bool(z >= CLAP_Z and r > SILENT_REL_DB) for z, r in zip(zw, rel)]
        yh = bool(zh >= CLAP_Z and rel_whole > SILENT_REL_DB)
        res['q'][q] = dict(clap_z_whole=zh, clap_z_windows=zw, part_rel_db_whole=round(rel_whole, 1),
                           part_rel_db_windows=[round(r, 1) for r in rel], yes_whole=yh, yes_windows=yw)
    return res

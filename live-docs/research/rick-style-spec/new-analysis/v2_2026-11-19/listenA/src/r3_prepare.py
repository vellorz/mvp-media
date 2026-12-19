# Route 3: sample OpenMIC clips (seed 0), split halves (seed 1), make clean / narrated wavs (seed 2).
import os, sys, json, tarfile, io, csv
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf, librosa
import route3_forms as F
D = '/root/work/v2/listenA'; R = f'{D}/r3'
os.makedirs(f'{R}/clean', exist_ok=True); os.makedirs(f'{R}/narr', exist_ok=True)
lab_csv = f'{R}/openmic-2018-aggregated-labels.csv'
assert os.path.exists(lab_csv)
lab = {}
for row in csv.DictReader(open(lab_csv)):
    rel = float(row['relevance'])
    if rel == 0.5: continue
    lab.setdefault(row['sample_key'], {})[row['instrument']] = rel > 0.5
def truth(key, members):
    l = lab.get(key, {})
    if any(l.get(m) is True for m in members): return True
    if l.get(members[0]) is False: return False
    return None
rng = np.random.default_rng(0)
keys = sorted(lab)
chosen = set()
for t, (mem, _, _) in F.TARGETS.items():
    pos = [k for k in keys if truth(k, mem) is True]; neg = [k for k in keys if truth(k, mem) is False]
    chosen |= set(rng.choice(pos, F.N_PER_SIDE, replace=False)); chosen |= set(rng.choice(neg, F.N_PER_SIDE, replace=False))
chosen = sorted(chosen)
r1 = np.random.default_rng(1); perm = r1.permutation(len(chosen))
half = {chosen[i]: ('tune' if j < len(chosen) // 2 else 'held') for j, i in enumerate(perm)}
meta = {k: dict(half=half[k], labels=lab[k], truth={t: truth(k, m) for t, (m, _, _) in F.TARGETS.items()}) for k in chosen}
json.dump(meta, open(f'{R}/clips.json', 'w'), indent=1)
print('clips', len(chosen))
# extract audio: one streaming pass over the archive
want = {f'{k}.ogg' for k in chosen}
with tarfile.open(f'{D}/data/openmic.tgz', 'r|gz') as tf:
    for m in tf:
        b = os.path.basename(m.name)
        if b in want and not os.path.exists(f'{R}/clean/{b[:-4]}.wav'):
            data = tf.extractfile(m).read()
            y, sr = sf.read(io.BytesIO(data), always_2d=True)
            y = librosa.resample(y.mean(1).astype(np.float32), orig_sr=sr, target_sr=44100)
            sf.write(f'{R}/clean/{b[:-4]}.wav', y, 44100, subtype='FLOAT')
vo, vsr = sf.read(F.VO, always_2d=True); vo = librosa.resample(vo.mean(1).astype(np.float32), orig_sr=vsr, target_sr=44100)
r2 = np.random.default_rng(2)
def rms(a): return float(np.sqrt(np.mean(a ** 2)) + 1e-12)
for k in chosen:
    y, _ = sf.read(f'{R}/clean/{k}.wav')
    o = int(r2.integers(0, len(vo) - len(y)))
    v = vo[o:o + len(y)]
    # VO RMS over the whole 10 s VO segment (pauses included)
    g = rms(y) * 10 ** (F.VO_OVER_DB / 20) / rms(v)
    x = y + v * g; x = x / max(1.0, np.abs(x).max() / 0.99)
    sf.write(f'{R}/narr/{k}.wav', x.astype(np.float32), 44100, subtype='FLOAT')
    meta[k]['vo_offset_s'] = round(o / 44100, 3)
json.dump(meta, open(f'{R}/clips.json', 'w'), indent=1)
print('done')

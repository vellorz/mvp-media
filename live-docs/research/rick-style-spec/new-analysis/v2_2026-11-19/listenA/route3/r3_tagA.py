import os, sys, json, warnings
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf
import engine
from earshot import audio
import route3_forms as F
R = '/root/work/v2/listenA/r3'
meta = json.load(open(f'{R}/clips.json'))
t = engine.tagger()
labs = sorted({c for v in F.TARGETS.values() for c in v[2] if c in t.index})
def nonvocal(k):
    d = f'/root/work/v2/listenA/sep_r3/{k}'
    return sum(sf.read(f'{d}/{s}.wav', always_2d=True)[0].mean(1) for s in ['drums', 'bass', 'other', 'guitar', 'piano'])
def p48(x, sr): return audio.resample(np.asarray(x, np.float32), sr, audio.SR)
out = {}
for k in meta:
    c, sr = sf.read(f'{R}/clean/{k}.wav'); n, _ = sf.read(f'{R}/narr/{k}.wav')
    sig = [p48(c, sr), p48(n, sr), p48(nonvocal(k), sr)]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore'); P = t.probs(sig)
    out[k] = {s: {l: float(P[i][t.index[l]]) for l in labs} for i, s in enumerate(['clean', 'narr_mix', 'narr_nonvocal'])}
json.dump(out, open(f'{R}/tags_A.json', 'w'))
print('A done', len(out))

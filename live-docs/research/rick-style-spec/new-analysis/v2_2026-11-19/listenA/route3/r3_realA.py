# Route 3 real videos, AST part (earshot venv): same non-vocal signal, whole (max over windows) + 10 s windows.
import os, sys, json, warnings
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf
import engine
from earshot import audio
import route3_forms as F
D = '/root/work/v2/listenA'
IDS = ['21_e9NoHjAXYIY', '22_i4hYq1oSXTg', '23_TRUkQ1wbV2E', '24_aD73kaL_PtY', '25_R-mWVMM-LAs', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', 'BF_round3_small']
t = engine.tagger()
labs = sorted({c for v in F.TARGETS.values() for c in v[2] if c in t.index})
out = {}
for vid in IDS:
    x, sr = sf.read(f'{D}/sep_real/{vid}__original/nonvocal.wav')
    x = audio.resample(x.astype(np.float32), sr, audio.SR); dur = len(x) / audio.SR
    wins = engine.windows(dur)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        P = t.probs([x] + [x[int(a * audio.SR):int(b * audio.SR)] for a, b in wins])
    out[vid] = dict(whole={l: float(P[0][t.index[l]]) for l in labs},
                    windows=[dict(start=round(a, 2), end=round(b, 2), p={l: float(P[i + 1][t.index[l]]) for l in labs}) for i, (a, b) in enumerate(wins)],
                    top_whole=[(l, round(float(p), 3)) for l, p in t.top(P[0], 10)])
    print(vid, flush=True)
json.dump(out, open(f'{D}/r3/real_A.json', 'w'))

# Route 3 real videos, Essentia part: non-vocal Demucs sum of stems/original.wav, whole + 10 s windows.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf, librosa
import tag3
D = '/root/work/v2/listenA'
IDS = ['21_e9NoHjAXYIY', '22_i4hYq1oSXTg', '23_TRUkQ1wbV2E', '24_aD73kaL_PtY', '25_R-mWVMM-LAs', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', 'BF_round3_small']
def windows(dur, w=10.0):
    if dur <= w: return [(0.0, dur)]
    st = list(np.arange(0, dur - w + 1e-6, w))
    if dur - (st[-1] + w) > 1.0: st.append(dur - w)
    return [(float(s), float(s + w)) for s in st]
out = {}
for vid in IDS:
    d = f'{D}/sep_real/{vid}__original'
    x = sum(sf.read(f'{d}/{s}.wav', always_2d=True)[0].mean(1) for s in ['drums', 'bass', 'other', 'guitar', 'piano'])
    sf.write(f'{d}/nonvocal.wav', x.astype(np.float32), 44100, subtype='FLOAT')
    y = librosa.resample(x.astype(np.float32), orig_sr=44100, target_sr=16000)
    dur = len(y) / 16000
    r = {'whole': tag3.tag(y), 'windows': []}
    for a, b in windows(dur):
        r['windows'].append(dict(start=round(a, 2), end=round(b, 2), **tag3.tag(y[int(a * 16000):int(b * 16000)])))
    out[vid] = r
    print(vid, flush=True)
json.dump(out, open(f'{D}/r3/real_E.json', 'w'))

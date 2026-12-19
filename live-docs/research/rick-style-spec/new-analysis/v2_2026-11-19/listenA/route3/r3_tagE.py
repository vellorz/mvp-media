import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf, librosa
import tag3
R = '/root/work/v2/listenA/r3'
meta = json.load(open(f'{R}/clips.json'))
def nonvocal(k):
    d = f'/root/work/v2/listenA/sep_r3/{k}'
    return sum(sf.read(f'{d}/{s}.wav', always_2d=True)[0].mean(1) for s in ['drums', 'bass', 'other', 'guitar', 'piano'])
def to16(x, sr): return librosa.resample(np.asarray(x, np.float32), orig_sr=sr, target_sr=16000)
out = {}
for k in meta:
    c, sr = sf.read(f'{R}/clean/{k}.wav'); n, _ = sf.read(f'{R}/narr/{k}.wav')
    out[k] = {s: tag3.tag(to16(x, sr))['inst'] for s, x in (('clean', c), ('narr_mix', n), ('narr_nonvocal', nonvocal(k)))}
json.dump(out, open(f'{R}/tags_E.json', 'w'))
print('E done', len(out))

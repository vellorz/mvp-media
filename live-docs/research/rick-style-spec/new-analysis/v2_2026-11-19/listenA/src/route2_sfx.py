# Route 2 B scoring. stage 'prep' writes the concatenated mixes for Demucs; stage 'score' scores all signals.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf, librosa
import phys
D = '/root/work/v2/listenA'
rows = json.load(open(f'{D}/sfx_bank_raw.json'))
stage = sys.argv[1]
SR2 = 44100
if stage == 'prep':
    parts, offs, t = [], [], 0
    gap = np.zeros(int(0.5 * SR2))
    for r in rows:
        y, sr = sf.read(f'{D}/bank_mix/{r["id"].replace("/", "__")}.wav')
        y = librosa.resample(y.astype(np.float32), orig_sr=sr, target_sr=SR2)
        offs.append([t, t + len(y)]); parts += [y, gap]; t += len(y) + len(gap)
    sf.write(f'{D}/bank_mix_concat.wav', np.concatenate(parts), SR2, subtype='FLOAT')
    json.dump(offs, open(f'{D}/bank_mix_concat_offsets.json', 'w'))
    sys.exit()
offs = json.load(open(f'{D}/bank_mix_concat_offsets.json'))
sd = f'{D}/sep_sfx/bank_mix_concat'
st = {s: sf.read(f'{sd}/{s}.wav', always_2d=True)[0].mean(1) for s in ['drums', 'bass', 'other', 'vocals', 'guitar', 'piano']}
res = []
for r, (a, b) in zip(rows, offs):
    tr = phys.truth(r['id'])
    y, sr = sf.read(f'{D}/bank/{r["id"].replace("/", "__")}.wav', always_2d=True); y = y.mean(1)
    clean = y[int(r['trim'][0] * sr):int(r['trim'][1] * sr)]
    m, msr = sf.read(f'{D}/bank_mix/{r["id"].replace("/", "__")}.wav')
    sig = dict(clean=(clean, sr), mix=(m, msr), other=(st['other'][a:b], SR2), residual=(st['drums'][a:b] + st['other'][a:b], SR2))
    row = dict(id=r['id'], truth=tr)
    for k, (x, s) in sig.items():
        mm = phys.measure(x, s); row[k] = dict(pred=phys.classify(mm), **mm)
    res.append(row)
json.dump(res, open(f'{D}/route2_sfx_raw.json', 'w'), indent=1)
out = {}
for k in ['clean', 'mix', 'other', 'residual']:
    sc = [r for r in res if r['truth']]
    ok = sum(r[k]['pred'] == r['truth'] for r in sc)
    conf = {}
    for r in sc: conf.setdefault(r['truth'], {}).setdefault(r[k]['pred'], 0); conf[r['truth']][r[k]['pred']] += 1
    # coarser: 2-class merges
    merges = {}
    for g in (('short', 'sweep'), ('short', 'tonal'), ('sweep', 'tonal')):
        mp = lambda c: 'merged' if c in g else c
        merges['+'.join(g)] = round(sum(mp(r[k]['pred']) == mp(r['truth']) for r in sc) / len(sc), 4)
    out[k] = dict(n=len(sc), right=ok, acc=round(ok / len(sc), 4), passed=ok / len(sc) >= 0.99, confusion=conf, two_class=merges)
    print(k, ok, len(sc), round(ok / len(sc), 4), merges, json.dumps(conf))
out['dropped'] = sorted({r['id'].split('/')[0] if not r['id'].startswith('fit') else '/'.join(r['id'].split('/')[:2]) for r in res if not r['truth']})
out['n_dropped_sounds'] = sum(1 for r in res if not r['truth'])
json.dump(out, open(f'{D}/route2_sfx_score.json', 'w'), indent=1)

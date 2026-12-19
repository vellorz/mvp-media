import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import engine_r2
from questions import ORDER
D = '/root/work/v2/listenA'
raw1 = json.load(open(f'{D}/known_instruments_raw.json'))
raw = {}
for name, d in raw1.items():
    r = engine_r2.instruments_r2(d['path'])
    raw[name] = dict(path=d['path'], truth=d['truth'], extra=d['extra'], **r)
    print(name, 'done', flush=True)
json.dump(raw, open(f'{D}/known_instruments_r2_raw.json', 'w'), indent=1)
score = {}
for q in ORDER:
    n = ok = 0; fails = []
    for name, d in raw.items():
        dq = d['q'][q]; t = d['truth'][q]
        if t is not None:
            n += 1; good = dq['yes_whole'] == t and all(y == t for y in dq['yes_windows']); ok += good
            if not good: fails.append(name)
        if d['extra'] == 'mallet_or_lead' and q in ('mallet', 'lead'):
            do = d['q']['lead' if q == 'mallet' else 'mallet']
            n += 1; good = (dq['yes_whole'] or do['yes_whole']) and all(a or b for a, b in zip(dq['yes_windows'], do['yes_windows']))
            ok += good
            if not good: fails.append(name + '(or-check)')
    ys = [d['q'][q]['clap_z_whole'] for d in raw.values() if d['truth'][q] is True]
    ns = [d['q'][q]['clap_z_whole'] for d in raw.values() if d['truth'][q] is False]
    score[q] = dict(n_checks=n, right=ok, fails=fails, validated=ok == n, n_pos=len(ys), n_neg=len(ns),
                    min_yes=min(ys) if ys else None, max_no=max(ns) if ns else None)
    print(q, ok, n, len(ys), score[q]['min_yes'], score[q]['max_no'], fails[:8])
json.dump(score, open(f'{D}/known_instruments_r2_score.json', 'w'), indent=1)

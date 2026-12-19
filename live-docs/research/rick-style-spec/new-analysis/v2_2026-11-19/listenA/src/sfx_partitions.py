import json
from sfx_classes import CLASSES
rows = json.load(open('/root/work/v2/listenA/sfx_bank_raw.json'))
def partitions(s):
    if not s: yield []; return
    f, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)): yield p[:i] + [[f] + p[i]] + p[i+1:]
        yield [[f]] + p
best = {}
for key in ('clean', 'mix', 'joint'):
    data = [(r['truth'], r['pred_clean']) for r in rows] if key == 'clean' else [(r['truth'], r['pred_mix']) for r in rows] if key == 'mix' else \
        [(r['truth'], r['pred_clean']) for r in rows] + [(r['truth'], r['pred_mix']) for r in rows]
    top = {}
    for p in partitions(CLASSES):
        g = {c: i for i, grp in enumerate(p) for c in grp}
        acc = sum(g[t] == g[pr] for t, pr in data) / len(data)
        k = len(p)
        if acc > top.get(k, (0,))[0]: top[k] = (acc, p)
    best[key] = {k: dict(acc=round(v[0], 4), groups=v[1]) for k, v in sorted(top.items())}
    for k, v in sorted(top.items()):
        print(key, k, round(v[0], 4), [g for g in v[1] if len(g) > 1] if k > 1 else 'all')
json.dump(best, open('/root/work/v2/listenA/sfx_partitions_best.json', 'w'), indent=1)

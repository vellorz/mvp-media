import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import route3_forms as F
R = '/root/work/v2/listenA/r3'
meta = json.load(open(f'{R}/clips.json'))
TE = json.load(open(f'{R}/tags_E.json')); TA = json.load(open(f'{R}/tags_A.json'))
SIG = ['clean', 'narr_mix', 'narr_nonvocal']
def score(k, s, q, cand):
    _, ce, ca = F.TARGETS[q]
    if cand == 'E': return max([TE[k][s][c] for c in ce]) if ce else None
    cl = [c for c in ca if c in TA[k][s]]
    return max(TA[k][s][c] for c in cl) if cl else None
def best_thr(vals):  # vals: [(score, truth)] -> (acc, thr)
    xs = sorted(set(v for v, _ in vals))
    cands = [xs[0] - 1e-6] + [(a + b) / 2 for a, b in zip(xs, xs[1:])] + [xs[-1] + 1e-6]
    best = (-1, None)
    for th in cands:
        acc = np.mean([(v >= th) == t for v, t in vals])
        if acc > best[0] + 1e-12: best = (acc, th)
    return best
frozen, table = {}, {}
for q in F.TARGETS:
    tune = [k for k in meta if meta[k]['half'] == 'tune' and meta[k]['truth'][q] is not None]
    held = [k for k in meta if meta[k]['half'] == 'held' and meta[k]['truth'][q] is not None]
    opts = []
    for cand in ('E', 'A'):
        if score(tune[0], 'clean', q, cand) is None: continue
        acc, th = best_thr([(score(k, 'narr_nonvocal', q, cand), meta[k]['truth'][q]) for k in tune])
        opts.append((acc, cand == 'A', cand, th))
    acc, _, cand, th = sorted(opts, key=lambda o: (-o[0], o[1]))[0]
    frozen[q] = dict(tagger=cand, threshold=round(th, 5), tune_acc=round(acc, 4), n_tune=len(tune))
    row = dict(n_held=len(held), n_held_pos=sum(meta[k]['truth'][q] for k in held))
    for s in SIG:
        row[s] = round(float(np.mean([(score(k, s, q, cand) >= th) == meta[k]['truth'][q] for k in held])), 4)
    row['passed'] = row['narr_nonvocal'] >= F.PASS
    table[q] = row
    print(q, frozen[q], row)
json.dump(dict(frozen=frozen, held_out=table, untested=F.UNTESTED), open(f'{R}/route3_score.json', 'w'), indent=1)

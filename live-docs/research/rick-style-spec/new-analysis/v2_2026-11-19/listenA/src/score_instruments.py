import json, os, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
import engine
from questions import Q, ORDER, CLAP_Z, AST_P
import numpy as np
D = '/root/work/v2/listenA'
meta = json.load(open(f'{D}/known_items/items.json'))
items = []
for name, m in meta.items():
    items.append((name, f'{D}/known_items/{name}.wav', m['truth'], None))
# kt00 = our own bed (layers known from music.py)
full = dict(meta['full']['truth'])
items.append(('kt00_bf_bed', '/root/known/tempo/kt00_bf_bed.wav', full, None))
NEG = ['piano', 'strings', 'brass', 'flute', 'eguitar', 'choir', 'snare']
for i in range(1, 9):
    tr = {q: None for q in ORDER}
    tr.update(bass=True, hat=True, **{q: False for q in NEG})
    items.append((f'kt0{i}', f'/root/known/tempo/kt0{i}.wav', tr, 'mallet_or_lead'))
raw = {}
for name, path, truth, extra in items:
    r = engine.instruments(path)
    for k in ('_Ewhole', '_Ew', '_pw'): r.pop(k)
    raw[name] = dict(path=path, truth=truth, extra=extra, **r)
    print(name, 'done', flush=True)
json.dump(raw, open(f'{D}/known_instruments_raw.json', 'w'), indent=1)
# scoring
score = {}
for q in ORDER:
    score[q] = {}
    for form in ('A', 'B'):
        n = ok = 0; fails = []
        for name, d in raw.items():
            dq = d['q'][q]
            if form == 'A': yw, yws = dq['clap_z_whole'] >= CLAP_Z, [z >= CLAP_Z for z in dq['clap_z_windows']]
            else: yw, yws = dq['ast_p_whole'] >= AST_P, [p >= AST_P for p in dq['ast_p_windows']]
            t = d['truth'][q]
            if t is not None:
                n += 1
                good = (yw == t) and all(y == t for y in yws)
                ok += good
                if not good: fails.append(name)
            if d['extra'] == 'mallet_or_lead' and q in ('mallet', 'lead'):
                other = 'lead' if q == 'mallet' else 'mallet'
                do = d['q'][other]
                if form == 'A': yo, yos = do['clap_z_whole'] >= CLAP_Z, [z >= CLAP_Z for z in do['clap_z_windows']]
                else: yo, yos = do['ast_p_whole'] >= AST_P, [p >= AST_P for p in do['ast_p_windows']]
                n += 1
                good = (yw or yo) and all(a or b for a, b in zip(yws, yos))
                ok += good
                if not good: fails.append(name + '(or-check)')
        # separation info (whole-item values only; informational, not used to choose thresholds)
        key = 'clap_z_whole' if form == 'A' else 'ast_p_whole'
        ys = [d['q'][q][key] for d in raw.values() if d['truth'][q] is True]
        ns = [d['q'][q][key] for d in raw.values() if d['truth'][q] is False]
        score[q][form] = dict(n_checks=n, right=ok, fails=fails, validated=(ok == n),
                              min_yes=(min(ys) if ys else None), max_no=(max(ns) if ns else None),
                              n_pos=len(ys), n_neg=len(ns))
json.dump(score, open(f'{D}/known_instruments_score.json', 'w'), indent=1)
for q in ORDER:
    print(q, {f: (s['right'], s['n_checks'], s['n_pos'], s['min_yes'], s['max_no'], s['fails'][:6]) for f, s in score[q].items()})

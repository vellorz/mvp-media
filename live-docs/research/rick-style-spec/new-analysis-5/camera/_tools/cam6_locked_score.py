#!/usr/bin/env python3
"""cam6_locked_score.py OUT.json CLIPDIR... - score locked-cell masks (CLIPDIR/locked.json) against truth shots (added check, PREREG)"""
import sys, json, numpy as np
outp, clips = sys.argv[1], sys.argv[2:]; rows = []
for cd in clips:
    T = json.load(open(cd + '/truth.json')); R = {(r['a'], r['b']): r for r in json.load(open(cd + '/locked.json'))}
    for m in T['moves']:
        for s in m['shots']:
            r = R.get(tuple(s['frames']))
            if r is None: continue
            e = dict(clip=cd.rstrip('/').split('/')[-1], frames=s['frames'], truth=s['locked'])
            for meth in ('L1', 'L2'):
                acc = float(np.mean([a == b for a, b in zip(r[meth], s['locked'])])); e[meth] = r[meth]; e[meth + '_acc'] = round(acc, 3); e[meth + '_pass'] = acc >= 0.9
                tl = [i for i, c in enumerate(s['locked']) if c == '1']; e[meth + '_locked_recall'] = round(float(np.mean([r[meth][i] == '1' for i in tl])), 3) if tl else None
            rows.append(e)
summ = {m: dict(n_shots=len(rows), shots_pass=int(sum(r[m + '_pass'] for r in rows)), rate=round(100*np.mean([r[m + '_pass'] for r in rows]), 1),
                median_cell_acc=float(np.median([r[m + '_acc'] for r in rows])), mean_locked_recall=float(np.mean([r[m + '_locked_recall'] for r in rows if r[m + '_locked_recall'] is not None])),
                passed=bool(np.mean([r[m + '_pass'] for r in rows]) >= 0.9), mark='cell accuracy >= 90 % on 90 %+ of shots (added, PREREG)') for m in ('L1', 'L2')}
json.dump(dict(summary=summ, rows=rows), open(outp, 'w'), indent=1); print(summ)

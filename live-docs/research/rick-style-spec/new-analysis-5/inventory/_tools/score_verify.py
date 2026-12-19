#!/usr/bin/env python3
"""Score the spot check: compares the mapped label (key_items.json) with the viewer's blind
label (blind_labels.json). strict = exact label match; accept = mapped label in the viewer's
accept set (labels the viewer judged also correct for those frames); found = an action is
visible in the logged frames. Wilson 95 % intervals. Writes verify/score.json.
Usage: python3 score_verify.py <verify dir>"""
import json, sys, os, math, collections
def wilson(k, n, z=1.96):
    if n == 0: return (None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d, 3), round((c + h) / d, 3))
def main(vd):
    key = {k['item']: k for k in json.load(open(os.path.join(vd, 'key_items.json')))['items']}
    bl = json.load(open(os.path.join(vd, 'blind_labels.json')))['items']
    rows, by = [], collections.defaultdict(lambda: [0, 0, 0])
    for it in sorted(key):
        k, b = key[it], bl[it]
        strict = k['label'] == b['label']; acc = k['label'] in b['accept']; found = bool(b['visible'])
        rows.append(dict(item=it, id=k['id'], video=k['video'][:2], frames=f"{k['start_f']}-{k['end_f']}", character=k['character'],
                         log_class=k['log_class'], mapped=k['label'], blind=b['label'], strict=strict, accept=acc, found=found, note=b['note']))
        s = k['vocab']; by[s][0] += 1; by[s][1] += strict; by[s][2] += acc
    n = len(rows); ns = sum(r['strict'] for r in rows); na = sum(r['accept'] for r in rows); nf = sum(r['found'] for r in rows)
    res = dict(n=n, found=nf, found_rate=round(nf / n, 3), strict=ns, strict_rate=round(ns / n, 3), strict_ci95=wilson(ns, n),
               accept=na, accept_rate=round(na / n, 3), accept_ci95=wilson(na, n),
               per_stratum={s: dict(n=v[0], strict=v[1], accept=v[2]) for s, v in by.items()},
               mismatches=[r for r in rows if not r['strict']], rows=rows)
    json.dump(res, open(os.path.join(vd, 'score.json'), 'w'), indent=1)
    for r in rows:
        print(f"{r['item']} {r['video']} {r['frames']:>10s} {r['log_class'][:28]:28s} mapped={r['mapped']:28s} blind={r['blind']:28s} {'OK' if r['strict'] else ('acc' if r['accept'] else 'MISS')}")
    print(f"n={n} found={nf} strict={ns} ({ns/n:.3f}, CI {wilson(ns,n)}) accept={na} ({na/n:.3f}, CI {wilson(na,n)})")
    print(json.dumps(res['per_stratum']))
if __name__ == '__main__':
    main(sys.argv[1])

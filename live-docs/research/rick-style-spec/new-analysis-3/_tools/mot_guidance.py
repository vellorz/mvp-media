#!/usr/bin/env python3
"""mot_guidance.py PER_ITEM.json OUT.json - per-class guidance numbers from CONSENSUS values (motion track, v4).
Consensus travel_f of an item = median of the travel_f of every source that found it (A, B, M1, M2), needs >= 2 sources.
Item agreement = share of source pairs whose travel_f agree within +-2 f (v4 tolerance).  Groups: v4 class of the consensus
travel (snap/tween/slow, cycle if >= 2 sources say cycle) and the first measurer's action label.  Reported per group: n,
median, p10, p90 of consensus travel_f, pairwise travel agreement rate in the group, overshoot rate (majority of A/M1/M2),
anticipation rate (majority of A/M1/M2 with anticipation_f > 0); hold items: hold length = logged window length, kept only
where A and B both confirm the hold (moving share < 0.2), with the confirmation rate."""
import sys, json, re, itertools
import numpy as np
P = json.load(open(sys.argv[1])); out = {}
def c4(tr): return 'snap' if tr <= 4 else ('tween' if tr <= 21 else 'slow')
rows = []; holds = []
for it in P:
    S = it['src']
    if it['hold_item']:
        conf = [S[k].get('hold') for k in ('A', 'B') if k in S]
        holds.append(dict(key=it['key'], len_f=it['logged'][1] - it['logged'][0] + 1, A=S.get('A', {}).get('hold'), B=S.get('B', {}).get('hold'), cls=it['cls']))
        continue
    tv = {k: v['travel'] for k, v in S.items() if v.get('found') and v.get('travel') is not None}
    if len(tv) < 2: rows.append(dict(key=it['key'], consensus=None)); continue
    pairs = list(itertools.combinations(tv, 2)); agree = np.mean([abs(tv[a] - tv[b]) <= 2 for a, b in pairs])
    ctr = float(np.median(list(tv.values())))
    cyc = sum(1 for k, v in S.items() if v.get('found') and v.get('cls') == 'cycle') >= 2
    ov = [S[k].get('overshoot') for k in ('A', 'M1', 'M2') if k in S and S[k].get('found') and S[k].get('overshoot') is not None]
    an = [(S[k].get('anti') or 0) > 0 for k in ('A', 'M1', 'M2') if k in S and S[k].get('found') and S[k].get('anti') is not None]
    lab = re.sub(r'\s*[\(:].*', '', it['cls']).strip().split(' - ')[0]
    rows.append(dict(key=it['key'], label=lab, consensus=ctr, cls=('cycle' if cyc else c4(ctr)), agree=float(agree), n_src=len(tv),
                     pair_ok=[abs(tv[a] - tv[b]) <= 2 for a, b in pairs],
                     overshoot=(sum(ov) > len(ov) / 2) if ov else None, anticipation=(sum(an) > len(an) / 2) if an else None))
def summ(rs):
    tr = np.array([r['consensus'] for r in rs]); po = [x for r in rs for x in r['pair_ok']]
    ov = [r['overshoot'] for r in rs if r['overshoot'] is not None]; an = [r['anticipation'] for r in rs if r['anticipation'] is not None]
    return dict(n=len(rs), travel_median=float(np.median(tr)), travel_p10=float(np.percentile(tr, 10)), travel_p90=float(np.percentile(tr, 90)),
                travel_pair_agreement_pct=round(100 * float(np.mean(po)), 1) if po else None, n_pairs=len(po),
                overshoot_rate_pct=round(100 * float(np.mean(ov)), 1) if ov else None, n_overshoot=len(ov),
                anticipation_rate_pct=round(100 * float(np.mean(an)), 1) if an else None, n_anticipation=len(an))
ok = [r for r in rows if r['consensus'] is not None]
out['note'] = __doc__
out['n_items_with_consensus'] = len(ok); out['n_items_without'] = len(rows) - len(ok)
out['by_v4_class'] = {c: summ([r for r in ok if r['cls'] == c]) for c in ('snap', 'tween', 'slow', 'cycle') if any(r['cls'] == c for r in ok)}
labs = sorted(set(r['label'] for r in ok))
out['by_action_label'] = {l: summ([r for r in ok if r['label'] == l]) for l in labs if sum(r['label'] == l for r in ok) >= 3}
out['all'] = summ(ok)
hl = [h['len_f'] for h in holds if h['A'] and h['B']]
out['holds'] = dict(n_hold_items=len(holds), n_confirmed_by_A_and_B=len(hl), confirm_rate_pct=round(100 * len(hl) / len(holds), 1) if holds else None,
                    len_median=float(np.median(hl)) if hl else None, len_p10=float(np.percentile(hl, 10)) if hl else None, len_p90=float(np.percentile(hl, 90)) if hl else None, items=holds)
out['items'] = rows
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for k, v in out['by_v4_class'].items(): print(k, v)
print('all', out['all']); print('holds', {k: v for k, v in out['holds'].items() if k != 'items'})

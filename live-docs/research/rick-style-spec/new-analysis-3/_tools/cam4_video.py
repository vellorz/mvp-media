#!/usr/bin/env python3
"""cam4_video.py VID TRACKDIR OUT.json - per-move measures for trackers A (old camA.csv), L, D (+P if present) on
(1) the FIXED v3 move list (camstatsA.json of new-analysis-2/VID) and (2) each tracker's own segmentation of its BG track
(camstats.py with joins.verified.csv; matched with cam_agree.py logic), compared pairwise under v3 and v4."""
import sys, os, json, csv, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/root/work/tools')
import cam4_lib as C, camstats, cam_agree
vid, td, out = sys.argv[1], sys.argv[2], sys.argv[3]
NA2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/' + vid + '/'
TR = {'A': C.load_old('/root/work/%s/camA.csv' % vid)}
for k in ('L', 'D', 'P'):
    p = '%s/%s_cam%s.csv' % (td, vid, k)
    if os.path.exists(p): TR[k] = C.load_new(p)
items = [m for s in json.load(open(NA2 + 'camstatsA.json'))['shots'] for m in s['moves']]
joins = camstats.load_joins(NA2 + 'joins.verified.csv')
pairs = [(a, b) for i, a in enumerate(TR) for b in list(TR)[i+1:]]
fixed = {k: [C.move_measure(T, m['start_f'], m['end_f']) for m in items] for k, T in TR.items()}
cmp_fixed = {f'{a}-{b}': [C.compare(x, y) for x, y in zip(fixed[a], fixed[b])] for a, b in pairs}
# own segmentation of each tracker's camera track (method 1: BG layer; method 2: band T), v3 camstats + cam_agree, plus v4 on matched moves
own = {}; cmp_own = {}; v3_own = {}
for cam in ('BG', 'T', 'T3'):
    for k, T in TR.items():
        own[f'{k}.{cam}'] = camstats.analyse({'tx': T[f'{cam}_tx'], 'ty': T[f'{cam}_ty'], 'scale': np.exp(T[f'{cam}_ls'])}, joins)
    for a, b in pairs:
        A_, B_ = own[f'{a}.{cam}'], own[f'{b}.{cam}']; key = f'{a}-{b}.{cam}'
        v3_own[key] = cam_agree.agree(A_, B_); rows = []
        for sa, sb in zip(A_['shots'], B_['shots']):
            used = set()
            for ma in sa['moves']:
                best = None
                for j, mb in enumerate(sb['moves']):
                    ov = min(ma['end_f'], mb['end_f']) - max(ma['start_f'], mb['start_f'])
                    if j not in used and ov > 0 and (best is None or ov > best[0]): best = (ov, j, mb)
                if best is None: continue
                used.add(best[1]); mb = best[2]
                x = C.move_measure(TR[a], ma['start_f'], ma['end_f']); y = C.move_measure(TR[b], mb['start_f'], mb['end_f'])
                R = C.compare(x, y); R['start'] = (abs(ma['start_f']-mb['start_f']) <= 2,) * 2; R['end'] = (abs(ma['end_f']-mb['end_f']) <= 2,) * 2; rows.append(R)
            if sa['hold_share'] is not None:
                rows.append({'hold_share': (abs(sa['hold_share']-sb['hold_share']) <= 0.05,)*2, 'n_moves': (len(sa['moves']) == len(sb['moves']),)*2})
        cmp_own[key] = rows
slim = lambda m: {k: v for k, v in m.items() if k != 'profile'}
json.dump(dict(video=vid, n_items=len(items), trackers=list(TR), fixed={k: [slim(m) for m in v] for k, v in fixed.items()},
               fixed_profiles={k: [m['profile'] for m in v] for k, v in fixed.items()},
               cmp_fixed={k: C.tally(v) for k, v in cmp_fixed.items()}, cmp_fixed_rows={k: [{f: list(x) for f, x in R.items()} for R in v] for k, v in cmp_fixed.items()},
               cmp_own={k: C.tally(v) for k, v in cmp_own.items()}, cam_agree_v3_own={k: {q: v[q] for q in ('ok', 'total', 'rate', 'per_field')} for k, v in v3_own.items()},
               own={k: dict(moving_share=v['moving_share'], shots=v['shots']) for k, v in own.items()}), open(out, 'w'), indent=1)
print(vid, 'items', len(items), {k: {f: (t['rate_v3'], t['rate_v4']) for f, t in C.tally(v).items()} for k, v in cmp_fixed.items()})

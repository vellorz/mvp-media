#!/usr/bin/env python3
"""mot_agree.py RESULTS_DIR OUTDIR - agreement for the motion track under definitions v3 and v4 (tolerances fixed in the
definition files, not changed here).  Sources: A (sparse points), B (dense difference), M1 (first measurer, merged.json),
M2 (blind second measurer, measurerB_motion.json).  Pairs: A-B, A-M1, A-M2, B-M1, B-M2, M1-M2.
v4 (non-hold items): found (both found or both not), start +-2, end +-2, travel (=end-start) +-2, class from travel
(snap 0..4 [0 = 1-frame swap, decided before real data], tween 5..21, slow 22+, cycle if periodic / human 'cycle'),
overshoot yes/no, settle +-1.  Timing fields are compared only when both found; one-sided 'not found' counts as a
disagreement in every timing field of that item (cannot-measure = disagreement unless both say it).
v3: start/end +-1 when M1 total <= 10 f else +-2; travel phase +-1; anticipation, overshoot, settle +-1; motion_type identical.
Hold items (logged motion_type 'none'): field hold (A/B: moving share of the logged window < 0.2; M2: motion_type none)."""
import sys, json, glob, os
import numpy as np
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
RD, OUT = sys.argv[1], sys.argv[2]
IDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
def cls4(tr, cyc):
    if tr is None: return None
    if cyc: return 'cycle'
    return 'snap' if tr <= 4 else ('tween' if tr <= 21 else 'slow')
def human(a, found=True):
    if not found: return dict(found=False)
    s, e = a.get('start_f'), a.get('end_f')
    if s is None or e is None: return dict(found=False)
    mt = a.get('motion_type'); ov = a.get('overshoot_f')
    return dict(found=True, start=s, end=e, travel=e - s, cls=cls4(e - s, mt == 'cycle'), overshoot=(None if ov is None else ov > 0),
                settle=a.get('settle_f'), mt3=mt, trav3=a.get('travel_f'), anti=a.get('anticipation_f'), ov3=ov, hold=(mt == 'none'))
def tool(r, which):
    if not r or not r.get('found'):
        return dict(found=False, hold=(r or {}).get('mov_share_logged') is not None and r['mov_share_logged'] < 0.2)
    tr = r['travel_f']; per = r.get('period')
    d = dict(found=True, start=r['start_f'], end=r['end_f'], travel=tr, cls=r['cls_v4'], hold=(r.get('mov_share_logged') is not None and r['mov_share_logged'] < 0.2))
    if which == 'A':
        d.update(overshoot=r.get('overshoot'), settle=r.get('settle_f'), anti=r.get('anticipation_f'), mt3=r.get('motion_type_v3'))
        if r.get('overshoot') is not None:
            ph = (r.get('anticipation_f') or 0) + (r.get('settle_f') or 0)
            d['ov3'] = 0 if not r.get('overshoot') else max(0, tr - ph - 1)   # overshoot phase length not separated from travel by tool A
            d['ov3'] = None                                                 # -> not measured (see note); v3 overshoot_f not compared
            d['trav3'] = tr - ph if r.get('overshoot') is False else None
    else:
        d.update(mt3=('cycle' if per else ('snap' if tr <= 3 else 'tween')))
    return d
PAIRS = [('A', 'B'), ('A', 'M1'), ('A', 'M2'), ('B', 'M1'), ('B', 'M2'), ('M1', 'M2')]
F4 = ['found', 'start', 'end', 'travel', 'class', 'overshoot', 'settle']
F3 = ['start', 'end', 'travel_phase', 'anticipation', 'overshoot_f', 'settle', 'motion_type']
def compare(x, y, t3, ident, pair, stats, disputes, vid):
    def add(ver, f, ok, xv, yv):
        k = (ver, pair, f); st = stats.setdefault(k, {}); v = st.setdefault(vid, [0, 0]); v[0] += bool(ok); v[1] += 1
        if not ok and pair[0] == 'A': disputes.append(dict(version=ver, pair='-'.join(pair), field=f, item=ident, a=xv, b=yv))
    if x.get('hold_item'):
        if x['hold'] is None or y['hold'] is None: return
        add('both', pair, None, None, None) if False else None
        k = ('hold', pair, 'hold'); st = stats.setdefault(k, {}); v = st.setdefault(vid, [0, 0]); v[0] += (x['hold'] == y['hold']); v[1] += 1
        if x['hold'] != y['hold'] and pair[0] == 'A': disputes.append(dict(version='hold', pair='-'.join(pair), field='hold', item=ident, a=x['hold'], b=y['hold']))
        return
    fx, fy = x['found'], y['found']
    add('v4', 'found', fx == fy, fx, fy)
    if not fx and not fy: return
    if fx != fy:
        for f in F4[1:]:
            if f in ('overshoot', 'settle') and 'B' in pair: continue
            add('v4', f, False, 'found' if fx else 'not found', 'found' if fy else 'not found')
        for f in F3:
            add('v3', f, False, 'found' if fx else 'not found', 'found' if fy else 'not found')
        return
    def num(f, tol, ver, name):
        a, b = x.get(f), y.get(f)
        if a is None and b is None: return
        if a is None or b is None: add(ver, name, False, a, b); return
        add(ver, name, abs(a - b) <= tol, a, b)
    num('start', 2, 'v4', 'start'); num('end', 2, 'v4', 'end'); num('travel', 2, 'v4', 'travel')
    add('v4', 'class', x['cls'] == y['cls'], x['cls'], y['cls'])
    if 'B' not in pair:
        a, b = x.get('overshoot'), y.get('overshoot')
        if not (a is None and b is None): add('v4', 'overshoot', (a is not None and b is not None and bool(a) == bool(b)), a, b)
        num('settle', 1, 'v4', 'settle')
    num('start', t3, 'v3', 'start'); num('end', t3, 'v3', 'end')
    if 'B' not in pair:
        num('trav3', 1, 'v3', 'travel_phase'); num('anti', 1, 'v3', 'anticipation'); num('ov3', 1, 'v3', 'overshoot_f'); num('settle', 1, 'v3', 'settle')
    a, b = x.get('mt3'), y.get('mt3')
    if not (a is None and b is None): add('v3', 'motion_type', a == b, a, b)
stats = {}; disputes = []; per_item = []; stats_locked = {}; dis_l = []
LOCK = {i['key']: i['locked'] for i in json.load(open('/root/work/scratch_motion/items.json'))}
for vid in IDS:
    m = json.load(open(N2 + vid + '/merged.json')); acts = m['actions']
    B2 = {b['id']: b for b in json.load(open(N2 + vid + '/measurerB_motion.json')).get('actions', [])}
    R = json.load(open(f'{RD}/res_{vid}.json'))
    for i, a in enumerate(acts):
        key = f'{vid[:2]}_{i:03d}'; r = R.get(key, {})
        hold_item = a.get('motion_type') == 'none'
        src = {'M1': human(a), 'A': tool(r.get('A'), 'A'), 'B': tool(r.get('B'), 'B')}
        if i in B2: src['M2'] = human(B2[i], bool(B2[i].get('found')))
        if hold_item:
            for k in src: src[k]['hold_item'] = True
            src['M1']['hold'] = True
            if 'M2' in src: src['M2']['hold'] = (B2[i].get('motion_type') == 'none') if B2[i].get('found') else None
        tot = a['end_f'] - a['start_f'] + 1; t3 = 1 if tot <= 10 else 2
        ident = f"{key} {a['character'][:20]} {a['class'][:28]} f{a['start_f']}-{a['end_f']}"
        for p, q in PAIRS:
            if p in src and q in src:
                compare(src[p], src[q], t3, ident, (p, q), stats, disputes, vid)
                if LOCK.get(key): compare(src[p], src[q], t3, ident, (p, q), stats_locked, dis_l, vid)
        per_item.append(dict(key=key, vid=vid, character=a['character'], cls=a['class'], logged=[a['start_f'], a['end_f']], hold_item=hold_item, locked=LOCK.get(key),
                             src={k: {kk: vv for kk, vv in v.items() if kk != 'hold_item'} for k, v in src.items()}))
# tables
def rate(ok, n): return round(100 * ok / n, 1) if n else None
table = []
for (ver, pair, f), st in sorted(stats.items()):
    ok = sum(v[0] for v in st.values()); n = sum(v[1] for v in st.values())
    table.append(dict(version=ver, pair='-'.join(pair), field=f, ok=ok, n=n, rate=rate(ok, n), per_video={k: [v[0], v[1], rate(*v)] for k, v in st.items()}))
table_l = []
for (ver, pair, f), st in sorted(stats_locked.items()):
    ok = sum(v[0] for v in st.values()); n = sum(v[1] for v in st.values())
    table_l.append(dict(version=ver, pair='-'.join(pair), field=f, ok=ok, n=n, rate=rate(ok, n)))
os.makedirs(OUT, exist_ok=True)
json.dump(dict(table=table, locked_subset=table_l, note='locked_subset = items whose logged window lies inside a locked-camera stretch (camA and camB speed < 0.05 % W/f for >= 12 f)'), open(OUT + '/agreement_motion_v4.json', 'w'), indent=1)
json.dump(disputes, open(OUT + '/disputes_motion.json', 'w'), indent=0)
json.dump(per_item, open(OUT + '/per_item_motion.json', 'w'), indent=0)
for row in table:
    if row['pair'] in ('A-B', 'A-M1', 'A-M2', 'M1-M2', 'B-M1', 'B-M2'):
        print(f"{row['version']:4s} {row['pair']:6s} {row['field']:14s} {row['ok']:4d}/{row['n']:4d} {row['rate']}")

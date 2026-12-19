#!/usr/bin/env python3
"""asset_guidance.py OUT.json - per asset class (first-measurer class label, the item list) distributions of method-A values:
duration (end-start+1), easing mix, bounce rate, overshoot rate, loop period, fall acceleration, blur rate, rotation rate,
travel (px at 1080 W). Also the same fields where A and B agree (v4 tolerances) = 'agreed' subset."""
import sys, json, re, statistics as st
from collections import defaultdict, Counter
sys.path.insert(0, '/root/work/tools4'); import asset_score as SC
RUN = '/root/work/scratch_assets/real'; N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
V = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
def q(xs):
    xs = sorted(x for x in xs if isinstance(x, (int, float)))
    if not xs: return None
    g = lambda p: xs[min(len(xs)-1, int(p*(len(xs)-1)+0.5))]
    return dict(n=len(xs), p10=round(g(.1), 2), median=round(st.median(xs), 2), p90=round(g(.9), 2))
G = defaultdict(lambda: defaultdict(list))
for v in V:
    try: R = json.load(open(f'{RUN}/{v}.json'))
    except Exception: continue
    M1 = json.load(open(N2+v+'/merged.json'))['assets']
    for k, r in R.items():
        A = r.get('A'); B = r.get('B')
        if not A or 'fail' in A: continue
        cls = SC.norm_cls(M1[int(k)]['class'])
        for key in (cls, 'ALL'):
            g = G[key]; g['dur'].append(A['end_f']-A['start_f']+1); g['ease'].append(A['easing']); g['bounce'].append(A['bounces'] > 0)
            g['overshoot'].append(bool(A['overshoot'])); g['blur'].append(A.get('blur')); g['travel'].append(A.get('travel_px'))
            if A.get('loop_f'): g['loop'].append(A['loop_f'])
            if A.get('g_Hps2'): g['g'].append(A['g_Hps2'])
            if A.get('rot_deg_per_f'): g['rot'].append(A['rot_deg_per_f'])
            g['twos'].append(bool(A.get('on_twos')))
            if B and 'fail' not in B:
                c = SC.compare(A, B, 'v4')
                if c.get('start_f') and c.get('end_f'): g['dur_agreed'].append(A['end_f']-A['start_f']+1)
                if c.get('easing'): g['ease_agreed'].append(A['easing'])
out = {}
for k, g in sorted(G.items(), key=lambda kv: -len(kv[1]['dur'])):
    n = len(g['dur']); bl = [x for x in g['blur'] if x is not None]
    out[k] = dict(n=n, duration_f=q(g['dur']), duration_f_AB_agreed=q(g['dur_agreed']), easing_mix=dict(Counter(g['ease']).most_common()),
                  easing_mix_AB_agreed=dict(Counter(g['ease_agreed']).most_common()), bounce_rate=round(sum(g['bounce'])/n, 3),
                  overshoot_rate=round(sum(g['overshoot'])/n, 3), blur_rate=round(sum(bl)/len(bl), 3) if bl else None, blur_n=len(bl),
                  on_twos_rate=round(sum(g['twos'])/n, 3), loop_f=q(g['loop']), fall_g_Hps2=q(g['g']), rot_deg_per_f=q(g['rot']), travel_px=q(g['travel']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
for k, v in out.items(): print(k, v['n'], v['duration_f'], v['easing_mix'], 'b', v['bounce_rate'], 'os', v['overshoot_rate'], 'blur', v['blur_rate'], 'loop', v['loop_f'], 'g', v['fall_g_Hps2'])

#!/usr/bin/env python3
"""asset_m2.py OUT_M2.json OUT_GUIDANCE.json - POST-HOC amendment M2 (added after seeing results; guidance only, never rule).
(1) start_f/end_f agreement-vs-tolerance curves (+-1,2,3,4,6,8,12 f; missing = disagreement) for M1-M2, A-C, A-M1, A-M2.
(2) 'core window' of a tool track = first..last frame whose 3-frame-mean speed >= 25 % of the track's peak speed
    (speed = derive()'s combined [C stores no log-scale: scale term omitted for C] per-frame motion of position, log-scale and angle; appearance-mode tracks use the 'a' signal);
    same curves for coreA/coreC vs M1/M2 and coreA-coreC, with M1-M2 as ceiling.
(3) easing: A vs C, tools vs humans (whole-motion easing from derive and core-window easing with the same templates);
    easing mix per asset class from A and C only where they agree.
(4) per asset class guidance with n and the agreeing sources; fall g with a RELAXED post-hoc R2 >= 0.9 (all sources)."""
import sys, json, math, statistics as st, numpy as np
from collections import defaultdict, Counter
sys.path.insert(0, '/root/work/tools4'); import asset_score as SC; from asset_track import g_fit, TEMPL
RUN = '/root/work/scratch_assets/real'; N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
V = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
TOLS = [1, 2, 3, 4, 6, 8, 12]; R2X = 0.9

def core(o, box):
    t = o.get('track') if o else None
    if not t or not box or len(t['frames']) < 3: return None
    fr = np.array(t['frames']); X = np.array(t['X'], float); LS = np.array(t.get('LS', [0.0]*len(t['frames'])), float); TH = np.array(t['TH'], float)
    diag = math.hypot(box[2]-box[0], box[3]-box[1]); n = len(fr); m = np.zeros(n)
    for i in range(1, n):
        m[i] = math.sqrt(np.sum((X[i]-X[i-1])**2) + (diag*(LS[i]-LS[i-1]))**2 + (diag*math.radians(TH[i]-TH[i-1]))**2)
    if o.get('mode') == 'appearance':
        if 'a' not in t: return dict(start_f=o['start_f'], end_f=o['end_f'], easing='n/a')   # C stores no appearance signal: derive window
        m = np.array(t['a'], float); m[0] = 0
    sm = np.convolve(m, np.ones(3)/3, mode='same'); pk = sm.max()
    if pk <= 0: return None
    idx = np.where(sm >= 0.25*pk)[0]; si, ei = int(idx[0]), int(idx[-1])
    out = dict(start_f=int(fr[si]), end_f=int(fr[ei]))
    ms = m[si+1:ei+1]
    if o.get('mode') == 'appearance': out['easing'] = 'n/a'
    elif out['end_f'] - out['start_f'] <= 4: out['easing'] = 'snap'
    else:
        cu = np.concatenate([[0], np.cumsum(ms)]); u = cu/cu[-1] if cu[-1] > 0 else cu; tt = np.linspace(0, 1, len(u))
        out['easing'] = min(TEMPL, key=lambda k: float(np.sqrt(((TEMPL[k](tt)-u)**2).mean())))
    return out

def g_relaxed_tool(o):
    t = o.get('track') if o else None
    if not t: return None
    fr = np.array(t['frames']); X = np.array(t['X'], float)
    try: si = list(fr).index(o['start_f']); ei = list(fr).index(o['end_f'])
    except Exception: return None
    yr = X[si:ei+1, 1]
    if len(yr) >= 5 and (yr.max()-yr[0]) >= 0.05*1920:
        k = int(np.argmax(yr))
        if k >= 4:
            g, r2, _ = g_fit(fr[si:si+k+1], yr[:k+1])
            if g is not None and g >= 0.5 and r2 >= R2X: return round(g, 2)
    return None

def g_relaxed_meas(d):
    fs = (d or {}).get('fall_samples') or []
    if len(fs) < 5: return None
    try:
        g, r2, _ = g_fit([p[0] for p in fs], [p[1] for p in fs])
        return round(g, 2) if (g is not None and g > 0 and r2 >= R2X) else None
    except Exception: return None

items = []
for v in V:
    R = json.load(open(f'{RUN}/{v}.json')); RC = json.load(open(f'{RUN}/{v}_C.json'))
    M1 = json.load(open(N2+v+'/merged.json'))['assets']; M2 = {b['id']: b for b in json.load(open(N2+v+'/measurerB_motion.json'))['assets']}
    for k, r in R.items():
        i = int(k); A = r.get('A'); C = (RC.get(k) or {}).get('C')
        A = A if A and 'fail' not in A else None; C = C if C and 'fail' not in C else None
        m2 = M2.get(i); m2 = m2 if (m2 and m2.get('found')) else None
        items.append(dict(vid=v, id=i, cls=SC.norm_cls(M1[i]['class']), obj=M1[i]['object'], A=A, C=C, M1=M1[i], M2=m2,
                          cA=core(A, r.get('box540')), cC=core(C, r.get('box540')), gA=g_relaxed_tool(A), gC=g_relaxed_tool(C),
                          g1=g_relaxed_meas(M1[i]), g2=g_relaxed_meas(m2)))
N = len(items)
def val(it, s, f):
    d = it[s] if s in ('A', 'C', 'M1', 'M2') else it['c'+s[-1]]   # 'coreA' -> cA
    return SC.num(d.get(f)) if d else None
PAIRS = [('M1', 'M2'), ('A', 'C'), ('A', 'M1'), ('A', 'M2'), ('C', 'M1'), ('C', 'M2'), ('coreA', 'M1'), ('coreA', 'M2'), ('coreC', 'M1'), ('coreC', 'M2'), ('coreA', 'coreC')]
curves = {}
for f in ('start_f', 'end_f'):
    curves[f] = {}
    for a, b in PAIRS:
        d = [(val(it, a, f), val(it, b, f)) for it in items]
        row = {}
        for t in TOLS:
            ok = sum(1 for x, y in d if x is not None and y is not None and abs(x-y) <= t); row[f'+-{t}'] = dict(agree=ok, n=N, rate=round(100*ok/N, 1))
        # v3 tolerance (+-1 if logged length <= 10 else +-2), same denominator
        ok3 = 0
        for it, (x, y) in zip(items, d):
            L = (it['M1'].get('end_f') or 0) - (it['M1'].get('start_f') or 0) + 1; tt = 1 if L <= 10 else 2
            ok3 += x is not None and y is not None and abs(x-y) <= tt
        row['v3_tol'] = dict(agree=ok3, n=N, rate=round(100*ok3/N, 1))
        diffs = [y-x for x, y in d if x is not None and y is not None]
        row['median_signed_diff_b_minus_a'] = st.median(diffs) if diffs else None
        row['smallest_tol_75pct'] = next((t for t in TOLS if row[f'+-{t}']['rate'] >= 75), None)
        curves[f][f'{a}-{b}'] = row
# easing
def ez(it, s):
    d = it[s] if s in ('A', 'C', 'M1', 'M2') else it['c'+s[-1]]
    return SC.norm_ease(d.get('easing')) if d else None
ease = {}
for a, b in [('A', 'C'), ('A', 'M1'), ('A', 'M2'), ('C', 'M1'), ('C', 'M2'), ('M1', 'M2'), ('coreA', 'coreC'), ('coreA', 'M1'), ('coreA', 'M2'), ('coreC', 'M1'), ('coreC', 'M2')]:
    ok = sum(1 for it in items if ez(it, a) and ez(it, a) == ez(it, b)); ease[f'{a}-{b}'] = dict(agree=ok, n=N, rate=round(100*ok/N, 1))
AC = [it for it in items if ez(it, 'A') and ez(it, 'A') == ez(it, 'C')]
hum_on_AC = dict(M1=sum(ez(it, 'M1') == ez(it, 'A') for it in AC), M2=sum(ez(it, 'M2') == ez(it, 'A') for it in AC), n=len(AC))
# guidance per class
def q(xs):
    xs = sorted(x for x in xs if isinstance(x, (int, float)))
    if not xs: return None
    g = lambda p: xs[min(len(xs)-1, int(p*(len(xs)-1)+0.5))]
    return dict(n=len(xs), p10=g(.1), median=st.median(xs), p90=g(.9))
G = defaultdict(list)
for it in items:
    G[it['cls']].append(it); G['ALL'].append(it)
guid = {}
for c, L in sorted(G.items(), key=lambda kv: -len(kv[1])):
    dA = [it['cA']['end_f']-it['cA']['start_f']+1 for it in L if it['cA']]
    dAC = [it['cA']['end_f']-it['cA']['start_f']+1 for it in L if it['cA'] and it['cC'] and abs(it['cA']['start_f']-it['cC']['start_f']) <= 3 and abs(it['cA']['end_f']-it['cC']['end_f']) <= 3]
    dM1 = [it['M1']['end_f']-it['M1']['start_f']+1 for it in L if SC.num(it['M1'].get('end_f')) is not None and SC.num(it['M1'].get('start_f')) is not None]
    dM2 = [it['M2']['end_f']-it['M2']['start_f']+1 for it in L if it['M2'] and SC.num(it['M2'].get('end_f')) is not None and SC.num(it['M2'].get('start_f')) is not None]
    dH = [(it['M1']['end_f']-it['M1']['start_f']+it['M2']['end_f']-it['M2']['start_f'])/2+1 for it in L if it['M2'] and all(SC.num(x) is not None for x in (it['M1'].get('start_f'), it['M1'].get('end_f'), it['M2'].get('start_f'), it['M2'].get('end_f')))
          and abs(it['M1']['start_f']-it['M2']['start_f']) <= 3 and abs(it['M1']['end_f']-it['M2']['end_f']) <= 3]
    eAC = Counter(ez(it, 'A') for it in L if ez(it, 'A') and ez(it, 'A') == ez(it, 'C'))
    ecAC = Counter(ez(it, 'coreA') for it in L if ez(it, 'coreA') and ez(it, 'coreA') == ez(it, 'coreC'))
    eH = Counter(ez(it, 'M1') for it in L if ez(it, 'M1') and ez(it, 'M1') == ez(it, 'M2'))
    def rate(src, f, both=None):
        xs = [bool(SC.num(it[src].get(f)) if f == 'bounces' else it[src].get(f)) for it in L if it[src] and it[src].get(f) is not None]
        return dict(n=len(xs), rate=round(sum(xs)/len(xs), 3)) if xs else None
    def rate_agree(s1, s2, f):
        xs = []
        for it in L:
            if not (it[s1] and it[s2]): continue
            x, y = it[s1].get(f), it[s2].get(f)
            if x is None or y is None: continue
            x, y = (bool(SC.num(x)), bool(SC.num(y))) if f == 'bounces' else (bool(x), bool(y))
            if x == y: xs.append(x)
        return dict(n=len(xs), rate=round(sum(xs)/len(xs), 3)) if xs else None
    loops = dict(A=[it['A']['loop_f'] for it in L if it['A'] and it['A'].get('loop_f')], C=[it['C']['loop_f'] for it in L if it['C'] and it['C'].get('loop_f')],
                 M1=[it['M1']['loop_f'] for it in L if SC.num(it['M1'].get('loop_f'))], M2=[it['M2']['loop_f'] for it in L if it['M2'] and SC.num(it['M2'].get('loop_f'))])
    loopAC = [it['A']['loop_f'] for it in L if it['A'] and it['C'] and it['A'].get('loop_f') and it['C'].get('loop_f') and abs(it['A']['loop_f']-it['C']['loop_f']) <= 1]
    loopH = [it['M1']['loop_f'] for it in L if it['M2'] and SC.num(it['M1'].get('loop_f')) and SC.num(it['M2'].get('loop_f')) and abs(it['M1']['loop_f']-it['M2']['loop_f']) <= 1]
    gs = dict(A=[it['gA'] for it in L if it['gA']], C=[it['gC'] for it in L if it['gC']], M1=[it['g1'] for it in L if it['g1']], M2=[it['g2'] for it in L if it['g2']])
    guid[c] = dict(n=len(L),
        core_duration_f=dict(A=q(dA), A_C_agreed_pm3=q(dAC)), logged_duration_f=dict(M1=q(dM1), M2=q(dM2), M1_M2_agreed_pm3=q(dH)),
        easing_mix=dict(A_C_agreed_whole=dict(eAC.most_common()), A_C_agreed_core=dict(ecAC.most_common()), M1_M2_agreed=dict(eH.most_common())),
        bounce_rate=dict(A=rate('A', 'bounces'), A_C_agreed=rate_agree('A', 'C', 'bounces'), M1=rate('M1', 'bounces'), M1_M2_agreed=rate_agree('M1', 'M2', 'bounces')),
        overshoot_rate=dict(A=rate('A', 'overshoot'), A_C_agreed=rate_agree('A', 'C', 'overshoot'), M1=rate('M1', 'overshoot'), M1_M2_agreed=rate_agree('M1', 'M2', 'overshoot')),
        loop_f={**{k: q(x) for k, x in loops.items()}, 'A_C_agreed_pm1': q(loopAC), 'M1_M2_agreed_pm1': q(loopH)},
        fall_g_Hps2_relaxed_R2_0p9={**{k: q(x) for k, x in gs.items()}})
# flat FX: core window of the fx examples (A and C) next to the curve-tool numbers
FX = json.load(open('/root/work/scratch_assets/fx_curves_v2.json')); idx = {(it['vid'], it['id']): it for it in items}; fx = {}
for kind, Lx in FX.items():
    rows = []
    for e in Lx:
        it = idx.get((e['video'], e['id']))
        s = [x[1] for x in e['rows']]; mx = max(s) or 1; i90 = next(j for j, x in enumerate(s) if x >= 0.9*mx)
        cA, cC = (it or {}).get('cA'), (it or {}).get('cC')
        rows.append(dict(video=e['video'], id=e['id'], object=e['object'], A_dur=e['A_end']-e['A_start']+1,
                         coreA_dur=(cA['end_f']-cA['start_f']+1) if cA else None, coreC_dur=(cC['end_f']-cC['start_f']+1) if cC else None,
                         M1_dur=(it['M1']['end_f']-it['M1']['start_f']+1) if it and SC.num(it['M1'].get('end_f')) is not None and SC.num(it['M1'].get('start_f')) is not None else None,
                         M2_dur=(it['M2']['end_f']-it['M2']['start_f']+1) if it and it['M2'] and SC.num(it['M2'].get('end_f')) is not None and SC.num(it['M2'].get('start_f')) is not None else None,
                         frames_to_90pct_size=e['rows'][i90][0]-e['A_start'], peak_size_px_1080=mx, easing_A=ez(it, 'A') if it else None, easing_C=ez(it, 'C') if it else None))
    fx[kind] = dict(n=len(rows), coreA_dur=q([r['coreA_dur'] for r in rows]), M1_dur=q([r['M1_dur'] for r in rows]), M2_dur=q([r['M2_dur'] for r in rows]),
                    frames_to_90pct_size=q([r['frames_to_90pct_size'] for r in rows]), examples=rows)
HDR = dict(amendment='M2', added_utc=__import__('datetime').datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
           statement='POST-HOC: added AFTER seeing the v3/v4 results; guidance with stated windows only, never rule; no earlier number or tolerance changed. '
                     'Denominator = all 414 logged items (2 without a tool track count as disagreements); a missing value on either side counts as a disagreement. Core window = frames with 3-frame-mean speed >= 25 % of the track peak. '
                     'Fall g uses a relaxed post-hoc R2 >= 0.9 (preregistered: 0.98).')
M2 = dict(**HDR, tolerance_curves=curves, easing_agreement=ease, easing_humans_on_A_C_agreed=hum_on_AC)
json.dump(M2, open(sys.argv[1], 'w'), indent=1)
json.dump(dict(**HDR, per_class=guid, flat_fx=fx), open(sys.argv[2], 'w'), indent=1)
for f in curves:
    print('==', f)
    for p, row in curves[f].items(): print(f'  {p:14s}', ' '.join(f"{row[f'+-{t}']['rate']:5.1f}" for t in TOLS), 'v3', row['v3_tol']['rate'], 'min75', row['smallest_tol_75pct'], 'med diff', row['median_signed_diff_b_minus_a'])
print('easing', {k: v['rate'] for k, v in ease.items()}, hum_on_AC)
for c, g in guid.items(): print(c, g['n'], 'coreA', g['core_duration_f']['A'], 'AC', g['core_duration_f']['A_C_agreed_pm3'], 'H', g['logged_duration_f']['M1_M2_agreed_pm3'], g['easing_mix']['A_C_agreed_whole'], g['fall_g_Hps2_relaxed_R2_0p9'])
for k, v in fx.items(): print(k, v['n'], v['coreA_dur'], v['M1_dur'], v['frames_to_90pct_size'])

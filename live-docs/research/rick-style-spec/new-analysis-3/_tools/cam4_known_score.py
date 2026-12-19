#!/usr/bin/env python3
"""cam4_known_score.py OUT.json SYNDIR... - score trackers A (camA.csv), L (camL.csv), D (camD.csv) against truth.json on the scripted move windows.
Pass rule (PREREG_camera_v4.md): BG size fields >= 95 % (v4 tol), peak+ease+profile >= 90 %, FG size fields >= 80 %."""
import sys, json, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cam4_lib as C
res = {}; per_move = []
for d in sys.argv[2:]:
    T, tr = C.load_truth(d + '/truth.json')
    trk = {}
    for k, fn, ld in (('A', 'camA.csv', C.load_old), ('L', 'camL.csv', C.load_new), ('D', 'camD.csv', C.load_new)):
        if os.path.exists(d + '/' + fn): trk[k] = ld(d + '/' + fn)
    for mv in tr['moves']:
        mv = dict(mv, start_f=mv['start_f']-1, end_f=mv['end_f']+1)   # amendment 4: blur spreads visible motion 1 f each side
        mt = C.move_measure(T, mv['start_f'], mv['end_f'])
        if mv['ease'] != 'snap': mt['ease'] = mv['ease']   # scripted ease is the truth; jolts: truth ease from the truth speed curve by the same rule (amendment 3)
        row = dict(clip=d, type=mv['type'], start=mv['start_f'], end=mv['end_f'], truth={L: {k: round(v, 4) for k, v in mt[L].items() if v is not None} for L in C.LAYERS if L in mt}, truth_rank=mt['band_rank'])
        for k, Tk in trk.items():
            m = C.move_measure(Tk, mv['start_f'], mv['end_f']); R = C.compare(m, mt)
            res.setdefault(k, []).append(R); row[k] = {f: v[1] for f, v in R.items()}
            row[k + '_vals'] = {L: {q: round(v, 4) for q, v in m[L].items() if v is not None} for L in C.LAYERS if L in m}; row[k + '_vals'].update(peak=m['peak_f'], ease=m['ease'], rank=m['band_rank'])
        row['truth_peak'] = mt['peak_f']; per_move.append(row)
summary = {}
def grp(t, L, fs=('scale', 'pan', 'tilt', 'roll')):
    ok = sum(t[f'{L}.{f}']['ok4'] for f in fs if f'{L}.{f}' in t); n = sum(t[f'{L}.{f}']['n4'] for f in fs if f'{L}.{f}' in t); return round(100*ok/n, 1) if n else None
for k, rows in res.items():
    t = C.tally(rows); tm = [t[f]['ok4'] for f in ('peak_f', 'ease', 'profile_r')]; tmn = [t[f]['n4'] for f in ('peak_f', 'ease', 'profile_r')]
    r_tm = round(100*sum(tm)/sum(tmn), 1); g = {L: grp(t, L) for L in C.LAYERS}
    summary[k] = dict(per_field=t, size_v4_by_layer=g, timing_v4=r_tm,
                      PASS_method1=bool((g['BG'] or 0) >= 95 and r_tm >= 90 and (g['FG'] or 0) >= 80), PASS_method2=bool((g['T'] or 0) >= 95 and r_tm >= 90),
                      parts=dict(T3=(g['T3'] or 0) >= 95, M3=(g['M3'] or 0) >= 80, B3=(g['B3'] or 0) >= 80, BG=(g['BG'] or 0) >= 95, FG=(g['FG'] or 0) >= 80, T=(g['T'] or 0) >= 95, M=(g['M'] or 0) >= 80, B=(g['B'] or 0) >= 80, timing=r_tm >= 90))
    print(k, 'size by layer', g, 'timing', r_tm, 'parts', summary[k]['parts'])
    print('   ', {f: (v['rate_v3'], v['rate_v4']) for f, v in t.items()})
json.dump(dict(summary=summary, moves=per_move), open(sys.argv[1], 'w'), indent=1)

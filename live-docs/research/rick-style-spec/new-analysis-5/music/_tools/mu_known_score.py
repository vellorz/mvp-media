#!/usr/bin/env python3
"""mu_known_score.py OUT.json - scores every method on the known-answer set against truth.json (marks: PREREG_music_v6.md s1/s2)."""
import sys, json, os, numpy as np
R = '/root/work/scratch_music/known/'; ids = sorted(d for d in os.listdir(R) if d.startswith('k'))
def fold(b):
    while b >= 128: b /= 2
    while b < 64: b *= 2
    return b
MARK = dict(key=0.90, tempo=0.90, loop=0.90, mood=0.75, genre=0.75, inst_recall=0.75, beat=0.75)
res = {}; per = {}
for st in ('uvr', 'dm', 'clean'):
    S = {}
    for i in ids:
        f = R+i+f'/m_{st}.json'
        if not os.path.exists(f): continue
        t = json.load(open(R+i+'/truth.json')); m = json.load(open(f)); tb = fold(t['bpm']); p = per.setdefault(i, {}).setdefault(st, {})
        for k in ('K1', 'K2', 'K3', 'K4', 'KA', 'KB', 'KC', 'KC2', 'KE'):
            ok = m[k]['tonic'] == t['tonic'] and m[k]['mode'] == t['mode']; S.setdefault('key_'+k, []).append(ok); p[k] = f"{m[k]['tonic']} {m[k]['mode']}"
        for k in ('T1_f', 'T2_f', 'T3_f', 'TA', 'TC'):
            v = m.get(k); ok = v is not None and abs(v-tb) <= 3; S.setdefault('tempo_'+k, []).append(ok); p[k] = v
            raw = m.get(k.replace('_f', '_raw') if k.endswith('_f') else k+'_raw'); S.setdefault('tempo_unfolded_'+k, []).append(raw is not None and abs(raw-t['bpm']) <= 3)
        for k in ('L1', 'L2', 'L3'):
            v = m[k]; ok = abs(v-t['loop_s']) <= 0.3; S.setdefault('loop_'+k, []).append(ok); p[k] = v
            S.setdefault('loop_multiple_'+k, []).append(any(abs(v-x*t['loop_s']) <= 0.3 for x in (0.5, 2)))
        for g in ('GA', 'GB', 'GC'):
            S.setdefault('mood_'+g, []).append(m[g]['mood'] == t['mood']); S.setdefault('genre_'+g, []).append(m[g]['genre'] == t['genre'])
            pr = set(m[g]['instruments']); tr = set(t['instruments']); rec = len(pr & tr)/len(tr); prec = len(pr & tr)/len(pr) if pr else 0
            S.setdefault('instrec_'+g, []).append(rec); S.setdefault('instprec_'+g, []).append(prec); p[g] = dict(mood=m[g]['mood'], genre=m[g]['genre'], inst=sorted(pr), rec=round(rec, 2))
        if st == 'uvr' and os.path.exists(R+i+'/beats.json'):
            b = json.load(open(R+i+'/beats.json'))
            for e in ('EA', 'EB', 'EC'):
                for tb_, mb in zip(t['boundaries'], b[e]['bnd']):
                    S.setdefault('beat_energy_'+e, []).append(mb['energy_change'] == tb_['energy_change']); S.setdefault('beat_density_'+e, []).append(mb['density_change'] == tb_['density_change'])
    out = {}
    for k, v in S.items():
        fam = k.split('_')[0]; fam = {'instrec': 'inst_recall', 'instprec': None}.get(fam, fam)
        rate = float(np.mean(v)); out[k] = dict(n=len(v), rate=round(rate, 3), mark=MARK.get(fam), passes=(None if MARK.get(fam) is None or 'unfolded' in k or 'multiple' in k else bool(rate >= MARK[fam])))
    res[st] = out
json.dump(dict(scores=res, per_clip=per), open(sys.argv[1], 'w'), indent=1)
for st in res:
    print('==', st)
    for k, v in res[st].items(): print(f"{k:24s} n={v['n']:2d} rate={v['rate']:.3f} pass={v['passes']}")

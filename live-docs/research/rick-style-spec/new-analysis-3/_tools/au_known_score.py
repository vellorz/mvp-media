#!/usr/bin/env python3
"""au_known_score.py K [K ...] -> scores one or more separated known-answer mixes (/root/work/scratch_audio/known/<k>/).
bed: au_bed tools A and B on sep/nonvocal + sep/vocals vs truth = tool A on bed_clean + vo (clean).
key/tempo/loop: au_keytempo on sep/nonvocal vs truth.json. sfx: au_sfx on sep/nonvocal + sep/stems/effects.wav vs truth sfx."""
import sys, json, os
sys.path.insert(0, '/root/work/tools4')
import au_bed, au_keytempo, au_sfx
from au_match import prf, match
B = '/root/work/scratch_audio/known/'
for k in sys.argv[1:]:
    d = B+k+'/'; T = json.load(open(d+'truth.json')); out = dict(k=k)
    if not os.path.exists(d+'score_bed.json'):
        tA, LA, _ = au_bed.seriesA(d+'bed_clean.wav'); tv, Lv, Iv = au_bed.seriesA(d+'vo.wav'); truth = au_bed.stats(tA, LA, tv, Lv, Iv)
        sA = au_bed.stats(*au_bed.seriesA(d+'sep/nonvocal.wav')[:2], *au_bed.seriesA(d+'sep/vocals.wav'))
        sB = au_bed.stats(*au_bed.seriesB(d+'sep/nonvocal.wav')[:2], *au_bed.seriesB(d+'sep/vocals.wav'))
        tM, LM, _ = au_bed.seriesA(d+'music_clean.wav'); truthM = au_bed.stats(tM, LM, tv, Lv, Iv)
        sC = au_bed.stats(*au_bed.seriesC(d+'sep/nonvocal.wav')[:2], *au_bed.seriesA(d+'sep/vocals.wav'))
        sD = au_bed.stats(*au_bed.seriesA(d+'sep/d_nonvocal.wav')[:2], *au_bed.seriesA(d+'sep/d_vocals.wav')) if os.path.exists(d+'sep/d_nonvocal.wav') else None
        bed = dict(truth_bed=truth, truth_music=truthM, A=sA, B=sB, C=sC, M2_demucs=sD)
        for f in ('range_v4', 'range_v3', 'closest_v4', 'closest_v3'):
            row = dict(T_bed=truth[f], T_music=truthM[f])
            for nm, s_ in (('A', sA), ('B', sB), ('C', sC), ('M2', sD)):
                if s_ is None: continue
                row[nm] = s_[f]; row[nm+'_errTbed'] = round(s_[f]-truth[f], 2); row[nm+'_errTmusic'] = round(s_[f]-truthM[f], 2)
            row['AB_v4'] = abs(sA[f]-sB[f]) <= 1.5; row['AB_v3'] = abs(sA[f]-sB[f]) <= 0.5; bed[f] = row
        json.dump(bed, open(d+'score_bed.json', 'w'), indent=1)
    if not os.path.exists(d+'score_kt.json'):
        r = au_keytempo.run(d+'sep/nonvocal.wav'); r['truth'] = dict(tonic=T['tonic'], mode=T['mode'], bpm=T['bpm'], loop_s=T['loop_s'])
        json.dump(r, open(d+'score_kt.json', 'w'), indent=1)
    if not os.path.exists(d+'score_sfx.json'):
        r = au_sfx.run(d+'sep/nonvocal.wav', d+'sep/stems/effects.wav'); tr = [e['t'] for e in T['sfx']]
        sc = {}
        for m in ('S1', 'S2'):
            det = [e['t'] for e in r[m]]; s, mm = prf(tr, det); cls = [(T['sfx'][i]['class'], r[m][j]['class']) for i, j in mm]
            s['class_ok'] = sum(a == b for a, b in cls); s['class_n'] = len(cls); s['pairs'] = cls; s['dt_ms'] = [round(1000*(r[m][j]['t']-tr[i])) for i, j in mm]; sc[m] = s
        s12, _ = prf([e['t'] for e in r['S1']], [e['t'] for e in r['S2']]); sc['S1_vs_S2'] = s12
        r['score'] = sc; r['truth'] = T['sfx']; json.dump(r, open(d+'score_sfx.json', 'w'), indent=1)
    print(k, 'done', flush=True)

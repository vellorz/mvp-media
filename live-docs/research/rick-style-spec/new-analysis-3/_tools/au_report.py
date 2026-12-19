#!/usr/bin/env python3
"""au_report.py - collects known-answer scores and real-video results of the audio track (v4) into results.json + tables (stdout)."""
import json, os, sys, numpy as np
sys.path.insert(0, '/root/work/tools4')
from au_match import prf, match
S = '/root/work/scratch_audio/'; K = S+'known/'; R = S+'real/'; N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
OUT = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/audio/'
V = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
KS = ['k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7']
res = dict(known={}, real={}, fields=[])
def row(field, n, agree, rate_v3, rate_v4, status, note=''):
    res['fields'].append(dict(field=field, n=n, agree=agree, rate_v3=rate_v3, rate_v4=rate_v4, status=status, note=note))
def status(rate, n):
    if rate is None: return 'n/a'
    return 'rule' if (rate >= 99 and n >= 20) else ('guidance' if rate >= 75 else 'uncertain')
pct = lambda a, n: round(100*a/n, 1) if n else None
# ---------------- BED: known answers
kb = {}
import au_bed
for k in KS:
    d = K+k+'/'
    if not os.path.exists(d+'sep/nonvocal.wav'): continue
    tv, Lv, Iv = au_bed.seriesA(d+'vo.wav'); T = au_bed.stats(*au_bed.seriesA(d+'bed_clean.wav')[:2], tv, Lv, Iv); TM = au_bed.stats(*au_bed.seriesA(d+'music_clean.wav')[:2], tv, Lv, Iv)
    sv = au_bed.seriesA(d+'sep/vocals.wav'); svb = au_bed.seriesB(d+'sep/vocals.wav')
    m = dict(A=au_bed.stats(*au_bed.seriesA(d+'sep/nonvocal.wav')[:2], *sv), B=au_bed.stats(*au_bed.seriesB(d+'sep/nonvocal.wav')[:2], *svb), C=au_bed.stats(*au_bed.seriesC(d+'sep/nonvocal.wav')[:2], *sv))
    if os.path.exists(d+'sep/d_nonvocal.wav'): m['M2'] = au_bed.stats(*au_bed.seriesA(d+'sep/d_nonvocal.wav')[:2], *au_bed.seriesA(d+'sep/d_vocals.wav'))
    kb[k] = {f: dict(T_bed=T[f], T_music=TM[f], **{nm: s[f] for nm, s in m.items()}) for f in ('range_v4', 'range_v3', 'closest_v4', 'closest_v3')}
res['known']['bed'] = kb
print('BED known answers (truth T_bed = clean bed+sfx, T_music = clean music only)')
for f in ('range_v4', 'range_v3', 'closest_v4', 'closest_v3'):
    for nm in ('A', 'B', 'C', 'M2'):
        e = [(kb[k][f][nm]-kb[k][f]['T_bed'], kb[k][f][nm]-kb[k][f]['T_music']) for k in kb if nm in kb[k][f]]
        if not e: continue
        e = np.array(e); res['known'].setdefault('bed_pass', {})[f+'_'+nm] = dict(n=len(e), pass_Tbed=int((abs(e[:, 0]) <= 1.0).sum()), pass_Tmusic=int((abs(e[:, 1]) <= 1.0).sum()),
                                                                                     err_Tbed=[round(x, 2) for x in e[:, 0]], err_Tmusic=[round(x, 2) for x in e[:, 1]])
        print(f, nm, res['known']['bed_pass'][f+'_'+nm])
# ---------------- BED: real videos, agreement
old = json.load(open(N2+'agreement_audio.json'))['videos']; rb = {}
for v in V:
    rb[v] = json.load(open(R+v+'_bed.json'))
res['real']['bed'] = rb
def agree_rows(name, fA, fB, keyA, keyB=None, tol3=0.5, tol4=1.5, src=None):
    keyB = keyB or keyA; d = [(src[v][fA][keyA] if src else None, None) for v in V]
for f, oldk in (('range_v3', 'bed_range'), ('closest_v3', 'gap_min'), ('range_v4', None), ('closest_v4', None)):
    diffs = [abs(rb[v]['A'][f]-rb[v]['B'][f]) for v in V]; n = len(diffs)
    a3 = sum(x <= 0.5 for x in diffs); a4 = sum(x <= 1.5 for x in diffs)
    before = None
    if oldk: bd = [abs(old[v][oldk]['A']-old[v][oldk]['B']) for v in V]; before = dict(rate_v3=pct(sum(x <= 0.5 for x in bd), n), rate_v4=pct(sum(x <= 1.5 for x in bd), n))
    ac = [abs(rb[v]['A'][f]-rb[v]['C'][f]) for v in V]; am = [abs(rb[v]['A'][f]-rb[v]['M2'][f]) for v in V if 'M2' in rb[v]]
    note = f"before(v3 tools) {before}; A vs C (low-band) within 1.5: {sum(x <= 1.5 for x in ac)}/{n}; A vs M2 (demucs) within 1.5: {sum(x <= 1.5 for x in am)}/{len(am)}"
    row('audio.bed.'+f, n, a4, pct(a3, n), pct(a4, n), status(pct(a4, n), n), note)
    print('BED real', f, [(v[:2], rb[v]['A'][f], rb[v]['B'][f], rb[v]['C'][f], rb[v].get('M2', {}).get(f)) for v in V], note)
# ---------------- KEY / TEMPO / LOOP: known answers
REL = lambda a, b: ((a['mode'] != b['mode']) and ((['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'].index(a['tonic']) - ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'].index(b['tonic'])) % 12 == (3 if a['mode'] == 'major' else 9)))
kk = {}; kpass = {m: 0 for m in ('K1', 'K2', 'K3', 'K4', 'T1', 'T2', 'T3', 'L1', 'L2', 'L3')}; kn = 0; krel = []
for k in KS:
    p = K+k+'/score_kt.json'
    if not os.path.exists(p): continue
    r = json.load(open(p)); t = r['truth']; kn += 1; tr = dict(tonic=t['tonic'], mode=t['mode']); row_ = dict(truth=t)
    for m in ('K1', 'K2', 'K3', 'K4'):
        ok = r[m]['tonic'] == t['tonic'] and r[m]['mode'] == t['mode']; kpass[m] += ok; row_[m] = f"{r[m]['tonic']} {r[m]['mode']}"
        if not ok and REL(r[m], tr): krel.append((k, m, row_[m], f"{t['tonic']} {t['mode']}"))
    for m in ('T1', 'T2', 'T3'):
        ok = abs(r[m]/t['bpm']-1) <= 0.03; kpass[m] += ok; row_[m] = (r[m+'_raw'], r[m])
    lt = {'L1': t['loop_s'], 'L2': (16.0 if k == 'k7' else t['loop_s']), 'L3': t['loop_s']}
    for m in ('L1', 'L2', 'L3'):
        ok = abs(r[m]/lt[m]-1) <= 0.03; kpass[m] += ok; row_[m] = r[m]
    kk[k] = row_
res['known']['keytempo'] = dict(per_mix=kk, passes=kpass, n=kn, relative_confusions=krel)
print('KEY/TEMPO known', kn, kpass, 'relative confusions', krel)
for k, x in kk.items(): print('  ', k, x)
# ---------------- KEY / TEMPO / LOOP: real
rk = {v: json.load(open(R+v+'_kt.json')) for v in V}; res['real']['keytempo'] = rk
def kagree(m1, m2):
    a = sum(rk[v][m1]['tonic'] == rk[v][m2]['tonic'] and rk[v][m1]['mode'] == rk[v][m2]['mode'] for v in V)
    rel = [(v[:2], f"{rk[v][m1]['tonic']} {rk[v][m1]['mode']}", f"{rk[v][m2]['tonic']} {rk[v][m2]['mode']}") for v in V if REL(rk[v][m1], rk[v][m2])]
    return a, rel
for m1, m2 in (('K1', 'K2'), ('K1', 'K3'), ('K2', 'K3'), ('K3', 'K4'), ('K2', 'K4')):
    a, rel = kagree(m1, m2); row(f'audio.key.{m1}_vs_{m2}', 7, a, pct(a, 7), pct(a, 7), status(pct(a, 7), 7), f'relative-major confusions: {rel}')
    print('KEY real', m1, m2, a, rel)
print('KEY real per video', [(v[:2], [f"{rk[v][m]['tonic']} {rk[v][m]['mode']}" for m in ('K1', 'K2', 'K3', 'K4')]) for v in V])
def tagree(m1, m2):
    a4 = sum(abs(rk[v][m1]/rk[v][m2]-1) <= 0.03 for v in V)
    def raw_ok(x, y):
        rr = x/y; return min(abs(rr-1), abs(rr-2)/2, abs(rr-0.5)/0.5) <= 0.015
    a3 = sum(raw_ok(rk[v][m1+'_raw'], rk[v][m2+'_raw']) for v in V)
    octv = [(v[:2], rk[v][m1+'_raw'], rk[v][m2+'_raw']) for v in V if abs(rk[v][m1+'_raw']/rk[v][m2+'_raw']-1) > 0.03 and abs(rk[v][m1]/rk[v][m2]-1) <= 0.03]
    rawsame = sum(abs(rk[v][m1+'_raw']/rk[v][m2+'_raw']-1) <= 0.03 for v in V)
    return a3, a4, octv, rawsame
for m1, m2 in (('T1', 'T2'), ('T2', 'T3'), ('T1', 'T3')):
    a3, a4, octv, rawsame = tagree(m1, m2)
    row(f'audio.tempo.{m1}_vs_{m2}', 7, a4, pct(a3, 7), pct(a4, 7), status(pct(a4, 7), 7), f'same raw level within 3 %: {rawsame}/7; octave-equivalent only (not counted): {octv}')
    print('TEMPO real', m1, m2, 'v3', a3, 'v4', a4, 'raw same', rawsame, 'octave', octv)
print('TEMPO real per video', [(v[:2], [(rk[v][m+'_raw'], rk[v][m]) for m in ('T1', 'T2', 'T3')]) for v in V])
def l3(x, y):
    return min(abs(x/y-1), abs(x/(2*y)-1), abs(2*x/y-1)) <= 0.005
for m1, m2 in (('L1', 'L2'), ('L1', 'L3'), ('L2', 'L3')):
    a4 = sum(abs(rk[v][m1]/rk[v][m2]-1) <= 0.03 for v in V); a3 = sum(l3(rk[v][m1], rk[v][m2]) for v in V)
    x2 = [(v[:2], rk[v][m1], rk[v][m2]) for v in V if abs(rk[v][m1]/rk[v][m2]-1) > 0.03]
    row(f'audio.loop_s.{m1}_vs_{m2}', 7, a4, pct(a3, 7), pct(a4, 7), status(pct(a4, 7), 7), f'v3 = within 0.5 % allowing exact x2; misses: {x2}')
    print('LOOP real', m1, m2, a3, a4, x2)
# beats per loop
res['real']['beats_per_loop'] = {v: dict(T2=rk[v]['T2'], L1=rk[v]['L1'], beats=round(rk[v]['L1']*rk[v]['T2']/60, 2)) for v in V}
print('beats per loop (L1 x T2)', res['real']['beats_per_loop'])
# ---------------- SFX: known answers
ks = {'dev_k1_k2_printout': open(S+'sfx_dev_k1k2.txt').read().splitlines()}
tot = {}
for k in ['k3', 'k4', 'k5', 'k6', 'k7']:
    sc = json.load(open(K+k+'/score_sfx_nv.json'))['score']; ks[k] = sc
    if os.path.exists(K+k+'/score_sfx_S2.json'): ks[k]['S2'] = json.load(open(K+k+'/score_sfx_S2.json'))['score']
    for m, x in ks[k].items():
        t = tot.setdefault(m, dict(tp=0, nr=0, nd=0, c=0)); t['tp'] += x['tp']; t['nr'] += x['n_ref']; t['nd'] += x['n_det']; t['c'] += x.get('class_ok', 0)
for m, t in tot.items():
    P = t['tp']/t['nd'] if t['nd'] else 0; Rr = t['tp']/t['nr']; t.update(P=round(P, 3), R=round(Rr, 3), F=round(2*P*Rr/(P+Rr), 3) if P+Rr else 0, class_acc=round(t['c']/t['tp'], 3) if t['tp'] else None)
ks['held_out_totals'] = tot; res['known']['sfx'] = ks
print('SFX known held-out totals', tot)
# ---------------- SFX: real agreement (S2 vs S1) and v3 before
before = json.load(open(S+'sfx_v3_before.json')); rs = {}; tot = dict(tp=0, n1=0, n2=0)
for v in V:
    r = json.load(open(R+v+'_sfx.json')); a = [e['t'] for e in r['S1']]; b = [e['t'] for e in r['S2']]; s, mm = prf(a, b)
    cls = sum(r['S1'][i]['class'] == r['S2'][j]['class'] for i, j in mm)
    rs[v] = dict(v4=s, class_agree=f'{cls}/{len(mm)}', before_v3=before[v]); tot['tp'] += s['tp']; tot['n1'] += s['n_ref']; tot['n2'] += s['n_det']
    print('SFX real', v[:2], s, 'class agree', cls, len(mm), 'before', before[v]['v3_rate_union'], before[v]['v4_2f']['F'])
res['real']['sfx'] = rs
union = tot['n1']+tot['n2']-tot['tp']; b_tp = sum(before[v]['v3_match_1f'] for v in V); b_un = sum(before[v]['nA']+before[v]['nB']-before[v]['v3_match_1f'] for v in V)
b4 = sum(before[v]['v4_2f']['tp'] for v in V); b4u = sum(before[v]['nA']+before[v]['nB']-before[v]['v4_2f']['tp'] for v in V)
row('audio.sfx.onset_S1_vs_S2', union, tot['tp'], None, pct(tot['tp'], union), status(pct(tot['tp'], union), union),
    f"matched/union at +-2 f. before (v3 tools sfxA/sfxB): v3 rate (+-1 f, matched/union) {pct(b_tp, b_un)} %, same tools at +-2 f {pct(b4, b4u)} %")
# ---------------- picture lag
lags = []; per = {}
for v in V:
    r = json.load(open(R+v+'_sfx.json')); pe = json.load(open(N2+v+'/merged.json'))['sound_picture_events']
    a = [e['t'] for e in r['S1']]; b = [e['t'] for e in r['S2']]; mm = match(a, b)
    agreed = [int(np.floor(((a[i]+b[j])/2)*30))+1 for i, j in mm]; s1f = [e['frame'] for e in r['S1']]
    lv = []; l1 = []
    for p in pe:
        f = int(p['frame']); c = [x-f for x in agreed if abs(x-f) <= 6]
        if c: lv.append(min(c, key=abs))
        c1 = [x-f for x in s1f if abs(x-f) <= 6]
        if c1: l1.append(min(c1, key=abs))
    per[v] = dict(n_picture=len(pe), matched_agreed=len(lv), matched_S1=len(l1), lags_agreed=lv); lags += lv
lags = np.array(lags)
res['real']['picture_lag'] = dict(per_video=per, n=int(len(lags)), median=float(np.median(lags)) if len(lags) else None, p25=float(np.percentile(lags, 25)) if len(lags) else None,
                                  p75=float(np.percentile(lags, 75)) if len(lags) else None, hist={int(x): int((lags == x).sum()) for x in range(-6, 7)})
# chance level: same events shifted by a random offset (how many picture events would get a partner within +-6 f by chance)
rng = np.random.default_rng(2026112003); ch = []
for v in V:
    r = json.load(open(R+v+'_sfx.json')); pe = [int(p['frame']) for p in json.load(open(N2+v+'/merged.json'))['sound_picture_events']]
    a = [e['t'] for e in r['S1']]; b = [e['t'] for e in r['S2']]; agreed = np.array([int(np.floor(((a[i]+b[j])/2)*30))+1 for i, j in match(a, b)])
    nf = max(pe+[1]); hits = []
    for _ in range(200):
        sh = (agreed+rng.integers(30, nf)) % nf; hits.append(sum((np.abs(sh-f) <= 6).any() for f in pe))
    ch.append((v[:2], len(pe), float(np.mean(hits))))
res['real']['picture_lag']['chance_matches'] = ch
print('LAG', res['real']['picture_lag']['n'], res['real']['picture_lag']['median'], res['real']['picture_lag']['hist'], {v[:2]: (x['n_picture'], x['matched_agreed'], x['matched_S1']) for v, x in per.items()}, 'chance', ch)
json.dump(res, open(OUT+'results.json', 'w'), indent=1, default=str)
print('FIELDS'); [print(r) for r in res['fields']]

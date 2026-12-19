#!/usr/bin/env python3
"""mu_real_agree.py KNOWN_SCORE.json OUT.json - per-video values and two-method agreement on Rick's 7 videos (PREREG_music_v6.md s1/s2).
Passing pairs (from the known-answer test) decide status; failing fields are printed as UNCERTAIN values only."""
import sys, json, numpy as np
O = '/root/work/scratch_music/real/'; SB = json.load(open('/root/work/scratch_music/storybeats.json')); V = list(SB)
KS = json.load(open(sys.argv[1]))['scores']
def kv(m, k): return f"{m[k]['tonic']} {m[k]['mode']}"
rows = {}; ag = {}
def status(n_ok, n):
    r = n_ok/n
    if r >= 0.99: return 'RULE by s8 wording (n=7<20: capped at GUIDANCE pending adjudication)'
    return 'GUIDANCE' if r >= 0.75 else 'not agreed'
for v in V:
    u = json.load(open(O+f'{v}_uvr.json')); d = json.load(open(O+f'{v}_dm.json')) if __import__('os').path.exists(O+f'{v}_dm.json') else None
    b = json.load(open(O+f'{v}_beats.json'))
    r = dict(tempo=dict(T3=u['T3_f'], TC=u['TC'], TA=u['TA'], T1=u['T1_f'], T2=u['T2_f'], TC_raw=u['TC_raw'], T3_raw=u['T3_raw'], dm_T3=d and d['T3_f'], dm_TC=d and d['TC']),
             loop=dict(L1=u['L1'], L3=u['L3'], L2=u['L2'], dm_L1=d and d['L1'], dm_L3=d and d['L3']),
             key={k: kv(u, k) for k in ('KA', 'KB', 'KC', 'KC2', 'KE', 'K1', 'K2', 'K3', 'K4')},
             mood={g: u[g]['mood'] for g in ('GA', 'GB', 'GC')}, genre={g: u[g]['genre'] for g in ('GA', 'GB', 'GC')},
             instruments={g: u[g]['instruments'] for g in ('GA', 'GB', 'GC')}, GA_top=dict(genre=u['GA']['genre_top5'], mood=u['GA']['moodtheme_top8'], inst=u['GA']['inst_top10']),
             beats={e: b[e]['bnd'] for e in ('EA', 'EB', 'EC')}, beat_levels={e: b[e]['seg'] for e in ('EA', 'EB', 'EC')}, gap_share=b['EC']['gap_share'], storybeats=SB[v]['beats'])
    if d: r['key_dm'] = {k: kv(d, k) for k in ('KA', 'KC', 'KE')}
    rows[v] = r
def pair(name, f, a, bb):
    ok = [f(rows[v], a, bb) for v in V]; n = sum(ok); ag[name] = dict(n=7, agree=n, rate=round(n/7, 3), status=status(n, 7), per_video=dict(zip(V, ok)))
pair('tempo T3 vs TC (+-3 BPM, folded)', lambda r, a, b: abs(r['tempo'][a]-r['tempo'][b]) <= 3, 'T3', 'TC')
pair('tempo T3 vs TA', lambda r, a, b: abs(r['tempo'][a]-r['tempo'][b]) <= 3, 'T3', 'TA')
pair('loop L1 vs L3 (+-0.3 s)', lambda r, a, b: abs(r['loop'][a]-r['loop'][b]) <= 0.3, 'L1', 'L3')
pair('beat energy EA vs EC (all 3 boundaries)', lambda r, a, b: all(x['energy_change'] == y['energy_change'] for x, y in zip(r['beats'][a], r['beats'][b])), 'EA', 'EC')
pair('beat energy EA vs EB (all 3 boundaries)', lambda r, a, b: all(x['energy_change'] == y['energy_change'] for x, y in zip(r['beats'][a], r['beats'][b])), 'EA', 'EB')
pair('beat density EA vs EC [failed known]', lambda r, a, b: all(x['density_change'] == y['density_change'] for x, y in zip(r['beats'][a], r['beats'][b])), 'EA', 'EC')
pair('key KC vs KE [failed known]', lambda r, a, b: r['key'][a] == r['key'][b], 'KC', 'KE')
pair('key KA vs KB [failed known]', lambda r, a, b: r['key'][a] == r['key'][b], 'KA', 'KB')
pair('mood GA vs GB [failed known]', lambda r, a, b: r['mood'][a] == r['mood'][b], 'GA', 'GB')
pair('genre GA vs GB [failed known]', lambda r, a, b: r['genre'][a] == r['genre'][b], 'GA', 'GB')
def instag(r, a, b):
    A, B = set(r['instruments'][a]), set(r['instruments'][b])
    return bool(A and B) and len(A & B)/len(B) >= 0.75 and len(A & B)/len(A) >= 0.75
pair('instruments GA vs GB [failed known]', instag, 'GA', 'GB')
# per-boundary energy agreement
pb = [x['energy_change'] == y['energy_change'] for v in V for x, y in zip(rows[v]['beats']['EA'], rows[v]['beats']['EC'])]
ag['beat energy EA vs EC per boundary'] = dict(n=len(pb), agree=int(sum(pb)), rate=round(float(np.mean(pb)), 3))
json.dump(dict(agreement=ag, per_video=rows), open(sys.argv[2], 'w'), indent=1)
for k, x in ag.items(): print(f"{k:45s} {x['agree']}/{x['n']} {x['rate']} {x.get('status','')}")
for v in V:
    r = rows[v]; print(v, 'T', r['tempo']['T3'], r['tempo']['TC'], r['tempo']['TA'], '| L', r['loop']['L1'], r['loop']['L3'], '| K', r['key']['KC'], '/', r['key']['KE'], '/', r['key']['KA'], '/', r['key']['KB'],
          '| mood', list(r['mood'].values()), '| genre', list(r['genre'].values()))
    for e in ('EA', 'EC'): print('   ', e, [(x['energy_delta_db'], x['energy_change'], x['density_rel'], x['density_change']) if x.get('energy_delta_db') is not None else None for x in r['beats'][e]])

#!/usr/bin/env python3
"""stats.py m.json [video-prefix-regex] [--src verified|auto|any] -> JSON with fields per measurer + A/B agreement."""
import sys, json, re, glob, numpy as np
from collections import Counter
M = json.load(open(sys.argv[1])); rx = re.compile(sys.argv[2] if len(sys.argv) > 2 else '.')
src = sys.argv[3] if len(sys.argv) > 3 else 'any'
TR = '/mnt/project-files/modern-vista-social/research/rick-style-spec/transcripts/'
FPS = 30

def words(video):
    f = glob.glob(TR + video + '*.json3')
    if not f: return None
    on = []
    for e in json.load(open(f[0]))['events']:
        for s in e.get('segs', []):
            if s.get('utf8', '').strip(): on.append((e['tStartMs'] + s.get('tOffsetMs', 0)) / 1000 * FPS)
    return np.array(sorted(on))

out = dict(A={}, B={}, agree={}); acc = {k: [] for k in ['mov', 'fam', 'fast', 'nseg', 'shape', 'enter', 'exit', 'start']}
P = {nm: dict(frames=0, mov=0, fast=0, fam=Counter(), segs=[], enter=[], exit=[], jit=[], wordhit=[], wordbase=[], secs=0, holdrun=[]) for nm in 'AB'}
par = []
rng = np.random.default_rng(1)
for v in M:
    if not rx.search(v['video']) or (src != 'any' and v['shotsrc'] != src): continue
    W = words(v['video'])
    for s in v['shots']:
        for nm in 'AB':
            x = s[nm]
            if not x: continue
            p = P[nm]; fam = np.array(x['fam']); tier = np.array(x['tier']); sp = np.array(x['sp'])
            p['frames'] += len(fam); p['mov'] += (fam > 0).sum(); p['fast'] += (tier == 3).sum(); p['secs'] += len(fam) / FPS
            p['fam'].update(fam[fam > 0].tolist())
            mv = [g for g in x['segs'] if g['fam'] != 'hold']; p['segs'] += mv
            p['holdrun'] += [g['len'] for g in x['segs'] if g['fam'] == 'hold']
            p['enter'].append(bool(sp[:3].mean() > 0.17)); p['exit'].append(bool(sp[-3:].mean() > 0.17))
            if x['jit'] is not None and (tier <= 1).mean() > 0.8: p['jit'].append(x['jit'])
            if W is not None:
                for g in mv:
                    f0 = s['s'] + g['s']
                    if g['s'] < 3: continue  # starts at the cut: not a word-timed start
                    p['wordhit'].append(np.min(np.abs(W - f0)) <= 3)
                    p['wordbase'].append(np.min(np.abs(W - (s['s'] + rng.integers(3, max(4, s['e'] - s['s']))))) <= 3)
        a, b = s['A'], s['B']
        if a and b:
            fa, fb = np.array(a['fam']), np.array(b['fam']); ta, tb = np.array(a['tier']), np.array(b['tier'])
            acc['mov'] += ((fa > 0) == (fb > 0)).tolist(); acc['fam'] += (fa == fb)[(fa > 0) | (fb > 0)].tolist()
            acc['fast'] += ((ta == 3) == (tb == 3)).tolist()
            na = sum(g['fam'] != 'hold' for g in a['segs']); nb = sum(g['fam'] != 'hold' for g in b['segs'])
            acc['nseg'].append(abs(na - nb) <= 1)
            for ga in a['segs']:
                if ga['fam'] == 'hold': continue
                for gb in b['segs']:
                    ov = min(ga['e'], gb['e']) - max(ga['s'], gb['s'])
                    if gb['fam'] == ga['fam'] and ov >= 0.5 * max(ga['len'], gb['len']):
                        acc['shape'].append(ga['shape'] == gb['shape']); acc['start'].append(abs(ga['s'] - gb['s']) <= 3); break
            acc['enter'].append((a['sp'][0] > 0.17) == (b['sp'][0] > 0.17) if True else None)
            acc['enter'][-1] = (np.mean(a['sp'][:3]) > 0.17) == (np.mean(b['sp'][:3]) > 0.17)
            acc['exit'].append((np.mean(a['sp'][-3:]) > 0.17) == (np.mean(b['sp'][-3:]) > 0.17))
        par += s.get('par', [])
NAMES = {1: 'push', 2: 'pull', 3: 'pan', 4: 'tilt', 5: 'roll'}
for nm in 'AB':
    p = P[nm]
    if not p['frames']: continue
    mv = p['segs']; tot = sum(p['fam'].values())
    out[nm] = dict(
        seconds=round(p['secs'], 1), moving=round(p['mov'] / p['frames'], 3), fast=round(p['fast'] / p['frames'], 3),
        family={NAMES[k]: round(c / tot, 3) for k, c in sorted(p['fam'].items())},
        moves_per_10s=round(len(mv) / p['secs'] * 10, 2),
        move_len_p10_50_90=np.percentile([g['len'] for g in mv], [10, 50, 90]).round(1).tolist() if mv else None,
        hold_len_p50_90=np.percentile(p['holdrun'], [50, 90]).round(1).tolist() if p['holdrun'] else None,
        shape={k: round(c / len(mv), 3) for k, c in Counter(g['shape'] for g in mv).items()} if mv else None,
        const_med=float(np.median([g['const'] for g in mv])) if mv else None,
        peak_p50_90=np.percentile([g['peak'] for g in mv], [50, 90]).round(2).tolist() if mv else None,
        push_zoom_p50_90=np.percentile([g['zoom'] for g in mv if g['fam'] == 'push'], [50, 90]).round(1).tolist() if any(g['fam'] == 'push' for g in mv) else None,
        enters_moving=round(float(np.mean(p['enter'])), 3), exits_moving=round(float(np.mean(p['exit'])), 3),
        jitter_slow_shots_p50_90=np.percentile(p['jit'], [50, 90]).round(3).tolist() if p['jit'] else None,
        start_on_word=round(float(np.mean(p['wordhit'])), 3) if p['wordhit'] else None,
        start_on_word_chance=round(float(np.mean(p['wordbase'])), 3) if p['wordbase'] else None, n_moves=len(mv))
out['agree'] = {k: (round(float(np.mean(v)), 3), len(v)) for k, v in acc.items() if v}
if par:
    r = []
    for w in par:
        r.append(w['far'] / w['near'] if abs(w['near']) > 1 else np.sign(w['far']) * 9)
    r = np.array(r)
    out['B']['parallax'] = dict(n=len(r), pan_like=round(float(((r > 0.8) & (r < 1.25)).mean()), 3),
                                near_faster_truck=round(float(((r >= 0) & (r <= 0.8)).mean()), 3),
                                far_faster=round(float((r >= 1.25).mean()), 3), opposite_orbit=round(float((r < 0).mean()), 3))
print(json.dumps(out, indent=1))

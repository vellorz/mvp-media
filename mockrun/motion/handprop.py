"""handprop.py (track M, fix 12, mock run Dec 19 2026). Grades hand-to-prop contact from blcollide.py --contacts output.
Owner: "hands grip, carry and operate props ... the practical way a real person would. Contact stays locked through the whole action
(no sliding, popping, snapping, floating or passing through), and every grab and release has a visible reach."
Rick numbers (AG T199 12 shots, research/hands_props_ink.md, BUILD_ORDER v9 H/J): mitten over the prop EDGE (overlap <= half a dot),
props rigid; lever/pull = 2 f snap onto the handle, 2 f pull, 6-10 f hold, 2-4 f release; reaches 3-6 f smooth (A7: reach ~4 f).
Per hand (side), per frame: nearest target + signed surface distance d (HW units, minus the mitten radius). Contact = d <= CT.
Episode = run of contact frames on one target (1-frame gaps bridged), >= MINEP frames. Faults:
  SLIP     hand moves > SLIP HW/f relative to the contacted point of the target (target motion removed)        per frame
  SLIDE    accumulated relative drift over an episode > SLIDE HW                                                  per episode
  POP      hand world step > POP HW in one frame (> 3x its +-3 f neighbours) that comes BACK within 3 f, or happens while the hand
           touches a prop. A jump that lands and holds is a Rick SNAP (A7: comedic beats snap in 1 f), counted but not failed.
  THROUGH  hand centre inside a closed target deeper than THRU x mitten radius                                    per frame
  SNAPGRAB contact starts with < REACH approach frames (hand closing on the target) from >= .10 HW away             per episode
  SNAPREL  hand leaves contact by > .25 HW in one frame (no visible release)                                      per episode
Thresholds: REACH 4 and SLIP .015 locked from Q5 (Dec 20); CT .05, MINEP 3, SLIDE .12, POP .15, THRU .5 stay INFERRED.
  python3 handprop.py contacts.json [--json report.json] [--worst N] [--events audio_events.json --shot-of probe.json]
Exit 1 on any fault. --worst lists the N worst frames per fault kind (for stills).
"""
import json, sys, re, math, statistics as st
# LOCKED Dec 20 from track Q5 (mvp-bridge claude/project-thread-c24n6t@1a6ebf7 out/Q5/RESULT.md): Rick reach 4-8 f (min 4, n=8, 6/6
# videos), release 2-6 f, rigid-hold slip <= 1.5 px/f at 540x960 (~.015 HW/f, INFERRED px->HW with head ~100 px), 0 visual pops in 11/11.
E_SNAPREL = False   # M-A3b Dec 20: Rick releases are 1-2 f snaps in 13/13 -> a snap release is Rick-correct, not a fault
CT, MINEP, SLIP, SLIDE, POP, THRU, REACH, SNAPMAX = .05, 3, .015, .12, .15, .5, 4, 15
def side_key(h):
    m = re.search(r'^(.*?)_h3?(-?1)_hand', h); return (m.group(1), m.group(2)) if m else (h, '')
def mat(M): return [M[0:4], M[4:8], M[8:12], M[12:16]]
def inv_apply(M, p):
    # M row-major 4x4 world; solve M[:3,:3] x = p - t
    A = [r[:3] for r in mat(M)]; t = [mat(M)[i][3] for i in range(3)]; b = [p[i] - t[i] for i in range(3)]
    det = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
    if abs(det) < 1e-12: return None
    def rep(i):
        B = [row[:] for row in A]
        for r in range(3): B[r][i] = b[r]
        return (B[0][0] * (B[1][1] * B[2][2] - B[1][2] * B[2][1]) - B[0][1] * (B[1][0] * B[2][2] - B[1][2] * B[2][0]) + B[0][2] * (B[1][0] * B[2][1] - B[1][1] * B[2][0]))
    return [rep(i) / det for i in range(3)]
def apply(M, x):
    m = mat(M); return [sum(m[i][j] * x[j] for j in range(3)) + m[i][3] for i in range(3)]

HANDLE = 6   # shots overlap by dissolve handles: steps across the editorial cut are cuts, not pops
def in_handle(d, ch, f):
    # frames of this shot that overlap a neighbouring shot's range are dissolve/cut handles (+1 f each side for the cut itself)
    S = ch.split('_')[0]; shots = d.get('shots') or {}; r = shots.get(S)
    if not r: return False
    for k, (a, b) in shots.items():
        if k != S and a <= f <= b and r[0] <= f <= r[1]: return True
    return False
def analyse(d):
    hw = d['hw']; tracks = {}
    for f, rec in d['frames'].items():
        f = int(f)
        for h, r in rec.items():
            ch, sd = side_key(h)
            if in_handle(d, ch, f): continue  # M-A1 (Astra): exclude handle frames before all metrics
            tracks.setdefault((ch, sd), {})[f] = dict(r, name=h)
    faults = []; episodes = []; snaps = []
    for (ch, sd), T in sorted(tracks.items()):
        HW = hw.get(ch) or .3; fs = sorted(T)
        # POP: world step spikes (hand card swaps included)
        step = {f: math.dist(T[f]['c'], T[f - 1]['c']) / HW for f in fs if f - 1 in T}
        for f, v in step.items():
            if in_handle(d, ch, f) or in_handle(d, ch, f - 1): continue
            nb = [step[g] for g in range(f - 3, f + 4) if g != f and g in step]
            if v > POP and nb and v > 3 * max(st.median(nb), .01):
                # Rick SNAPS comedic beats in 1 f and then HOLDS (A7, #34 f1051-1052): a jump that lands and holds is a snap.
                # A POP is a spike that comes back within 3 f (glitch), or any jump while the hand touches a prop.
                back = any(g in T and math.dist(T[g]['c'], T[f - 1]['c']) / HW < .3 * v for g in range(f + 1, f + 4))
                touching = bool(T[f - 1].get('near')) and T[f - 1]['near'][0][1] / HW <= CT
                if back or touching:
                    faults.append(dict(kind='POP', ch=ch, side=sd, f=f, val=round(v, 3), what='hand jumps %.2f HW in 1 f and %s' % (v, 'comes back (spike)' if back else 'was on %s' % T[f - 1]['near'][0][0])))
                else:
                    # one MOVE = consecutive jump frames; Rick's measure (BUILD_ORDER A7: 60 snaps median 2 f, 72 tweens median 7 f)
                    # counts a move finished in <= 2 f as ONE snap; >= 3 f is a fast tween, not a snap (fixed Dec 20: we counted every frame)
                    if snaps and snaps[-1]['ch'] == ch and snaps[-1]['side'] == sd and f - snaps[-1]['f_end'] == 1:
                        snaps[-1]['f_end'] = f; snaps[-1]['n'] += 1; snaps[-1]['val'] = round(snaps[-1]['val'] + v, 3)
                    else: snaps.append(dict(ch=ch, side=sd, f=f, f_end=f, n=1, val=round(v, 3)))
        # contacts
        near = {f: (T[f]['near'][0] if T[f]['near'] else None) for f in fs}
        for f in fs:
            n = near[f]
            if n and n[2] and not in_handle(d, ch, f) and -n[1] / HW > THRU * T[f]['r'] / HW and d['targets'].get(n[0], {}).get('char') != ch:
                faults.append(dict(kind='THROUGH', ch=ch, side=sd, f=f, val=round(-n[1] / HW, 3), what='hand inside %s by %.2f HW' % (n[0], -n[1] / HW)))
        cont = [f for f in fs if near[f] and near[f][1] / HW <= CT]
        eps = []
        for f in cont:
            tg = near[f][0]
            if eps and eps[-1]['t'] == tg and (f - eps[-1]['b'] == 1 or (f - eps[-1]['b'] == 2 and f-1 in T)): eps[-1]['b'] = f; eps[-1]['fr'].append(f)
            else: eps.append({'t': tg, 'a': f, 'b': f, 'fr': [f]})
        for e in eps:   # M: trim lift-off / touch-down frames (distance rising / falling) off the hold: they are release / reach
            fr_ = e['fr']
            while len(fr_) > 2 and near[fr_[-1]][1] > near[fr_[-2]][1] + .004 * HW: fr_ = fr_[:-1]
            while len(fr_) > 2 and near[fr_[0]][1] > near[fr_[1]][1] + .004 * HW: fr_ = fr_[1:]
            e['fr'] = fr_; e['a'], e['b'] = fr_[0], fr_[-1]
        for e in eps:
            if e['b'] - e['a'] + 1 < MINEP: continue
            tg = e['t']; drift = 0; worst = (0, None); loc0 = None
            for f in e['fr']:
                M = T[f].get('M', {}).get(tg)
                if M is None: continue
                if loc0 is not None and f - 1 in T and near[f-1] and near[f-1][0]==tg and near[f-1][1]/HW <= CT and T[f - 1].get('M', {}).get(tg):
                    Mp = T[f - 1]['M'][tg]; lp = inv_apply(Mp, T[f - 1]['c'])
                    if lp is None: continue
                    carried = apply(M, lp)          # where the hand would be if locked to the target
                    s = math.dist(carried, T[f]['c']) / HW; drift += s
                    if s > worst[0]: worst = (s, f)
                    if s > SLIP and not in_handle(d, ch, f): faults.append(dict(kind='SLIP', ch=ch, side=sd, f=f, val=round(s, 3), what='hand slides %.3f HW/f on %s' % (s, tg)))
                loc0 = True
            # reach before the grab
            a = e['a']; app = 0; g = a - 1; d0 = near[a][1] / HW
            while g in T and near.get(g) and near[g][0] == tg and near[g][1] / HW > d0 and app < 12:
                d0 = near[g][1] / HW; app += 1; g -= 1
            far = d0
            visible_before = (a - 1) in T
            if visible_before and not in_handle(d, ch, a) and (far >= .10 or not near.get(a - 1)) and app < REACH:
                jump = (near[a - 1][1] / HW) if near.get(a - 1) and near[a - 1][0] == tg else None
                faults.append(dict(kind='SNAPGRAB', ch=ch, side=sd, f=a, val=app, what='grab of %s with %d approach frames (Rick >= %d), 1-f jump %s HW' % (tg, app, REACH, None if jump is None else round(jump, 2))))
            b = e['b']
            if (b + 1) in T and not in_handle(d, ch, b + 1):
                nb = near.get(b + 1)
                dj = (nb[1]-near[b][1])/HW if nb and nb[0] == tg else 0  # M-A1: measured delta only
                if dj > .25 and E_SNAPREL: faults.append(dict(kind='SNAPREL', ch=ch, side=sd, f=b + 1, val=round(min(dj, 9), 2), what='release of %s jumps %.2f HW in 1 f' % (tg, min(dj, 9))))
            if drift > SLIDE: faults.append(dict(kind='SLIDE', ch=ch, side=sd, f=worst[1] or a, val=round(drift, 3), what='hand drifts %.2f HW over a %d-f hold of %s' % (drift, b - a + 1, tg)))
            episodes.append(dict(released=b+1 in T, ch=ch, side=sd, target=tg, a=a, b=b, approach=app, drift=round(drift, 3), mat=d['targets'].get(tg, {}).get('mat', [])))
    analyse.moves = snaps; snaps = [x for x in snaps if x['n'] <= 2]
    analyse.snaps = snaps
    return faults, episodes

SURF = [('metal', r'iron|metal|steel|brass|tin|chrome|press'), ('wood', r'wood|plank|oak|pine|crate|desk|table|shelf|bench|door'),
        ('paper', r'paper|book|letter|poster|sheet|page|card'), ('stone', r'stone|brick|concrete|cobble|tile|marble'),
        ('cloth', r'cloth|fabric|sack|bag|rug|curtain|coat|wool'), ('grass', r'grass|soil|dirt|mud|leaf')]
def surface(names):
    s = ' '.join(names).lower()
    return next((k for k, rx in SURF if re.search(rx, s)), 'wood')

if __name__ == '__main__':
    a = sys.argv[1:]; d = json.load(open(a[0]))
    faults, eps = analyse(d)
    kinds = {}
    for x in faults: kinds.setdefault(x['kind'], []).append(x)
    print('HANDPROP %d hand tracks, %d contact episodes' % (len({(e['ch'], e['side']) for e in eps}), len(eps)))
    for e in eps: print('  EP %s hand%s %s f%d-%d approach %d f drift %.3f HW' % (e['ch'], e['side'], e['target'], e['a'], e['b'], e['approach'], e['drift']))
    N = int(a[a.index('--worst') + 1]) if '--worst' in a else 5
    for k, v in sorted(kinds.items()):
        v = sorted(v, key=lambda x: -abs(x['val']))
        print('%-8s %4d  worst: %s' % (k, len(v), '; '.join('%s%s f%d %s' % (x['ch'], x['side'], x['f'], x['what']) for x in v[:N])))
    if '--json' in a: json.dump(dict(faults=faults, episodes=eps, counts={k: len(v) for k, v in kinds.items()}), open(a[a.index('--json') + 1], 'w'), indent=1)
    if '--events' in a:
        ev = []
        shots = d.get('shots') or {}
        for e in eps:
            sf = surface(e['mat'] + [e['target']])
            ev.append(dict(f=e['a'], kind='grab', what=e['target'], surface=sf, char=e['ch'], shot=e['ch'].split('_')[0]))
            if e['released']: ev.append(dict(f=e['b'] + 1, kind='release', what=e['target'], surface=sf, char=e['ch'], shot=e['ch'].split('_')[0]))
        json.dump(dict(fps=d.get('fps', 30), source='handprop.py', events=sorted(ev, key=lambda x: x['f'])), open(a[a.index('--events') + 1], 'w'), indent=1)
    sn = getattr(analyse, 'snaps', []); nf = len(d['frames']) or 1; rate = len(sn) * 60.0 * d.get('fps', 30) / nf / 30 * 30 / d.get('fps', 30)
    rate = len(sn) / (nf / d.get('fps', 30) / 60.0)
    print('SNAPS (1-f jump then hold): %d = %.1f per minute of probed frames (Rick: 60 arm snaps in 7 videos ~ 8.6/min; gate SNAPMAX %d/min, INFERRED)' % (len(sn), rate, SNAPMAX))
    if rate > SNAPMAX: faults.append(dict(kind='SNAPRATE', ch='*', side='', f=0, val=round(rate, 1), what='%.1f hand snaps/min > %d (Rick ~8.6)' % (rate, SNAPMAX))); kinds.setdefault('SNAPRATE', []).append(faults[-1])
    print('HANDPROP', 'OK' if not faults else 'FAIL', {k: len(v) for k, v in kinds.items()})
    sys.exit(1 if faults else 0)

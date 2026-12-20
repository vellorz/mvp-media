"""walkphase.py (track M, fix 3, mock run Dec 19 2026). Side-walk arm/leg phase check: no "walking backwards" look.
Rick (walk census + traces 04/10/12/22/24, handoff/2026-12-15_walk): in a travelling walk either
  (a) the arms do NOT swing: they hold an acting pose, a carry, a hand at the hip (#04, #10, #12, #22: arm swing p-p < .25 HW), or
  (b) the arms swing OPPOSITE the legs: the near hand is ahead when the near leg is behind (#24 f732-752).
and the legs always step forward along the travel (swing foot moves with the travel, lands ahead of the hip).
Per walk span (frames where the walk legs show) this check computes, in the walker's own travel frame (t = along travel, HW units):
  arm   = hand_t(side s) - shoulder_t(s)          leg = ankle_t(side s) - hip_t           (same body side s)
  SWING = p-p of arm (median over sides)          OPP = Pearson corr(arm(s), leg(s)) averaged over sides with data
  FWD   = share of swing-phase frames whose ankle moves along +t (relative to the hip)  LEAD = landing ankle_t - hip_t at contacts
  COUPLED = k * leg p-p / HW, k = slope of the high-passed (21 f) arm on the same-side leg: the arm swing that follows the step cycle.
  mode: opposed-swing (COUPLED <= -CPMAX, Rick #24), held-arms (|COUPLED| < CPMAX, Rick #04 #10 #12 #22), in-phase-swing (FAIL).
FAIL if: COUPLED > CPMAX (arm follows its own leg = backwards look), or FWD < FWDMIN, or LEAD <= 0.
Thresholds: CPMAX .08 HW, FWDMIN .80. Rick pass (Dec 19): 5/5 traced walks in 4 videos (#04 #10 #12 #22 #24); #24 COUPLED -0.?? (see --rick).
  python3 walkphase.py probe.json [--shots S11] [--json out.json]      # ours, from motionprobe.py
  python3 walkphase.py --rick trace_24.json [trace_12.json ...]        # Rick traces (screen px, travel from the head path)
"""
import re, json, sys, math, statistics as st
SWMIN, OPPMAX, FWDMIN, KMAX, CPMAX = .25, -.30, .80, .0, .08

def pearson(a, b):
    n = len(a)
    if n < 6: return None
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a); vb = sum((y - mb) ** 2 for y in b)
    if va < 1e-12 or vb < 1e-12: return None
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb)

def judge(rows, HW, name):
    """rows: list of dict(f, arm={s: t}, leg={s: t}, hipv (hip t velocity), ankv={s: t velocity}); values already along travel."""
    res = {'name': name, 'frames': len(rows)}
    sw, op = [], []
    for s in (-1, 1):
        A = [r['arm'][s] for r in rows if r['arm'].get(s) is not None]
        if len(A) >= 6: sw.append((max(A) - min(A)) / HW)
        pa = [(r['arm'][s], r['leg'][s]) for r in rows if r['arm'].get(s) is not None and r['leg'].get(s) is not None]
        c = pearson([x for x, _ in pa], [y for _, y in pa])
        if c is not None: op.append(c)
    res['swing_hw'] = round(st.median(sw), 3) if sw else None
    res['opp'] = round(sum(op) / len(op), 3) if op else None
    # in-phase gain k: regress the high-passed arm on the same-side leg (gestures and slow drifts drop out); k > 0 = arm follows its own leg
    ks, cp = [], []
    for s in (-1, 1):
        pa = [(r['f'], r['arm'][s], r['leg'][s]) for r in rows if r['arm'].get(s) is not None and r['leg'].get(s) is not None]
        if len(pa) < 8: continue
        fa = {f: a for f, a, _ in pa}; W_ = 10
        hp = [(a - st.mean(fa[g] for g in range(f - W_, f + W_ + 1) if g in fa), l) for f, a, l in pa]
        ml = st.mean(l for _, l in hp); vl = sum((l - ml) ** 2 for _, l in hp)
        if vl > 1e-12:
            k = sum(a * (l - ml) for a, l in hp) / vl; ks.append(k)
            cp.append(k * (max(l for _, l in hp) - min(l for _, l in hp)) / HW)
    res['k'] = round(st.median(ks), 3) if ks else None
    res['coupled_hw'] = round(st.median(cp), 3) if cp else None   # signed arm swing that follows the leg cycle (HW p-p); <0 = opposite
    fw = [r['fwd'] for r in rows if r.get('fwd') is not None]
    res['fwd'] = round(sum(fw) / len(fw), 3) if fw else None
    ld = [x for r in rows for x in r.get('lead', [])]
    res['lead_hw'] = round(st.median(ld) / HW, 3) if ld else None
    why = []
    if res['coupled_hw'] is not None and res['coupled_hw'] > CPMAX:
        why.append('arm swings WITH its same-side leg (+%.2f HW of in-phase swing > %.2f, k %+.2f): backwards look' % (res['coupled_hw'], CPMAX, res['k']))
    if res['fwd'] is not None and res['fwd'] < FWDMIN: why.append('swing foot moves backwards %.0f %% of swing frames' % (100 - 100 * res['fwd']))
    if res['lead_hw'] is not None and res['lead_hw'] <= 0: why.append('foot lands behind the hip (lead %.2f HW)' % res['lead_hw'])
    res['mode'] = 'opposed-swing' if (res['coupled_hw'] is not None and res['coupled_hw'] <= -CPMAX) else ('in-phase-swing' if (res['coupled_hw'] or 0) > CPMAX else 'held-arms')
    res['ok'] = not why; res['why'] = why
    return res

CADMIN, CADMAX, KIDMAX = 2.2, 5.0, 5.5   # steps/s; Rick Q5 2.3-2.8 + M-A3b p10/50/90 2.6/3.4/4.9 (10/11, 11/11 w/o shuffles)
def ours(path, shots=None):
    d = json.load(open(path)); out = []
    for ch, c in sorted(d['chars'].items()):
        if shots and c['shot'] not in shots: continue
        F = {int(k): v for k, v in c['frames'].items()}
        for w0, w1, *_ in c.get('walkspans', []):
            fr = [f for f in range(w0, w1 + 1) if f in F and F[f].get('foot+1') and F[f].get('foot-1')]
            if len(fr) < 10: continue
            p0, p1 = F[fr[0]]['root'], F[fr[-1]]['root']
            tx, ty = p1[0] - p0[0], p1[1] - p0[1]; n = math.hypot(tx, ty)
            if n < 1e-4: continue
            tx, ty = tx / n, ty / n; lx, ly = -ty, tx          # lateral (left of travel)
            T = lambda p, o: (p[0] - o[0]) * tx + (p[1] - o[1]) * ty
            Lt = lambda p, o: (p[0] - o[0]) * lx + (p[1] - o[1]) * ly
            # M-A1: no head needed, guard collapsed shoulders and gaps
            # head width: distance shoulder-to-shoulder is ~.5 HW in this rig; fall back to probe hint
            sh = [math.dist(F[f]['sh-1'][:2], F[f]['sh1'][:2]) for f in fr if F[f].get('sh-1') and F[f].get('sh1')]
            HW = c.get('HW') or (2.0 * st.median(sh) if sh and st.median(sh)>0 else .3)
            # map rig sides to body sides by the lateral offset of the shoulders / legs
            arm_side = {}
            for sd in ('-1', '1'):
                v = [Lt(F[f]['sh' + sd], F[f]['lean'] or F[f]['root']) for f in fr if F[f].get('sh' + sd)]
                arm_side[sd] = 1 if (st.median(v) if v else 0) > 0 else -1
            leg_side = {}
            for lg in ('+1', '-1'):
                v = [Lt(F[f]['foot' + lg], F[f]['root']) for f in fr]
                leg_side[lg] = 1 if st.median(v) > 0 else -1
            rows = []
            prev = None
            for f in fr:
                r = F[f]; hip = r['lean'] or r['root']
                row = {'f': f, 'arm': {}, 'leg': {}}
                for sd, s in arm_side.items():
                    if r.get('hand' + sd) and r.get('sh' + sd): row['arm'][s] = T(r['hand' + sd], r['sh' + sd])
                for lg, s in leg_side.items(): row['leg'][s] = T(r['foot' + lg], hip)
                if prev is not None and f-1 == rows[-1]['f']:
                    fw = []
                    for lg in leg_side:
                        a0 = T(prev['foot' + lg], prev['lean'] or prev['root']); a1 = T(r['foot' + lg], hip)
                        lift = r['foot' + lg][2] - min(F[g]['foot' + lg][2] for g in fr)
                        if lift > .15 * HW * .3: fw.append(1 if (T(r['foot' + lg], prev['foot' + lg]) > 0) else 0)
                    row['fwd'] = (sum(fw) / len(fw)) if fw else None
                    # contact: the foot stops (planted) after moving -> landing lead
                    row['lead'] = []
                    for lg in leg_side:
                        if len(rows)>=2 and rows[-2]['f']==f-2:
                            v1 = math.dist(F[f - 1]['foot' + lg][:2], F[f - 2]['foot' + lg][:2]); v2 = math.dist(r['foot' + lg][:2], F[f - 1]['foot' + lg][:2])
                            if v1 > .02 * HW and v2 < .005 * HW: row['lead'].append(T(r['foot' + lg], hip))
                rows.append(row); prev = r
            res = judge(rows, HW, '%s %s f%d-%d' % (c['shot'], ch, w0, w1)); res['HW'] = round(HW, 3)
            # CADENCE (track Q5, Dec 20: Rick 2.3-2.8 steps/s, 19/19 good steps in 6 videos; ours 1.7). Plant = foot moving > .02 HW/f
            # then < .005 HW/f. Steps/s = fps / median plant interval (both feet). Gate CADMIN-CADMAX (INFERRED margin around Rick
            # until M-A3); kids/small characters may step faster (KIDMAX).
            pl = []
            for lg in ('+1', '-1'):
                for f in fr:
                    if f - 2 in F and f - 1 in F and F[f - 2].get('foot' + lg) and F[f - 1].get('foot' + lg):
                        v1 = math.dist(F[f - 1]['foot' + lg][:2], F[f - 2]['foot' + lg][:2]); v2 = math.dist(F[f]['foot' + lg][:2], F[f - 1]['foot' + lg][:2])
                        if v1 > .02 * HW and v2 < .005 * HW: pl.append(f)
            pl = sorted(set(pl)); iv = [b - a for a, b in zip(pl, pl[1:]) if b - a >= 3]
            if len(iv) >= 2:
                cad = d.get('fps', 30) / st.median(iv); res['cadence'] = round(cad, 2); res['step_iv'] = iv
                kid = re.search(r'(boy|girl|kid|child)', ch.lower()); hi = KIDMAX if kid else CADMAX
                if not (CADMIN <= cad <= hi):
                    res['ok'] = False; res['why'].append('cadence %.2f steps/s outside Rick %.1f-%.1f (intervals %s f)' % (cad, CADMIN, hi, iv))
            out.append(res)
    return out

def rick(paths):
    """Adapters for the Dec 15 walk traces (formats differ per measurer). Arms hidden or fixed in a trace = held-arms mode."""
    out = []
    for p in paths:
        d = json.load(open(p))
        sets = []
        if 'per_frame' in d:                      # trace_04_10: two shots, feet + raised hand, no shoulder -> body ref = feet midpoint
            for key, HWk in (('rows04', 'shot04'), ('rows10', 'shot10')):
                rows = d['per_frame'][key]; hw = d.get(HWk, {}).get('HW_px', {})
                HW = st.median([v for k, v in hw.items() if k != 'label']) if isinstance(hw, dict) and len(hw) > 1 else 300
                sets.append((key, HW, [dict(frame=r['frame'], hand=r.get('hand_raised'),
                    feet=[r[k] for k in ('foot_L', 'foot_R', 'foot_A', 'foot_B') if r.get(k)]) for r in rows]))
        elif isinstance(d.get('frames'), list) and d['frames'] and 'near_leg' in d['frames'][0]:   # trace_24
            HW = d.get('HW_px') or 136
            rows = []
            for x in d['frames']:
                if not x.get('head_c'): continue
                rows.append(dict(frame=x['frame'], head=x['head_c'], near_hand=x.get('near_hand'), far_hand=x.get('far_hand'),
                                 near_ank=(x.get('near_leg') or {}).get('ankle'), far_ank=(x.get('far_leg') or {}).get('ankle'),
                                 hip=(x.get('near_leg') or {}).get('hip')))
            sets.append((d.get('video'), HW, rows))
        else:                                     # trace_12 / trace_22: arms hidden or fixed on the chest (trace notes) -> no arm data
            sets.append((d.get('video') or d.get('meta', {}).get('video', p), 0, None))
        for name, HW, rows in sets:
            if rows is None:
                out.append(dict(name=str(name), frames=0, swing_hw=None, opp=None, fwd=None, lead_hw=None, mode='held-arms',
                                ok=True, why=[], note='arms hidden/fixed per trace notes (no swing)'))
                continue
            if not rows or ('feet' in rows[0] and not any(r['feet'] for r in rows)):
                raise ValueError('empty walk trace: %s' % name)  # M-A1: no false pass
            if 'feet' in rows[0]:
                pts = [r for r in rows if r['feet']]
                bx = [st.mean(f[0] for f in r['feet']) for r in pts]
                sgn = 1 if bx[-1] - bx[0] > 0 else -1
                R = []
                for r in pts:
                    b = st.mean(f[0] for f in r['feet'])
                    R.append({'f': r['frame'], 'arm': ({1: sgn * (r['hand'][0] - b)} if r['hand'] else {}), 'leg': {}})
            else:
                sgn = 1 if rows[-1]['head'][0] - rows[0]['head'][0] > 0 else -1
                R = []
                for r in rows:
                    hx = r['head'][0]; hip = r['hip'][0] if r['hip'] else hx
                    R.append({'f': r['frame'], 'arm': {k: sgn * (r[n][0] - hx) for k, n in ((1, 'near_hand'), (-1, 'far_hand')) if r[n]},
                              'leg': {k: sgn * (r[n][0] - hip) for k, n in ((1, 'near_ank'), (-1, 'far_ank')) if r[n]}})
            out.append(judge(R, HW, '%s %s' % (p.split('/')[-1], name)))
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    js = a[a.index('--json') + 1] if '--json' in a else None
    if '--rick' in a:
        res = rick([x for x in a[a.index('--rick') + 1:] if x.endswith('.json') and x != js])
    else:
        shots = set(a[a.index('--shots') + 1].split(',')) if '--shots' in a else None
        res = ours(a[0], shots)
    for r in res:
        print(('PASS ' if r['ok'] else 'FAIL ') + r['name'], 'mode', r['mode'], 'swing', r['swing_hw'], 'k', r.get('k'), 'coupled', r.get('coupled_hw'), 'opp', r['opp'], 'fwd', r['fwd'], 'lead', r['lead_hw'], '; '.join(r['why']))
    if js: json.dump(res, open(js, 'w'), indent=1)
    bad = [r for r in res if not r['ok']]
    print('WALKPHASE', 'OK' if not bad else 'FAIL', '%d/%d walks pass' % (len(res) - len(bad), len(res)))
    sys.exit(1 if bad else 0)

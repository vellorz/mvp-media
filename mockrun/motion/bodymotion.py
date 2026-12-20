"""bodymotion.py (track M, fixes 9 + 11, mock run Dec 19 2026): two checks on motionprobe.py output.
IDLECHECK (fix 9, owner: "characters are never idle: every visible character has secondary motion in every shot")
  per shot and visible character: frames where NOTHING of the character changes (root, hips, head, shoulders, hands move < EPS HW
  relative to the world, and the face/body cards stay the same). Gates: longest frozen run <= IDLEMAX f, and >= 1 body change
  (not only face cards) in every shot longer than IDLEMAX. Rick: holds 5-16 f, narration rests 15+ f (BUILD_ORDER A7); band from Q3.
BODYCOHESION (fix 11, owner: "upper and lower body move together as one natural action ... upper-body-only motion only where Rick
  does it"). upper(f) = mean speed of head, shoulders, hands RELATIVE to the hips (lean pivot), HW/f; lower(f) = speed of the hips
  (lean pivot, includes root travel, bob, weight shift) + feet, HW/f; both box-smoothed over 5 f.
  COH = Pearson corr(upper, lower) per character-shot (>= 20 f, some upper motion); UONLY = share of upper-moving frames
  (upper > MOVE) where lower < STILL (arms move, body frozen). Gates: COH >= COHMIN and UONLY <= UOMAX per character-shot.
Thresholds are PROVISIONAL (INFERRED) until track Q's Rick bands land (Q3: corr upper vs lower per shot, upper-only share, longest
idle run per character); then set COHMIN = Rick p10, UOMAX = Rick p90, IDLEMAX = Rick p90 with --band rick_bands.json.
  python3 bodymotion.py probe.json [--shots S04,S11] [--band rick_bands.json] [--json out.json]
REPEATCHECK (owner Dec 19 22:35Z "no pre-planned approach, every character has his own fluid motions"): fails when two beats in
  one shot share duration + normalised curve + peak (corr > .985): a canned, looped or copy-pasted move.
"""
import re, os, json, sys, math, statistics as st
EPS, MOVE, STILL = .002, .012, .004   # EPS = Rick idle threshold .002 HW/f (Q3 definition parity)
# LOCKED Dec 20 from track Q3 (mvp-bridge claude/project-thread-c24n6t@1a6ebf7 out/Q3/RESULT.md, 11 windows in 10 Rick videos,
# recalibrated gates pass 10/10 Rick): idle incl. face <= 6 f, body idle <= 9 f, seated <= 19 f (both); COH inside Rick's observed
# range [-.953, .974] is the hard gate, COH < Rick p10 (-.139) is a REVIEW flag; UONLY (2 eligible Rick windows) is a REVIEW flag.
B = dict(IDLEMAX=6, BODYMAX=9, SEATMAX=19, COHMIN=-.95305, COHFLAG=-.13909, UOMAX=.90)
SEATED = re.compile(os.environ.get('SEATED', r'$^'))   # regex of seated character names (e.g. S12_dad)
def dist(a, b): return math.dist(a, b) if a and b else 0.0
def smooth(x, w=2):
    return [st.mean(x[max(0, i - w):i + w + 1]) for i in range(len(x))]
def pearson(a, b):
    if not a: return None  # M-A1: empty series
    n = len(a); ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a); vb = sum((y - mb) ** 2 for y in b)
    return None if va < 1e-12 or vb < 1e-12 else sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb)
def rel(p, o): return [p[i] - o[i] for i in range(3)] if p and o else None
UP = ('head', 'sh-1', 'sh1', 'hand-1', 'hand1')
def run(path, shots=None):
    d = json.load(open(path)); res = []
    SH = d['shots']
    for ch, c in sorted(d['chars'].items()):
        S = c['shot']
        if shots and S not in shots: continue
        F = {int(k): v for k, v in c['frames'].items()}
        a, b = SH[S]
        # exclude handle frames shared with neighbouring shots
        hs = {f for k, (x, y) in SH.items() if k != S for f in range(x, y + 1)}
        fr = [f for f in range(a, b + 1) if f in F and F[f]['vis'] and f not in hs]
        if len(fr) < 8: continue
        sh = [math.dist(F[f]['sh-1'][:2], F[f]['sh1'][:2]) for f in fr if F[f].get('sh-1') and F[f].get('sh1')]
        HW = c.get('HW') or (2.0 * st.median(sh) if sh and st.median(sh) > 1e-3 else .4)  # M-A1: respect probe scale
        up, lo, chg, body = [], [], [], []
        for i, f in enumerate(fr):
            if i == 0 or fr[i - 1] != f - 1: up.append(0); lo.append(0); chg.append(True); body.append(None); continue
            p, q = F[f - 1], F[f]
            hip0, hip1 = p['lean'] or p['root'], q['lean'] or q['root']
            u = [dist(rel(q[k], hip1), rel(p[k], hip0)) for k in UP if q.get(k) and p.get(k)]
            l = [dist(hip1, hip0)] + [dist(q[k], p[k]) for k in ('foot+1', 'foot-1') if q.get(k) and p.get(k)]
            U = (sum(u) / len(u) / HW) if u else 0; L = max(l) / HW
            up.append(U); lo.append(L)
            mv = U > EPS or L > EPS or dist(q['root'], p['root']) / HW > EPS
            cards = q['face'] != p['face'] or q['body'] != p['body'] or q.get('arms') != p.get('arms') or q.get('hv-1') != p.get('hv-1') or q.get('hv1') != p.get('hv1')
            body.append(mv or q['body'] != p['body'] or q.get('arms') != p.get('arms'))
            chg.append(mv or cards)
        def longest(flags):
            best = cur = 0; at = fr[0]; st_ = fr[0]
            for f, x in zip(fr, flags):
                if x is not False: cur = 1; st_ = f  # M-A1: count first frame too
                else:
                    cur += 1
                    if cur > best: best, at = cur, st_
            return best, at
        frozen, fat = longest(chg); bstill, bat = longest(body)
        # M-A1: no smoothing or burst across visibility gaps
        cuts = [i for i,v in enumerate(body) if v is None] + [len(fr)]
        def segmented(values):
            return [v for a,b in zip(cuts,cuts[1:]) for v in smooth(values[a:b])]
        us, ls = segmented(up), segmented(lo)
        wk = {f for w0, w1, *_ in c.get('walkspans', []) for f in range(w0, w1 + 1)}
        walky = sum(1 for f in fr if f in wk) > .5 * len(fr)   # walks are graded by walkphase.py (constant travel breaks the corr)
        coh = pearson(us, ls) if len(fr) >= 20 and max(us) > MOVE and not walky else None
        mvf = [i for i, x in enumerate(us) if x > MOVE]
        uonly = (sum(1 for i in mvf if ls[i] < STILL) / len(mvf)) if mvf and not walky else None
        why = []; flags = []; seat = bool(SEATED.search(ch))
        im, bm = (B['SEATMAX'], B['SEATMAX']) if seat else (B['IDLEMAX'], B['BODYMAX'])
        if frozen > im: why.append('frozen %d f from f%d (> %d, Rick p90 incl. face%s)' % (frozen, fat, im, ', seated' if seat else ''))
        if bstill > bm: why.append('frozen body %d f from f%d (> %d, Rick body p90%s)' % (bstill, bat, bm, ', seated' if seat else ''))
        if len(fr) > bm and not any(body[1:]): why.append('frozen body: no body motion in the whole shot (cards only)')
        if coh is not None and coh < B['COHMIN']: why.append('upper/lower corr %.2f outside Rick range (< %.2f)' % (coh, B['COHMIN']))
        elif coh is not None and coh < B['COHFLAG']: flags.append('REVIEW upper/lower corr %.2f < Rick p10 %.2f' % (coh, B['COHFLAG']))
        if uonly is not None and uonly > B['UOMAX']: flags.append('REVIEW upper-only %.0f %% of moving frames > %.0f %% (Rick p90, 2 windows)' % (100 * uonly, 100 * B['UOMAX']))
        # beats (for REPEATCHECK): upper-speed bursts, their duration and normalised curve
        bursts = []; i = 0
        while i < len(us):
            if us[i] > MOVE:
                j = i
                while j + 1 < len(us) and fr[j+1]==fr[j]+1 and us[j + 1] > MOVE: j += 1
                if j - i >= 2: bursts.append(dict(a=fr[i], n=j - i + 1, curve=[round(x / max(us[i:j + 1]), 3) for x in us[i:j + 1]], peak=round(max(us[i:j + 1]), 4)))
                i = j + 1
            else: i += 1
        res.append(dict(shot=S, ch=ch, bursts=bursts, frames=len(fr), HW=round(HW, 3), frozen=frozen, frozen_at=fat, body_still=bstill, body_still_at=bat,
                        coh=None if coh is None else round(coh, 3), uonly=None if uonly is None else round(uonly, 3),
                        upper_mean=round(st.mean(up), 4), lower_mean=round(st.mean(lo), 4), ok=not why, why=why, flags=flags,
                        idle_ok=not any(w.startswith('frozen') for w in why), coh_ok=not any(w.startswith('upper') for w in why)))
    return res
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--band' in a: B.update({k: v for k, v in json.load(open(a[a.index('--band') + 1])).items() if k in B})
    shots = set(a[a.index('--shots') + 1].split(',')) if '--shots' in a else None
    res = run(a[0], shots)
    for r in res:
        print('%s %s %-22s %3d f frozen %3d body-still %3d coh %5s uonly %5s %s' % ('PASS' if r['ok'] else 'FAIL', r['shot'], r['ch'], r['frames'], r['frozen'], r['body_still'], r['coh'], r['uonly'], '; '.join(r['why'])))
    ni = sum(1 for r in res if not r['idle_ok']); nc = sum(1 for r in res if not r['coh_ok'])
    cohs = [r['coh'] for r in res if r['coh'] is not None]; uos = [r['uonly'] for r in res if r['uonly'] is not None]
    q = lambda v, p: sorted(v)[min(len(v) - 1, int(p * len(v)))] if v else None
    print('IDLECHECK %s %d/%d character-shots | BODYCOHESION %s %d/%d | coh p10/50/90 %s/%s/%s uonly p10/50/90 %s/%s/%s | thresholds %s'
          % ('OK' if not ni else 'FAIL', len(res) - ni, len(res), 'OK' if not nc else 'FAIL', len(res) - nc, len(res),
             q(cohs, .1), q(cohs, .5), q(cohs, .9), q(uos, .1), q(uos, .5), q(uos, .9), B))
    # REPEATCHECK (owner 22:35Z: no rigid repeated pattern): two beats with the same duration and a near-identical normalised
    # curve and peak (corr > .985, peak within 5 %), in one character or two characters of a shot = canned / looped move.
    rep = []
    allb = [(r['shot'], r['ch'], b) for r in res for b in r['bursts']]
    for x in range(len(allb)):
        for y in range(x + 1, len(allb)):
            (S1, c1, b1), (S2, c2, b2) = allb[x], allb[y]
            if S1 != S2 or b1['n'] != b2['n'] or b1['n'] < 4: continue
            cc = pearson(b1['curve'], b2['curve'])
            if cc is None and b1['curve']==b2['curve']: cc = 1.0  # M-A1: identical flat beats
            if cc is not None and cc > .985 and abs(b1['peak'] - b2['peak']) <= .05 * max(b1['peak'], b2['peak']):
                rep.append('%s %s f%d ~ %s f%d (%d f, corr %.3f)%s' % (S1, c1, b1['a'], c2, b2['a'], b1['n'], cc, ' SAME FRAME' if b1['a'] == b2['a'] else ''))
    # Q9a (Rick 7/7 videos: no identical move-hold-move triple per character; Reykjavik repeated equal lengths 7 times)
    for r in res:
        b = r['bursts']; seen = {}
        for i in range(len(b) - 1):
            t = (b[i]['n'], b[i + 1]['a'] - (b[i]['a'] + b[i]['n']), b[i + 1]['n'])
            if t in seen: rep.append('%s %s move-hold-move %s at f%d repeats f%d (Rick Q9a: never)' % (r['shot'], r['ch'], t, b[i]['a'], seen[t]))
            else: seen[t] = b[i]['a']
    for r in res:
        for fl in r.get('flags', []): print('FLAG', r['shot'], r['ch'], fl)
    for r_ in rep[:30]: print('REPEAT', r_)
    print('REPEATCHECK %s %d repeated beat pairs' % ('OK' if not rep else 'FAIL', len(rep)))
    if '--json' in a: json.dump(dict(repeats=rep, rows=res, thresholds=B), open(a[a.index('--json') + 1], 'w'), indent=1)
    sys.exit(1 if (ni or nc or rep) else 0)

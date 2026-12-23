"""movecheck.py (owner Dec 22 02:31Z, rows 21, 25, 27, 29, 34, 37, 40): does the whole body act, and do hands really do the work?
Reads the blend once and prints one line per check. --only wholebody,armswing,... runs some of them.
WHOLEBODY  FROZEN   nothing of a person on screen moves (hands, head, chest, hips, feet all within STILL head widths) for more than 24 frames
           ARMSTILL a drawn arm with no job keeps one pose against its body for more than 48 frames (a Rick hold is 9-24, owner: "left arm in one fixed position for the whole scene")
           ARMONLY  the hand makes a big move (>= .35 HW within 10 f) while chest, hips and head stay put (< .05 HW and < 2 degrees)
ARMSWING   FLOATARM on a walk of >= 12 f the near arm, without a job, swings < .25 HW fore and aft    INPHASE it swings together with its own leg
           (13 of 19 Rick walks keep the arm still, Q21; the owner asked for the swing here, so his word decides)
SELFMOVE   UNHELD   a door, lid, key, lock or contact prop moves while no hand is on it (nearest hand > REACH HW). After a push it may swing on for COAST f
           NOHANDLE a door the contacts call "pull" or "hold" starts to move while the hand is not on its handle
BRACECHECK in a push of >= 8 f (contact "push", in which the person moves along with the thing, unless "light": true): FEETFRONT the feet are not behind the hips; KNEEFRONT a knee is bent out in front; BENTBACK the back leg is not straight; on > 20 % of the frames
GRIPCHECK  HANDHID  more than half of the drawn hand is covered by the prop it holds; NOTOUCH the hand is > .15 HW from it; NOHAND no hand is drawn
           (contact kind "hold"; a hand that works inside something says "into")
FOOTLEVEL  ONEDGE   the sole of a standing or planted foot is drawn on the upright side of a curb, step or wall, not on top of a surface
           LEVEL    the feet stand on two surfaces, but the lower foot is not drawn lower by at least the height of the step
           (sunk or floating feet: legjoin.py)
WALKBOUNCE FLATWALK the body or head bobs less than .06 HW on a walk of >= 14 f with 2 steps; TOOHIGH more than .4 HW; OFFBEAT fewer than .7 or more than 4 dips per step
           (Rick 35, tracked: two dips a step of .08-.10 HW, head up to 4 dips; brisk side walks in 07, 21, 24: one of .21-.33 HW)
LOOSEPARTS a hat, cap or other loose part (its own object under the head or body) when the head shoots up >= .3 HW within 12 f and stops: STUCKHAT it never lifts off (< .04 HW);
           LATEHAT it tops out before the head stops or > 6 f after; WOBBLE it hops more than once; LOSTHAT it is not back within .06 HW after 12 f (Rick 35: lifts .13 HW, tops 2-3 f after the head, lands in 3 f, stays crooked).
           Lists people with a hard move and no loose part as NOTE: a painted cap cannot react
Distances in head widths (HW). Limits without a Rick number are set by eye. A check that found nothing to test says NOT RUN, never OK.
  python bpyrun.py -- X.blend movecheck.py OUT.json [--contacts C.json] [--shots S01,..] [--only a,b] [--also REGEX]     env STILL .08 REACH .2 COAST 8
"""
import bpy, sys, os, re, json, math
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as R
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
STILL, REACH, COAST = (float(os.environ.get(k, d)) for k, d in (('STILL', .08), ('REACH', .2), ('COAST', 8)))
ALL = ['wholebody', 'armswing', 'selfmove', 'bracecheck', 'gripcheck', 'footlevel', 'walkbounce', 'looseparts']; WANT = [k for k in ALL if k in (arg('--only') or ','.join(ALL))]
ONLY = set(filter(None, (arg('--shots') or '').split(','))); O = bpy.data.objects; sc = bpy.context.scene; EV = R.events(arg('--contacts')); FLY = R.flights(arg('--steps')); JOB = R.jobs(EV); SH = {k: v for k, v in R.shots().items() if not ONLY or k in ONLY}
MOV = re.compile(r'door|lid(_|$|\.)|(^|_)key(_|$|\.)|padlock|shackle|_leaf[LR]?$|drawer|hatch' + ('|' + arg('--also') if arg('--also') else ''), re.I); NOT = re.compile(r'frame|mould|panel|rivet|strap|keyhole|plate|leak|cut$|^CAM|MARK|_SHW|^SHT|^SF_|light|glow', re.I)
def job(c, s, f, pad=4): return any(g - pad <= f <= r + pad for g, r, _, _ in JOB.get((c, s), []))
def animated(o):
    """the node that moves this part: itself or the nearest animated parent"""
    while o:
        if (o.animation_data and o.animation_data.action and any(re.match('location|rotation|scale', c.data_path) for c in o.animation_data.action.fcurves)) or any(k.type in ('CHILD_OF', 'COPY_TRANSFORMS', 'COPY_LOCATION') for k in o.constraints): return o
        o = o.parent
    return None
PROPS = {o.name for o in O if o.type == 'MESH' and MOV.search(o.name) and not NOT.search(o.name) and animated(o)} | {e['prop'] for e in EV if e.get('prop') and O.get(e['prop']) and O[e['prop']].type == 'MESH' and not re.search(r'_btop|_head|_d_', e['prop'])}
MOVER = {}
for n in sorted(PROPS, key=lambda n: (n not in {e.get('prop') for e in EV}, len(n))): m = animated(O[n]) or O[n]; MOVER.setdefault(m.name, n)      # parts that move as one are tested once, under the name the contacts use
PROPS = {n: O[m] for m, n in MOVER.items()}
CH = {c.name for S in SH for c in R.chars(S)}; MINE = {k.name for n in CH for k in O[n].children_recursive} | {o.name for o in O if re.search(r'_act(leg|foot)[+-]1', o.name)}
SKIP = re.compile(r'^(basket|sandbag|bag)|^gr(ass)?(\.\d+)?$|_SHW|^fx|^FX|shadow|_n3|_wleg|_noodle|armcap|^SHT|bubble|steam|smoke|dust', re.I)
def ground(C, p, root, vd, hw):
    """the surface the camera sees where the sole is drawn; people, effects and furniture standing in front of the person are looked past"""
    dg = bpy.context.evaluated_depsgraph_get(); C = Vector(C); d = (p - C).normalized(); o = C.copy()
    for _ in range(60):
        ok, h, nr, _, ob, _ = sc.ray_cast(dg, o, d)
        if not ok: return None
        o = h + d * 1e-4; ob = ob.original if ob.original else ob
        if abs(nr.z) > .5 and nr.z * d.z > 0: continue      # the underside of a slab
        if ob.hide_render or ob.name in MINE or SKIP.search(ob.name) or ob.name in PROPS: continue
        if (np.array(h) - root) @ vd > 1.2 * hw and not (min(ob.dimensions[:2]) > 1.5 and h.z < root[2] + .5 * hw and abs(nr.z) > .5): continue
        return abs(nr.z), h.z, ob.name
D, PR = {}, {}
LOOSE = {n: [k for k in O[n].children_recursive if k.type == 'MESH' and re.search(r'(^|_)(hat|cap|shako|helmet|beret|feather|plume|glasses|scarf|bonnet)(_|\d|\.|$)', k.name[len(n):], re.I) and not k.name.endswith('_SHW')] for n in CH}
def hand(c, s):
    h = O.get('%s_h3%s' % (c.name, s)); m = [x for x in (h.children_recursive if h else []) if x.type == 'MESH' and '_hand' in x.name and not x.name.endswith('_SHW')]; v = [x for x in m if R.shown(x)]
    return h, (v[0] if v else None)
def mitt(card): p = R.Card(card).points(); return p
for S, (f0, f1) in sorted(SH.items()):
    cs = R.chars(S); HW = {c.name: R.headw(c) for c in cs}
    for f in range(f0, f1):
        sc.frame_set(f); cam = sc.camera or O['cam_' + S]; C = np.array(cam.matrix_world.translation); H = []
        for c in cs:
            tv = next((o for o in c.children_recursive if o.type == 'MESH' and R.TORSO.search(o.name) and R.shown(o)), None)
            if c.hide_render or not tv: continue
            n = c.name; L = O[n + '_lean'].matrix_world; hp = O.get(n + '_hp'); tp = R.Card(tv).points(); on = float(R.inframe(tp, cam).mean()) >= .3
            r = dict(on=on, yaw=int(R.TORSO.search(tv.name).group(2) or 0), view=tv.name, hw=HW[n], root=np.array(c.matrix_world.translation), hip=np.array(L.translation), chest=tp.mean(0), up=np.array(L.to_3x3().col[2].normalized()), head=np.array(hp.matrix_world @ Vector((0, 0, .3))) if hp else tp.mean(0), arm={}, z=np.array(cam.matrix_world.to_3x3().col[2].normalized()))
            for s in ('1', '-1'):
                h, hv = hand(c, s); n3 = O.get('%s_n3%s' % (n, s)); ap = O.get('%s_ap%s' % (n, s))
                if not h or not ap: continue
                P = mitt(hv) if hv else None; w = P.mean(0) if P is not None else np.array(h.matrix_world.translation); H.append((n, s, w, P, hv, n3 is not None and R.shown(n3)))
                r['arm'][s] = dict(drawn=n3 is not None and R.shown(n3), w=w, rel=np.array(L.inverted() @ Vector(w)) , sh=np.array(ap.matrix_world.translation))
            r['feet'], r['legs'] = R.feet(c)
            if hp and 'looseparts' in WANT:
                HM = hp.matrix_world.inverted(); r['hz'] = np.array(hp.matrix_world.to_3x3().col[2].normalized())
                r['loose'] = {k.name: np.array(HM @ (sum((k.matrix_world @ Vector(v) for v in k.bound_box), Vector()) / 8)) * hp.matrix_world.to_scale()[2] for k in LOOSE.get(n, []) if R.shown(k)}
            D.setdefault(n, {})[f] = r
        for n in PROPS if {'selfmove', 'gripcheck'} & set(WANT) else []:
            o = O[n]
            if not R.shown(o): PR.setdefault(n, {})[f] = None; continue
            bb = np.array([(o.matrix_world @ Vector(v))[:] for v in o.bound_box]); p = PR.setdefault(n, {}).get(f - 1); mv = float(np.linalg.norm(bb - p['bb'], axis=1).max()) if p else 0.; q = dict(bb=bb, mv=mv, on=bool(R.inframe(bb, cam).any()), S=S)
            if mv > .003 and q['on'] and 'selfmove' in WANT:
                fam = list({m.name: m for x in (o, PROPS[n]) for m in R.family(x)}.values()); hd = [m for m in fam if re.search('handle|ring|knob', m.name, re.I)]
                q['d'] = min(((R.reach(C, w, fam) / HW[c], c, s) for c, s, w, _, _, dr in H if R.dist(Vector(w), fam) < .4 * HW[c]), default=(min((R.dist(Vector(w), fam) / HW[c] for c, s, w, _, _, dr in H), default=99), '', '')); q['hd'] = min((R.reach(C, w, hd) / HW[c] for c, s, w, _, _, dr in H if R.dist(Vector(w), hd) < .4 * HW[c]), default=99) if hd else None
            PR[n][f] = q
        if 'gripcheck' in WANT:
            for e in EV:
                if e.get('kind') != 'hold' or e.get('into') or not (e['grab'] <= f <= e['release']) or e.get('char') not in D or f not in D[e['char']] or not D[e['char']][f]['on']: continue
                o = O.get(e.get('prop', ''))
                if not o or not R.shown(o): continue
                s = re.sub('^h3', '', e['hand']); w = next((x for x in H if x[0] == e['char'] and x[1] == s), None)
                if not w: continue
                fam = R.family(o); hw = HW[e['char']]
                g = dict(nohand=w[3] is None) if w[3] is None else dict(cover=float(R.blocks(C, w[3][::2], fam).mean()), d=min(R.reach(C, p, fam) for p in list(w[3][::6]) + [w[2]]) / hw)
                g['seen'] = w[3] is None or bool(R.inframe(w[3], cam).mean() > .5); D[e['char']][f].setdefault('grip', {})[(s, e['prop'])] = g
        if 'footlevel' in WANT and f % 3 == 0:
            for c in cs:
                r = D.get(c.name, {}).get(f)
                if not r or not r['feet'] or not r['on']: continue
                vd = r['z'].copy(); vd[2] = 0; vd /= np.linalg.norm(vd); up = Vector((0, 0, .04 * r['hw'])); b = R.feet_before(c, f) if r['legs'] == 'walk' else None; r['ground'] = []
                for i, x in enumerate(r['feet']):
                    air = b is not None and (x[2] - b[i]).length > .02 * r['hw']; see = not air and bool(R.inframe(np.array([x[2]]), cam)[0])
                    r['ground'].append([ground(C, x[2] + k * up, r['root'], vd, r['hw']) for k in (1, -1)] if see else None)
F, N, INFO = [], {k: 0 for k in WANT}, {}
def bad(chk, kind, who, fr, what=''): F.append(dict(check=chk, kind=kind, who=who, frames=sorted(int(x) for x in fr), what=what))
def runs(fr):
    out = []
    for f in sorted(fr):
        if out and f == out[-1][-1] + 1: out[-1].append(f)
        else: out.append([f])
    return out
for n, rows in D.items():
    vis = [f for f in rows if rows[f]['on']]
    if not vis: continue
    if 'wholebody' in WANT:
        N['wholebody'] += 1
        def track(f): r = rows[f]; return np.stack([r['head'], r['chest'], r['hip']] + [r['arm'][s]['w'] if s in r['arm'] and r['arm'][s]['drawn'] else r['chest'] for s in ('1', '-1')] + ([np.array(x[2]) for x in r['feet']] if r['feet'] else [r['hip']] * 2)) / r['hw']
        def still(run, tr, lim, most):
            """longest stretches in which no tracked point leaves a box of size lim"""
            i, out = 0, []
            while i < len(run):
                lo = hi = tr[run[i]]; j = i
                while j + 1 < len(run):
                    lo2, hi2 = np.minimum(lo, tr[run[j + 1]]), np.maximum(hi, tr[run[j + 1]])
                    if np.linalg.norm(hi2 - lo2, axis=-1).max() > lim: break
                    lo, hi, j = lo2, hi2, j + 1
                if j - i + 1 > most: out += run[i:j + 1]; i = j + 1
                else: i += 1
            return out
        for run in runs(vis):
            tr = {f: track(f) for f in run}; z = still(run, tr, STILL, 24)
            INFO.setdefault('still24', {})[n] = sorted(round(float(np.linalg.norm(np.ptp(np.stack([tr[k] for k in range(f, f + 24)]), axis=0), axis=-1).max()), 3) for f in run if f + 23 in tr)[::max(1, len(run) // 6)]
            for s in ('1', '-1'):
                v = [rows[f]['arm'][s]['rel'] / rows[f]['hw'] for f in run if s in rows[f]['arm'] and rows[f]['arm'][s]['drawn']]
                if len(v) > 48: INFO.setdefault('arm48', {})[n + s] = round(float(min(np.linalg.norm(np.ptp(np.stack(v[k:k + 48]), axis=0)) for k in range(len(v) - 47))), 3)
            if z: bad('wholebody', 'FROZEN', n, z)
            for s in ('1', '-1'):
                sub = [f for f in run if s in rows[f]['arm'] and rows[f]['arm'][s]['drawn'] and not job(n, s, f)]; z = []
                for q in runs(sub): z += still(q, {f: (rows[f]['arm'][s]['rel'] / rows[f]['hw'])[None] for f in q}, STILL, 48)
                if z: bad('wholebody', 'ARMSTILL', n + ' arm ' + s, z)
                q = [f for f in run if s in rows[f]['arm'] and rows[f]['arm'][s]['drawn']]; last = -99
                for f in q:
                    g = f + 10
                    if f < last or any(k not in rows for k in range(f - 4, g + 5)) or g not in q: continue
                    if len({rows[k]['view'] for k in range(f - 4, g + 5)}) > 1: continue           # a turn is a whole-body move
                    if np.linalg.norm(rows[g]['arm'][s]['rel'] - rows[f]['arm'][s]['rel']) / rows[f]['hw'] < .35: continue
                    last = g + 6; W = range(f - 4, g + 5); body = max(np.ptp(np.stack([rows[k][p] for k in W]), axis=0).max() for p in ('head', 'chest', 'hip')) / rows[f]['hw']; U = np.stack([rows[k]['up'] for k in W]); tilt = math.degrees(math.acos(min(1, (U @ U.T).min())))
                    INFO.setdefault('arm_moves', []).append((n, s, f, round(float(body), 3), round(tilt, 1)))
                    if body < .05 and tilt < 2: bad('wholebody', 'ARMONLY', n + ' arm ' + s, range(f, g + 1), 'body %.2f HW, tilt %.1f deg' % (body, tilt))
    # jointed legs are called 'walk' all the time: a walk is only the frames within 6 frames of a foot that moves, not the standing in between
    moved = [f for f in vis if f + 1 in rows and rows[f]['legs'] == 'walk' == rows[f + 1]['legs'] and max(np.linalg.norm(np.array(p[2]) - np.array(q[2])) for p, q in zip(rows[f]['feet'], rows[f + 1]['feet'])) > .02 * rows[f]['hw']]
    going = [f for f in vis if rows[f]['legs'] == 'walk' and any(abs(f - g) <= 6 for g in moved)]
    if 'armswing' in WANT:
        for w in runs(going):
            if len(w) < 3: continue
            if len(w) < 12 or np.linalg.norm(rows[w[-1]]['root'] - rows[w[0]]['root']) / rows[w[0]]['hw'] < .8: continue
            d = rows[w[-1]]['root'] - rows[w[0]]['root']; d[2] = 0; d /= np.linalg.norm(d); y = np.median([rows[f]['yaw'] for f in w]); far = ('1' if y > 0 else '-1') if 22 <= abs(y) <= 158 else None
            for s in ('1', '-1'):
                q = [f for f in w if s in rows[f]['arm'] and rows[f]['arm'][s]['drawn'] and not job(n, s, f, 6)]
                if s == far or len(q) < 12: continue
                N['armswing'] += 1; hw = rows[q[0]]['hw']; x = np.array(q, float); v = np.array([(rows[f]['arm'][s]['w'] - rows[f]['arm'][s]['sh']) @ d for f in q]) / hw; l = np.array([(np.array(rows[f]['feet'][0 if s == '1' else 1][2]) - rows[f]['hip']) @ d for f in q]) / hw
                v = v - np.polyval(np.polyfit(x, v, 1), x); l = l - np.polyval(np.polyfit(x, l, 1), x); amp = float(np.ptp(v)); r_ = float(np.corrcoef(v, l)[0, 1]) if v.std() > 1e-4 and l.std() > 1e-4 else 0.
                INFO.setdefault('swing', []).append((n, s, w[0], w[-1], round(amp, 2), round(r_, 2)))
                if amp < .25: bad('armswing', 'FLOATARM', n + ' arm ' + s, q, 'swing %.2f HW' % amp)
                elif r_ > .2: bad('armswing', 'INPHASE', n + ' arm ' + s, q, 'corr with own leg %.2f' % r_)
    if 'walkbounce' in WANT:
        for w in runs(going):
            if len(w) < 3: continue
            hw = rows[w[0]]['hw']; x = np.array(w, float); S2 = np.array([[np.array(t[2]) for t in rows[f]['feet']] for f in w]); go = np.linalg.norm(np.diff(S2, axis=0), axis=2) > .02 * hw
            steps = sum(int(np.sum(~go[:-1, i] & go[1:, i])) for i in (0, 1)) + int(go[0].any())
            if len(w) < 14 or steps < 2 or np.linalg.norm(rows[w[-1]]['root'] - rows[w[0]]['root']) < .8 * hw: continue
            N['walkbounce'] += 1
            for part in ('chest', 'head'):
                v = np.array([rows[f][part][2] for f in w]) / hw; per = max(5, int(round(1.5 * len(w) / steps))) | 1; pad = np.pad(v, per // 2, mode='reflect', reflect_type='odd'); v = v - np.convolve(pad, np.ones(per) / per, 'valid')      # hills and stairs out, bobbing in
                bob = float(np.percentile(v, 95) - np.percentile(v, 5)); dips = sum(1 for i in range(1, len(v) - 1) if v[i] <= v[i - 1] and v[i] < v[i + 1] and max(v[max(0, i - 6):i + 7]) - v[i] > .4 * bob) / steps
                INFO.setdefault('bounce', []).append((n, part, w[0], w[-1], steps, round(bob, 3), round(dips, 1)))
                if bob < .06: bad('walkbounce', 'FLATWALK', n + ' ' + part, w, 'bobs %.2f HW over %d steps' % (bob, steps))
                elif bob > .4: bad('walkbounce', 'TOOHIGH', n + ' ' + part, w, 'bobs %.2f HW' % bob)
                elif dips * steps < .7 * (steps - 1) or dips > 4: bad('walkbounce', 'OFFBEAT', n + ' ' + part, w, '%.1f dips a step' % dips)
    if 'looseparts' in WANT:
        last = -99
        for run in runs(vis):
            h = {f: rows[f]['head'][2] / rows[f]['hw'] for f in run}
            for t in run[3:-1]:
                if t - last < 12 or not (h[t] >= h[t - 1] and h[t] > h[t + 1] - .01) or rows[t]['legs'] == 'walk': continue
                lo = min(h[k] for k in range(max(run[0], t - 12), t)); rise = h[t] - lo
                if rise < .3 or h[t] - h[t - 1] > .2 and h.get(t + 1, 0) - h[t] > .02: continue
                last = t; W = [f for f in range(t - 12, t + 13) if f in rows and rows[f].get('loose') is not None]; names = {k for f in W for k in rows[f]['loose']}
                if not names: INFO.setdefault('noloose', []).append((n, t, round(rise, 2))); continue
                for k in names:
                    v = {f: rows[f]['loose'][k][2] / rows[f]['hw'] for f in W if k in rows[f]['loose']}; b = np.median([v[f] for f in v if f <= t - 6] or [v[min(v)]]); d = {f: v[f] - b for f in v}; top = max(d, key=d.get); N['looseparts'] += 1
                    pk = sum(1 for f in d if f - 1 in d and f + 1 in d and d[f] > .03 and d[f] >= d[f - 1] and d[f] > d[f + 1]); INFO.setdefault('hats', []).append((k, t, round(rise, 2), round(d[top], 3), top - t))
                    if d[top] < .04: bad('looseparts', 'STUCKHAT', k, [t], 'the head shoots up %.2f HW and stops, the part lifts %.2f HW' % (rise, d[top]))
                    elif not 0 <= top - t <= 6: bad('looseparts', 'LATEHAT', k, [t, top], 'tops out %d f after the head' % (top - t))
                    elif pk > 1: bad('looseparts', 'WOBBLE', k, [t], '%d hops' % pk)
                    elif abs(d[max(d)]) > .06: bad('looseparts', 'LOSTHAT', k, [t], 'still %.2f HW off its seat after %d f' % (d[max(d)], max(d) - t))
    if 'gripcheck' in WANT:
        G = {}
        for f in vis:
            for k, g in rows[f].get('grip', {}).items(): G.setdefault(k, {})[f] = g
        for (s, p), g in G.items():
            N['gripcheck'] += 1; who = '%s arm %s on %s' % (n, s, p); g = {f: x for f, x in g.items() if x['seen']}
            for kind, z in (('NOHAND', [f for f, x in g.items() if x.get('nohand')]), ('HANDHID', [f for f, x in g.items() if x.get('cover', 0) > .5]), ('NOTOUCH', [f for f, x in g.items() if x.get('d', 0) > .15])):
                if len(z) > 2: bad('gripcheck', kind, who, z, 'covered %.0f %%' % (100 * np.median([g[f]['cover'] for f in z])) if kind == 'HANDHID' else '%.2f HW away' % np.median([g[f]['d'] for f in z]) if kind == 'NOTOUCH' else '')
    if 'footlevel' in WANT:
        E = {}
        for f in vis:
            g = rows[f].get('ground')
            if not g: continue
            N['footlevel'] += 1; x = [q[0] if q and q[0] and q[1] else None for q in g]; z = [t[2].z for t in rows[f]['feet']]
            for i, q in enumerate(g):
                if x[i] and q[0][0] < .5 and q[1][0] < .5: E.setdefault(('ONEDGE', i), []).append((f, 'drawn on the side of ' + q[0][2]))
            if x[0] and x[1] and min(x[0][0], x[1][0]) > .5 and abs(x[0][1] - x[1][1]) > .06 * rows[f]['hw']:
                hi = 0 if x[0][1] > x[1][1] else 1; step, drawn = x[hi][1] - x[1 - hi][1], z[hi] - z[1 - hi]
                if drawn < step: E.setdefault(('LEVEL', 1 - hi), []).append((f, 'on %s beside %s, a step of %.2f HW, drawn only %.2f HW lower than the other foot' % (x[1 - hi][2], x[hi][2], step / rows[f]['hw'], drawn / rows[f]['hw'])))
        for (k, i), q in E.items():
            if len(q) > 3: bad("footlevel", k, '%s foot %d' % (n, i), [t[0] for t in q], q[len(q) // 2][1] + ' (every 3rd frame tested)')
if 'bracecheck' in WANT:
    for e in EV:
        if e.get('kind') != 'push' or e.get('light') or e['release'] - e['grab'] < 8 or e['char'] not in D: continue
        s = re.sub('^h3', '', e['hand']); rows = D[e['char']]; B = {'FEETFRONT': [], 'KNEEFRONT': [], 'BENTBACK': []}; q = [f for f in range(e['grab'], e['release'] + 1) if f in rows and rows[f]['feet'] and s in rows[f]['arm']]
        if not q or np.linalg.norm(rows[q[-1]]['root'] - rows[q[0]]['root']) < .3 * rows[q[0]]['hw']: continue      # he works with the hand, he does not push with his weight
        N['bracecheck'] += 1; m = []
        for f in q:
            r = rows[f]; hw = r['hw']; pr = O.get(e['prop']); a_, b_ = (rows[k]['root'] for k in (q[0], q[-1])); d = b_ - a_; d[2] = 0
            d /= np.linalg.norm(d); hip = np.mean([np.array(x[0]) for x in r['feet']], axis=0); x = [float((np.array(t[2]) - hip) @ d) / hw for t in r['feet']]; m.append(x); b = int(np.argmin(x))
            if np.mean(x) > -.1 or min(x) > -.25: B['FEETFRONT'].append(f)
            if r['legs'] == 'walk':
                kn = []
                for h, k, t, _ in r['feet']:
                    h, k, t = (np.array(v) for v in (h, k, t)); k = (h + t) / 4 + k / 2; u, v = h - k, t - k; kn.append((float((k - (h + t) / 2) @ d) / hw, math.degrees(math.acos(max(-1, min(1, u @ v / np.linalg.norm(u) / np.linalg.norm(v)))))))       # middle of the drawn curve
                if max(k[0] for k in kn) > .3: B['KNEEFRONT'].append(f)
                if kn[b][1] < 155: B['BENTBACK'].append(f)
        INFO.setdefault('push', []).append((e['char'], e['prop'], q[0], q[-1], np.round(np.mean(m, axis=0), 2).tolist()))
        for k, z in B.items():
            if len(z) > .2 * len(q): bad('bracecheck', k, '%s on %s' % (e['char'], e['prop']), z, 'feet %.2f and %.2f HW from the hips along the push' % tuple(np.mean(m, axis=0)))
if 'selfmove' in WANT:
    for n, T in PR.items():
        mv = [f for f, q in T.items() if q and q['mv'] > .003 and q['on'] and not R.flying(O[n], f, FLY)]      # propfly.py judges a listed flight
        if not mv: continue
        N['selfmove'] += 1; touch = [f for f in mv if T[f]['d'][0] <= REACH]
        pu = [e for e in EV if e.get('prop') == n and e.get('kind') == 'push']; z = [f for f in mv if f not in touch and not (pu and any(0 < f - t <= COAST for t in touch))]
        low = lambda f: T[f]['bb'][:, 2].mean()
        if touch: z = [f for f in z if not (f > touch[-1] and T.get(f - 1) and low(f) < low(f - 1) - 1e-3 and np.ptp(T[f]['bb'], axis=0).max() < .5)]      # a small thing that was let go may fall
        if len(z) > 2: bad('selfmove', 'UNHELD', n, z, '%d of its %d moving frames, nearest hand %.2f HW (%s)' % (len(z), len(mv), np.median([T[f]['d'][0] for f in z]), T[z[0]]['d'][1]))
        for e in EV:                                   # "pull"/"hold" on a door: the hand must be on its handle while the door starts to move
            if e.get('prop') == n and e.get('kind') in ('pull', 'hold') and T[mv[0]].get('hd') is not None:
                w = [f for f in mv if e['grab'] <= f <= e['release']][:4]
                if len(w) > 2 and min(T[f]['hd'] for f in w) > REACH: bad('selfmove', 'NOHANDLE', n, w, 'hand %.2f HW from the handle' % min(T[f]['hd'] for f in w))
state = {}
for k in WANT:
    X = [x for x in F if x['check'] == k]; state[k] = R.finish(k.upper(), X, N[k], '%d tested' % N[k])
    for x in sorted(X, key=lambda x: (x['who'], x['frames'][0])): print('  ', x['kind'], x['who'], '%d frames' % len(x['frames']), R.spans(x['frames'], 6), x['what'])
for n, t, r_ in INFO.get('noloose', []): print('   NOTE %s: hard move at f%d (%.2f HW), nothing loose on this person' % (n, t, r_))
got = {v: [k for k in WANT if state[k] == v] for v in ('FAIL', 'NOT RUN', 'OK')}
print('MOVECHECK', 'FAIL' if got['FAIL'] else 'OK' if got['OK'] and not R.people()[1] else 'NOT RUN', '| fail: %s | nothing to test: %s | ok: %s' % tuple(', '.join(got[v]) or '-' for v in ('FAIL', 'NOT RUN', 'OK')))
json.dump(dict(state=state, faults=F, tested=N, info=INFO), open(OUTJ, 'w'), default=str)
sys.stdout.flush(); os._exit(0)      # pip bpy crashes while shutting down after reading curve meshes; the results are written by now

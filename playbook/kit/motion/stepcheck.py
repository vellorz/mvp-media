"""stepcheck.py -- OUT.json TABLE.json : an action that needs steps shows all of them, in the right order (issue row 66; owner Dec 22 20:43Z, 0:59: "he doesn't turn the key before
taking it out. Make sure you have checkers that check for these types of actions to be correct").
The shot plan lists the steps; this confirms each one in the motion of the finished scene. TABLE.json (or scene property gate_steps, which wins) = {"actions": [{"shot", "action", "f0", "f1", "steps": [STEP, ...]}],
"carried": [REGEX of worn or carried things that have no action, such as a key on a belt]}
STEP = {"do": .., "obj": REGEX of object names, "what": "words for the report", ...}
  near   obj comes within "dist" (m, .03) of "at" (REGEX)                       away   obj has been near "at" and is now more than "dist" away from it
  turn   obj turns by at least "min" degrees (60) relative to "of" (REGEX, else the world)     move   obj shifts by at least "min" m (.05) relative to "of"
  show   obj comes into view          gone   obj is taken out of view (egg becomes yolk, an open recipe becomes a folded one)
  stretch   obj changes its size by at least "min" (a share, .1)
  extras: "hand": REGEX   a hand of that person (or hand object) is, as the camera sees it, on obj (or on "grip") for at least half of the step          "at_all": REGEX  obj stays near this during the whole step
          "within": N     starts at most N frames after the step before it started (a reaction)     "overlap": true   may start before the step before it has ended
          "open": {"obj": REGEX, "of": REGEX, "min": N}   while this step happens that part still stands open: at least N degrees or N/100 m from where it is at the end of the action (the shackle while the lock goes into the hasp)
          "slot": true    key: whenever it slides in or out of the hole its bit lies along the slot (20 degrees)      "unseen": true   the step may be hidden, the report says so
Faults: SKIPPED the step never happens (the most that was measured is shown)     ORDER it happens, but before the step that must come first     NOHAND nobody does it     LATE the reaction comes too late
  COVERED  a painted hand or body hides more than 40 % of a thing while it turns (Q, Dec 22: S23_v4, the hand lay over the key, 46 %; S23_v5 22 %; all other turns 15 % or less)
  UNSEEN  it happens out of the picture, behind something, or smaller than .4 % of the picture's width      ACROSS  the key slides with its bit across the slot
  SHUT      the part named in "open" has already closed when the thing goes in (Lisbon 0:47: the shackle was shut and still went through the hasp)
  TEMPLATE  the table itself leaves out a step this kind of thing always needs (TEMPLATES below: padlock, door key, telescope). The list was checked before, nobody checked whether the list was right
  UNLISTED  a key, lock, lid, door, hasp or lever moves in this scene and no action in the table lists it          NOTE other moving props without an action
It proves the steps, not that they look good. It needs the 3D scene, so it can't run on a Rick video. Result line: STEPCHECK OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json, math
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
SEEPX, MUST = .004, re.compile(r'key(?!hole)|lock(?!plate)|_lid|door|leaf[LR]|hasp|lever|shackle|latch|bolt', re.I); O = bpy.data.objects
QUIET = re.compile(r'fx_|grit|crumb|puff|dust|steam|smoke|flour|fire|shimmer|bubble|cloud|bush|clump|tuft|bird|tracker|motes|_SHW|SLV_|halo|glow|shadow|light|cam', re.I)
TEMPLATES = [('padlock', r'padlock|pad_lock|lock_body', [('the open lock goes into the hasp (near, with "open")', lambda s: s['do'] == 'near' and s.get('open')), ('the shackle snaps shut (turn or move of the shackle)', lambda s: s['do'] in ('turn', 'move') and re.search('shackle|swing|bow', s['obj'])),
    ('the key goes in', lambda s: s['do'] == 'near' and 'key' in s['obj']), ('the key turns', lambda s: s['do'] == 'turn' and 'key' in s['obj']), ('the key comes out', lambda s: s['do'] == 'away' and 'key' in s['obj'])]),
    ('telescope', r'(^|_|\^)(TB|TELE\w*|SPY\w*|telescope|spyglass)', [('one hand holds the thick tube, the other moves the thin one (move or stretch, with "hand")', lambda s: s['do'] in ('move', 'stretch') and s.get('hand')), ('it comes up to the eye (near an eye or a face)', lambda s: s['do'] == 'near' and re.search('eye|_d_|face|pov', s.get('at', '')))])]
def ang(a, b): return math.degrees(2 * math.acos(min(1., abs(a.dot(b)))))
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; J = [x for x in a if x.endswith('.json')]; out = J[0]; sc = bpy.context.scene; t = sc.get('gate_steps'); T = json.loads(t) if isinstance(t, str) else json.load(open(J[1])) if len(J) > 1 else {}
    F0, F1 = sc.frame_start, sc.frame_end; ACT = [dict(x, f0=max(F0, x['f0']), f1=min(F1, x['f1'])) for x in T.get('actions', []) if x['f0'] < F1 and x['f1'] > F0 and min(F1, x['f1']) - max(F0, x['f0']) >= .5 * (x['f1'] - x['f0'])]
    ppl = tuple(o.name + '_' for o in O if o.type == 'EMPTY' and (o.get('kind') or O.get(o.name + '_n31'))); body = lambda o: o.name.startswith(ppl) and not re.search(r'key|lock|chain', o.name) if ppl else False
    def match(rx): return [o for o in O if o.type in ('MESH', 'EMPTY', 'CURVE') and '_SHW' not in o.name and re.search(rx, o.name)]
    V, COVER, BADT = {}, {}, []
    def pts(o, n=60):
        if o.name not in V:
            v = np.array([p.co[:] for p in o.data.vertices]) if o.type == 'MESH' and len(o.data.vertices) else np.array(o.bound_box) if o.type == 'CURVE' else np.zeros((1, 3)); V[o.name] = v[np.linspace(0, len(v) - 1, min(n, len(v))).astype(int)]
        M = np.array(o.matrix_world); return V[o.name] @ M[:3, :3].T + M[:3, 3]
    def dist(A, B):
        """smallest distance between two groups of things; inside counts as 0"""
        best = 9.
        for x in A:
            P = pts(x)
            for y in B:
                if y.type == 'MESH' and rr.solid(y):
                    M = np.array(y.matrix_world); I = np.linalg.inv(M)
                    for p in P[::3] if len(P) > 30 else P:
                        q = rr.solid(y).find_nearest(Vector(I[:3, :3] @ p + I[:3, 3]))[0]
                        if q: best = min(best, float(np.linalg.norm(M[:3, :3] @ np.array(q) + M[:3, 3] - p)))
                else: Q = pts(y); best = min(best, float(np.linalg.norm(P[:, None] - Q[None], axis=2).min()))
        return best
    def grips(H, G, cam):
        """how far the painted hand is from the thing as the camera sees it (a mitten is drawn up to 25 cm in front of what it holds)"""
        P = np.concatenate([rr.Card(h).points(7) if rr.alpha(h) is not None else pts(h) for h in H]); Q = np.concatenate([pts(g) for g in G]); c = np.array(cam.matrix_world.translation); v = Q.mean(0) - c; v /= np.linalg.norm(v); D = P[:, None] - Q[None]; a = D @ v
        return float(np.where(np.abs(a) < .25, np.linalg.norm(D - a[..., None] * v, axis=2), 9.).min())
    def under(L, cam):
        """share of the thing that a painted hand or body hides"""
        P = np.concatenate([pts(o) for o in L]); P = P[rr.inframe(P, cam)]; C = np.array(cam.matrix_world.translation); h = np.zeros(len(P), bool)
        for o in SKIN:
            if len(P) and rr.shown(o) and o not in L: p, back = rr.Card(o).hit(C, P); h |= p & (back < -.002)
        return float(h.mean()) if len(P) else 0.
    def seen(L, cam):
        """share of the thing's points the camera sees (painted people don't count as cover: a hand may hold it), and their places in the picture (1 = the picture's width)"""
        P = np.concatenate([(lambda v: v[::max(1, len(v) // 12)])(pts(o)) for o in L]) if L else np.zeros((0, 3))
        if not len(P): return 0., None
        Q = np.array(cam.matrix_world.normalized().inverted()); w = np.abs(np.array([v[:] for v in cam.data.view_frame(scene=sc)])[:, 0]).max() / abs(cam.data.view_frame(scene=sc)[0][2]) * 2; q = P @ Q[:3, :3].T + Q[:3, 3]; xy = q[:, :2] / -q[:, 2:3] / w
        ok = rr.inframe(P, cam); C = cam.matrix_world.translation; dg = bpy.context.evaluated_depsgraph_get(); own = {o.name for o in L}
        for i in np.nonzero(ok)[0]:
            s, e = Vector(C), Vector(P[i]); d = (e - s).normalized()
            for _ in range(60):
                left = (e - s).length - .006
                if left <= 0: break
                h, loc, _, _, ob, _ = sc.ray_cast(dg, s, d, distance=left)
                if not h: break
                if ob.hide_render or not ob.visible_camera or ob.name in own or body(ob) or QUIET.search(ob.name) or re.search('glass|hand|arm|finger', ob.name) or not rr.solid(ob): s = loc + d * 1e-3; continue
                ok[i] = False; COVER[ob.name] = COVER.get(ob.name, 0) + 1; break
        return float(ok.mean()), xy
    def only(keep):
        """measure faster: things that play no part are switched off in this working copy (never saved)"""
        for o in O:
            if o.type in ('MESH', 'CURVE'): o.hide_viewport = OFF[o.name] or keep is not None and o.name not in keep
    def moves(o):
        while o:
            if o.animation_data or o.constraints or o.data and getattr(o.data, 'animation_data', None) or o.parent_type == 'BONE': return True
            o = o.parent
        return False
    for A in ACT:
        text = ' '.join(s['obj'] for s in A['steps'])
        for kind, rx, need in TEMPLATES:
            if A.get('kind', kind if re.search(rx, text) else '') != kind: continue
            i = 0; miss = []
            for what, ok in need:
                j = next((k for k in range(i, len(A['steps'])) if ok(A['steps'][k])), None)
                if j is None: miss.append(what)
                else: i = j + 1
            if miss and not A.get('part_of'): BADT.append(dict(kind='TEMPLATE', shot=A['shot'], step=A['action'], why='%s: the table leaves out or misplaces: %s' % (kind, '; '.join(miss))))
    COVERS = {o.name for o in O if o.type == 'MESH' and o.visible_camera and rr.ever(o) and not body(o) and not QUIET.search(o.name) and not re.search('glass|hand|arm|finger|leaves|blades|grass|tuft', o.name)}; SKIN = [o for o in O if o.type == 'MESH' and '_SHW' not in o.name and body(o) and rr.ever(o) and rr.alpha(o) is not None]; OFF = {o.name: o.hide_viewport for o in O}; rows, tested, log = list(BADT), len(BADT), []
    for A in ACT:
        ST = [dict(s) for s in A['steps']]; FR = list(range(A['f0'], A['f1'] + 1)); D = [{} for _ in ST]
        for s in ST:
            s['O'] = match(s['obj']); s['AT'] = match(s['at']) if s.get('at') else []; s['ALL'] = match(s['at_all']) if s.get('at_all') else []; s['OF'] = (match(s['of']) or [None])[0] if s.get('of') else None; s['G'] = match(s['grip']) if s.get('grip') else s['O']
            s['OP'] = [match(s['open']['obj'])[:1], match(s['open']['of'])[:1]] if s.get('open') else None
            s['H'] = [o for o in O if o.type == 'MESH' and '_SHW' not in o.name and re.search(r'_h3-?1_hand|pov_hand|mitt|glove', o.name) and re.search(s['hand'], o.name)] if s.get('hand') else []
        use = {o.name for s in ST for k in ('O', 'AT', 'ALL', 'G', 'H') for o in s[k]}; use |= {c.name for n in list(use) for c in O[n].children_recursive}; only(use)
        for f in FR:
            sc.frame_set(f)
            for s, d in zip(ST, D):
                L = [o for o in s['O'] if rr.shown(o)]; vis = [o for o in L if o.type != 'EMPTY']; m = s['O'] or None
                r = dict(on=bool(vis)); at = [o for o in s['AT'] if o.type == 'EMPTY' or rr.shown(o)]
                if m is not None: r['pose'] = [(o.name, R.to_quaternion(), np.array(R.to_translation()), np.array(o.matrix_world.to_scale())) for o in s['O'][:12] for R in [s['OF'].matrix_world.inverted() @ o.matrix_world if s['OF'] else o.matrix_world]]
                if s['OP'] and all(s['OP']): m_ = s['OP'][1][0].matrix_world.inverted() @ s['OP'][0][0].matrix_world; r['open'] = (m_.to_quaternion(), np.array(m_.to_translation()))
                if at and L: r['d'] = dist(vis or L, at)
                if s['ALL'] and L: r['all'] = dist(vis or L, [o for o in s['ALL'] if o.type == 'EMPTY' or rr.shown(o)])
                if s['H']: H = [o for o in s['H'] if rr.shown(o)]; g = [o for o in s['G'] if o.type != 'EMPTY' and rr.shown(o)]; r['h'] = min(grips(H, g, sc.camera), dist(H, g)) if H and g else 9.
                if s.get('slot') and L:
                    bit, hole = [o for o in s['O'] if re.search('bit', o.name)], [o for o in s['AT'] if o.type == 'MESH']
                    if bit and hole:
                        w = np.array([hole[0].matrix_world @ v.co for v in hole[0].data.vertices]); ax = np.linalg.svd(w - w.mean(0), full_matrices=False)[2]; sh = next((o for o in s['O'] if re.search('shaft|stem', o.name)), s['O'][0]); X = pts(sh); c = X.mean(0); k = np.linalg.svd(X - c, full_matrices=False)[2][0]; b = pts(bit[0]).mean(0) - c; b = b - (b @ k) * k
                        if np.linalg.norm(b) > 1e-5: r['slot'] = math.degrees(math.acos(min(1., abs(float(b / np.linalg.norm(b) @ ax[0]))))); r['along'] = float((c - w.mean(0)) @ ax[2])
                d[f] = r
        only(COVERS | use); cur = (A['f0'], A['f0'])
        for i, (s, d) in enumerate(zip(ST, D)):
            tested += 1; do, name = s['do'], '%s, step %d %s' % (A['action'], i + 1, s.get('what') or s['do'] + ' ' + s['obj']); mn = s.get('min', dict(turn=60., move=.05, stretch=.1).get(do)); near = s.get('dist', .03)
            fault = lambda k, w: rows.append(dict(kind=k, shot=A['shot'], step=name, why=w))
            if not s['O']: fault('SKIPPED', 'nothing in the scene is called /%s/' % s['obj']); continue
            def windows():
                """every stretch of frames in which the step happens, the earliest end first"""
                if do in ('near', 'away', 'show', 'gone'):
                    for j, f in enumerate(FR):
                        x = d[f]; y = d[FR[j - 1]] if j else {}
                        if do == 'near' and x.get('d', 9.) <= near: yield f, min(f + 2, FR[-1])
                        if do == 'away' and x.get('d', 0.) > near and any(d[g].get('d', 9.) <= near for g in FR[:j]): yield max([g for g in FR[:j] if d[g].get('d', 9.) <= near]), f
                        if do == 'show' and x['on'] and j and not y['on']: yield f, f + 2
                        if do == 'gone' and not x['on'] and j and y['on']: yield FR[j - 1], FR[j - 1]
                    return
                for j, f in enumerate(FR):
                    for g in FR[:j][::-1]:
                        if value(g, f) >= mn and (not s['ALL'] or all(d[k].get('all', 9.) <= s.get('all_dist', .03) for k in range(g, f + 1))): yield g, f; break
                        if s['ALL'] and d[g].get('all', 9.) > s.get('all_dist', .03): break
            def value(g, f):
                x, y = d[g], d[f]
                if 'pose' not in x or not (x['on'] or s['O'][0].type == 'EMPTY' or s.get('unseen')): return 0.
                return max(ang(a[1], b[1]) if do == 'turn' else float(np.linalg.norm(a[2] - b[2])) if do == 'move' else float(np.abs(b[3] / np.maximum(a[3], 1e-6) - 1).max()) for a, b in zip(x['pose'], y['pose']))
            W = list(windows()); lo = cur[0] if s.get('overlap') or s.get('within') else cur[1] - 1; G = [w for w in W if w[0] >= lo]
            if not W:
                most = 'never closer than %.0f mm' % (1000 * min(x.get('d', 9.) for x in d.values())) if do == 'near' else 'it never leaves' if do == 'away' else '' if do in ('show', 'gone') else 'the most it does is %.2f of %.2f%s%s' % (max([value(g, f) for f in FR for g in FR if g < f and (not s['ALL'] or max(d[g].get('all', 9.), d[f].get('all', 9.)) <= s.get('all_dist', .03))] or [0.]), mn, ' degrees' if do == 'turn' else ' m' if do == 'move' else '', ' (while near %s)' % s['at_all'] if s['ALL'] else ''); fault('SKIPPED', most); continue
            if not G: fault('ORDER', 'it happens f%d-%d, before the step ahead of it is done (f%d)' % (W[0] + (cur[1],))); continue
            w = next((x for x in G if not s['H'] or np.mean([d[k]['h'] <= s.get('hand_dist', .09) for k in range(x[0], min(x[1], FR[-1]) + 1)]) >= .5), None)
            if w is None: w = G[0]; fault('NOHAND', 'f%d-%d, nearest hand %.0f mm away' % (w + (1000 * min(d[k]['h'] for k in range(w[0], min(w[1], FR[-1]) + 1)),)))
            if s.get('within') and w[0] > cur[0] + s['within']: fault('LATE', 'f%d, the step before it starts f%d' % (w[0], cur[0]))
            if s.get('open'):
                e = d[FR[-1]].get('open'); x = d[w[0]].get('open')
                if not e: fault('SKIPPED', 'nothing is called /%(obj)s/ or /%(of)s/' % s['open'])
                elif max(ang(e[0], x[0]), 100 * np.linalg.norm(e[1] - x[1])) < s['open'].get('min', 15): fault('SHUT', 'f%d, it is already closed when it goes in' % w[0])
            if s.get('slot'):
                X = [k for k in FR[1:] if min(d[k].get('d', 9.), d[k - 1].get('d', 9.)) <= .03 and 'along' in d[k] and 'along' in d[k - 1] and abs(d[k]['along'] - d[k - 1]['along']) > .004 and d[k - 1].get('slot', 0) > 20]
                if X: fault('ACROSS', '%s, bit %.0f degrees off the slot' % (rr.spans(X), max(d[k - 1]['slot'] for k in X)))
            K = [k for k in range(w[0], min(w[1], FR[-1]) + 1)]; K = K if len(K) < 13 else [K[int(x)] for x in np.linspace(0, len(K) - 1, 12)]; z = []; COVER.clear()
            for k in K: sc.frame_set(k); z.append(seen([o for o in s['O'] if o.type != 'EMPTY' and rr.shown(o)] or [o for o in s['O'][0].children_recursive if o.type in ('MESH', 'CURVE') and rr.shown(o)], sc.camera))
            if do == 'turn' and not s.get('unseen'):
                only(None); hid = []
                for k in K: sc.frame_set(k); hid.append(under([o for o in s['O'] if o.type != 'EMPTY' and rr.shown(o)] or [o for o in s['O'][0].children_recursive if o.type in ('MESH', 'CURVE') and rr.shown(o)], sc.camera))
                only(COVERS | use); log.append(('NOTE cover', A['shot'], name, 'hands and bodies hide %.0f %% of it' % (100 * np.median(hid))))
                if np.median(hid) > .4: fault('COVERED', 'f%d-%d, a hand or body hides %.0f %% of it while it turns' % (w + (100 * np.median(hid),)))
            sh = [x[0] for x in z]; xy = [x[1] for x in z if x[1] is not None]; size = max([float(np.ptp(x, axis=0).max()) for x in xy] or [0.]); shift = max([float(np.linalg.norm((x - x.mean(0)) - (xy[0] - xy[0].mean(0)), axis=1).max() + np.linalg.norm(x.mean(0) - xy[0].mean(0))) for x in xy if x.shape == xy[0].shape] or [0.])
            if np.mean([x >= .2 for x in sh] or [0]) < .5 or size < SEEPX or do in ('turn', 'move') and shift < SEEPX:
                txt = 'f%d-%d, %.0f %% of it in view, %.1f %% of the picture wide, changes by %.1f %%' % (w + (100 * max(sh or [0]), 100 * size, 100 * shift)) + (', behind ' + max(COVER, key=COVER.get) if COVER and max(sh or [0]) < .5 else ''); (log.append(('NOTE hidden step, allowed', A['shot'], name, txt)) if s.get('unseen') else fault('UNSEEN', txt))
            log.append(('step', A['shot'], name, 'f%d-%d' % w)); cur = w if w[1] >= cur[1] else (w[0], cur[1])
    named = [s[k] for A in T.get('actions', []) for s in A['steps'] for k in ('obj', 'at', 'of', 'at_all', 'grip') if s.get(k)]; M0, span = {}, {}
    U = [o for o in O if o.type == 'MESH' and '_SHW' not in o.name and not QUIET.search(o.name) and not body(o) and not re.search('hand|arm|finger', o.name) and moves(o)]; only({o.name for o in U})
    for f in range(F0, F1 + 1, 4):
        sc.frame_set(f); cam = sc.camera
        for o in U:
            if not rr.shown(o): M0.pop(o.name, None); continue
            m = o.matrix_world; c = np.array(m @ (sum((Vector(x) for x in o.bound_box), Vector()) / 8)); p = M0.get(o.name)
            if p is None: M0[o.name] = (c, m.to_quaternion()); continue
            if (np.linalg.norm(c - p[0]) > .15 or ang(p[1], m.to_quaternion()) > 25) and rr.inframe(c[None], cam).any(): span.setdefault(o.name, []).append(f)
    un = {}
    for n in span:
        if any(re.search(x, n) for x in named): continue
        o = O[n]
        while o.parent and not re.search('SETROOT', o.parent.name): o = o.parent
        if any(re.search(x, o.name) for x in T.get('carried', [])) or any(re.search(x, n) for x in T.get('carried', [])): continue
        if any(re.search(x, o.name) for x in named): continue
        un.setdefault((bool(MUST.search(n) or MUST.search(o.name)), o.name), []).extend(span[n])
    for (must, n), f in sorted(un.items()):
        tx = 'moves f%d-%d and no action lists its steps' % (min(f), max(f)); (rows.append(dict(kind='UNLISTED', shot='', step=n, why=tx)) if must else log.append(('NOTE unlisted', '', n, tx)))
    for x in log: print('   ' + ' | '.join(x))
    for r in rows: print('  ', r['kind'], r['shot'], '|', r['step'], '|', r['why'])
    st = rr.finish('STEPCHECK', rows, tested, '%d actions, %d steps tested, %d faults' % (len(ACT), tested, len(rows))); json.dump(dict(state=st, faults=rows, log=log), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()

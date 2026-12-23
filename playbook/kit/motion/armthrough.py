"""armthrough.py -- OUT.json : the whole arm, shoulder to hand (and the legs down to the ankle), against everything it passes (owner Dec 23 21:05Z, rules 1 and 2: book, picture frames, window pane, pillow; "it should never look like it starts from the pillow").
Follows both arms ring by ring, as the camera sees them, and asks every thing near them: is this bit of the arm in front of you or behind you?
  PIERCE  the arm changes from in front of a thing to behind it in the middle of that thing: it goes through (a hand that comes round the edge is fine)
  START   the first bit of an arm that can be seen lies on top of a held thing that covers the body there: the arm seems to grow out of the pillow or book. The thing must cover the shoulder, or the shoulder must be free
  SPLIT   a thing stands in front of the top of a leg but behind the body it belongs to (window ledge through the hips)
  OWNFACE an arm covers more than FACE of its owner's face for half a second        ROPE   a rope or pole runs across a face for half a second (BAR: a prison bar or window frame does; a look, not a stop)
Held things count too, and window panes: setclip left both out on purpose (a held thing was "judged by gripcheck", glass "is clear"), which is how the book, the frames and the pane got through.
Things that go into the fist (rope, handle, pen: narrower than NARROW hand widths) can't be pierced. Counts from HOLD frames on. Limits set by eye.
Meant: scene property through_ok = [{"kind","who","what","why","crop"}] (beginnings of names; crop = picture the reviewer looked at). Result line: ARMTHROUGH OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; O = bpy.data.objects; HOLD, FACE, LONG, NARROW, N = 3, .18, 15, 1.3, 28
SKIP = re.compile(r'(_SHW|SHWL|contact\d|cloud|smoke|puff|shadow|sky|glow|halo|spark|steam|star|dust|flame|light|beam|smear|fx_|FX_|Grid|land|horizon|grass|straw)', re.I)
OKS = [w for w in json.loads(sc.get('through_ok', '[]')) if all(w.get(k) for k in ('kind', 'who', 'what', 'why'))]
def top(o):
    while o.parent: o = o.parent
    return o
def moving(o):
    while o:
        if o.animation_data and o.animation_data.action or o.type == 'CURVE' and o.data.animation_data: return True
        o = o.parent
    return False
def tree(o, dg, live):
    if o.name not in _T or live:
        from mathutils.bvhtree import BVHTree
        e = o.evaluated_get(dg); me = e.to_mesh()
        if me is None or not len(me.polygons): _T[o.name] = None
        else: _T[o.name] = (BVHTree.FromPolygons([v.co[:] for v in me.vertices], [p.vertices[:] for p in me.polygons]), np.array([v.co[:] for v in me.vertices]))
        e.to_mesh_clear()
    return _T[o.name]
_T, HIT, tested = {}, {}, 0
def add(k, who, what, f, v): HIT.setdefault((k, who, what), {})[f] = round(float(v), 2)
def depth(o, t, C, D):
    """distances along the camera rays D (unit) to the first and the last skin of the thing; nan = beside it"""
    I = o.matrix_world.inverted_safe(); c = I @ Vector(C); out = np.full((len(D), 2), np.nan)
    for i, d in enumerate(D):
        e = (I.to_3x3() @ Vector(d)); k = e.length; e = e / k; h = t.ray_cast(c, e)
        if h[0] is None: continue
        a = b = h[3]
        for _ in range(12):
            h = t.ray_cast(c + e * (b + 1e-4), e)
            if h[0] is None: break
            b += h[3] + 1e-4
        out[i] = a / k, b / k
    return out
def covered(j, X, far, D, C, BX, own, rad):
    """the bit of the limb that is in front is itself hidden behind something else (legs inside a basket)"""
    for q, *_ in BX:
        if q is not own and _T.get(q.name) is not None or q is not own and tree(q, bpy.context.evaluated_depsgraph_get(), False):
            d = depth(q, _T[q.name][0], C, D[j:j + 1])[0, 0]
            if d < far[j] - rad: return True
    return False
for S, (f0, f1) in R.shots().items():
    a, b = max(f0, sc.frame_start), min(f1, sc.frame_end + 1); CH = R.chars(S); NM = tuple(c.name for c in CH)
    if not CH: continue
    TH = [o for o in sc.objects if o.type in ('MESH', 'CURVE') and R.ever(o) and o.visible_camera and not SKIP.search(o.name) and not (o.data.materials and all(m and re.search('grass|straw', m.name, re.I) for m in o.data.materials)) and not o.name.startswith(NM) and not top(o).name.startswith(NM)]
    HELDN = {str(e.get('prop')) for e in R.events_in()}
    for f in range(a, b):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; C = np.array(cam.matrix_world.translation); PM = np.array(cam.matrix_world.normalized().inverted())
        def pj(P): q = P @ PM[:3, :3].T + PM[:3, 3]; return q[:, :2] / np.maximum(-q[:, 2:], .02)
        BX = []
        for o in TH:
            if not R.shown(o): continue
            w = np.array([o.matrix_world @ Vector(c) for c in o.bound_box]); q = w @ PM[:3, :3].T + PM[:3, 3]
            if (q[:, 2] < -.05).all(): p = q[:, :2] / -q[:, 2:]; BX.append((o, p.min(0), p.max(0), -q[:, 2].max(), -q[:, 2].min()))
        for c in CH:
            tor = next((o for o in c.children_recursive if o.type == 'MESH' and R.TORSO.search(o.name) and R.shown(o)), None); fc = next((o for o in c.children_recursive if '_d_' in o.name and '_d_back' not in o.name and not o.name.endswith('_SHW') and o.type == 'MESH' and R.shown(o)), None)
            if not tor or c.hide_render: continue
            tk = R.Card(tor); hw = R.headw(c) * abs(c.matrix_world.to_scale().x) * .21      # a painted hand is about a fifth of a head wide
            if not R.inframe(tk.points(), cam).any(): continue
            fk = R.Card(fc) if fc else None; fp = fk.points(17) if fk else None; fq = pj(fp) if fk else None; cover = np.zeros(len(fp) if fk else 0, bool)
            for s in ('1', '-1', 'leg+1', 'leg-1'):
                n3 = next((x for k in (('_n3' + s,) if s[0] != 'l' else ('_act' + s, '_w' + s)) for x in [O.get(c.name + k)] if x and R.shown(x)), None); hd = None if s[0] == 'l' else O.get('%s_h3%s_hand' % (c.name, s))
                if not n3 or not R.shown(n3): continue
                r = R.tube(n3, dg)
                if r is None or len(r) < 5: continue
                X = r.mean(1); rad = np.linalg.norm(r[len(r) // 2] - X[len(X) // 2], axis=1).mean(); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]
                if L[-1] < 2 * rad: continue
                leg = s[0] == 'l'
                u = np.linspace(0, L[-1], N); X = np.stack([np.interp(u, L, X[:, i]) for i in range(3)], 1)[: int(N * .85) if leg else N]      # the sole stands on something
                if hd and R.shown(hd): h = R.Card(hd).points(5).mean(0); X = np.concatenate([X, h[None]])
                D = X - C; far = np.linalg.norm(D, axis=1); D = D / far[:, None]; Q = pj(X); tested += 1; lo, hi = Q.min(0), Q.max(0); see = R.inframe(X, cam); z = far.mean(); hq = hw / z; on, dep = tk.hit(C, X)
                if fk and not leg:
                    k, fd = fk.hit(C, X)
                    if (k & (fd > 0)).any():
                        dd = np.min([np.linalg.norm(fq - (Q[i] + np.clip(((fq - Q[i]) @ (Q[i + 1] - Q[i])) / max(1e-9, (Q[i + 1] - Q[i]) @ (Q[i + 1] - Q[i])), 0, 1)[:, None] * (Q[i + 1] - Q[i])), axis=1) for i in range(len(Q) - 1)], axis=0); cover |= dd < rad / z
                for o, p0, p1, z0, z1 in BX:
                    if (p0 > hi).any() or (p1 < lo).any() or z0 > far.max() + .3 or z1 < far.min() - .5: continue
                    if min(p1 - p0) < NARROW * hq: continue
                    live = o.type == 'CURVE' and bool(o.data.animation_data) or bool(o.modifiers) or bool(o.type == 'MESH' and o.data.shape_keys); t = tree(o, dg, live)
                    if not t: continue
                    dz = depth(o, t[0], C, D); st = np.where(np.isnan(dz[:, 0]), 0, np.where(dz[:, 0] < far - .6 * rad, -1, 1)); st[(st == 1) & (dz[:, 0] > far + 1.5)] = 0      # 1 = the arm is in front, -1 = behind or inside
                    w = tuple(o.name.startswith(h) or top(o).name.startswith(h) for h in HELDN)
                    for i in range(len(st) - 1):
                        if st[i] * st[i + 1] < 0 and see[i] and see[i + 1]:
                            j = i if st[i] > 0 else i + 1; jb = i + 1 if st[i] > 0 else i
                            # how deep into the thing's outline is the change? four probes one hand's half width around it
                            m = (X[i] + X[i + 1]) / 2; R_ = np.array(cam.matrix_world.normalized().to_3x3()); pr = [m + R_[:, 0] * x * .45 * hw + R_[:, 1] * y * .45 * hw for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))]; e = np.array(pr) - C; e /= np.linalg.norm(e, axis=1)[:, None]
                            if np.isnan(depth(o, t[0], C, e)[:, 0]).any(): continue      # at the edge: the hand comes round it
                            if abs(dz[jb, 0] - far[jb]) > .5: continue
                            if covered(j, X, far, D, C, BX, o, rad): continue
                            add('PIERCE', c.name + ' ' + s, top(o).name if any(w) else o.name, f, (i + .5) / len(st)); break
                    if leg and (st[: N // 3] < 0).sum() >= 2 and see[: N // 3].any():      # the thing hides the top of the leg: then it can't be behind the body that the leg hangs on
                        P = tk.points(15); P = P[P[:, 2] < P[:, 2].min() + .1 * np.ptp(P[:, 2])]; e = P - C; n = np.linalg.norm(e, axis=1); y = depth(o, t[0], C, e / n[:, None])[:, 0]
                        if np.isfinite(y).sum() >= 3 and np.nanmean(y > n + .004) > .5 and abs(np.nanmedian(y) - np.nanmedian(dz[: N // 3, 0][st[: N // 3] < 0])) < .12:      # the same side of it, not the far rim of a basket
                            add('SPLIT', c.name + ' ' + s, o.name, f, 1)
                    if any(w) and not leg and st[0] == 1 and st[1] == 1 and see[0] and on[0] and dep[0] >= 0 and dz[0, 0] < far[0] + dep[0]: add('START', c.name + ' ' + s, top(o).name, f, 1)
            if fk is not None and len(cover) and cover.mean() > FACE: add('OWNFACE', c.name, 'own face', f, cover.mean())
            if fk is not None and R.inframe(fp, cam).mean() > .5:
                f0_, f1_ = fq.min(0), fq.max(0); wf = (f1_ - f0_)[0]; fz = np.linalg.norm(fp.mean(0) - C)
                for o, p0, p1, z0, z1 in BX:
                    if (p0 > f1_).any() or (p1 < f0_).any() or z0 > fz: continue
                    live = o.type == 'CURVE' and bool(o.data.animation_data); t = tree(o, dg, live)
                    if not t: continue
                    m_ = np.array(o.dimensions); 
                    if not (o.type == 'CURVE' or sorted(m_)[1] < .12 * sorted(m_)[2]) : continue
                    mid = fp[abs(fq[:, 0] - fq[:, 0].mean()) < .36 * wf]; g = np.concatenate([mid + (np.array(cam.matrix_world.to_3x3())[:, 0] * k * .02 * fz * wf)[None] for k in (-1, 0, 1)]); d = g - C; n = np.linalg.norm(d, axis=1); z = depth(o, t[0], C, d / n[:, None])[:, 0]; k = np.nan_to_num(z, nan=99) < n - .01; rows = len({round(float(v), 3) for v in pj(g[k])[:, 1]}) if k.any() else 0
                    if rows >= 5 and k.mean() < .5: add('ROPE' if o.type == 'CURVE' and moving(o) or re.search(r'(stay|rope|guy|string|(^|_)line|pole|stick)', o.name, re.I) else 'BAR', c.name, o.name, f, k.mean())
def waived(k, w, x): return any(o['kind'] == k and w.split('_', 1)[-1].startswith(o['who'].split('_', 1)[-1]) and x.startswith(o['what']) for o in OKS)
F = [dict(kind=k, who=w, what=x, frames=sorted(L), most=max(L.values())) for (k, w, x), L in HIT.items() if len(L) >= (HOLD if k in ('PIERCE', 'START', 'SPLIT') else LONG) and not waived(k, w, x)]; F.sort(key=lambda x: (x['kind'], -len(x['frames'])))
R.finish('ARMTHROUGH', F, tested, '%d arm-frames, %d faults' % (tested, len(F)))
for x in F: print('  ', x['kind'], x['who'], '<>', x['what'], R.spans(x['frames']), x['most'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)

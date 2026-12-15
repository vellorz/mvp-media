# walkcad (motion thread, Dec 11): FOOT-LOCKED walk cadence for side walks. The faces/body thread's walkcards16 (ygfz4h 469bb553,
# Rick #24 f733-757 / #03 f1022-1039: stride st 1.0 / nm 1.3 / br 1.6 HW = 430/560/690 card px per HALF cycle) need the drawings
# to advance with the root's travel, not on a fixed 2-frame clock: at the old clock the stance foot slides back (moonwalk) unless the
# root ran at 1.29/2.10/3.45 m/s, while our walkers move .29-.93 m/s.
# For every character with blegswk<dir><gait><i> cards (dir R/L; F = toward camera is left alone) and each span where those cards
# show: the drawing index = i0 + floor(travel / step), step = stride_px[gait] * (metres per card px) / (N/2), N = cards in the cycle,
# travel = cumulative ground distance of the legs card. hide_render is rekeyed CONSTANT only where the drawing changes; outside the
# spans nothing changes. _SHW twin cards share the actions (keyed once).
#   blender -b X.blend -P walkcad.py -- OUT.blend     env WALKCAD=0 off, SHOTS, STRIDE="st:430,nm:560,br:690" (card px per half cycle,
#   WALKSPEED (default ON, Dec 11: rule 604 + owner 'copy Rick as identically as possible'; WALKSPEED=0 off) retimes walk spans to Rick's foot-locked speed (see retime()).
#   ARMSYNC (default ON, ARMSYNC=0 off, GEST .06 m): arm swing follows the new leg phase, see armsync().
#   STRIDE must match the card set: walkcards16; the old bodycards16b strides were ~0.33-0.43 HW -> STRIDE="st:140,nm:160,br:180" INFERRED)
import bpy, sys, os, re, json, math
from collections import defaultdict
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
STRIDE = {k: float(v) for k, v in (x.split(':') for x in os.environ.get('STRIDE', 'st:430,nm:560,br:690').split(','))}

def hfc(o):
    ad = o.animation_data
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None

HALF = {k: int(v) for k, v in (x.split(':') for x in os.environ.get('HALF', 'st:12,nm:10,br:8').split(','))}   # frames per STEP (half cycle). Dec 14: Codex T092 (9 Rick walkers: 8-16 f/step, #24 11-12) + faces thread -> st 12 / nm 10 / br 8 (was 10/8/6, faster than any Rick walker)

def retime(ch, a, b, f1, f2, P, vt, cards, fcs, idx):
    """WALKSPEED (default on, Dec 11): Rick's walkers move at the foot-locked speed of his stride + cadence (vt m/f).
    Span entering at the shot start: start further back, same arrival. Span leaving at the shot end: same start, walks out faster.
    Mid-shot span: walk at Rick speed, reach the same mark early, then stand there (standing legs card) until the old end. Returns the new span."""
    d = sum(math.hypot(P[f].x - P[f - 1].x, P[f].y - P[f - 1].y) for f in range(a + 1, b + 1)); v = d / max(1, b - a)
    if v <= 0 or vt / v < 1.05: return a, b
    k = vt / v; r = O[ch]; w = O.get(ch + '_whole')
    tgt = next((o for o in (r, w) if o and o.animation_data and o.animation_data.action and
                any(fc.data_path == 'location' and fc.array_index < 2 and len({round(kp.co[1], 4) for kp in fc.keyframe_points}) > 1
                    for fc in o.animation_data.action.fcurves)), None)
    if tgt is None: return a, b
    acts = {tgt.animation_data.action}
    tw = O.get(tgt.name + '_SHW')
    if tw and tw.animation_data and tw.animation_data.action: acts.add(tw.animation_data.action)
    for act in acts:   # anchor the span ends with keys so scaling/remapping acts on the span, not on far-away keys
        for fc in [x for x in act.fcurves if x.data_path == 'location']:
            for t in (a, b):
                if not any(abs(kp.co[0] - t) < .5 for kp in fc.keyframe_points): _kins(fc, t, fc.evaluate(t))
            fc.update()
    if a <= f1 + 1 or b >= f2 - 1:
        piv = b if a <= f1 + 1 and b < f2 - 1 else a   # enter -> pivot on the end mark; exit -> pivot on the start
        for act in acts:
            for fc in [x for x in act.fcurves if x.data_path == 'location' and x.array_index < 2]:
                c = fc.evaluate(piv)
                if not any(abs(kp.co[0] - piv) < .5 for kp in fc.keyframe_points): _kins(fc, piv, c)
                for kp in fc.keyframe_points:
                    if a - .5 <= kp.co[0] <= b + .5:
                        dv = (kp.co[1] - c) * (k - 1); kp.co[1] += dv; kp.handle_left[1] += dv; kp.handle_right[1] += dv
                fc.update()
        print('WALKSPEED', ch, 'span %d-%d x%.2f (%s)' % (a, b, k, 'enter' if piv == b else 'exit'))
        return a, b
    T2 = max(4, int(round((b - a) / k))); e0 = a + T2   # walk fast first, reach the mark early, then stand and wait (Rick: brisk walk, stop)
    for act in acts:
        for fc in [x for x in act.fcurves if x.data_path == 'location']:
            c = fc.evaluate(b)
            for kp in fc.keyframe_points:
                if a - .5 <= kp.co[0] <= b + .5:
                    t = kp.co[0]; nt = a + (t - a) * T2 / (b - a); dt = nt - t
                    kp.co[0] = nt; kp.handle_left[0] += dt; kp.handle_right[0] += dt
            kp = _kins(fc, b, c); kp.interpolation = 'LINEAR'   # motion after the span resumes (only e0..b holds)
            fc.keyframe_points.sort() if hasattr(fc.keyframe_points, 'sort') else None
            for kp in fc.keyframe_points:
                if abs(kp.co[0] - e0) < .5: kp.interpolation = 'CONSTANT'
            fc.update()
    st = O.get(ch + '_body_blegs'); sf = hfc(st) if st else None
    if sf:
        for t, v in ((e0 + 1, 0.0), (b + 1, sf.evaluate(b + 1))):
            kp = _kins(sf, t, v); kp.interpolation = 'CONSTANT'
        sf.update()
    for i in idx:
        kp = _kins(fcs[i], e0 + 1, 1.0); kp.interpolation = 'CONSTANT'; fcs[i].update()
    print('WALKSPEED', ch, 'span %d-%d x%.2f -> walks %d-%d, stands on the mark %d-%d (same arrival mark)' % (a, b, k, a, e0, e0 + 1, b))
    return a, e0

ARMDONE = set()
def armsync(ch, a, b0, b1, bh, vis_old, ph_new, N):
    """ARMSYNC (default on, Dec 11): walk arm swing locked to the foot-locked leg phase. Per hand target (h3/b3/b3b, both sides)
    fit the old walk span as trend + swing (cos/sin of the OLD drawing phase, least squares): that keeps each hand's swing axis,
    size, side (contralateral) and phase offset as drawn. Rewrite the span with the same swing on the NEW phase, fading to rest
    over 4 f when the walker stands on the mark (WALKSPEED mid-shot spans), and keep every gesture (residual > GEST m, e.g. a mail
    throw) at its original frame, so a throw lands where the walker now stands. LINEAR keys on ones."""
    import numpy as np
    G = float(os.environ.get('GEST', .06))
    chg = sum(1 for f in range(a + 1, b0 + 1) if vis_old[f] != vis_old[f - 1])
    if chg < N - 1: print('ARMSYNC', ch, 'skip: old span %d-%d has under one cycle' % (a, b0)); return
    for sd in ('-1', '1'):
        for nm in ('_h3', '_b3', '_b3b'):
            o = O.get(ch + nm + sd); act = o.animation_data.action if o and o.animation_data else None
            if not act or (act.name, a) in ARMDONE: continue
            fcs = [act.fcurves.find('location', index=i) for i in range(3)]
            if not all(fcs): continue
            ARMDONE.add((act.name, a))
            F = list(range(a, b0 + 1)); Y = np.array([[fc.evaluate(f) for fc in fcs] for f in F])
            ph = np.array([2 * math.pi * vis_old[f] / N for f in F]); t = np.array(F, float) - a
            X = np.stack([np.ones_like(t), t, np.cos(ph), np.sin(ph)], 1); C = np.linalg.lstsq(X, Y, rcond=None)[0]
            osc = X[:, 2:] @ C[2:]; res = Y - X @ C
            share = osc.var(0).sum() / max(1e-12, osc.var(0).sum() + res.var(0).sum())
            if share < .25: print('ARMSYNC', o.name, 'skip: swing share %.2f' % share); continue
            R = {f: res[i] for i, f in enumerate(F)}
            gest = {f for f in F if np.linalg.norm(R[f]) > G}
            gest = {g for f in gest for g in range(f - 3, f + 4) if a <= g <= b0}
            orig = {f: np.array([fc.evaluate(f) for fc in fcs]) for f in range(a, bh + 1)}
            V = {}
            for f in range(a, bh + 1):
                to = a + (f - a) * (b0 - a) / max(1, b1 - a) if f <= b1 else b0
                env = 1.0 if f <= b1 else max(0.0, 1 - (f - b1) / 4.0)
                v = C[0] + C[1] * (to - a) + env * (math.cos(ph_new[f]) * C[2] + math.sin(ph_new[f]) * C[3]) if f in ph_new else C[0] + C[1] * (to - a)
                if f in gest: v = v + R[f]
                w = min(1.0, (f - a) / 3.0); v = (1 - w) * orig[f] + w * v
                if bh == b0 == b1 and bh - f < 3: w2 = (bh - f) / 3.0; v = (1 - w2) * orig[f] + w2 * v
                V[f] = v
            for i, fc in enumerate(fcs):
                for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= bh + .5][::-1]: fc.keyframe_points.remove(k)
                for f in range(a, bh + 1):
                    kp = _kins(fc, f, float(V[f][i]), options={'FAST'})
                    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, float(V[f][i]))
                    kp.interpolation = 'LINEAR'
                fc.update()
            print('ARMSYNC %s old %d-%d -> walk %d-%d rest to %d swing %.3f m share %.2f gesture frames %d'
                  % (o.name, a, b0, a, b1, bh, float(np.abs(osc).max()), share, len(gest)))

if os.environ.get('WALKCAD', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    want = os.environ.get('SHOTS')
    for S, (f1, f2) in sorted(SH.items()):
        if want and S not in want.split(','): continue
        groups = defaultdict(dict)
        for o in O:
            m = re.match(r'(' + S + r'_[^_]+)_body_blegswk([RL])(st|nm|br)(\d+)$', o.name)
            if m and hfc(o): groups[(m.group(1), m.group(2), m.group(3))][int(m.group(4))] = o
        for (ch, dr, g), cards in sorted(groups.items()):
            N = len(cards); idx = sorted(cards)
            if N < 4 or idx != list(range(N)): continue
            fcs = {i: hfc(cards[i]) for i in idx}
            vis = {f: next((i for i in idx if fcs[i].evaluate(f) < .5), None) for f in range(f1, f2 + 1)}
            frames = [f for f in range(f1, f2 + 1) if vis[f] is not None]
            if not frames: continue
            spans = []
            for f in frames:
                if spans and f == spans[-1][1] + 1: spans[-1][1] = f
                else: spans.append([f, f])
            c0 = cards[0]; im = next((n.image for s in c0.material_slots for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
            pxw = im.size[0] if im and im.size[0] else 800
            for a, b in spans:
                P = {}
                for f in range(a, b + 1):
                    sc.frame_set(f); P[f] = c0.matrix_world.translation.copy()
                xs = [v.co.x for v in c0.data.vertices]; mpp = abs(c0.matrix_world.to_scale().x) * (max(xs) - min(xs)) / pxw   # metres per card px (world)
                step = STRIDE[g] * mpp / (N / 2.0)
                a0, b0 = a, b
                if os.environ.get('WALKSPEED', '1') == '1':
                    a, b = retime(ch, a, b, f1, f2, P, STRIDE[g] * mpp / HALF[g], cards, fcs, idx)
                    P = {}
                    for f in range(a, b + 1):
                        sc.frame_set(f); P[f] = c0.matrix_world.translation.copy()
                d = 0.0; i0 = vis[a]; new = {}
                for f in range(a, b + 1):
                    if f > a: d += math.hypot(P[f].x - P[f - 1].x, P[f].y - P[f - 1].y)
                    new[f] = (i0 + int(d / step)) % N
                if os.environ.get('ARMSYNC', '1') != '0':
                    ph = {}; dd = 0.0
                    for f in range(a, b + 1):
                        if f > a: dd += math.hypot(P[f].x - P[f - 1].x, P[f].y - P[f - 1].y)
                        ph[f] = 2 * math.pi * (i0 + dd / step) / N
                    armsync(ch, a0, b0, b, max(b, b0), vis, ph, N)
                after = {i: fcs[i].evaluate(b + 1) for i in idx}
                for i in idx:
                    fc = fcs[i]
                    for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= b + 1.5][::-1]: fc.keyframe_points.remove(k)
                    prev = None
                    for f in range(a, b + 1):
                        v = 0.0 if new[f] == i else 1.0
                        if v != prev:
                            kp = _kins(fc, f, v)
                            if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, v)
                            kp.interpolation = 'CONSTANT'; prev = v
                    kp = _kins(fc, b + 1, after[i])
                    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (b + 1, after[i])
                    kp.interpolation = 'CONSTANT'; fc.update()
                chg = sum(1 for f in range(a + 1, b + 1) if new[f] != new[f - 1])
                print('WALKCAD %s %s%s span %d-%d travel %.2f m speed %.2f m/s step %.3f m drawings changed %d (was %d)'
                      % (ch, dr, g, a, b, d, d / max(1, b - a) * 30, step, chg, sum(1 for f in range(a + 1, b + 1) if vis[f] != vis[f - 1])))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('WALKCAD_OK', OUT)

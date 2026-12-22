"""insertcheck.py (track M, owner issue 9, Dec 21 22:33Z: the key must be INSIDE the lock, not beside it or in front of it).
Tests a prop that goes into something (key -> keyhole) on every frame it is near the hole. contactcheck only tests that things touch.
  depth  how far the tip is past the face of the hole, as a share of the prop's length
  side   how far the prop's axis passes from the middle of the hole, in the plane of the hole, in half hole sizes (1 = the edge)
  angle  between the prop and the direction straight into the hole
  roll   turning about its own axis: only allowed while it is in
  size   the part that goes in (what is past the face of the hole; the first 45 % of the prop from its tip if it never gets there) against the opening, measured across the way in, while it is at the hole
Faults: TOOBIG (it does not fit the opening), TOOSMALL (it fills less than 45 % of the opening's long side), WRONGSHAPE (long and narrow in a square hole or the
other way round: the two width-to-height ratios differ more than 2.2 times), MORPH (the prop's own size changes by > 3 % between frames), NEVERIN (no run of >= RUN frames in the hole), TURNOUT (it turns at the mouth of the hole, within .1 of its length, without being in), POKE (tip past the face but beside the hole),
FROMINSIDE (the handle end is on the lock's side of the hole: straight out from the hole toward the handle there is lock, not open air).
The limits are set by geometry and by eye, NOT measured on Rick.
  python bpyrun.py -- X.blend insertcheck.py OUT.json [--pair KEY_big:GATE_keyhole[:f0-f1],...]
Without --pair, every key* mesh is paired with the nearest *keyhole* mesh. No pair found = NOT RUN, never OK.
"""
import bpy, sys, re, json, math
import numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
DEPTH, SIDE, ANG, RUN, NEAR, ROLL = .12, 1.0, 20., 6, .6, 4.
O = bpy.data.objects; sc = bpy.context.scene

def mesh(o): return [x for x in [o] + list(o.children_recursive) if x.type == 'MESH' and not x.name.endswith('_SHW')]
def local(o):
    """vertices of the prop with its parts, in the prop's own space (rest scale)"""
    inv = o.matrix_world.inverted(); P = []
    for m in mesh(o):
        M = np.array(inv @ m.matrix_world); v = np.array([tuple(x.co) for x in m.data.vertices])
        P.append((m, v @ M[:3, :3].T + M[:3, 3]))
    return P
def shape(o):
    P = local(o); allv = np.vstack([p for _, p in P]); own = P[0][1] if o.type == 'MESH' else allv; ax = int(np.argmax(np.ptp(own, axis=0)))
    mid = (own.min(0) + own.max(0)) / 2; lo, hi = allv[:, ax].min(), allv[:, ax].max()
    # the handle end is the wide end; the tip is the other one
    w = [np.ptp(np.delete(allv[s], ax, 1), axis=0).max() if s.sum() > 2 else 0 for s in (allv[:, ax] < lo + .3 * (hi - lo), allv[:, ax] > hi - .3 * (hi - lo))]
    t, b = mid.copy(), mid.copy(); t[ax], b[ax] = (hi, lo) if w[0] > w[1] else (lo, hi)
    s = np.zeros(3); s[(ax + 1) % 3] = 1
    return t, b, s
def cross(o, tip, way, c, n):
    """the outline of the part that goes in, looking along the way in: two half sizes (long, short), and its long direction"""
    P = np.vstack([p for _, p in local(o)]); M = np.array(o.matrix_world); w = P @ M[:3, :3].T + M[:3, 3]; along = (tip - w) @ way; L = np.ptp(w @ way); past = (w - c) @ n > 0; q = w[past] if past.sum() > 7 else w[along < .45 * L]; q = q - np.outer(q @ way, way); q = q - q.mean(0)
    _, _, vt = np.linalg.svd(q, full_matrices=False); r = np.ptp(q @ vt[:2].T, axis=0) / 2; i = int(np.argmax(r)); return r[i], r[1 - i], vt[i]
def hidden(o):
    return o.hide_render or max(abs(v) for v in o.matrix_world.to_scale()) < 1e-3
def family(o):
    """the lock the hole belongs to: everything under the same top parent, and everything with the same name in front of the last _"""
    top = o
    while top.parent: top = top.parent
    pre = re.sub(r'_?keyhole$', '', o.name, flags=re.I); kin = {x for x in [top] + list(top.children_recursive)} | {x for x in O if pre and x.name.startswith(pre)}
    return [x for x in kin if x.type == 'MESH' and x != o and len(x.data.polygons) and not re.search(r'(^|_)key\d*(_|$)', x.name, re.I) and not x.name.endswith('_SHW')]
def blocked(c, out, L, kin):
    """first piece of the lock met on the way out of the hole, .1 to 2 key lengths away"""
    for x in kin:
        if x.hide_render: continue
        inv = x.matrix_world.inverted(); p, q = inv @ Vector(c + out * .1 * L), inv @ Vector(c + out * 2 * L)
        if (q - p).length and x.ray_cast(p, (q - p).normalized(), distance=(q - p).length)[0]: return x.name
def hole(o):
    v = np.array([tuple(x.co) for x in o.data.vertices]); M = np.array(o.matrix_world); w = v @ M[:3, :3].T + M[:3, 3]
    c = (w.min(0) + w.max(0)) / 2; _, _, vt = np.linalg.svd(w - w.mean(0), full_matrices=False); q = (w - c) @ vt.T
    return c, vt, np.abs(q).max(0)          # axes long, short, normal; half sizes

pairs = []
if arg('--pair'):
    for p in arg('--pair').split(','):
        k, h, *w = p.split(':'); pairs.append((k, h, tuple(map(int, w[0].split('-'))) if w else None))
else:
    H = [o for o in O if o.type == 'MESH' and re.search(r'keyhole$', o.name, re.I)]
    for k in O:
        if (k.type == 'MESH' or k.type == 'EMPTY' and mesh(k)) and re.search(r'(^|_)key\d*(_|$)', k.name, re.I) and not re.search(r'bow|bit|hole|ring|collar|_ink', k.name, re.I) and not (k.parent and re.search(r'(^|_)key\d*$', k.parent.name, re.I)): pairs += [(k.name, h.name, None) for h in H]
miss = [p for p in pairs if not O.get(p[0]) or not O.get(p[1])]
pairs = [p for p in pairs if p not in miss]
SH = {p[0]: shape(O[p[0]]) for p in pairs}; KIN = {p[1]: family(O[p[1]]) for p in pairs}; T = {i: [] for i in range(len(pairs))}
for f in range(sc.frame_start, sc.frame_end + 1):
    if not pairs: break
    sc.frame_set(f)
    for i, (k, h, w) in enumerate(pairs):
        if w and not w[0] <= f <= w[1]: continue
        K, Q = O[k], O[h]
        if hidden(K) or hidden(Q): continue
        M = np.array(K.matrix_world); t, b, s = SH[k]; t, b = M[:3, :3] @ t + M[:3, 3], M[:3, :3] @ b + M[:3, 3]
        c, vt, half = hole(Q); L = np.linalg.norm(t - b); d = (t - b) / L
        if not w and np.linalg.norm(t - c) > NEAR * L: continue
        n = vt[2] * (1 if (c - b) @ vt[2] > 0 else -1); dn = float(d @ n)
        x = b + d * (((c - b) @ n) / dn) if abs(dn) > .2 else t; e = x - c
        side = math.hypot(e @ vt[0] / max(half[0], 1e-4), e @ vt[1] / max(half[1], 1e-4)); s = M[:3, :3] @ s; s = s / np.linalg.norm(s)
        T[i].append(dict(wall=blocked(c, -n, L, [x for x in KIN[h] if x not in mesh(K)]), cr=cross(K, t, d, c, n), half=half, vt=vt, sc=float(K.matrix_world.to_scale().length), f=f, depth=round(float((t - c) @ n) / L, 3), side=round(side, 2), ang=round(math.degrees(math.acos(max(-1, min(1, dn)))), 1), s=s, d=d))
rep, bad = [], 0
for i, (k, h, w) in enumerate(pairs):
    R = T[i]
    if not R: rep.append(dict(prop=k, hole=h, result='NOT NEAR')); continue
    for r in R: r['ok'] = r['depth'] >= DEPTH and r['side'] <= SIDE and r['ang'] <= ANG
    run = best = 0
    for j, r in enumerate(R):
        run = run + 1 if r['ok'] and (run == 0 or R[j - 1]['f'] == r['f'] - 1) else int(r['ok']); best = max(best, run)
    turn = []
    for p, q in zip(R, R[1:]):
        if q['f'] - p['f'] != 1: continue
        u, v = (x['s'] - (x['s'] @ q['d']) * q['d'] for x in (p, q)); c = u @ v / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-9)
        if math.degrees(math.acos(max(-1, min(1, c)))) > ROLL and not q['ok'] and q['depth'] > -.1: turn.append(q['f'])
    poke = [r['f'] for r in R if r['depth'] > .02 and r['side'] > SIDE]
    F = dict(NEVERIN=best < RUN, TURNOUT=turn, POKE=poke)
    z = max(R, key=lambda r: (r['ok'], r['depth'], -r['side'])); lg, sh, _ = z['cr']; hl, hs = z['half'][0], z['half'][1]
    F['TOOBIG'] = bool(lg > 1.05 * hl or sh > 1.05 * hs); F['TOOSMALL'] = bool(lg < .45 * hl); q = (lg / max(sh, 1e-6)) / (hl / max(hs, 1e-6)); F['WRONGSHAPE'] = bool(q > 2.2 or q < 1 / 2.2)
    F['FROMINSIDE'] = z['wall']
    F['MORPH'] = [y['f'] for x, y in zip(R, R[1:]) if y['f'] - x['f'] == 1 and abs(y['sc'] / x['sc'] - 1) > .03]; size = 'goes in %.0f x %.0f mm, opening %.0f x %.0f mm' % (2000 * lg, 2000 * sh, 2000 * hl, 2000 * hs)
    fail = any(bool(v) for v in F.values()); bad += fail
    m = max(R, key=lambda r: (r['ok'], r['depth'], -r['side']))
    rep.append(dict(prop=k, hole=h, result='FAIL' if fail else 'OK', frames=[R[0]['f'], R[-1]['f']], longest_run_in=best, faults={k_: v_ for k_, v_ in F.items() if v_}, size=size, best={x: m[x] for x in ('f', 'depth', 'side', 'ang')}))
for r in rep: print('INSERT', json.dumps(r)[:420])
tested = [r for r in rep if r['result'] != 'NOT NEAR']
state = 'FAIL' if bad or miss else 'OK' if tested else 'NOT RUN'
print('INSERTCHECK', state, len(tested), 'pairs tested', ('missing objects %s' % miss) if miss else '')
json.dump(dict(state=state, pairs=rep, missing=miss), open(OUTJ, 'w'), indent=1)
sys.stdout.flush()

"""propfly.py -- OUT.json TABLE.json : a loose prop that pops off, is thrown, drops or bounces moves like a real thing, and we get to see it (issue row 68; owner Dec 22 21:30Z,
the brass button at 0:21: "needs to look like it springs off and pops off. The way it is now looks bad").
TABLE.json (or scene property gate_steps, which wins) is stepcheck's table; it lists the flights:
"flights": [{"shot", "prop": REGEX, "what", "f0", "f1" (a few frames before it leaves .. after it rests),
  "kind": "pop" springs off by itself | "toss" thrown by a hand | "drop" falls,      "ends": "rest" | "hand" caught | "gone" leaves the picture on purpose,
  "from": REGEX  what it sits on before it leaves (needed for a pop),   "cue": REGEX  a thing that shows the strain, such as a thread that stretches}]
Faults
  NOBUILD    pop: in the 7 frames before it leaves nothing strains: it does not shift by .25 of its own size, tilt by 10 degrees or swell by 10 % against what it sits on, and no cue moves
  SLOWSTART  pop, toss: it is not at its fastest in the first 3 frames (under .8 of the top speed on the way up)
  STRAIGHT   a stretch of 6 frames or more in the air without falling faster (a straight line at one speed)
  GRAVITY    the pull downwards differs more than 1.8 times between two stretches of one flight: it floats
  NOSPIN     it turns less than 90 degrees in the air         SPINSTOP  it turns at one speed and then stops, or snaps, within a frame (over 45 degrees; Rick's helmet turns 24 a frame and may stop dead after its bounces)
  NOBOUNCE   it ends at rest without two bounces (soft things: "soft": true)          BOUNCE  a bounce is not at least 20 % lower than the one before
  UNSEEN     the flight is outside the picture for over 15 % of its frames, or the first two landings are          TINY  smaller than SMALL (.04) of the picture's width
  UNLISTED   note only: something falls freely and the table does not list it
Limits are physics, a few Rick clips read by eye (LEG_AND_LIMB_RULES.md section 5: full speed on frame 1, turns on every frame, two bounces, then still) and the button the owner turned down (it fails). Result line: PROPFLY OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json, math
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
O = bpy.data.objects; SMALL = float(os.environ.get('SMALL', .04)); QUIET = re.compile(r'_ink|fx_|grit|crumb|hand|puff|dust|steam|smoke|fire|shimmer|bubble|cloud|bird|motes|halo|glow|light|cam|tracker', re.I)
deg = lambda a, b: math.degrees(2 * math.acos(min(1., abs(a.dot(b)))))
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; J = [x for x in a if x.endswith('.json')]; sc = bpy.context.scene; t = sc.get('gate_steps'); T = json.loads(t) if isinstance(t, str) else json.load(open(J[1])) if len(J) > 1 else {}
    F0, F1 = sc.frame_start, sc.frame_end; ppl = tuple(o.name + '_' for o in O if o.type == 'EMPTY' and (o.get('kind') or O.get(o.name + '_n31')))
    want = [dict(x, f0=max(F0, x['f0']), f1=min(F1, x['f1'])) for x in T.get('flights', []) if x['f0'] < F1 and x['f1'] > F0]
    for x in want: x['O'] = sorted((o for o in O if o.type in ('MESH', 'EMPTY') and '_SHW' not in o.name and re.search(x['prop'], o.name)), key=lambda o: len(o.name)); x['B'] = [o for o in O if x.get('from') and '_SHW' not in o.name and re.search(x['from'], o.name)]; x['C'] = [o for o in O if x.get('cue') and o.type in ('MESH', 'CURVE') and re.search(x['cue'], o.name)]
    def moves(o):
        while o:
            if o.animation_data or o.constraints: return True
            o = o.parent
        return False
    free = [o for o in O if o.type == 'MESH' and '_SHW' not in o.name and moves(o) and not o.name.startswith(ppl) and not QUIET.search(o.name) and rr.ever(o) and not (o.parent and o.parent.type == 'MESH')]; hands = [o for o in O if o.type == 'MESH' and re.search(r'_h3-?1_hand', o.name) and '_SHW' not in o.name]
    keep = {c.name for x in want for k in 'OBC' for o in x[k] for c in [o] + list(o.children_recursive)} | {o.name for o in free + hands}
    for o in O:                                             # faster: nothing else is needed (working copy, never saved)
        if o.type in ('MESH', 'CURVE') and o.name not in keep: o.hide_viewport = True
    R, tr = {i: {} for i in range(len(want))}, {o.name: {} for o in free}
    def size(o):
        """longest side of the thing with all its parts"""
        P = np.array([list(m.matrix_world @ Vector(v)) for m in [o] + list(o.children_recursive) if m.type == 'MESH' and '_SHW' not in m.name and rr.shown(m) for v in m.bound_box]); return float(np.ptp(P, axis=0).max()) if len(P) else .1
    for f in range(F0, F1 + 1):
        sc.frame_set(f); cam = sc.camera; Q = np.array(cam.matrix_world.normalized().inverted()); vf = cam.data.view_frame(scene=sc); w = max(abs(v[0]) for v in vf) / abs(vf[0][2]) * 2
        def pic(p): q = Q[:3, :3] @ p + Q[:3, 3]; return q[:2] / -q[2] / w if q[2] < 0 else np.full(2, 9.), -q[2] * w
        for i, x in enumerate(want):
            if not x['f0'] <= f <= x['f1'] or not x['O']: continue
            o = next((o for o in x['O'] if rr.shown(o)), None)
            if not o: continue
            b = next((b for b in x['B'] if rr.shown(b)), None); p = np.array(o.matrix_world.translation); s, W = pic(p); r = b.matrix_world.inverted() @ o.matrix_world if b else None
            R[i][f] = dict(p=p, q=o.matrix_world.to_quaternion(), s=s, w=size(o) / W, m=size(o), seen=bool(rr.inframe(p[None], cam)[0]), name=o.name, rel=(b.name, np.array(b.matrix_world.to_3x3() @ r.to_translation()), r.to_quaternion(), max(r.to_scale())) if b else None,
                           cue=[(c.name, np.array(c.matrix_world)) for c in x['C'] if rr.shown(c)])
        H = np.array([h.matrix_world @ (sum((Vector(v) for v in h.bound_box), Vector()) / 8) for h in hands if rr.shown(h)])
        for o in free:
            if rr.shown(o): p = np.array(o.matrix_world.translation); tr[o.name][f] = (p, float(np.linalg.norm(H - p, axis=1).min()) if len(H) else 9., bool(rr.inframe(p[None], cam)[0]))
    rows, tested, log = [], 0, []
    for i, x in enumerate(want):
        D = R[i]; F = sorted(D); say = lambda k, why: rows.append(dict(kind=k, shot=x['shot'], prop=x['what'], why=why))
        if len(F) < 6: continue
        tested += 1; P = np.array([D[f]['p'] for f in F]); v = np.diff(P, axis=0); sp = np.linalg.norm(v, axis=1); big = D[F[0]]['m']
        # leaves: the first frame its own step is more than a third of its fastest step
        up = next(k for k in range(len(sp)) if sp[k] > .34 * sp.max()); r = F[up]
        still = [k for k in range(up + 3, len(sp)) if sp[k:k + 5].max() < .002]; e = still[0] if still else len(sp); E = F[min(e, len(F) - 1)]
        air = range(up, e); A = np.diff(v[up:e], axis=0); med = np.median(np.linalg.norm(A, axis=1)) if len(A) else 0.
        hit = [k for k in range(len(A)) if np.linalg.norm(A[k] - np.median(A, axis=0)) > max(.03, 1.5 * med)]; cut = [0] + [k + 1 for k in hit] + [len(v[up:e])]; seg = [(c, d) for c, d in zip(cut, cut[1:]) if d - c >= 3]      # stretches between two knocks
        g = [(F[up + c], F[up + d], -float(np.polyfit(range(d - c), v[up + c:up + d, 2], 1)[0]) * 900) for c, d in seg]; land = [up + k + 1 for k in hit if v[up + k, 2] < -.01 and v[up + k + 1, 2] > .25 * v[up + k, 2]]
        log.append('%s f%d-%d, %.1f %% of the picture wide, pull %s m/s2, landings %s' % (x['what'], r, E, 100 * np.median([D[f]['w'] for f in F]), ', '.join('%.1f (f%d-%d)' % (q[2], q[0], q[1]) for q in g), ' '.join('f%d' % F[k] for k in land)))
        if x['kind'] == 'pop':
            pre = [D[f] for f in F if r - 7 <= f <= r and D[f]['rel']]; pre = [q for q in pre if q['rel'][0] == pre[-1]['rel'][0]] if pre else []
            sh = max((np.linalg.norm(q['rel'][1] - pre[0]['rel'][1]) for q in pre), default=0) / max(big, 1e-6); ti = max((deg(q['rel'][2], pre[0]['rel'][2]) for q in pre), default=0); gr = max((abs(q['rel'][3] / pre[0]['rel'][3] - 1) for q in pre), default=0)
            C = [D[f]['cue'] for f in F if r - 7 <= f <= r]; cue = any(len(p) != len(q) or any(np.abs(m[1] - n[1]).max() > .01 for m, n in zip(p, q)) for p, q in zip(C, C[1:])); log.append('   build-up: shift %.2f of its size, tilt %.0f degrees, swells %.0f %%, cue %s' % (sh, ti, 100 * gr, cue))
            if sh < .25 and ti < 10 and gr < .1 and not cue: say('NOBUILD', 'f%d-%d: shifts %.2f of its size, tilts %.0f degrees, swells %.0f %%' % (max(F[0], r - 7), r, sh, ti, 100 * gr))
        first = seg[0] if seg else (0, len(air))
        if x['kind'] != 'drop':
            rise = sp[up:up + max(first[1], 3)]
            if rise[:3].max() < .8 * rise.max(): say('SLOWSTART', 'f%d: %.0f %% of the top speed' % (r, 100 * rise[:3].max() / rise.max()))
        for (c, d), q in zip(seg, g):
            if d - c >= 6 and abs(q[2]) < 1.: say('STRAIGHT', 'f%d-%d' % q[:2])
        G = [q for q in g if q[2] > 1.]
        if len(G) > 1 and max(q[2] for q in G) > 1.8 * min(q[2] for q in G): hi, lo = max(G, key=lambda q: q[2]), min(G, key=lambda q: q[2]); say('GRAVITY', 'pulled down %.1f times harder f%d-%d than f%d-%d: it floats there' % (hi[2] / lo[2], hi[0], hi[1], lo[0], lo[1]))
        dq = [deg(D[F[k]]['q'], D[F[k + 1]]['q']) for k in range(len(F) - 1)]; tot = sum(dq[up:e])
        if tot < 90 and x['ends'] != 'hand': say('NOSPIN', '%.0f degrees in the whole flight' % tot)
        if x['ends'] == 'rest':
            late = dq[max(up, e - 3):e + 2]; k = int(np.argmax(late)) if late else 0
            if late and max(late) > 45 and (k + 1 >= len(late) or late[k + 1] < .5 * late[k]): say('SPINSTOP', 'f%d: %.0f degrees in one frame, then %.0f' % (F[max(up, e - 3) + k + 1 if max(up, e - 3) + k + 1 < len(F) else -1], late[k], late[k + 1] if k + 1 < len(late) else 0))
            hop = [P[a_:b_ + 1, 2].max() - max(P[a_, 2], P[b_, 2]) for a_, b_ in zip(land, land[1:] + [min(e, len(P) - 1)]) if b_ - a_ > 1]
            if len([h for h in hop if h > .1 * big]) < 2 and not x.get('soft'): say('NOBOUNCE', '%d bounces' % len([h for h in hop if h > .1 * big]))
            for h, n in zip(hop, hop[1:]):
                if h > .1 * big and n > .8 * h: say('BOUNCE', '%.0f mm after %.0f mm' % (1000 * n, 1000 * h)); break
        if x['ends'] != 'gone':
            out = [F[k] for k in range(up, min(e + 1, len(F))) if not D[F[k]]['seen']]; lo = [F[k] for k in land[:2] if F[k] in out]
            if len(out) > .15 * (e - up + 1) or lo: say('UNSEEN', '%d of %d frames out of the picture (%s)%s' % (len(out), e - up + 1, rr.spans(out), ', landing f%s too' % ' f'.join(map(str, lo)) if lo else ''))
        wd = float(np.median([D[F[k]]['w'] for k in range(up, min(e + 1, len(F)))]))
        if wd < SMALL: say('TINY', '%.1f %% of the picture wide' % (100 * wd))
    names = [x['prop'] for x in want]
    done = set()
    for n, D in tr.items():
        root = O[n]
        while root.parent and 'SETROOT' not in root.parent.name: root = root.parent
        if any(re.search(p, x) for p in names for x in (n, root.name)) or root.name in done: continue
        F = sorted(D); run = []
        for k in range(1, len(F) - 1):
            if F[k + 1] - F[k - 1] != 2: continue
            z = D[F[k + 1]][0][2] - 2 * D[F[k]][0][2] + D[F[k - 1]][0][2]
            if -.08 < z < -.004 and D[F[k]][1] > .25 and D[F[k]][2] and D[F[k + 1]][0][2] < D[F[k]][0][2] - .01: run.append(F[k])
        L = [f for f in run if all(f + i in run for i in (1, 2, 3))]
        if L: done.add(root.name); log.append('NOTE unlisted: %s falls freely f%d-%d' % (root.name, L[0], L[-1] + 2))
    for l in log[:40]: print('   ' + l)
    for r in rows: print('  ', r['kind'], r['shot'], '|', r['prop'], '|', r['why'])
    st = rr.finish('PROPFLY', rows, tested, '%d flights tested, %d faults' % (tested, len(rows))); json.dump(dict(state=st, faults=rows, log=log), open(J[0], 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()

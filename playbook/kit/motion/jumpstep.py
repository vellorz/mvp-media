"""jumpstep.py -- OUT.json [--contacts C.json] : nobody jumps or changes place on stiff legs (issue row 69; owner Dec 22 21:31Z, people in the line, 0:40: "jumping around awkwardly.
No walking or bent legs in the jumping movement makes it look awful"). Lengths in head widths (HW).
  STIFFHOP   both shoes leave the ground (over .12) and no knee is bent (hip-knee-shoe under 160 degrees) in the 4 frames before, or in the 3 frames after the landing
             (Rick 10 f1342-1353: bent within 3 frames before, 3 frames in the air, bent within 2 after)
  NOSTEPS    somebody's feet travel over .5 and less than half of the moving frames show a step: one shoe stands (under .02 a frame) while the other moves
  STRETCH    the body rises or sinks while the shoes stay: the legs get over 12 % longer than when standing, or a painted leg without a knee gets over 12 % shorter
Painted leg cards have no knee: a jump or a walk needs the walk legs (_wleg) or the acting legs (_actleg). Frames without a shoe in the picture are not tested.
Carried, falling or sitting people: contacts event {"kind": "legsok", "char", "f0", "f1", "why"}. Limits set by eye, the owner's scene fails (S12_crowd3, 4, 5). Result line: JUMPSTEP OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
O = bpy.data.objects; UP, KNEE, GO, LEN = .12, 160, .5, .12
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else rr.events_in()
    sc = bpy.context.scene; S = rr.shots(); names = rr.people()[0]; free = {(e['char'], f) for e in ev if e.get('kind') == 'legsok' and e.get('why') for f in range(e['f0'], e['f1'] + 1)}; ours = {c.name for n in names for c in O[n].children_recursive}
    for o in O:                                             # sets and props are switched off in the working copy (never saved)
        if o.type == 'MESH' and o.name not in ours and not o.name.startswith(tuple(names)): o.hide_viewport = True
    D, T = {}, {n: next((c for c in O[n].children_recursive if c.type == 'MESH' and rr.TORSO.search(c.name) and '_SHW' not in c.name), None) for n in names}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f)
        for n in names:
            s0, s1 = S[n.split('_')[0]] if not n.startswith('S12_') else (sc.frame_start, sc.frame_end)
            if not s0 <= f <= s1 or not any(rr.shown(c) for c in O[n].children_recursive if c.type == 'MESH' and rr.TORSO.search(c.name)): continue
            L, kind = rr.feet(O[n])
            if not L: continue
            P = np.array([[list(q[0]), list(q[1]) if q[1] is not None else list(q[0]), list(q[2])] for q in L]); hw = rr.headw(O[n])
            if rr.inframe(P[:, 2], sc.camera).any(): D.setdefault(n, {})[f] = (P, L[0][1] is not None, hw)
    rows, seen, cuts = [], 0, {v[0] for v in S.values()} | {m.frame for m in sc.timeline_markers}
    for n, R in D.items():
        runs, F = [], sorted(R); seen += len(F)
        for f in F: (runs[-1].append(f) if runs and f == runs[-1][-1] + 1 and f not in cuts else runs.append([f]))
        way = lambda P: (np.linalg.norm(P[..., 0, :] - P[..., 1, :], axis=-1) + np.linalg.norm(P[..., 1, :] - P[..., 2, :], axis=-1)).max(-1)      # along the leg over the knee, the longer leg: getting up from a crouch is no stretching
        stand = {k: np.median([way(R[f][0]) if k else np.linalg.norm(R[f][0][:, 0] - R[f][0][:, 2], axis=1).mean() for f in F if R[f][1] == k]) for k in {R[f][1] for f in F}}
        def add(k, fr, why): fr = [f for f in fr if (n, f) not in free]; (rows.append(dict(kind=k, char=n, frames=fr, why=why)) if fr else None)
        for r in runs:
            if len(r) < 4: continue
            P = np.array([R[f][0] for f in r]); hw = R[r[0]][2]; z = P[:, :, 2, 2].min(1); m = len(r)
            base = np.array([max(z[max(0, i - 15):i + 1].min(), z[i:i + 16].min()) for i in range(m)]); up = z - base > UP * hw
            ang = np.full((m, 2), 180.)
            for i, f in enumerate(r):
                if R[f][1]:
                    for s in (0, 1): u, v = P[i, s, 0] - P[i, s, 1], P[i, s, 2] - P[i, s, 1]; ang[i, s] = math.degrees(math.acos(np.clip(u @ v / max(np.linalg.norm(u) * np.linalg.norm(v), 1e-9), -1, 1)))
            hops, stiff, whys = [], [], []
            for i in np.nonzero(up)[0]: (hops[-1].append(i) if hops and i <= hops[-1][-1] + 1 else hops.append([i]))
            for h in hops:
                pre, post = ang[max(0, h[0] - 4):h[0] + 1].min(), ang[h[-1]:h[-1] + 4].min()
                if (pre > KNEE and h[0] > 2) or (post > KNEE and h[-1] < m - 3): stiff += [r[i] for i in h]; whys.append('f%d-%d %.2f HW high, knee %.0f degrees before and %.0f after' % (r[h[0]], r[h[-1]], (z - base)[h].max() / hw, pre, post))
            if stiff: add('STIFFHOP', stiff, '%d jumps: ' % len(whys) + '; '.join(whys[:4]))
            v = np.linalg.norm(np.diff(P[:, :, 2, :2], axis=0), axis=2) / hw; go = v.mean(1) > .03; ep = []
            for i in np.nonzero(go)[0]: (ep[-1].append(i) if ep and i <= ep[-1][-1] + 4 else ep.append([i]))
            for e in ep:
                c = P[:, :, 2, :2].mean(1); far = np.linalg.norm(c[e[-1] + 1] - c[e[0]]) / hw; st = np.mean([(v[i].min() < .02) for i in e])
                if far > GO and st < .5: add('NOSTEPS', [r[i] for i in range(e[0], e[-1] + 2)], 'travels %.1f HW, a step shows on %.0f %% of the moving frames' % (far, 100 * st))
            ln = np.where([R[f][1] for f in r], way(P), np.linalg.norm(P[:, :, 0] - P[:, :, 2], axis=2).mean(1)) / np.array([stand[R[f][1]] for f in r]); bad = [i for i in range(m) if (ln[i] > 1 + LEN or not R[r[i]][1] and ln[i] < 1 - LEN) and not R[r[i]][1] or R[r[i]][1] and ln[i] > 1.25]
            if len(bad) > 1: w = max(bad, key=lambda i: abs(ln[i] - 1)); add('STRETCH', [r[i] for i in bad], 'legs %.0f %% of their standing length at f%d, shoes on the ground' % (100 * ln[w], r[w]))
    for r in rows: print('  ', r['kind'], r['char'], rr.spans(r['frames']), '|', r['why'])
    st = rr.finish('JUMPSTEP', rows, seen, '%d people, %d person-frames, %d faults' % (len(D), seen, len(rows))); json.dump(dict(state=st, faults=rows), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()

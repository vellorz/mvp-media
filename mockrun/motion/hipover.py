"""hipover.py -- OUT.json : legs and body are one piece, on every frame, as the camera sees it (issue row 56; owner Dec 22 19:13Z: 0:32 "the monk's legs bend outward to the
right while his body is to the left", 0:34 "his body is far to the left while his legs are off to the side ... his back leg is barely connected").
All in head widths (HW), measured along the picture from the middle of the lowest fifth of the coat:
  HIPEDGE  the outer leg starts more than HIPMAX (.19) from the middle, so it hangs on the coat's rim instead of under it
  OFFFEET  a standing person's coat bottom is not between the two feet (more than .04 outside): the body leans off its own legs
  SLIDE    on standing legs the coat's bottom slides more than SLIDEMAX (.2) over the hips within 24 frames: the body moves and the legs stay behind
  LEGOFF   a hip lies below the painted coat, or outside it by more than .03: the leg is not attached
People whose head is under 6 % of the picture's width are skipped (nobody can see it).
Needs 3 frames in a row. Walking legs are tested for HIPEDGE and LEGOFF only. Limits set by eye on version 2: they fail the owner's frames and pass the queue people Q called clean;
it cannot run on a Rick video. A planned odd pose: contacts event {"kind": "lean", "char", "f0", "f1", "why"} (SLIDE and OFFFEET only; a push or pull with the feet braced counts as one). Result line: HIPOVER OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
E_ = lambda k, d: float(os.environ.get(k, d)); HIPMAX, SLIDEMAX, RUN = E_('HIPMAX', .19), E_('SLIDEMAX', .2), 3; SMALL = .06
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else rr.events_in()
    sc = bpy.context.scene; S = rr.shots(); names = rr.people()[0]; bad, T, seen = {}, {}, 0; lean = {(e['char'], f) for e in ev if e.get('char') and (e.get('kind') == 'lean' and e.get('why') or e.get('kind') in ('push', 'pull')) for f in range(int(e.get('f0', e.get('grab', 0))), int(e.get('f1', e.get('release')) or e.get('f0', e.get('grab', 0))) + 1)}
    P = {n: [o for o in bpy.data.objects[n].children_recursive if o.type == 'MESH' and rr.TORSO.search(o.name) and '_SHW' not in o.name] for n in names}
    def hit(k, n, f, v): bad.setdefault((k, n), {})[f] = v
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera; Q = np.array(cam.matrix_world.normalized().inverted())
        def scr(X): q = np.atleast_2d(np.array(X, float)) @ Q[:3, :3].T + Q[:3, 3]; return q[:, :2] / -q[:, 2:3]
        for n in names:
            s0, s1 = S[n.split('_')[0]]; t = next((o for o in P[n] if rr.shown(o)), None)
            if not s0 <= f <= s1 or not t or bpy.data.objects[n].hide_render: continue
            L, kind = rr.feet(bpy.data.objects[n])
            if not L: continue
            p = rr.Card(t).points(33); see = rr.inframe(p, cam)
            if not see.any() or not rr.inframe(np.array([list(q[0]) for q in L]), cam).any(): continue
            hw = rr.headw(bpy.data.objects[n]) / -(Q[2, :3] @ np.array(t.matrix_world.translation) + Q[2, 3])
            if hw / (np.abs(np.array([v[:] for v in cam.data.view_frame(scene=sc)])[:, 0]).max() / abs(cam.data.view_frame(scene=sc)[0][2]) * 2) < SMALL: continue
            s = scr(p) / hw; lo, H = s[:, 1].min(), np.ptp(s[:, 1]); b = s[s[:, 1] < lo + .2 * H]; mid = (b[:, 0].min() + b[:, 0].max()) / 2
            hip = np.array([scr(q[0])[0] / hw for q in L]); foot = np.array([scr(q[2])[0] / hw for q in L]); hx, fx = hip[:, 0] - mid, foot[:, 0] - mid; seen += 1
            T.setdefault(n, []).append((f, kind, float(hx.mean()), float(np.abs(hx).max()), float(fx.min()), float(fx.max())))
            if np.abs(hx).max() > HIPMAX: hit('HIPEDGE', n, f, float(hx[np.abs(hx).argmax()]))
            for h in hip:
                r = s[np.abs(s[:, 1] - max(h[1], lo + .04 * H)) < .06]
                if h[1] < lo or (len(r) and max(r[:, 0].min() - h[0], h[0] - r[:, 0].max()) > .03): hit('LEGOFF', n, f, float(h[1] - lo))
            if kind == 'card' and (n, f) not in lean:
                if fx.min() > .04 or fx.max() < -.04: hit('OFFFEET', n, f, float(fx[np.abs(fx).argmin()]))
                w = [x[2] for x in T[n][-24:] if x[1] == 'card' and x[0] > f - 24]
                if max(w) - min(w) > SLIDEMAX: hit('SLIDE', n, f, max(w) - min(w))
    rows = []
    for (k, n), F in sorted(bad.items()):
        keep, run = [], []
        for f in sorted(F) + [10 ** 9]:
            if run and f != run[-1] + 1: keep += run if len(run) >= RUN else []; run = []
            run.append(f)
        if keep: w = max(keep, key=lambda f: abs(F[f])); rows.append(dict(kind=k, char=n, frames=keep, worst=round(F[w], 2), at=w))
    for r in rows: print('  ', r['kind'], r['char'], rr.spans(r['frames']), 'worst %+.2f HW at f%d' % (r['worst'], r['at']))
    st = rr.finish('HIPOVER', rows, seen, '%d people, %d person-frames, %d faults' % (len(T), seen, len(rows))); json.dump(dict(state=st, faults=rows, track=T), open(out, 'w')); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()

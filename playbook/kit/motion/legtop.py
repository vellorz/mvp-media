"""legtop.py -- OUT.json [--contacts C.json] [--frames A B] : the place where a leg comes out of the coat looks the same on every frame (issue row 67; owner Dec 22 20:47Z, man in green, 0:34:
"the sockets from where the legs come out don't often stay consistent ... for a split second had the socket shown, and then it wasn't"). Three checks in one line, OK only if all three are:
  SOCKET  hipsocket.py --check (queue builder): a leg top lies nearer to the camera than the coat. The same script moves the tops back: hipsocket.py OUT.blend
  HEM     hem_clean.py --check (Q): leg stubs are drawn into the bottom edge of a coat picture. The same script redraws the edge: hem_clean.py IN.blend OUT.blend
  note ontop   measured along the whole upper leg, also for painted and acting legs: it covers the coat by more than OVER (.045 head widths) for 3 frames or more.
          Only a note: at the gate (J1, soldiers) .09 lies inside the dark outline of the coat and can't be seen. Look at a close-up
  FLIP    between two frames a leg goes from behind the coat to in front of it or back (more than STEP, .03, and more than OVER on one of the two) and the coat did not turn on that frame
Rick (20 shots, thread "Research Rick's leg and limb movement"): leg tops behind the coat when people stand, walk, turn or lean; seated with raised thighs they lie over it, with a round end, on every frame.
Seated person: contacts event {"kind": "legfront", "char", "f0", "f1", "why"}. It allows SOCKET, never FLIP. FLIP skips people with a head under 5 % of the picture's width.
Rick switches now and then himself, so a clip of his is no test of this rule; the limit is the owner's. Result line: LEGTOP OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json, io, contextlib, runpy
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
E_ = lambda k, d: float(os.environ.get(k, d)); OVER, STEP, SMALL = E_('OVER', .045), E_('STEP', .03), .05; O = bpy.data.objects
def q3(L): return L[0][1] is not None
def borrowed():
    """the two checks of the queue builder and Q, run as they are: {person: frames}, [faulty coat pictures], pictures looked at, people looked at"""
    here, argv, buf = os.path.dirname(os.path.abspath(__file__)), sys.argv, io.StringIO(); g = {'__file__': 'hipsocket.py', '__name__': '__main__'}; sys.argv = ['hipsocket.py', '--', 'x', '--check']
    with contextlib.redirect_stdout(buf):
        try: exec(compile(open(os.path.join(here, 'hipsocket.py')).read(), 'hipsocket.py', 'exec'), g)
        except SystemExit: pass
        sys.argv = argv; runpy.run_path(os.path.join(here, 'hem_clean.py'), run_name='hem')['check']()
    L = buf.getvalue().splitlines(); n = next(int(x) for x in re.findall(r'\d+', next(l for l in L if re.match('HEMCHECK (FAIL|PASS)', l)))[::-1])
    return g['bad'], [l.split(' ', 1)[1] for l in L if re.match('HEMCHECK (LEG|ERROR)', l)], n, len(g['P'])
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else rr.events_in()
    sc = bpy.context.scene
    if '--frames' in a: sc.frame_start, sc.frame_end = (int(x) for x in a[a.index('--frames') + 1:][:2])
    S = rr.shots(); names = rr.people()[0]; bad, T, seen, ran = {}, {}, 0, set(); ok = {(e['char'], f) for e in ev if e.get('kind') == 'legfront' and e.get('why') for f in range(e['f0'], e['f1'] + 1)}
    TUBES = {n: [o for o in O if o.type == 'CURVE' and re.match(re.escape(n) + r'_(wleg|actleg)[+-]1(\.\d+)?$', o.name)] for n in names}
    P = {n: [o for o in O[n].children_recursive if o.type == 'MESH' and rr.TORSO.search(o.name) and '_SHW' not in o.name] for n in names}; hit = lambda k, n, f, v: bad.setdefault((k, n), {}).__setitem__(f, max(v, bad.get((k, n), {}).get(f, 0)))
    ours = {n for n in names} | {c.name for n in names for c in O[n].children_recursive}      # sets and props are switched off in the working copy (never saved): 3 times faster
    for o in O:
        if o.type == 'MESH' and o.name not in ours and not o.name.startswith(tuple(names)): o.hide_viewport = True
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera; C = np.array(cam.matrix_world.translation); Q = np.array(cam.matrix_world.normalized().inverted()); wide = np.abs(np.array([v[:] for v in cam.data.view_frame(scene=sc)])[:, 0]).max() / abs(cam.data.view_frame(scene=sc)[0][2]) * 2
        for n in names:
            s0, s1 = S[n.split('_')[0]]; t = next((o for o in P[n] if rr.shown(o)), None)
            if not s0 <= f <= s1 or not t: continue
            L, kind = rr.feet(O[n]); hw = rr.headw(O[n]); z = -(Q[2, :3] @ np.array(t.matrix_world.translation) + Q[2, 3])
            if not L or z <= 0 or hw / z / wide < SMALL: continue
            K = rr.Card(t); w = []; G = next((o for o in TUBES[n] if rr.shown(o)), None) if kind == 'walk' or q3(L) else None
            rad = G.data.bevel_depth * G.data.splines[0].points[0].radius * abs(G.matrix_world.to_scale()[0]) * .9 if G else 0.       # a drawn leg is a round tube: its front can stick out of the coat while its middle lies behind
            if not rr.inframe(np.array([list(q[0]) for q in L]), cam).any(): continue
            for q in L:
                h, e = np.array(q[0]), np.array(q[1] if q[1] is not None else q[2]); n_ = np.linalg.norm(e - h); X = h + (e - h) * (np.arange(0, .5 * hw, .01 * hw) / max(n_, 1e-6))[:, None]; p, back = K.hit(C, X); w.append(float((p & (back > -rad)).sum() * .01))
            seen += 1; ran.add(n); T.setdefault(n, []).append((f, t.name, kind, w))
    SOC, HEM, npic, npeople = borrowed()
    for n, F in SOC.items():
        for f in F:
            if (n, f) not in ok: hit('SOCKET', n, f, max(next((r[3] for r in T.get(n, []) if r[0] == f), [0.])))
    for n, R in T.items():
        for i, (f, t, k, w) in enumerate(R):
            if max(w) > OVER and n not in SOC and (n, f) not in ok: hit('ONTOP', n, f, max(w))
            if i and R[i - 1][0] == f - 1 and R[i - 1][1] == t:
                d = max(abs(x - y) for x, y in zip(sorted(w), sorted(R[i - 1][3])))
                if d > STEP and max(w + R[i - 1][3]) > OVER: hit('FLIP', n, f, d)
    rows = []
    for (k, n), F in sorted(bad.items()):
        keep, run = [], []
        for f in sorted(F) + [10 ** 9]:
            if run and f != run[-1] + 1: keep += run if len(run) >= (3 if k == 'ONTOP' else 1) else []; run = []
            run.append(f)
        if keep: m = max(keep, key=F.get); rows.append(dict(kind=k, char=n, frames=keep, worst=round(F[m], 2), at=m))
    for r in [r for r in rows if r['kind'] == 'ONTOP']: print('   note ontop', r['char'], rr.spans(r['frames']), 'most %.2f HW at f%d' % (r['worst'], r['at']))
    rows = [r for r in rows if r['kind'] != 'ONTOP']
    if HEM: rows.append(dict(kind='HEM', char='%d of %d coat pictures' % (len(HEM), npic), frames=[], worst=0, at=0, art=HEM))
    for r in rows: print('  ', r['kind'], r['char'], 'have leg stubs drawn into the edge: ' + ', '.join(x.replace('LEG STUBS ', '') for x in r['art'][:6]) if r['kind'] == 'HEM' else rr.spans(r['frames']) + ' most over the coat %.2f HW at f%d' % (r['worst'], r['at']))
    st = rr.finish('LEGTOP', rows, npeople and npic, '%d people, %d coat pictures, %d faults' % (npeople, npic, len(rows))); json.dump(dict(state=st, faults=rows, track=T), open(out, 'w')); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()

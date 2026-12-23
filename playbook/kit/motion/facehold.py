"""facehold.py -- OUT.json : no face stays on longer than Rick lets it (owner Dec 23 04:32Z, point 7).  facehold.py --film A.json B.json ... (plain python): the middle over a whole film
  STALE   the same expression on one person for more than LONG (87 frames, Rick's longest 5 %). Rick: middle 21 frames, 75 % under 40, 90 % under 63, longest 173 (353 spans, 9 videos, read at steps
          of about 22 frames; mvp-bridge out/Q24 F_expressions). Blinks, looks and brow twitches on the same face are not a new expression; talking on one face counts as one
  FROZEN  nothing at all changes in the face, not even a blink, for more than STILL (75 frames; Rick's longest spell per shot: middle 30, 90 % under 75, longest 139; out/Q1/RESULT.md)
  FACEFILM (whole film, --film) the middle of all expression spans is over 40 frames, or the main face of the scenes stands still too long: the longest spell without any change has a middle of more than 34 (Rick 30)
Only faces wider than 6 % of the picture and turned to us. A span ends where the person leaves the picture or the shot is cut. Waiver: scene property face_ok = [{"who","f0","f1","why"}].
Names of face cards decide what is a new expression: two names with nearly the same drawing pass, that stays with the reviewer. Result line: FACEHOLD OK / FAIL / NOT RUN."""
import sys, os, re, json
LONG, STILL, MID, LEAD = 87, 75, 40, 34
if '--film' in sys.argv:
    J = [json.load(open(p)) for p in sys.argv[sys.argv.index('--film') + 1:]]; L = sorted(x for j in J for x in j['spans']); H = sorted(j['lead'][0] for j in J if j.get('lead') and j['lead'][1] >= 30); q = lambda L, s: L[min(len(L) - 1, int(s * len(L)))] if L else 0
    bad = q(L, .5) > MID or q(L, .9) > 63 or q(H, .5) > LEAD or q(H, .9) > STILL
    print('FACEFILM', 'NOT RUN' if len(L) < 10 or len(H) < 5 else 'FAIL' if bad else 'OK', '%d expressions, middle %d frames (Rick 21), 90 %% under %d (Rick 63); main face with no change at all, longest per scene: middle %d (Rick 30, limit %d), 90 %% under %d (Rick 75)' % (len(L), q(L, .5), q(L, .9), q(H, .5), LEAD, q(H, .9))); sys.exit()
import bpy, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); WT, LG = {}, {}; O, sc = bpy.data.objects, bpy.context.scene; F, SP, tested = [], [], 0
OKS = [w for w in kitrig.full(json.loads(sc.get('face_ok', '[]'))) if all(k in w for k in ('who', 'f0', 'f1', 'why'))]
def base(n):
    n = n.split('_d_')[1]; n = re.sub(r'(\.\d+|~\w+|@\w+)', '', n); return 'talking' if n.startswith('talk_') else re.sub(r'\+.*', '', n)
def close(c, k, a, b, e):
    n = b - a + 1
    if any(w['who'] == c and w['f0'] <= a + n // 2 <= w['f1'] for w in OKS): return
    if k == 'STALE': SP.append(n)
    else: LG[c] = max(LG.get(c, 0), n)
    if n > (LONG if k == 'STALE' else STILL): F.append(dict(kind=k, who=c, f0=a, f1=b, face=e))
for S, (f0, f1) in R.shots().items():
    C = {c: [o for o in c.children_recursive if o.type == 'MESH' and '_d_' in o.name and '_SHW' not in o.name] for c in R.chars(S)}; run = {}; lastcam = None
    for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1)):
        sc.frame_set(f); cam = sc.camera; M = cam.matrix_world; key = (M.translation.copy(), M.to_3x3() @ __import__('mathutils').Vector((0, 0, -1)))
        cut = lastcam is not None and ((key[0] - lastcam[0]).length > .6 or key[1].angle(lastcam[1]) > .35); lastcam = key; I = np.array(M.normalized().inverted())
        for c, D in C.items():
            on = [o for o in D if R.shown(o)]; now = None
            if on and not re.search(r'_d_back', on[0].name):
                p = I[:3, :3] @ np.array(on[0].matrix_world.translation) + I[:3, 3]; w = R.headw(c) * abs(c.matrix_world.to_scale().x) / max(-p[2], .01) * cam.data.lens / 36. * 16 / 9
                if p[2] < -.05 and w >= .06 and R.inframe(np.array([on[0].matrix_world.translation[:]]), cam)[0]: now = (base(on[0].name), on[0].name); tested += 1; WT[c.name] = WT.get(c.name, 0) + w
            for i, k in enumerate(('STALE', 'FROZEN')):
                r = run.get((c, k)); v = now and now[i]
                if r and (v != r[0] or cut): close(c.name, k, r[1], f - 1, r[0]); r = None
                run[c, k] = r or ((v, f) if v else None)
    for (c, k), r in run.items():
        if r: close(c.name, k, r[1], min(f1 - 1, sc.frame_end), r[0])
R.finish('FACEHOLD', F, tested, '%d face-frames, %d expressions, middle %d frames, %d faults' % (tested, len(SP), sorted(SP)[len(SP) // 2] if SP else 0, len(F)))
for x in F: print('  ', x['kind'], x['who'], 'f%d-%d' % (x['f0'], x['f1']), '%d frames' % (x['f1'] - x['f0'] + 1), x['face'])
for w in OKS: print('   WAIVED', json.dumps(w))
top = max(WT, key=WT.get) if WT else None
json.dump(dict(faults=F, spans=SP, lead=[LG.get(top, 0), sc.frame_end - sc.frame_start + 1] if top else None, tested=tested), open(sys.argv[-1], 'w'), default=str); sys.stdout.flush(); os._exit(0)

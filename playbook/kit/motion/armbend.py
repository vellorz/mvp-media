"""armbend.py -- OUT.json : the curve of every drawn arm bends the way Rick bends it, as the camera sees it (owner Dec 23 04:32Z, point 4 and 0:22, 0:27, 0:31, 0:35, 0:56 of the
Beethoven film: "arms are often bent inward or both bent the same way"). Works on the Lisbon people and the videokit people.
Widest point of the arm against the straight line shoulder to hand, in the picture (the way research/Q18/arm_shape.py read 55 Rick arms):
  INWARD    the elbow points to the body's own middle line, or up. Turned body: to the side the person faces (an elbow points back or down, never forward). Rick: 3 of 127 arms
  SAMEWAY   both arms are bent and both elbows point to the same side of the picture. Rick: 1 of 14 pairs, and that one slightly
  KINK      the arm is folded sharper than FOLD (40 degrees; the sharpest of 55 Rick arms is 53)
A fault needs HOLD frames in a row (a gesture may pass through a bad shape). Waiver: scene property arm_ok = [{"who","f0","f1","why"}] with all four fields.
Limits by eye on Rick's numbers; crossed arms count too, he draws them with the elbows out and down. Result line: ARMBEND OK / FAIL / NOT RUN."""
import bpy, sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
from mathutils import Vector
kitrig.adopt(); O, sc = bpy.data.objects, bpy.context.scene; HOLD, BOW, BOTH, FOLD, SLANT = 6, .10, .12, 40., .6; FAULT, POSE, tested = {}, {}, 0
OKS = [w for w in kitrig.full(json.loads(sc.get('arm_ok', '[]'))) if all(k in w for k in ('who', 'f0', 'f1', 'why'))]
def yaw(c):
    """-1 / 1: the side of the picture a turned person faces, 0 front, None back; from the coat that is drawn"""
    import re
    for o in c.children_recursive:
        if o.type == 'MESH' and '_SHW' not in o.name and R.shown(o):
            m = re.search(r'btop_y([+-]\d+)', o.name)
            if m: a = int(m[1]); return None if abs(a) > 157 else 0 if abs(a) < 22 else int(np.sign(a)) * (-1 if o.matrix_world.to_scale().x < 0 and o.matrix_world.determinant() < 0 else 1)
    return 0
def shape(P):
    """P: points of the arm in the picture (x right, y up, head widths): (sideways, up) of the elbow off the line, share of its length, elbow angle, elbow point"""
    S, H = P[0], P[-1]; d = H - S; L = np.hypot(*d)
    if L < .12: return None
    n = np.array([-d[1], d[0]]) / L; q = (P - S) @ n; i = int(np.abs(q).argmax()); b = n * q[i] / L; E = P[i]; u, v = S - E, H - E; return b[0], b[1], abs(q[i]) / L, float(np.degrees(np.arccos(np.clip(u @ v / (np.hypot(*u) * np.hypot(*v) + 1e-9), -1, 1)))), E
for S, (f0, f1) in R.shots().items():
    C = R.chars(S)
    for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1)):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; I = np.array(cam.matrix_world.normalized().inverted()); lens = cam.data.lens / 36.
        for c in C:
            hw = R.headw(c) * abs(c.matrix_world.to_scale().x); y = yaw(c); hp = O.get(c.name + '_hp') or O.get(c.name + '_lean')
            if y is None or hw < 1e-3: continue
            def pic(P): q = np.asarray(P) @ I[:3, :3].T + I[:3, 3]; return q[:, :2] / -q[:, 2:] , -q[:, 2]
            hd, z = pic([hp.matrix_world.translation[:]])
            if z[0] < .05 or hw / z[0] * lens * 16 / 9 < .05: continue                     # head under 5 % of the picture's width: nobody sees the elbow
            U = hw / z[0]; cx = pic([O[c.name + '_lean'].matrix_world.translation[:]])[0][0, 0] / U; two = {}
            for sd in ('1', '-1'):
                a = O.get('%s_n3%s' % (c.name, sd))
                if not a or not R.shown(a): continue
                T = R.tube(a, dg)
                if T is None: continue
                W = T.mean(1); P, zz = pic(W)
                if zz.min() < .05 or not R.inframe(W, cam)[[len(W) // 2, -1]].any(): continue
                g = shape(P / U)
                if g is None: continue
                tested += 1; bx, by, bow, ang, E = g; two[sd] = g; k = None
                if ang < FOLD: k = 'KINK'
                if bow >= BOW:
                    side = y and -y or np.sign(P[0, 0] / U - cx) or 1                      # where the elbow belongs
                    if abs(bx) >= SLANT * abs(by) and bx * side < 0: k = 'INWARD'
                    elif by > abs(bx): k = 'INWARD'
                if k: FAULT.setdefault((k, c.name, 'arm ' + sd), []).append(f); POSE[k, c.name, 'arm ' + sd, f] = '%.2f, %.0f deg' % (bow, ang)
            if len(two) == 2 and all(g[2] >= BOTH and abs(g[0]) >= .09 for g in two.values()) and two['1'][0] * two['-1'][0] > 0: FAULT.setdefault(('SAMEWAY', c.name, 'both arms'), []).append(f)
F = []
for (k, c, a), L in FAULT.items():
    L = [f for f in L if not any(w['who'] == c and w['f0'] <= f <= w['f1'] for w in OKS)]; run = []
    for f in L + [10 ** 9]:
        if run and f > run[-1] + 1:
            if len(run) >= HOLD or len(run) >= 4 and run[-1] >= sc.frame_end: F.append(dict(kind=k, who=c, what=a, f0=run[0], f1=run[-1], bow=POSE.get((k, c, a, run[len(run) // 2]), '')))
            run = []
        run.append(f)
R.finish('ARMBEND', F, tested, '%d arm-frames, %d faults' % (tested, len(F)))
for x in sorted(F, key=lambda x: (x['who'], x['f0'])): print('  ', x['kind'], x['who'], x['what'], 'f%d-%d' % (x['f0'], x['f1']), x['bow'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(sys.argv[-1], 'w'), default=str); sys.stdout.flush(); os._exit(0)

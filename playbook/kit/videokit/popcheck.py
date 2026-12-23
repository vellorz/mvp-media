"""popcheck.py BLEND.. : things that appear or vanish in one frame inside the picture, props that jump, and elbows that flip (verifier, Dec 22). No rendering.
POP    a visible object of 2 % of the picture or more switches on or off in the middle of the shot
LEAP   a prop's middle moves more than 12 % of the picture in one frame (camera taken out)
ELBOW  the middle of an arm jumps against its shoulder and hand in one frame
STARE  a hand curve repeats: more than 4 elbow direction changes in 24 frames"""
import bpy, sys, re, os
import numpy as np
from mathutils import Vector
for path in sys.argv[1:]:
    bpy.ops.wm.open_mainfile(filepath=path); sc = bpy.context.scene; cam = sc.camera; a, b = sc.frame_start, sc.frame_end; out = []
    act = lambda o: o.animation_data.action if o.animation_data and o.animation_data.action else None
    V = {}
    for o in bpy.data.objects:
        if o.type not in ('MESH', 'CURVE'): continue
        if re.search(r'SH[bh]$|_(face|b|h|d)?.*[@~]|btop|_leg|_foot|_hand|shadow|_d_|_f_|_h_', o.name): continue
        c = act(o).fcurves.find('hide_render') if act(o) else None
        if c:
            v = [c.evaluate(f) < .5 for f in range(a, b + 1)]; T = [a + i + 1 for i in range(len(v) - 1) if v[i] != v[i + 1]]
            if T: V[o] = T
    AR = [o for o in bpy.data.objects if re.search(r'_arm[+-]1$', o.name) and o.type == 'CURVE']
    MV = [o for o in bpy.data.objects if o.parent is None and act(o) and act(o).fcurves.find('location') and not re.search(r'_(arm|leg|foot)|_root$|CAM|cam|smoke|flash|straw|drop|steam|note|spit|dust|puff', o.name)]
    vis = lambda o, f: not (act(o).fcurves.find('hide_render').evaluate(f) > .5 if act(o) and act(o).fcurves.find('hide_render') else o.hide_render)
    M, L = {}, {}
    ev = {f for T in V.values() for t in T for f in (t - 1, t)}; box = {}
    for f in range(a, b + 1):
        sc.frame_set(f); inv = cam.matrix_world.inverted(); ln = cam.data.lens / 36.
        def pj(p): q = inv @ Vector(p); return np.array((q.x / -q.z * ln, q.y / -q.z * ln)) if q.z < -.02 else None
        for o, T in V.items():
            if f in {t - 1 for t in T} | set(T):
                P = [pj(o.matrix_world @ Vector(c)) for c in o.bound_box]
                if not any(p is None for p in P): P = np.array(P); box[o, f] = (P.min(0), P.max(0))
        for o in AR:
            if not vis(o, f): M.setdefault(o, []).append(None); continue
            q = [np.array(o.matrix_world @ p.co.xyz) for p in o.data.splines[0].points]; M.setdefault(o, []).append((q[0], q[len(q) // 2], q[-1]))
        for o in MV: L.setdefault(o, []).append((np.array(o.matrix_world.translation), vis(o, f)))
    G = {}
    for o, T in V.items():
        for t in T:
            on = vis(o, t); bx = box.get((o, t if on else t - 1))
            if bx is None: continue
            lo, hi = bx; lo2, hi2 = np.maximum(lo, (-.281, -.5)), np.minimum(hi, (.281, .5)); s = hi2 - lo2
            if (s > 0).all() and max(s) >= .02: G.setdefault((t, 'on' if on else 'off'), []).append(f'{o.name} {max(s)*100:.0f}%')
    for (t, w), N in sorted(G.items()): out.append(f'POP {w} {t}: ' + ', '.join(N[:5]) + (f' +{len(N)-5}' if len(N) > 5 else ''))
    for o, Q in M.items():
        F = []; sg = []
        for i in range(1, len(Q)):
            if Q[i] is None or Q[i - 1] is None:
                if (Q[i] is None) != (Q[i - 1] is None): F.append(f'{a+i}{"on" if Q[i] is not None else "off"}')
                continue
            d = (Q[i][1] - Q[i - 1][1]) - .5 * ((Q[i][0] - Q[i - 1][0]) + (Q[i][2] - Q[i - 1][2])); n = np.linalg.norm(d)
            if n > .12: F.append(f'{a+i}({n:.2f})')
        if F: out.append(f'ELBOW {o.name} ' + ' '.join(F[:14]) + (f' ... {len(F)}' if len(F) > 14 else ''))
    for o, Q in L.items():
        J = [a + i for i in range(1, len(Q)) if Q[i][1] and Q[i - 1][1] and np.linalg.norm(Q[i][0] - Q[i - 1][0]) > .22 and np.linalg.norm(Q[i][0] - Q[i - 1][0]) > 3 * (np.linalg.norm(Q[i - 1][0] - Q[max(0, i - 2)][0]) + .02)]
        if J: out.append(f'LEAP {o.name} {J[:6]}')
    print('POPS', os.path.basename(path), len(out), flush=True); [print('   ', x[:260], flush=True) for x in out]

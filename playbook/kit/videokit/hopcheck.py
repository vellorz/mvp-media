"""hopcheck.py BLEND.. : how people leave the ground or change place, read from the drawn legs (no rendering). Owner, Dec 22: "No walking or bent legs in the jumping movement makes it look awful."
STIFFHOP  both feet leave the ground without a knee bend just before, in the air or on landing (says which)
SLIDE     both feet stay on the ground and move more than 2 cm a frame for 3+ frames (no step)
RUBBER    a leg shown straight gets more than 9 % shorter or longer (the body bobs without bent knees)"""
import bpy, sys, re, os
import numpy as np
def runs(F, gap=2):
    R = []
    for f in F:
        if R and f - R[-1][1] <= gap: R[-1][1] = f
        else: R.append([f, f])
    return R
for path in sys.argv[1:]:
    bpy.ops.wm.open_mainfile(filepath=path); O = bpy.data.objects; sc = bpy.context.scene; a, b = sc.frame_start, sc.frame_end; bad = []; n_ = 0
    for r in sorted(o.name[:-5] for o in O if o.name.endswith('_root')):
        L = [O.get(f'{r}_leg{k:+d}') for k in (1, -1)]
        if None in L or not L[0].data.splines: continue
        sz = O[r + '_root'].scale[0]; C = [o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None for o in L]
        n_ += 1; FT = [O.get(f'{r}_foot{k:+d}') for k in (1, -1)]; H, K, A, on, T = [], [], [], [], []
        for f in range(a, b + 1):
            sc.frame_set(f); p = [[np.array(o.matrix_world @ q.co.xyz) for q in o.data.splines[0].points] for o in L]
            H.append([q[0] for q in p]); K.append([q[2] for q in p]); A.append([q[4] for q in p]); T.append([min((o.matrix_world @ q.co.xyz).z for q in o.data.splines[0].points) for o in FT]); on.append(not (C[0].evaluate(f) > .5 if C[0] else L[0].hide_render))
        H, K, A, on, T = (np.array(x) for x in (H, K, A, on, T))
        if not on.any(): continue
        d = np.linalg.norm(H - A, axis=2); path_ = np.linalg.norm(H - K, axis=2) + np.linalg.norm(K - A, axis=2); bend = (1 - d / path_).max(1)      # 0 = straight
        low = T.min(1); base = np.array([low[max(0, i - 12):i + 13].min() for i in range(len(low))]); up = (low - base > .015 * sz) & on
        for x, y in runs([i for i in range(len(up)) if up[i]]):
            if y - x < 2: continue
            m = [w for w, v in (('before', bend[max(0, x - 7):x + 1].max() if x > 3 else 1), ('in the air', bend[x:y + 1].max()), ('landing', bend[y:y + 7].max() if y < len(up) - 4 else 1)) if v < .025]
            if m: bad.append(f'STIFFHOP {r} {a+x}-{a+y} {(low-base)[x:y+1].max():.2f} m, straight {", ".join(m)}')
        v = np.linalg.norm(np.diff(A[:, :, :2], axis=0), axis=2).min(1); sl = (v > .02 * sz) & on[1:] & ~up[1:] & (np.abs(np.diff(A[:, :, 2], axis=0)).max(1) < .004)
        for x, y in runs([i for i in range(len(sl)) if sl[i]]):
            if y - x >= 2: bad.append(f'SLIDE {r} {a+x}-{a+y} {np.linalg.norm(A[y+1,0,:2]-A[x,0,:2]):.2f} m')
        st = on & (bend < .02); q = d.max(1)
        if st.sum() > 3 and (q[st].max() / q[st].min() - 1) > .09: i, j = np.where(st, q, 9).argmin(), np.where(st, q, 0).argmax(); bad.append(f'RUBBER {r} {q[i]:.3f} at {a+i}, {q[j]:.3f} at {a+j}')
    print('HOP', os.path.basename(path), 'FAIL' if bad else 'OK', n_, 'people', flush=True)
    for x in bad: print('   ', x, flush=True)

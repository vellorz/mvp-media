"""j2_armfinal.py: last word on the near arms of J2, right after limbfix.sh.   bpyrun.py -- X.blend j2_armfinal.py
The limb step swings every walking arm and smooths quick ones, which folds the pointing arm and takes the hand off the door frame. This puts the
planned hand paths back (scene['j2_hands'] from j2_act2.py), keeps every arm at one length (hand never further than the arm reaches) and lets the elbow
change side only while the arm is almost straight, so no arm snaps, shrinks or stretches.
Second pass, after j2_spoon.py:  j2_armfinal.py flick   = the shop man's hand lands on the bowl of the held-out spoon at f744 (the spoon is measured there).
Hand tables below replace the ones in j2_act2.py for their frames (Q's points on v13)."""
import bpy, json, math, sys
O = bpy.data.objects; sc = bpy.context.scene; ARM = .372; plan = {(c, d, f): (x, z, w) for c, d, f, x, z, w in json.loads(sc['j2_hands'])}
FLICK = sys.argv[-1] == 'flick'
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def path(P, polar=None):
    out = {}
    for a, b in zip(P, P[1:]):
        for f in range(a[0], b[0] + 1): u = ease((f - a[0]) / (b[0] - a[0])); out[f] = a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
    return out
def arc(c, pts):                                   # hand on a circle round the shoulder: (frame, degrees, radius), 0 = screen right, 90 = up
    return {f: (c[0] + q[1] * math.cos(math.radians(q[0])), c[1] + q[1] * math.sin(math.radians(q[0]))) for f, q in path(pts).items()}
M, S = 'S06_monk', 'S06_shopman'; TOUCH = 744
NEW = {(M, '-1'): {**path([(479, .0, -.05), (482, .10, .02), (486, .35, .26), (504, .35, .25), (511, .02, -.02)]), **path([(733, .06, .11), (739, .27, .15), (744, .28, .15), (747, .05, .14), (748, .05, .14)])},   # points while the camera is still close; holds the spoon out, pulls it back
       (S, '1'): {**path([(545, .10, .04), (550, .12, .06), (553, .42, .27), (555, .42, .26), (558, .42, .12), (565, .17, .07)]),                                              # nothing comes through the closed leaf; from f551 the hand goes to the edge
                  **arc((.06, .30), [(717, 215, .30), (721, 190, .36), (723, 192, .36), (731, 365, .365), (736, 362, .365)]),       # "Nobody": wide sweep from in front of the green door, low past the apron, out to the right
                  **path([(736, .425, .31), (740, .02, .16), (744, -.30, .20), (745, -.30, .20), (748, -.10, .10)])}}
SIDE = {(S, '1'): [(545, 1), (552, -1), (558, 1), (650, -1), (687, 1), (731, -1), (736, 1)]}                              # elbow side, changed only on frames where the arm is stretched
for (ch, sd), P in NEW.items():
    for f, (x, z) in P.items(): plan[ch, sd, f] = x, z, 1
if FLICK:                                          # measured: end of the spoon's bowl on the touch frame, in the shop man's own space
    from mathutils import Vector
    sc.frame_set(TOUCH); sp = O[M + '_spoon']; a_ = O[S + '_ap1']; I = (a_.parent.matrix_world @ a_.matrix_parent_inverse).inverted(); g = O[M + '_h3-1'].matrix_world.translation
    V = [sp.matrix_world @ v.co for v in sp.data.vertices]; far = max((v - g).length for v in V); tip = sum((v for v in V if (v - g).length > far * .75), Vector()) / sum((v - g).length > far * .75 for v in V)
    cam = I @ sc.camera.matrix_world.translation; q = I @ tip; q = cam + (q - cam) * ((-.055 - cam.y) / (q.y - cam.y)); hx, hz = q.x + .012, q.z - .012
    for f, (x, z) in path([(740, .02, .16), (744, hx, hz), (745, hx - .02, hz - .01), (748, -.10, .10)]).items(): plan[S, '1', f] = x, z, 1
    print('FLICK target', round(hx, 3), round(hz, 3), 'from shoulder', round(math.dist((hx, hz), (a_.location.x, a_.location.z)), 3), 'arm', ARM)
def fcs(o): return [next(c for c in O[o].animation_data.action.fcurves if c.data_path == 'location' and c.array_index == i) for i in range(3)]
def bow(s, h, side):
    dx, dz = h[0] - s[0], h[1] - s[1]; d = math.hypot(dx, dz) or 1e-4; nx, nz = -dz / d, dx / d; lo, hi = 0, .3
    q = lambda t, m: (s[0] + dx * t + side * nx * m * 4 * t * (1 - t), s[1] + dz * t + side * nz * m * 4 * t * (1 - t))
    for _ in range(24):
        m = (lo + hi) / 2; p = [q(t, m) for t in (0, .2, .4, .6, .8, 1)]; l = sum(math.dist(a, b) for a, b in zip(p, p[1:])); lo, hi = (m, hi) if l < ARM else (lo, m)
    return q(.36, lo), q(.70, lo)
def want(s, h, sd):
    dx, dz = h[0] - s[0], h[1] - s[1]; d = math.hypot(dx, dz) or 1e-4; return -dz / d * sd * .75 - dx / d * .5
for ch, sd, a, b in (('S06_monk', '-1', 479, 511), ('S06_monk', '-1', 528, 748), ('S06_shopman', '1', 545, 748)):
    C = {n: fcs(f'{ch}_{n}{sd}') for n in ('h3', 'b3', 'b3b', 'ap')}; new = {}; side = 0; late = []
    for f in range(a, b + 1):
        s = (C['ap'][0].evaluate(f), C['ap'][2].evaluate(f)); h = (C['h3'][0].evaluate(f), C['h3'][2].evaluate(f)); p = plan.get((ch, sd, f))
        if p: w = p[2]; h = (h[0] + (p[0] - h[0]) * w, h[1] + (p[1] - h[1]) * w)
        r = math.dist(s, h); top = ARM * .999
        if r > top: h = tuple(s[i] + (h[i] - s[i]) * top / r for i in (0, 1)); r = top
        k = want(s, h, int(sd)); t = 1 if k > 0 else -1
        if (ch, sd) in SIDE: side = [v for x, v in SIDE[ch, sd] if x <= f][-1]
        elif not side: side = t
        elif t != side and abs(k) > .12:
            if r > ARM * .93: side = t; late = [x for x in late if x < f - 12]
            else: late.append(f)
        new[f] = h, *bow(s, h, side)
    for n, j in (('h3', 0), ('b3', 1), ('b3b', 2)):
        for i, q in ((0, 0), (2, 1)):
            for f, v in new.items(): C[n][i].keyframe_points.insert(f, v[j][q], options={'FAST'}).interpolation = 'LINEAR'
            C[n][i].update()
    if ch == M and b == 748:                        # after the last knock his hand comes back in front of his body, not through it
        c = C['h3'][1]; y0 = c.evaluate(548)
        for f in range(549, 749): c.keyframe_points.insert(f, y0 + (-.055 - y0) * min(1, (f - 548) / 2), options={'FAST'}).interpolation = 'LINEAR'
        c.update()
    print('ARMFINAL_OK', ch, sd, a, b, 'elbow waits for a straight arm on', len(late), 'frames', late[:12])
def show(ch, view, spans):                         # only cards that are already in the file
    cards = [o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW') and o.animation_data and o.animation_data.action]
    for o in cards:
        fc = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None)
        if not fc: continue
        v = {f: fc.evaluate(f) > .5 for f in range(467, 749)}; w = dict(v)
        for a, b, n in spans:
            assert f'{ch}_d_{n}~{view}' in O
            for f in range(a, b + 1): w[f] = o.name != f'{ch}_d_{n}~{view}'
        if w == v: continue
        for f, x in w.items(): o.hide_render = x; o.keyframe_insert('hide_render', frame=f)
        for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
        on = [f for f in w if not w[f]]; runs = []
        for f in on:
            if runs and f == runs[-1][1] + 1: runs[-1][1] = f
            else: runs.append([f, f])
        if 'vis' in o: o['vis'] = json.dumps(runs)
show(S, 'QL', [(652, 675, 'cry_laugh')]); show(M, 'QR', [(735, 743, 'hope'), (744, 748, 'startle')])      # tears stay until the hand wipes them (f673-682); he offers the spoon and gets it flicked
cd = sc.camera.data                                # the slaps shake the picture a little
for f in range(650, 668): cd.shift_y = {653: .004, 654: -.003, 655: .0015, 660: .006, 661: -.0045, 662: .002}.get(f, 0); cd.keyframe_insert('shift_y', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)

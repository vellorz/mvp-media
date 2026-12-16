# keepwin.py (camera thread, Dec 16 2026, AY.28): keep named heads inside the frame over a window by easing a camera BACK-OFF
# (dolly out along the view ray) + a small yaw centring, then easing back. For base moves that swing a lead to the edge or a
# partner out mid-line (S03 f148-156: bookseller at .03 W, shopkeeper exits). Keys camera + TRACK_TO target every frame.
# usage: blender -b X.blend -P keepwin.py -- OUT.blend "S03:140-158:bookseller+shopkeeper" ["S..:..:.."]
#   Env MARGIN .10 (heads kept inside MARGIN..1-MARGIN), KMAX 1.5, EASE 8 (frames of ease in/out outside the window).
import bpy, sys, os, json, math
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Matrix
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; SPECS = a[1:]
MG, KMAX, EZ = float(os.environ.get('MARGIN', .10)), float(os.environ.get('KMAX', 1.5)), int(os.environ.get('EASE', 8))
sc = bpy.context.scene; O = bpy.data.objects
def ev(ob, f):
    ad = ob.animation_data; v = ob.location.copy()
    for fc in (ad.action.fcurves if ad and ad.action else []):
        if fc.data_path == 'location': v[fc.array_index] = fc.evaluate(f)
    return v
def clear(f, cl):   # no set geometry between the backed-off camera and each kept head, and the camera not inside a mesh
    dg = bpy.context.evaluated_depsgraph_get()
    for n in names:
        p = O[n].matrix_world.translation; d = p - cl; L = d.length
        hit, loc, nor, i, ob, mx = sc.ray_cast(dg, cl, d.normalized(), distance=L * 0.92)
        if hit and not ob.name.startswith(S + '_'): return False
    fr = [cam.matrix_world @ v for v in cam.data.view_frame(scene=sc)]   # nothing within NEAR m across the view (camera backed into a shelf)
    for u in (.1, .5, .9):
        for v in (.1, .5, .9):
            p = fr[3].lerp(fr[0], u).lerp(fr[2].lerp(fr[1], u), v); dd = (p - cl).normalized()
            hit, loc, nor, i, ob, mx = sc.ray_cast(dg, cl, dd, distance=float(os.environ.get('NEAR', 1.2)))
            if hit and not ob.name.startswith(S + '_'): return False
    return True
def sm(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
for spec in SPECS:
    S, rng, names = spec.split(':'); f0, f1 = map(int, rng.split('-')); names = ['%s_%s_hp' % (S, n) for n in names.split('+')]
    cam, tgt = O['cam_' + S], O['tgt_' + S]; A, B = max(f0 - EZ, 0), f1 + EZ
    C = {f: ev(cam, f) for f in range(A, B + 1)}; T = {f: ev(tgt, f) for f in range(A, B + 1)}
    need = {}
    for f in range(f0, f1 + 1):
        best = (1.0, 0.0)
        for k in [1 + 0.05 * i for i in range(int((KMAX - 1) / .05) + 1)]:
            ok = None
            for yd in [d * 0.5 for d in range(-12, 13)]:
                y = math.radians(yd); cam.location = T[f] + Matrix.Rotation(y, 3, 'Z') @ ((C[f] - T[f]) * k); tgt.location = T[f]
                sc.frame_set(f); cam.location = T[f] + Matrix.Rotation(y, 3, 'Z') @ ((C[f] - T[f]) * k); tgt.location = T[f]; bpy.context.view_layer.update()
                xs = [w2c(sc, cam, O[n].matrix_world.translation) for n in names]
                if all(v.z > 0 and MG <= v.x <= 1 - MG and .05 <= v.y <= .95 for v in xs) and clear(f, cam.location):
                    sc_ = abs(sum(v.x for v in xs) / len(xs) - .5)
                    if ok is None or sc_ < ok[0]: ok = (sc_, y)
            if ok: best = (k, ok[1]); break
        else: best = None
        if best: need[f] = best
    # smooth: hold the max back-off over the window, ease in/out over EZ frames
    if not need: print('KEEPWIN', S, 'no clear back-off; unchanged'); continue
    kmax = max(v[0] for v in need.values()); ys = sorted(v[1] for v in need.values()); ymed = ys[len(ys) // 2]
    while kmax > 1.0:   # the window-wide back-off must stay clear on EVERY frame (else shrink it)
        bad = False
        for f in range(A, B + 1, 2):
            w = sm((f - A) / EZ) if f < f0 else sm((B - f) / EZ) if f > f1 else 1.0
            sc.frame_set(f); cam.location = T[f] + Matrix.Rotation(ymed * w, 3, 'Z') @ ((C[f] - T[f]) * (1 + (kmax - 1) * w)); tgt.location = T[f]; bpy.context.view_layer.update()
            if not clear(f, cam.location): bad = True; break
        if not bad: break
        kmax = round(kmax - 0.05, 2)
    for f in range(A, B + 1):
        w = sm((f - A) / EZ) if f < f0 else sm((B - f) / EZ) if f > f1 else 1.0
        k = 1 + (kmax - 1) * w; y = ymed * w
        cam.location = T[f] + Matrix.Rotation(y, 3, 'Z') @ ((C[f] - T[f]) * k); tgt.location = T[f]
        cam.keyframe_insert('location', frame=f); tgt.keyframe_insert('location', frame=f)
    rep = []
    for f in range(f0, f1 + 1, 3):
        sc.frame_set(f); rep.append((f, [round(w2c(sc, cam, O[n].matrix_world.translation).x, 2) for n in names]))
    print('KEEPWIN', S, f0, f1, 'backoff x%.2f yaw %.1f deg' % (kmax, math.degrees(ymed)), rep, flush=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('KEEPWIN_OK')

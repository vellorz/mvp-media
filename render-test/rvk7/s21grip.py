# s21grip (lead, Dec 16): run LAST on a built blend. The S21 customs officer's grab hand rides the stamp on EVERY frame of
# the stamp's PROPSNAP span (clipgate GRIP: hand had drifted .25-1.0 m off the moving stamp after later passes re-parented
# under _lean; hand also lagged the 1384-1387 snap). Hand + both arm points re-keyed in world space from the FINAL stamp
# path (beatpose grab formula, GRABUP 0), stamp keys untouched; every stamp key frame -> sc['snaphold'] (Rick snap corners).
#   GRIPFIX "CH:SIDE:OBJ:a-b"   blender -b X.blend -P s21grip.py -- OUT.blend
import bpy, os, sys, json
from mathutils import Vector, Matrix
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
ELB = float(os.environ.get('ELB', .93))
def act(o):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + '_act')
    return o.animation_data.action
def key_world(o, f, wp):
    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else Matrix()
    loc = pm.inverted() @ wp; a = act(o)
    for i in range(3):
        fc = a.fcurves.find('location', index=i) or a.fcurves.new('location', index=i)
        for m in list(fc.modifiers): fc.modifiers.remove(m)
        kp = fc.keyframe_points.insert(f, loc[i], options={'FAST'}); kp.interpolation = 'LINEAR'
SH = json.loads(sc.get('snaphold', '{}')) if isinstance(sc.get('snaphold', '{}'), str) else {}
for spec in [s for s in os.environ.get('GRIPFIX', 'S21_customs:1:O_stamp:1385-1444').split(',') if s.strip()]:
    ch, sd, pn, span = spec.split(':'); a, b = (int(v) for v in span.split('-'))
    ob = O[pn]; cam = O['cam_' + ch.split('_')[0]]
    d = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None); HW = d.dimensions.x * 810 / 1024 if d else .3
    objs = [O.get(ch + n + sd) for n in ('_h3', '_b3', '_b3b')]
    kn = O.get(pn + 'knob')
    W = {}
    for f in range(a, b + 1):   # compute all targets first (keying a parent-relative child must not shift later reads)
        sc.frame_set(f)
        R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0)); cu = R @ Vector((0, 1, 0))
        C = (O.get(ch + '_lean') or O[ch]).matrix_world.translation
        s0 = O[ch + '_ap' + sd].matrix_world.translation.copy()
        out = 1.0 if (s0 - C).dot(cr) >= 0 else -1.0
        bb = [o_.matrix_world @ Vector(c) for o_ in (ob, kn) if o_ for c in o_.bound_box]
        hp = sum(bb, Vector()) / len(bb); hp.z = max(v.z for v in bb)
        el = s0.lerp(hp, .5) + cr * (out * .25 * HW) - cu * (.10 * HW)
        W[f] = (hp, s0.lerp(el, ELB), el.lerp(hp, 1 - ELB))
    for f in range(a, b + 1):
        for o, w in zip(objs, W[f]):
            if o: key_world(o, f, w)
    fs = set()
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves:
            fs |= {int(k.co[0]) for k in fc.keyframe_points if a - 3 <= k.co[0] <= b + 3}
    fs |= {a - 1, a, b, b + 1}
    SH.setdefault(ch, []); SH[ch] = sorted(set(SH[ch]) | fs)
    print('GRIPFIX', ch, sd, pn, a, b, 'snaphold +%d' % len(fs))
sc['snaphold'] = json.dumps(SH)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('GRIPFIX_OK', OUT)

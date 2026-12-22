"""bodyshade.py (J1): the coat (and sleeves) get a readable shade side where the sun stands almost behind the camera (S03, S05: lightonchar body ratio .80-.97).
The drawn shade's lamp point is turned about the person so it stands at least MIN degrees beside the camera line, same side as before. Faces, real light and floor shadows
stay as they are (lc_lp_real is not touched).  LAST step after shadowfix.   bpyrun.py -- X.blend bodyshade.py [MIN]"""
import bpy, re, sys, math
from mathutils import Vector, Matrix
O = bpy.data.objects; sc = bpy.context.scene; MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 58.
OB = [o for o in O if re.search(r'S01_(monk|soldierL?)_(btop(_y[+-]\d+)?|sleeve-?1)$', o.name) and 'lc_lp' in o]; K = {o.name: [] for o in OB}; n = 0; prev = {}
FR = range(sc.frame_start, sc.frame_end + 1)
for f in FR:
    sc.frame_set(f); cam = sc.camera.matrix_world.translation
    for ch in ('S01_monk', 'S01_soldier', 'S01_soldierL'):
        p = O[ch + '_lean'].matrix_world.translation; v = (cam - p).to_2d()
        for o in OB:
            if not re.match(re.escape(ch) + r'_(btop|sleeve)', o.name): continue
            q = Vector(o['lc_lp']); w = q - p; an = math.degrees(v.angle_signed(w.to_2d()))
            if abs(an) < MIN: s = math.copysign(1, an); q = p + Matrix.Rotation(-math.radians(s * MIN - an), 3, 'Z') @ w; n += 1
            if f in (195, 310, 435) and o.name.endswith('btop'): print('BS', f, o.name, round(an, 1), '->', round(math.degrees(v.angle_signed((q - p).to_2d())), 1))
            K[o.name].append(tuple(q))
for o in OB:
    ad = o.animation_data or o.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(o.name + '_lp')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    for i in range(3):
        c = ad.action.fcurves.find('["lc_lp"]', index=i)
        if c: ad.action.fcurves.remove(c)
        c = ad.action.fcurves.new('["lc_lp"]', index=i); c.keyframe_points.add(len(FR)); c.keyframe_points.foreach_set('co', [z for f, q in zip(FR, K[o.name]) for z in (f, q[i])])
        for k in c.keyframe_points: k.interpolation = 'CONSTANT'
        c.update()
bpy.ops.wm.save_mainfile(compress=True); print('BODYSHADE_OK', len(OB), 'cards', n, 'card-frames turned')

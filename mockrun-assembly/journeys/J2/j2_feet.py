"""j2_feet.py : S08-S09, the monk's feet were 3.5 cm inside the door step and one hung over its front edge (curbfeet, final version; nobody saw it in version 2).
He stands 10 cm further back on the line camera-monk (so he keeps his place in the picture) and exactly on the step. S06 start: soles clear of the curb.
bpyrun.py -- X.blend j2_feet.py     before j2_details.py and sleeves.py"""
import bpy
from mathutils import Vector
O = bpy.data.objects; sc = bpy.context.scene; r, w = O['S06_monk'], O['S06_monk_whole']; t = O.get('S06_monk_SHW')
print('FEET twin', t and (t.parent and t.parent.name, [c.type for c in t.constraints], bool(t.animation_data)))
cam = {}
for f in range(576, 749): sc.frame_set(f); cam[f] = sc.camera.matrix_world.translation.copy()
cut = max(range(577, 590), key=lambda f: (cam[f] - cam[f - 1]).length); BACK = Vector((-.107, .10, 0))
def fc(o, p, i):
    a = o.animation_data and o.animation_data.action; c = a and a.fcurves.find(p, index=i)
    if not c: o.keyframe_insert(p, index=i, frame=467); c = o.animation_data.action.fcurves.find(p, index=i)
    return c
if not sc.get('j2_feet'):
    R = [fc(r, 'location', i) for i in range(3)]; z = fc(w, 'location', 2); v = {f: [c.evaluate(f) for c in R] + [z.evaluate(f)] for f in range(467, 749)}
    for f, (x, y, h, d) in v.items():
        if f >= cut: x += BACK.x; y += BACK.y; d = .003
        if f <= 486: h += .015 * min(1, (486 - f) / 6)
        for c, q in zip(R + [z], (x, y, h, d)): c.keyframe_points.insert(f, q).interpolation = 'LINEAR' if f != cut - 1 else 'CONSTANT'
    for c in R + [z]: c.update()
    # door leaves end on top of the step, not inside it
    for n in ('shop_doorR', 'shop_doorL'):
        o = O[n]; M = o.matrix_world; I = M.inverted()
        for q in o.data.vertices:
            p = M @ q.co
            if p.z < .11: p.z = .124; q.co = I @ p
    # f552-563: the shop man's near hand went on through the open leaf and the wall; it comes to his side instead
    import math
    src = open(__file__.replace('j2_feet', 'j2_act2')).read(); ns = dict(math=math, ARM=.372); exec(src[src.index('def elbows('):src.index('keep = []')], ns); ns['ease'] = ease = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u)))
    S = 'S06_shopman'; cv = {n: [fc(O[f'{S}_{n}1'], 'location', i) for i in range(3)] for n in ('h3', 'b3', 'b3b', 'ap')}; P = {(n, f): [c.evaluate(f) for c in cv[n]] for n in cv for f in range(551, 566)}; prev = 0
    for f in range(552, 565):
        u = ease((f - 551) / 4) * ease((565 - f) / 3); x, y, h = P['h3', f]; H = (min(x, .18) + (.165 - min(x, .18)) * u, h + (.075 - h) * u); s = (P['ap', f][0], P['ap', f][2]); e1, e2, prev = ns['elbows'](s, H, 1, prev)
        for n, (a, b) in (('h3', H), ('b3', e1), ('b3b', e2)):
            for i, q in ((0, a), (2, b)): cv[n][i].keyframe_points.insert(f, q).interpolation = 'LINEAR'
    print('SHOPHAND', prev)
sc['j2_feet'] = 1; print('FEET_OK cut', cut); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)

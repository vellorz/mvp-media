"""s24_look.py (version 2, Q + K): two flour sacks stand in front of the table (a third of the picture was bare floor), and the two bakers away from the
fire get a warm fill of their own (their faces measured .79 and bluish).   bpyrun.py -- X.blend s24_look.py OUT.blend [WATTS]"""
import bpy, sys
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; W = float(a[1]) if len(a) > 1 else 7.0; O = bpy.data.objects; sc = bpy.context.scene
for k, (x, y, r) in enumerate(((198.80, 2.12, .3), (199.32, 2.16, -.5), (199.62, 2.62, .9))):
    sfx = '' if k == 0 else '.%03d' % k; b = O['S2_sack' + sfx]; p0 = b.matrix_world.translation.copy()
    for n in ('S2_sack', 'S2_sack_flour', 'S2_sack_neck'):
        o = O[n + sfx]; m = o.matrix_world.copy(); m.translation = m.translation + Vector((x - p0.x, y - p0.y, 0)); o.matrix_world = m
sc.frame_set(1815)
for c in ('S24_baker1', 'S24_baker3'):
    ld = bpy.data.lights.new(c + '_fill', 'AREA'); ld.energy = W; ld.size = .8; ld.color = (1, .87, .68); ld.use_shadow = False; L = O.new(ld.name, ld); sc.collection.objects.link(L)
    t = O[c + '_head'].matrix_world.translation; L.location = t + Vector((.15, -1.0, .35)); L.rotation_euler = (t - L.location).to_track_quat('-Z', 'Y').to_euler(); L.visible_glossy = False
    g = bpy.data.collections.new('S24_only_' + c); L.light_linking.receiver_collection = g; n = 0
    for o in O:
        if o.type == 'MESH' and o.name.startswith((c + '_head', c + '_d_', c + '_btop', c + '_hat_', c + '_under_')) and not o.name.endswith('_SHW'): g.objects.link(o); n += 1
    print('FILL', c, n)
# the far fist changes edges behind the tray: hidden while it travels (it floated over the tarts without an arm)
for o in [q for q in O if q.name.startswith('S24_baker2_') and any(k in q.name for k in ('_h3-1_hand', '_n3-1', '_n3cap-1'))]:
    fc = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')
    v = [(f, (fc.evaluate(f) > .5) if fc else o.hide_render) for f in range(1844, 1856)]
    for f, x in v: o.hide_render = True if 1846 <= f <= 1852 else x; o.keyframe_insert('hide_render', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('LOOK_OK')

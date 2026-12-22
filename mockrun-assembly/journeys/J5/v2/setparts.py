# setparts.py: puts the set thread's oven door and strong box into J5 and hands back the points the hands hold
import bpy, sys, os, math
from mathutils import Vector
sys.path.insert(0, os.environ.get('RICKPROPS', '/home/user/w/08p9yu/rick-set-look')); import rick_props as P
from act_s19 import door_u, A, B
from perf import put, curves
def oven():
    O = bpy.data.objects
    ov = O['S2_bigoven1']; ov.animation_data_clear(); ov.location = (.70, 2.95, 0)
    p1 = P.install_oven(1, 1384); O = bpy.data.objects; vis_like(p1, O['S2_bigoven1_body']); p1['pivot'].rotation_euler = (0, 0, 0); L1 = O['S2_bigoven1_firebox_light']; L1.animation_data_clear(); L1.hide_render = True; L1.data.energy = 0
    p = P.install_oven(2, 1384); O = bpy.data.objects; pv = p['pivot']; g = p['grip']; g.location.x = -.13; vis_like(p, O['S2_bigoven2_body'])
    OPEN = 1.22
    for q in O['S2_bigoven2_door'].material_slots:      # a lighter door, so his dark hand shows on it
        m = q.material.copy(); m.name = 'v2_door_iron'; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); l = b.inputs['Base Color'].links[0]; h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = 3.0; nt.links.new(l.from_socket, h.inputs['Color']); nt.links.new(h.outputs[0], b.inputs['Base Color']); q.link = 'OBJECT'; q.material = m
    for f in range(A, B): pv.rotation_euler.x = OPEN * door_u(f); pv.keyframe_insert('rotation_euler', index=0, frame=f)
    for c in pv.animation_data.action.fcurves:
        for k in c.keyframe_points: k.interpolation = 'LINEAR'
    for n, e in (('S2_bigoven2_fire', 34.0), ('S2_bigoven1_fire', 0.0)):      # fire light follows the real opening
        L = next((o for o in O if o.name.startswith(n) and o.type == 'LIGHT'), None)
        if not L: print('NO FIRE', n); continue
        print('FIRE', L.name, L.data.energy, L.location[:], [d.driver.expression for d in (L.data.animation_data.drivers if L.data.animation_data else [])])
        if L.data.animation_data: L.data.animation_data_clear()
        for f in range(A, B): L.data.energy = e * door_u(f) * (1 + .10 * math.sin(f * 1.7) + .06 * math.sin(f * 2.9)); L.data.keyframe_insert('energy', frame=f)
    return dict(handle=lambda f: g.matrix_world.translation.copy(), pivot=pv)
def vis_like(p, ref):
    for o in p.values():
        if getattr(o, 'type', '') == 'MESH': o['prop'] = 1

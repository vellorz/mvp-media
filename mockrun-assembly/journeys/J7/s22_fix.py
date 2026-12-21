"""s22_fix.py (J7 S22, after the chain): faults seen on stills that no gate caught.
 - camera: own dolly along the kerb side of the queue (K's tram follow drove it through the people)
 - transparent bounces 8 -> 48: a dozen overlapping cards ran out of bounces and rendered as black shapes
 - sky: blue gradient with the set's own clouds for camera rays (was blown to white)
 - costumes: hue shift per person on the torso cards (all came out teal)
  python bpyrun.py -- X.blend s22_fix.py OUT.blend"""
import bpy, sys, math
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1:][0]; sc = bpy.context.scene; O = bpy.data.objects
sc.cycles.transparent_max_bounces = max(48, sc.cycles.transparent_max_bounces)
# ---- camera
c = O['cam_S22']; c.animation_data_clear(); c.data.animation_data_clear(); c.constraints.clear()
c.delta_location = (0, 0, 0); c.delta_rotation_euler = (0, 0, 0); c.data.shift_x = c.data.shift_y = 0; c.data.lens = 24; c.rotation_mode = 'XYZ'
A, B = 1585, 1696; P0, P1 = Vector((9.0, -1.35, 0.95)), Vector((5.35, -0.62, 0.95)); T0, T1 = Vector((5.0, 1.1, 1.12)), Vector((2.3, 1.1, 1.08))
for f in range(A, B + 1):
    u = (f - A) / (B - A); u = u * u * (3 - 2 * u); c.location = P0.lerp(P1, u); d = T0.lerp(T1, u) - c.location
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
# ---- sky
nt = sc.world.node_tree; N = nt.nodes; ramp = next(n for n in N if n.type == 'VALTORGB'); mx = N['Mix.001']
e = ramp.color_ramp.elements
while len(e) > 2: e.remove(e[1])
e[0].position, e[0].color = 0.0, (0.34, 0.62, 0.90, 1); e[1].position, e[1].color = 1.0, (0.05, 0.22, 0.62, 1)
lp = N.new('ShaderNodeLightPath'); mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
cl = N.new('ShaderNodeMix'); cl.data_type = 'RGBA'; fac = N['Map Range.002'].outputs[0]
nt.links.new(fac, cl.inputs[0]); nt.links.new(ramp.outputs[0], cl.inputs[6]); cl.inputs[7].default_value = (0.92, 0.95, 1.0, 1)
nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs[0]); nt.links.new(mx.outputs['Result'] if mx.data_type != 'RGBA' else mx.outputs[2], mix.inputs[6]); nt.links.new(cl.outputs[2], mix.inputs[7])
nt.links.new(mix.outputs[2], N['Background'].inputs['Color'])
# ---- costumes
HUE = {1: .80, 2: .04, 3: .14, 5: .62, 6: .97, 8: .40, 9: .10, 10: .02, 11: .66, 12: .15}
n = 0; seen = set()
for i, h in HUE.items():
    for o in [o for o in O if o.name.startswith('S22_crowd_%d_btop' % i) and o.type == 'MESH']:
        for s in o.material_slots:
            m = s.material
            if not m or m.name in seen: continue
            seen.add(m.name); t = m.node_tree
            for tx in [x for x in t.nodes if x.type == 'TEX_IMAGE']:
                hs = t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value = h; ls = [(l.to_socket) for l in tx.outputs['Color'].links]
                t.links.new(tx.outputs['Color'], hs.inputs['Color'])
                for sk in ls: t.links.new(hs.outputs[0], sk)
                n += 1
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S22FIX_OK torso cards', n)

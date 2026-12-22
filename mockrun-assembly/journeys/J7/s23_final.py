"""s23_final.py (version 2): last small look fixes on the finished S23 blend: far shoulder stub hidden with its arm, smaller dust specks.
  bpyrun.py -- X.blend s23_final.py OUT.blend"""
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; C = 'S23_baker'
def vis(o):
    fc = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'); return fc
sc = bpy.context.scene; n = 0
for sd in ('1', '-1'):
    arm, cap = O[C + '_n3' + sd], O[C + '_n3cap' + sd]
    H = []
    for f in range(sc.frame_start, sc.frame_end + 1): sc.frame_set(f); H.append((f, arm.hide_render, cap.hide_render))
    if any(a and not c for _, a, c in H):
        for f, a, c in H: cap.hide_render = a or c; cap.keyframe_insert('hide_render', frame=f); n += a and not c
print('CAPS hidden frames', n)
o = O['S2_VAULT_motes']; ng = next(m for m in o.modifiers if m.type == 'NODES').node_group
rv = ng.nodes['Random Value.001'].inputs
for k in (2, 3): rv[k].default_value *= .55
# dark arms vanished against the dark door and lock: lighter oak and iron on this door only
import os
G = {'S2_oak_y': float(os.environ.get('OAK', '3.2')), 'S2_iron': float(os.environ.get('IRON', '4.0'))}; new = {}
for x in [O['S23_private_door']] + list(O['S23_private_door'].children_recursive):
    for sl in x.material_slots:
        m = sl.material
        if not m or m.name not in G or 'keyhole' in x.name: continue
        if m.name not in new:
            c = m.copy(); c.name = m.name + '_door'; t = c.node_tree; b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED').inputs['Base Color']; src = b.links[0].from_socket
            g = t.nodes.new('ShaderNodeVectorMath'); g.operation = 'SCALE'; g.inputs['Scale'].default_value = G[m.name]; t.links.new(src, g.inputs[0]); t.links.new(g.outputs[0], b); new[m.name] = c
        sl.link = 'OBJECT'; sl.material = new[m.name]
print('DOOR lighter', list(new))
# the ring belongs to the key: child of the shaft, same place, so the key is checked as one piece
s_, b_ = O['S23_key_shaft'], O['S23_key_bow']
if b_.parent != s_: mb = b_.matrix_basis.copy(); b_.parent = s_; b_.matrix_parent_inverse = (s_.matrix_parent_inverse @ s_.matrix_basis).inverted(); b_.matrix_basis = mb
bpy.ops.wm.save_as_mainfile(filepath=out); print('S23_FINAL_OK')

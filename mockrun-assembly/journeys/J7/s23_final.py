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
bpy.ops.wm.save_as_mainfile(filepath=out); print('S23_FINAL_OK')

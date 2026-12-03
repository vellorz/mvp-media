# sth r31c: full-res A/B (S02 f160) still showed 2 small rings at a walking character's feet (leg cards keep 2 % below the foot art);
# opening 2 -> 3 px drops specks up to 6 px. Thin card art is 10+ px at 2K, so outlines of limbs are unchanged.
import bpy, sys
out=sys.argv[sys.argv.index('--')+1]; nt=bpy.context.scene.node_tree; n=0
for nd in nt.nodes:
    if nd.name.startswith('r31_') and nd.name.endswith(('_2','_3')): nd.distance=-3 if nd.name.endswith('_2') else 3; n+=1
print('R31C nodes',n,[ (nd.name,nd.distance) for nd in nt.nodes if nd.name.startswith('r31_')])
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('R31C_SAVED',out)

# r32 (Dec 3, sth5 verifier): the r31c ID-mask OPENING (3 px) erased thin limbs of small/distant characters -> limbs drawn as bead chains (S14 f1430). Opening off; closing raised 4 -> 8 px so whip speckle (S09 f905) fills instead.
import bpy
sc=bpy.context.scene; n=0
for nd in sc.node_tree.nodes:
    if nd.name.startswith('r31_'):
        k=nd.name[-1]; nd.distance={'0':8,'1':-8,'2':0,'3':0}[k]; n+=1
print('R32_NODES',n,[(nd.name,nd.distance) for nd in sc.node_tree.nodes if nd.name.startswith('r31_')])
bpy.ops.wm.save_as_mainfile(filepath='/root/cc/r30/sth6.blend',compress=True)
print('R32_SAVED')

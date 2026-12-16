# Dec 16 cloud: rickfinish_post MODE=night re-run on a nofs-finished blend (rvk7n_night) wraps the finish around inksh_mix and cuts its image
# feed -> blown white frames with only ink lines. Run right after rickfinish_post on the nightx build:  blender -b X.blend -P nightxcomp.py
# nightx compositor repair: rickfinish comp() re-run after nofs wrapped the finish AROUND the ink-shadow mix and cut the image feed.
# Restore N's order: ink_col.001 -> [rkfin finish] -> inksh_mix(image) -> Composite.
import bpy
sc=bpy.context.scene; N=sc.node_tree.nodes; L=sc.node_tree.links
cp=next(n for n in N if n.type=='COMPOSITE'); im=next(n for n in N if n.name.startswith('inksh_mix'))
gl=cp.inputs['Image'].links[0].from_node; assert gl.get('rkfin'), gl.name
cb=next(l.to_node for l in im.outputs[0].links if l.to_node.get('rkfin')); 
src=N['ink_col.001']; print('BEFORE free inputs', [i.name for i in im.inputs if not i.is_linked], 'cb',cb.name,'gl',gl.name)
for l in list(im.outputs[0].links):
    if l.to_node.get('rkfin'): L.new(src.outputs[0], l.to_socket)
assert not im.inputs[1].is_linked
L.new(gl.outputs[0], im.inputs[1]); L.new(im.outputs[0], cp.inputs['Image'])
assert not any(l.to_node.get('rkfin') for l in im.outputs[0].links)
print('COMPFIX_OK')
bpy.ops.wm.save_mainfile()

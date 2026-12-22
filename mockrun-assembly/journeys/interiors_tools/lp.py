import bpy,sys,runpy
src,dst=sys.argv[1:3]
bpy.ops.wm.open_mainfile(filepath=src)
print('had LOC', sum(1 for m in bpy.data.materials if m.use_nodes and 'LOC_f' in m.node_tree.nodes))
runpy.run_path('/tmp/ls/mockrun-sets/lightonchar_pass.py',run_name='__main__')
bpy.ops.wm.save_as_mainfile(filepath=dst)

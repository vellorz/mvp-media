import bpy, os, runpy
F=float(os.environ.get('FST','2.2')); B=int(os.environ.get('FGS','5'))
bpy.data.objects['cam_S08'].data.dof.aperture_fstop=F
n=bpy.context.scene.node_tree.nodes.get('fg_soft'); n.size_x=B; n.size_y=B
runpy.run_path('/root/cc/src/stills_sth.py', run_name='__main__')

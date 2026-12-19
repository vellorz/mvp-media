import bpy, os, sys, runpy
sys.path.insert(0,'/root/cc/src'); import lib as L
F=float(os.environ.get('FST','2.2')); B=int(os.environ.get('FGS','5'))
bpy.data.objects['cam_S08'].data.dof.aperture_fstop=F
n=bpy.context.scene.node_tree.nodes.get('fg_soft'); n.size_x=B; n.size_y=B
m=L.surf('coatcheck','coat_check',(float(os.environ.get('TILE','0.3')),)*2)
for nm in ('S08_fg_coat','S08_fg_hat'): o=bpy.data.objects[nm]; o.data.materials.clear(); o.data.materials.append(m)
runpy.run_path('/root/cc/src/stills_sth.py', run_name='__main__')

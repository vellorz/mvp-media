import sys, math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/drop125')
import bpy, lib as L, propdrop as PD
OUT=sys.argv[sys.argv.index('--')+1]; N=21
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.location=(0,-2.2,0.75); tg.location=(0,0,0.65)
L.box('mouth',(0,0,1.15),(0.3,0.3,0.12),L.flat('bronze',(0.45,0.38,0.32),0.6))
L.box('bowl',(0,0,0.12),(0.35,0.35,0.12),L.flat('toad',(0.3,0.32,0.6),0.9))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06,location=(0,0,1.03)); b=bpy.context.object; b.data.materials.append(L.flat('ball',(0.5,0.28,0.15),0.4))
# Rick #14: 'ball' 33.96 = f0, release +3 f, 'dropped.' 34.24 = f8.4 -> land f11 (+2..+3 f)
fl=PD.prop_drop(b,3,(0,0,1.03),(0,0,0.2),f_land=11); print('LAND',fl)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.15,0.2,0.5,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=3
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=4; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=270; r.resolution_y=480; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'; bpy.ops.render.render(animation=True)

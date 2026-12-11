# blender -b -P walkrig.py -- kind outdir [px] : bean body WALKING on the real rig (lib.walk stride cards), frames 0..15, side-ish camera
import sys,os,math;A=sys.argv[sys.argv.index('--')+1:]; KIND,OUT=A[0],A[1]; PX=int(A[2]) if len(A)>2 else 540
sys.path[:0]=['/root/cc/src']; os.chdir('/root/cc/src')
import bpy, lib as L
N=24; sc=L.init(N); sc.render.engine='CYCLES'; os.makedirs(OUT,exist_ok=True)
co,tg=L.cam('s1',85); co.data.dof.use_dof=False
sys.path.insert(0,'/home/user/r31/costumes16/roles'); import body16
for _k,_b in body16.BODY16.items():
    if _k in L.CI: L.CI[_k]['body']=_b
if os.environ.get('BEAN16','1')=='1': sys.path.insert(0,'/home/user/r31/costumes16/sil'); import bean16; bean16.lib_apply(L)
k0=list(L.CI[KIND]['faces'])[0]
ch=L.char('a',KIND,'s1',(0,0,0),(0,N),face0=k0,walker=True)
L.walk(ch,0,N,(-0.6,0,0),(0.6,0,0))
L.finish(ch,blink_every=10**6)
co.location=(0.0,-5.6,1.0); tg.location=(0,0,0.92)
fl=bpy.data.meshes.new('fl'); import bmesh; bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=6); bm.to_mesh(fl)
fo=bpy.data.objects.new('floor',fl); sc.collection.objects.link(fo); m=bpy.data.materials.new('flm'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.55,0.45,0.32,1); fl.materials.append(m)
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.55,0.68,0.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.8
ld=bpy.data.lights.new('key','SUN'); ld.energy=3.0; lo=bpy.data.objects.new('key',ld); sc.collection.objects.link(lo); lo.rotation_euler=(math.radians(50),0,math.radians(-35))
sc.view_settings.view_transform='Standard'; sc.camera=co; r=sc.render; sc.cycles.samples=16; sc.cycles.use_denoising=False; r.resolution_x=PX; r.resolution_y=int(PX*1.25)
for f in [int(x) for x in os.environ.get('FR','2,6,10,14').split(',')]:
    sc.frame_set(f); r.filepath=f'{OUT}/{KIND}__walk{f:02d}.png'; bpy.ops.render.render(write_still=True)
print('WALK_OK')

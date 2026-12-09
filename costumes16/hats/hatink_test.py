import bpy, sys, os, math
sys.path.insert(0,'/home/user/mm/costumes16/hats'); import hatink_layer, hats_caps
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; D=0.4
def emis(n,c):
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
setc=bpy.data.collections.new('SET'); sc.collection.children.link(setc)
bpy.ops.mesh.primitive_circle_add(vertices=96,radius=D/2,fill_type='NGON',rotation=(math.pi/2,0,0)); hd=bpy.context.object; hd.data.materials.append(emis('sk',(0.9,0.88,0.86)))
bpy.ops.mesh.primitive_plane_add(size=0.12,location=(0.10,-0.35,0.17),rotation=(math.pi/2,0,0)); occ=bpy.context.object; occ.data.materials.append(emis('occ',(0.8,0.2,0.1)))
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=int(os.environ.get('SUB','6')),radius=3,location=(0,6,0))
for o in list(sc.collection.objects):
    sc.collection.objects.unlink(o); setc.objects.link(o)
hat=hats_caps.police('hat',D); hat.location=(0,-0.02,D/2-0.32*D); hat.rotation_euler=(math.radians(6),0,math.radians(32))
hc=bpy.data.collections.new('HATS'); sc.collection.children.link(hc)
for o in [hat]+list(hat.children_recursive):
    for c in list(o.users_collection): c.objects.unlink(o)
    hc.objects.link(o)
cam_d=bpy.data.cameras.new('c'); cam_d.lens=85; cam=bpy.data.objects.new('cam',cam_d); sc.collection.objects.link(cam)
el=math.radians(8); cam.location=(0,-2.05*math.cos(el),0.13+2.05*math.sin(el)); cam.rotation_euler=(math.pi/2-el,0,0); sc.camera=cam
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.55,0.7,0.9,1)
sd=bpy.data.lights.new('sun','SUN'); sd.energy=3; s=bpy.data.objects.new('sun',sd); sc.collection.objects.link(s); s.rotation_euler=(math.radians(50),0,math.radians(-55))
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=32; r.resolution_x=400; r.resolution_y=380; sc.view_settings.view_transform='Standard'
cam_d.sensor_width=36*0.95
hatink_layer.setup(sc,hc,7,px=float(os.environ.get('PX','4')),silhouette=os.environ.get('SIL','1')=='1')
r.filepath=os.environ.get('OUT','/home/user/c16/fsmem/t2.png'); bpy.ops.render.render(write_still=True)

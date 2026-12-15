"""blender -b -P lookdev.py -- in.gltf out.exr [RES=720x1280 SPP=32 YAW=35 TOD=day]
Standard Rick look-dev: sun key from screen-left (Rick 58% side key), soft sky fill, Standard view
+ Medium High Contrast (as pilot blends). Asset framed to ~62% of frame height. Writes multilayer EXR
(Combined, IndexMA, Normal) and a JPG beside it."""
import bpy,sys,math,mathutils,os
a=sys.argv[sys.argv.index('--')+1:]; src,out=a[0],a[1]
kv=dict(x.split('=',1) for x in a[2:])
W,H=map(int,kv.get('RES','720x1280').split('x')); SPP=int(kv.get('SPP','32')); YAW=float(kv.get('YAW','35'))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
if src.endswith('.blend'):
    with bpy.data.libraries.load(src) as (fr,to): to.collections=[c for c in fr.collections if c.startswith('ALIB_')]
    for c in to.collections: sc.collection.children.link(c)
    bpy.context.view_layer.update()
else:
    bpy.ops.import_scene.gltf(filepath=src)
objs=[o for o in sc.objects if o.type=='MESH']
if kv.get('NOSPEC')=='1' or 'ROUGH' in kv:   # gloss probes: NOSPEC=1 kills specular (diffuse-only baseline); ROUGH=x floors roughness
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        for nd in m.node_tree.nodes:
            if nd.type!='BSDF_PRINCIPLED': continue
            if kv.get('NOSPEC')=='1': nd.inputs['Specular IOR Level'].default_value=0; nd.inputs['Coat Weight'].default_value=0; nd.inputs['Metallic'].default_value=0
            if 'ROUGH' in kv:
                ri=nd.inputs['Roughness']
                for l in list(ri.links): m.node_tree.links.remove(l)
                ri.default_value=float(kv['ROUGH'])
for i,m in enumerate(bpy.data.materials): m.pass_index=i+1
mn=mathutils.Vector((1e9,)*3); mx=-mn
for o in objs:
    for c in o.bound_box:
        w=o.matrix_world@mathutils.Vector(c); mn=mathutils.Vector(map(min,mn,w)); mx=mathutils.Vector(map(max,mx,w))
ctr=(mn+mx)/2; size=mx-mn; h=max(size.z,0.05); rad=max(size.x,size.y,size.z)*0.5
# ground
bpy.ops.mesh.primitive_plane_add(size=200,location=(ctr.x,ctr.y,mn.z)); g=sc.objects[-1] if False else bpy.context.active_object
gm=bpy.data.materials.new('ld_ground'); gm.use_nodes=True; gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.18,.17,.15,1); gm.pass_index=0; g.data.materials.append(gm)
# camera
cam=bpy.data.cameras.new('c'); cam.lens=35; co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co
vfov=2*math.atan(cam.sensor_width/2/cam.lens)  # sensor fit auto -> width is larger dim = height in portrait
dist=(max(h, size.x*H/W*0.9)/0.62)/2/math.tan(vfov/2)
yaw=math.radians(YAW); pit=math.radians(12)
d=mathutils.Vector((math.sin(yaw)*math.cos(pit),-math.cos(yaw)*math.cos(pit),math.sin(pit)))
co.location=ctr+d*dist; co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
# lights: sun from camera-left, 40 deg up
sun=bpy.data.lights.new('sun','SUN'); sun.energy=float(kv.get('SUNE','4.0')); sun.angle=math.radians(2); sun.color=(1,.95,.88)
so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so)
az=yaw-math.radians(70)
sd=mathutils.Vector((math.sin(az)*math.cos(math.radians(40)),-math.cos(az)*math.cos(math.radians(40)),math.sin(math.radians(40))))
so.rotation_euler=(-sd).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']
bg.inputs[0].default_value=(.45,.62,.95,1); bg.inputs[1].default_value=float(kv.get('SKYE','0.5'))
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.device='CPU'
r.resolution_x=W; r.resolution_y=H; r.film_transparent=False
sc.view_settings.view_transform='Standard'; sc.view_settings.look='Medium High Contrast'
vl=sc.view_layers[0]; vl.use_pass_material_index=True; vl.use_pass_normal=True
r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='32'
r.filepath=out; bpy.ops.render.render(write_still=True)
r.image_settings.file_format='PNG'; r.image_settings.color_depth='8'; r.image_settings.color_mode='RGB'
bpy.data.images['Render Result'].save_render(out[:-4]+'.png',scene=sc)
open(out+'.sun','w').write(' '.join(map(str,sd))+'\n'+' '.join(f'{m.pass_index}:{m.name}' for m in bpy.data.materials))

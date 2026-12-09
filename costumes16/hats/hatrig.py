"""C16 hat test rig (costume thread, Dec 7 2026). Blender 4.2, Cycles CPU.
blender -b --python hatrig.py -- <module> <hatfn> <out.png> [view=front|q|tilt] [seat=fitted|perched]
A Rick head = flat cream disc card (D=0.40 m) with dark ink ring; the hat object's origin = band bottom centre (hat3d convention).
Seat (G130): fitted band bottom 0.32 D under the head top; perched 0.07 D. Light from screen-LEFT (C16 shade study, Rick 86 %).
Camera 85 mm, ~8 deg above (Rick's hats show their top/brim plane slightly)."""
import bpy, sys, math, os, importlib
A=sys.argv[sys.argv.index('--')+1:]; MOD,FN,OUT=A[0],A[1],A[2]; VIEW=A[3] if len(A)>3 else 'front'; SEAT=A[4] if len(A)>4 else 'fitted'
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
D=0.40; INK=(0.038**2.2*0+0.0189,0.0080,0.0123)   # Rick ink (38,22,30) linear
def emis(name,rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission')
    e.inputs['Color'].default_value=(*rgb,1); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
# head disc + ink ring (card faces -Y = camera)
bpy.ops.mesh.primitive_circle_add(vertices=128,radius=D/2,fill_type='NGON',location=(0,0,0),rotation=(math.pi/2,0,0)); hd=bpy.context.object
hd.data.materials.append(emis('skin',(0.93,0.90,0.88)))
bpy.ops.mesh.primitive_circle_add(vertices=128,radius=D/2*1.065,fill_type='NGON',location=(0,0.002,0),rotation=(math.pi/2,0,0)); rg=bpy.context.object
rg.data.materials.append(emis('ink',INK))
# simple face marks so the seat reads against brows/eyes (Rick eye line ~0.43 HH from the top, brows ~0.30)
for x in (-0.09*D/0.4*0.4,0.09*D/0.4*0.4):
    bpy.ops.mesh.primitive_circle_add(vertices=24,radius=0.018,fill_type='NGON',location=(x,-0.002,D/2-0.43*D),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(emis('ink2',INK))
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x,-0.002,D/2-0.30*D),rotation=(math.pi/2,0,0)); b=bpy.context.object; b.scale=(0.05,0.008,1); b.data.materials.append(emis('ink3',INK))
if VIEW=='q' and 'HATLOOK' not in os.environ: os.environ['HATLOOK']='1'   # head-locked hats read the look side from HATLOOK
M=importlib.import_module(MOD); hat=getattr(M,FN)('hat',D)
HEADLOCK=bool(hat.get('headlock'))   # rule 605: head cards stay front, so head-locked hats never take the body yaw
INKW=float(os.environ.get('HATINK','0.024'))   # Rick hat outline ~0.025-0.03 D (G54 line head .031 HW); hat3d_base used 0.007 D (invisible at 1080)
for o_ in [hat]+list(hat.children):
    for m_ in o_.modifiers:
        if m_.type=='SOLIDIFY' and m_.name=='ink': m_.thickness=INKW*D; m_.show_render=os.environ.get('HATHULL')=='1'; m_.show_viewport=m_.show_render
_im=bpy.data.materials.get('hat_ink')
if False:   # emission on back faces of the flipped hull (the original wiring showed no outline in 4.2)
    nt=_im.node_tree; mx=[n for n in nt.nodes if n.type=='MIX_SHADER'][0]; em=[n for n in nt.nodes if n.type=='EMISSION'][0]; tr=[n for n in nt.nodes if n.type=='BSDF_TRANSPARENT'][0]
    for l in list(mx.inputs[1].links)+list(mx.inputs[2].links): nt.links.remove(l)
    nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); em.inputs['Color'].default_value=(*INK,1)
drop={'fitted':0.32,'perched':0.07}.get(SEAT,float(SEAT) if SEAT.replace('.','').isdigit() else 0.32)
hat.location=(0,-0.02,D/2-drop*D)
if HEADLOCK and VIEW in ('q','tilt'): hat.location.x+=hat.get('lookdx',0.0); hat.rotation_euler=(0,0,math.radians(hat.get('lookyaw',0.0)))
elif VIEW=='q': hat.rotation_euler=(math.radians(6),0,math.radians(32))
if VIEW=='tilt' and not HEADLOCK: hat.rotation_euler=(math.radians(8),math.radians(-12),math.radians(15))
if VIEW=='back': hat.rotation_euler=(0,0,math.radians(180))
cam_d=bpy.data.cameras.new('c'); cam_d.lens=85; cam=bpy.data.objects.new('cam',cam_d); sc.collection.objects.link(cam)
dist=2.05; el=math.radians(8); cam.location=(0,-dist*math.cos(el),0.13+dist*math.sin(el)); cam.rotation_euler=(math.pi/2-el,0,0); sc.camera=cam
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(0.55,0.70,0.90,1); bg.inputs['Strength'].default_value=0.7
sd=bpy.data.lights.new('sun','SUN'); sd.energy=3.2; sd.angle=math.radians(12); s=bpy.data.objects.new('sun',sd); sc.collection.objects.link(s)
s.rotation_euler=(math.radians(50),math.radians(0),math.radians(-55))   # from camera-left, above
fd=bpy.data.lights.new('fill','AREA'); fd.energy=40; fd.size=2; f=bpy.data.objects.new('fill',fd); sc.collection.objects.link(f); f.location=(1.5,-1.5,0.6); f.rotation_euler=(math.radians(70),0,math.radians(45))
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=32; sc.cycles.device='CPU'; sc.cycles.use_denoising=True
r.resolution_x=400; r.resolution_y=380; sc.view_settings.view_transform='Standard'; r.film_transparent=False
cam_d.sensor_fit='HORIZONTAL'; cam_d.sensor_width=36*0.95
# C16 ink = Freestyle on the hat collection only (the hat3d inverted hull failed on mixed-normal lathes): silhouette + border + crease,
# thickness = Rick's hat outline ~0.026 D in px at this framing, plum-black (38,22,30)
hc=bpy.data.collections.new('HATS'); sc.collection.children.link(hc)
for o_ in [hat]+list(hat.children_recursive):
    for c_ in list(o_.users_collection): c_.objects.unlink(o_)
    hc.objects.link(o_)
r.use_freestyle=True; r.line_thickness_mode='ABSOLUTE'
vl=sc.view_layers[0]; fs=vl.freestyle_settings; fs.crease_angle=math.radians(float(os.environ.get('HATCREASE','120')))
for ls_ in list(fs.linesets): fs.linesets.remove(ls_)
ls=fs.linesets.new('hat'); ls.select_by_collection=True; ls.collection=hc; ls.select_by_visibility=True
ls.select_silhouette=True; ls.select_border=True; ls.select_crease=True
lsty=ls.linestyle; lsty.color=INK; lsty.thickness=float(os.environ.get('HATPX','0'))or 0.026*D/(0.8/400*2.05/2.05); lsty.thickness_position='CENTER'
r.filepath=OUT; r.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)

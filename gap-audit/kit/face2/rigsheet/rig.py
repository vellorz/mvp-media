# blender -b -P rig.py -- kind keys(comma, with @ang) outdir [px]
# one real-rig character (lib.char: body card, both arm cards, head pivot + face2 face card, ground blob) lit like the builds;
# one frame per face key, rendered as a stills strip
import sys,os,math;A=sys.argv[sys.argv.index('--')+1:]; KIND,KEYS,OUT=A[0],A[1].split(','),A[2]; PX=int(A[3]) if len(A)>3 else 540
sys.path[:0]=['/root/cc/src']; os.chdir('/root/cc/src')
import bpy, lib as L
sc=L.init(len(KEYS)); sc.render.engine='CYCLES'; os.makedirs(OUT,exist_ok=True)
_F0=L.CI[KIND]['faces']; L.CI[KIND]['faces']={k:_F0.get(k,_F0.get('neutral@'+k.split('@')[1],list(_F0.values())[0])) for k in KEYS}
co,tg=L.cam('s1',85); co.location=(0,-3.4,1.42); tg.location=(0,0,1.12); co.data.dof.use_dof=False
if os.environ.get('RIGFULL')=='1': co.location=(0,-5.6,1.0); tg.location=(0,0,0.92)
if os.environ.get('RIGDOF'): co.data.dof.use_dof=True; co.data.dof.focus_object=tg; co.data.dof.aperture_fstop=float(os.environ['RIGDOF']); tg.location=(0,-0.6,0.92)   # focus 0.6 m in front: the card is soft
sys.path.insert(0,'/home/user/r31/costumes16/roles'); import body16
for _k,_b in body16.BODY16.items():
    if _k in L.CI: L.CI[_k]['body']=_b
if os.environ.get('BEAN16','1')=='1': sys.path.insert(0,'/home/user/r31/costumes16/sil'); import bean16; bean16.lib_apply(L)
if os.environ.get('RIGARM2')=='1': L.ARM2=True
ch=L.char('a',KIND,'s1',(0,0,0),(0,len(KEYS)),face0=KEYS[0])
for i,k in enumerate(KEYS): L.face(ch,i,k)
if os.environ.get('RIGMIR')=='1':
    for _o in bpy.data.objects:
        if _o.name.startswith('a_body'): _o.scale[0]*=-1   # mirrored torso card (pilot right-facing roots show it at world scale -1)   # whole-character mirror like the pilot's right-facing roots
L.finish(ch,blink_every=10**6)
sc.view_layers[0].use_pass_object_index=True
if os.environ.get('HAT3D')=='1': sys.path.insert(0,'/home/user/r31/costumes16/hats'); import hat3d_rick; hat3d_rick.post(None)
fl=bpy.data.meshes.new('fl'); import bmesh; bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=6); bm.to_mesh(fl)
fo=bpy.data.objects.new('floor',fl); sc.collection.objects.link(fo); m=bpy.data.materials.new('flm'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.55,0.45,0.32,1); fl.materials.append(m)
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.55,0.68,0.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.8
ld=bpy.data.lights.new('key','SUN'); ld.energy=3.0; lo=bpy.data.objects.new('key',ld); sc.collection.objects.link(lo); lo.rotation_euler=(math.radians(50),0,math.radians(-35))
if os.environ.get('INKSH'):   # inkshadow test: char cards index 7, legs 9, then the shadow-side ring
    for o in bpy.data.objects:
        if o.type in ('MESH','CURVE') and o.name.startswith('a_'): o.pass_index = 9 if ('blegs' in o.name or o.type=='CURVE') else 7
    sys.path.insert(0,'/home/user/r31/gap-audit/kit/face2/ink'); import inkshadow; inkshadow.apply(sc, px=float(os.environ['INKSH']), sign=int(os.environ.get('INKSIGN','1')))
if os.environ.get('MITT16'): sys.path.insert(0,'/home/user/r31/costumes16/arms'); import mitt16; mitt16.apply()
if os.environ.get('INKHEAD'): sys.path.insert(0,'/home/user/r31/gap-audit/kit/face2/ink'); import inkhead; inkhead.apply(sc, float(os.environ['INKHEAD']))
if os.environ.get('BODYPASS'): sys.path.insert(0,'/home/user/r31/costumes16/shade'); import bodypass; bodypass.apply()
if os.environ.get('SKINPASS'): sys.path.insert(0,'/home/user/r31/gap-audit/kit/face2/skin'); import skinpass; skinpass.apply()
if os.environ.get('RIGKEY')=='1':   # flat neutral-grey world, no floor: for cut-out character cards (PIL keys the green out)
    bpy.data.objects.remove(fo); w.node_tree.nodes['Background'].inputs[0].default_value=(0.5,0.5,0.5,1)   # neutral grey: a green key world tinted hats/skin
    for _o in [o for o in bpy.data.objects if any(t in o.name.lower() for t in ('blob','gshadow','_sh'))]: bpy.data.objects.remove(_o)
sc.view_settings.view_transform=os.environ.get('RIGVT','Standard'); sc.camera=co; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=False; r.resolution_x=PX; r.resolution_y=int(PX*1.25); r.film_transparent=False
for i,k in enumerate(KEYS):
    sc.frame_set(i); r.filepath=f'{OUT}/{KIND}__{k}.png'; bpy.ops.render.render(write_still=True)
print('RIG_OK',len(KEYS))

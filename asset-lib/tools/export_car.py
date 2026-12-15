import bpy,sys,os,json
a=sys.argv[sys.argv.index('--')+1:]; src,cid,outroot=a[:3]; force=a[3] if len(a)>3 and '=' not in a[3] else None
searchroot=os.path.dirname(os.path.dirname(src))
bpy.ops.wm.read_factory_settings(use_empty=True)
if src.lower().endswith('.fbx'): bpy.ops.import_scene.fbx(filepath=src)
else: bpy.ops.import_scene.gltf(filepath=src)
if 'FIXFBX=1' in a:   # Y-up Unity-style FBX: importer put -90deg on every node (compounds down the hierarchy) -> only roots get +90 X
    import math
    for o in bpy.data.objects:
        o.rotation_mode='XYZ'; o.rotation_euler=(math.radians(90) if o.parent is None else 0,0,0)
bpy.context.view_layer.update()
for o in [o for o in bpy.data.objects if o.type=='MESH' and o.parent is not None]:
    mw=o.matrix_world.copy(); o.parent=None; o.matrix_world=mw
for o in list(bpy.data.objects):
    if o.type not in ('MESH',): bpy.data.objects.remove(o)
kv=dict(x.split('=',1) for x in a if x.startswith(('ROTX=','LEN=')))
if kv:
    import mathutils,math
    Rx=mathutils.Matrix.Rotation(math.radians(float(kv.get('ROTX','0'))),4,'X')
    objs=[o for o in bpy.data.objects if o.type=='MESH']
    for o in objs:
        mw=o.matrix_world.copy(); o.parent=None; o.matrix_world=Rx@mw
    bpy.context.view_layer.update()
    mn=mathutils.Vector((1e9,)*3); mx=-mn
    for o in objs:
        for c in o.bound_box:
            w=o.matrix_world@mathutils.Vector(c); mn=mathutils.Vector(map(min,mn,w)); mx=mathutils.Vector(map(max,mx,w))
    s=float(kv['LEN'])/max(mx.y-mn.y,1e-6) if 'LEN' in kv else 1.0
    S=mathutils.Matrix.Scale(s,4)
    for o in objs: o.matrix_world=S@o.matrix_world
    bpy.context.view_layer.update()
    print('ORIENT dims',tuple(mx-mn),'scale',s)
d=os.path.join(outroot,cid+'_1k'); os.makedirs(d,exist_ok=True)
# relink missing textures by basename search under the pack folder
idx={}
for r,ds,fs in os.walk(searchroot):
    for fn in fs: idx.setdefault(fn.lower(),os.path.join(r,fn))
for im in bpy.data.images:
    p=bpy.path.abspath(im.filepath)
    if im.filepath and not os.path.exists(p):
        q=idx.get(os.path.basename(p).lower())
        if q: im.filepath=q; im.reload()
if force:
    fi=bpy.data.images.load(idx[force.lower()])
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b=m.node_tree.nodes.get('Principled BSDF')
        if b is None or b.inputs['Base Color'].is_linked: continue
        t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=fi; m.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
for im in bpy.data.images:
    try:
        w,h=im.size
        if max(w,h)>2048: s=2048/max(w,h); im.scale(int(w*s),int(h*s))
    except Exception as e: print('scale fail',im.name,e)
for m in bpy.data.materials: m.name=m.name.strip().replace(' ','_')   # lookdev .sun name list is whitespace-split
mats={}
for o in bpy.data.objects:
    for s in o.material_slots:
        if s.material: mats.setdefault(s.material.name,0); mats[s.material.name]+=len(o.data.polygons)
info=[]
for m in bpy.data.materials:
    tex=[n.image.name for n in (m.node_tree.nodes if m.use_nodes else []) if n.type=='TEX_IMAGE' and n.image]
    bc=tuple(round(x,2) for x in m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value) if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes else None
    info.append(dict(name=m.name,tris=mats.get(m.name),tex=tex,base=bc))
open(os.path.join(d,'matinfo.json'),'w').write(json.dumps(info))
bpy.ops.export_scene.gltf(filepath=os.path.join(d,cid+'_1k.gltf'),export_format='GLTF_SEPARATE',export_texture_dir='textures',export_image_format='AUTO',use_selection=False,export_apply=True)
print('EXPORTED',cid)


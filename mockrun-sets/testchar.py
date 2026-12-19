"""testchar: drop a C-kit test character (monk face2 card + btop + legs) into a set blend for rule 723 tests.
blender -b SET.blend -P testchar.py -- OUT.blend KIT_DIR [x y yaw_deg cam_from(x,y,z) cam_at(x,y,z) lens]
Cards are Principled (base = emission = card PNG, emission 0.88, alpha) like rvk7; _SHW shadow twins (holdout-free,
camera-invisible) cast the card shadow; lightlink.apply() hooks the set's _CHR twins. Shot 'T' = frames 1-10, cam_T."""
import bpy, sys, os, math, json, mathutils
sys.path.insert(0, os.path.dirname(os.path.abspath(globals().get('__file__', '/home/user/mvp-media/mockrun-sets/x'))))
import lightlink
a = sys.argv[sys.argv.index('--') + 1:]
out, kit = a[0], a[1]
x, y, yaw = (float(a[2]), float(a[3]), float(a[4])) if len(a) > 4 else (-0.9, 1.0, 0.0)
cf = tuple(map(float, a[5].split(','))) if len(a) > 5 else (0.0, -1.6, 1.0)
ct = tuple(map(float, a[6].split(','))) if len(a) > 6 else (x, y, 0.75)
lens = float(a[7]) if len(a) > 7 else 35
sc = bpy.context.scene
col = bpy.data.collections.new('CHR_T'); sc.collection.children.link(col)
shc = bpy.data.collections.new('SHC_T'); sc.collection.children.link(shc)
root = bpy.data.objects.new('T_monk', None); col.objects.link(root); root.location = (x, y, 0); root.rotation_euler.z = math.radians(yaw)

def mat(png):
    m = bpy.data.materials.new('T_' + os.path.basename(png)); m.use_nodes = True; m.blend_method = 'HASHED'
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(png); t.interpolation = 'Closest' if False else 'Linear'
    nt.links.new(t.outputs['Color'], p.inputs['Base Color']); nt.links.new(t.outputs['Color'], p.inputs['Emission Color'])
    nt.links.new(t.outputs['Alpha'], p.inputs['Alpha']); p.inputs['Emission Strength'].default_value = 0.88
    p.inputs['Roughness'].default_value = 1.0
    return m

def card(name, png, w, zc, dy=0.0):
    img = bpy.data.images.load(png, check_existing=True); ar = img.size[1] / max(img.size[0], 1)
    h = w * ar
    me = bpy.data.meshes.new(name)
    v = [(-w / 2, 0, zc - h / 2), (w / 2, 0, zc - h / 2), (w / 2, 0, zc + h / 2), (-w / 2, 0, zc + h / 2)]
    me.from_pydata(v, [], [(0, 1, 2, 3)]); me.uv_layers.new(); uv = me.uv_layers[0].data
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv[i].uv = c
    me.polygons[0].normal  # facing -Y after winding check below
    if me.polygons[0].normal.y > 0: me.flip_normals()
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.parent = root; o.location.y = dy
    o.data.materials.append(mat(png))
    s = o.copy(); s.data = o.data; s.name = name + '_SHW'; shc.objects.link(s); s.parent = root
    s.visible_camera = False; s.visible_diffuse = s.visible_glossy = s.visible_transmission = s.visible_volume_scatter = False
    o.visible_shadow = False
    return o, s

f = os.path.join(kit, 'face2cards', 'monk_h_neutral@F.png'); b = os.path.join(kit, 'bodycards')
cast, tw = [], []
for nm, png, w, zc, dy in (('T_monk_blegs', os.path.join(b, 'monk_blegs.png'), 0.8, 0.50, 0.0),
                           ('T_monk_btop', os.path.join(b, 'monk_btop_y-015.png') if not os.path.exists(os.path.join(b, 'monk_btop.png')) else os.path.join(b, 'monk_btop.png'), 0.8, 0.50, -0.01),
                           ('T_monk_d_neutral', f, 0.405, 1.03, -0.02)):
    o, s = card(nm, png, w, zc, dy); cast.append(o); tw.append(s)
cam = bpy.data.objects.new('cam_T', bpy.data.cameras.new('cam_T')); sc.collection.objects.link(cam)
cam.location = cf; cam.data.lens = lens
d = mathutils.Vector(ct) - mathutils.Vector(cf); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam; sc['shots'] = json.dumps({'T': [1, 10]}); sc.frame_start, sc.frame_end = 1, 10
lightlink.apply(cast, tw)
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('TESTCHAR_OK', out, flush=True)

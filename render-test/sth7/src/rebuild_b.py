# ===== sth7 part B: JOIN DEVICES (rule 474 clarified: no blanket scene shift). Each join is a hidden cut inside a device that fills the frame. =====
# self-contained (also run by r40/patch_dev.py on a built blend): own card mesh + emissive device material
import bpy, math, json
from mathutils import Vector, Quaternion as _Q, Matrix as _M
sc = bpy.context.scene
TXD = '/root/cc/tex/'
def _camq(n, f):
    sc.frame_set(f); m_ = bpy.data.objects['cam_' + n].matrix_world; return m_.translation.copy(), m_.to_quaternion()
_DM = {}
def devmat(img, strength=1.3, soft=False):
    k = (img, strength, soft)
    if k in _DM: return _DM[k]
    m = bpy.data.materials.new(f'dev_{img}_{strength}'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.clear(); Lk = nt.links.new
    it = N.new('ShaderNodeTexImage'); it.image = bpy.data.images.load(TXD + img + '.png', check_existing=True)
    em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = strength; Lk(it.outputs['Color'], em.inputs['Color'])
    tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    if soft: Lk(it.outputs['Alpha'], mx.inputs['Fac'])
    else:
        gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.5; Lk(it.outputs['Alpha'], gt.inputs[0]); Lk(gt.outputs[0], mx.inputs['Fac'])
    Lk(tr.outputs[0], mx.inputs[1]); Lk(em.outputs[0], mx.inputs[2]); out = N.new('ShaderNodeOutputMaterial'); Lk(mx.outputs[0], out.inputs['Surface'])
    _DM[k] = m; return m
def _vis(o, a, b):
    o.hide_render = True; o.keyframe_insert('hide_render', frame=-1); o.hide_render = False; o.keyframe_insert('hide_render', frame=a)
    o.hide_render = True; o.keyframe_insert('hide_render', frame=b + 1)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'hide_render':
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
DEVLOG = []
def dev(name, img, shot, keys, strength=1.3, soft=False, emit=None, fx=None):
    """camera-relative world card; keys [(f, dist, dx, dz, size)] in the shot camera's space at frame f"""
    me = bpy.data.meshes.new(name); me.from_pydata([(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='UVMap')
    for i, co in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = co
    me.materials.append(devmat(img, strength, soft)); o = bpy.data.objects.new(name, me); bpy.data.collections['CHR_' + shot].objects.link(o)
    o['noink'] = 1; o['device'] = 1; o.visible_shadow = False; o.pass_index = 0; o.rotation_mode = 'QUATERNION'; o.cycles.use_motion_blur = False
    for f, d_, dx, dz, sz in keys:
        p_, q_ = _camq(shot, f); o.location = p_ + q_ @ Vector((dx, dz, -d_)); o.rotation_quaternion = q_ @ _Q((1, 0, 0), -math.pi / 2)
        o.scale = (sz, sz, sz)
        for dp in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(dp, frame=f)
    _vis(o, keys[0][0], keys[-1][0]); DEVLOG.append((shot, name, img, keys[0][0], keys[-1][0])); return o
def puffs(tag, shot, f0, f1, inward=True, img='fx_puff'):
    """a cluster of cartoon puffs that grows over the lens (inward) or opens away from it (outward); full cover only the middle 2-3 frames"""
    offs = [(-0.25, -0.15, 0), (0.22, -0.05, 2), (0.0, 0.2, 1), (-0.1, 0.05, 3), (0.28, 0.25, 1)]
    for i, (dx, dz, lag) in enumerate(offs):
        if inward: ks = [(f0 + lag, 0.9, dx * 2.2, dz * 2.2, 0.15), (f1 - 2, 0.45, dx, dz, 0.75), (f1, 0.35, dx * 0.6, dz * 0.6, 1.0)]
        else: ks = [(f0, 0.35, dx * 0.6, dz * 0.6, 1.0), (f0 + 2, 0.45, dx, dz, 0.75), (f1 - lag, 0.9, dx * 2.6, dz * 2.6, 0.12)]
        dev(f'{tag}_{i}', img, shot, ks, strength=1.25)
# J1 S01->S02 smoke: the fuse puff blooms over the lens, the reading starts out of the same smoke
puffs('J1a', 'S01', 78, 88, True, img='fx_smoke')
puffs('J1b', 'S02', 82, 96, False, img='fx_smoke')
# J2 S02->S03 portrait dive: the camera pushes into the inventor's portrait (P_portrait) and pulls out of his real face in the lab (path keys)
# J3 S03->S04 window pane: push into the lab window's bright blinds; S04 opens flying back through a pane into the parlour
dev('J3b', 'dev_pane', 'S04', [(312, 0.25, 0.0, 0.0, 0.9), (318, 0.1, 0.0, 0.0, 0.9), (322, -0.05, 0.0, 0.0, 0.9)], strength=1.1)
# J4 S04->S05 door light: the parlour door bursts with daylight; S05 steps out of the same light onto the street
dev('J4a', 'dev_flash', 'S04', [(446, 0.3, 0.0, 0.0, 0.03), (452, 0.25, 0.0, 0.0, 0.1), (456, 0.2, 0.0, 0.0, 0.45), (460, 0.18, 0.0, 0.0, 1.2)], strength=6.0, soft=True)   # in front of the door: the door seam blazes open
dev('J4b', 'dev_flash', 'S05', [(454, 0.3, 0.0, 0.0, 1.8), (460, 0.5, 0.0, 0.0, 1.2), (464, 0.6, 0.0, 0.0, 0.35)], strength=6.0, soft=True)
# J5 S05->S06 foreground wipe: a passer-by crosses the lens right-to-left, the aunt's coat continues the wipe in the parlour
dev('J5a', 'dev_wipe', 'S05', [(548, 0.5, 0.9, -0.1, 0.8), (560, 0.5, -0.05, -0.1, 0.8)], strength=0.9)
dev('J5b', 'dev_wipe', 'S06', [(556, 0.5, 0.05, -0.1, 0.8), (568, 0.5, -1.0, -0.1, 0.8)], strength=0.9)
# J6 S06->S07 dust: the will lands in the bin with a dust puff over the lens; the sprint starts out of street dust
puffs('J6a', 'S06', 636, 646, True, img='fx_smoke')
puffs('J6b', 'S07', 640, 652, False, img='fx_smoke')
# J7 S07->S08 door pass: the camera flies into the bank door; the talks room opens as a door swings away from the lens
dev('J7b', 'dev_door', 'S08', [(770, 0.3, 0.0, 0.0, 1.3), (776, 0.32, 0.5, 0.0, 1.3), (784, 0.4, 1.6, 0.0, 1.3)], strength=0.8)
# J8 S08->S09 whip pan (path keys). J9 S09->S10 rack focus: the jumping money bag fills the lens, S10 racks from the bag to the helper
dev('J9b', 'moneybag', 'S10', [(978, 0.35, -0.12, -0.05, 0.6), (996, 0.4, -0.25, -0.12, 0.6)], strength=0.9)
_c10 = bpy.data.objects['cam_S10'].data; _c10.dof.use_dof = True; _c10.dof.aperture_fstop = 1.6
for f_, d_ in ((978, 0.35), (984, 0.4), (994, 2.4), (1088, 2.4)): _c10.dof.focus_distance = d_; _c10.dof.keyframe_insert('focus_distance', frame=f_)
# J10 S10->S11 paper match: tilt down onto the white scroll; the hall opens tilting up off a white plaque cloth
dev('J10a', 'scroll', 'S10', [(1076, 0.6, 0.0, -0.2, 0.5), (1088, 0.2, 0.0, 0.0, 0.9)], strength=1.0)
dev('J10b', 'scroll', 'S11', [(1082, 0.2, 0.0, 0.0, 0.9), (1090, 0.25, 0.0, -0.25, 0.8), (1098, 0.4, 0.0, -0.8, 0.6)], strength=1.0)
# J11 S11->S12: one continuous move (identical keys across the overlap)
# J12 S12->S13 POP: the POP burst fills the lens; the dove flies off the lens in the parlour
dev('J12a', 'fx_pop', 'S12', [(1280, 0.8, 0.0, 0.0, 0.5), (1286, 0.45, 0.0, 0.0, 1.0)], strength=1.4)
dev('J12f', 'dev_flash', 'S12', [(1285, 0.3, 0.0, 0.0, 0.3), (1290, 0.25, 0.0, 0.0, 1.0), (1294, 0.2, 0.0, 0.0, 1.3)], strength=6.0, soft=True)
dev('J12g', 'dev_flash', 'S13', [(1288, 0.2, 0.0, 0.0, 1.3), (1292, 0.3, 0.0, 0.0, 0.8), (1295, 0.4, 0.0, 0.0, 0.25)], strength=6.0, soft=True)
dev('J12b', 'fx_dove', 'S13', [(1288, 0.3, 0.0, 0.0, 1.2), (1294, 0.7, 0.3, 0.2, 0.8), (1304, 2.2, 1.0, 0.8, 0.6)], strength=1.4)
# J13 S13->S14 stamp: the APPROVED stamp lifts up into the lens; the hall opens as it lifts away off the banner
dev('J13a', 'stamp', 'S13', [(1388, 0.9, 0.0, -0.3, 0.4), (1400, 0.25, 0.0, 0.0, 1.0)], strength=0.9)
dev('J13b', 'stamp', 'S14', [(1394, 0.25, 0.0, 0.0, 1.0), (1402, 0.3, 0.0, 0.3, 1.0), (1410, 0.5, 0.0, 1.2, 0.8)], strength=0.9)
# J14 S14->S15 map dive: the hall's framed map fills the frame, the map table continues it (path keys)
# J15 S15->S16 red match: the PARIS pin head fills the frame; the club opens on the red wax seal of the will
dev('J15b', 'dev_red', 'S16', [(1662, 0.25, 0.0, 0.0, 0.8), (1668, 0.4, 0.0, 0.0, 0.5), (1673, 0.5, 0.0, -0.9, 0.3)], strength=1.0)
# J16 S16->S17 window pane: push into the club window; the winter square opens flying out through a pane
dev('J16b', 'dev_pane', 'S17', [(1770, 0.25, 0.0, 0.0, 1.0), (1776, 0.1, 0.0, 0.0, 1.0), (1780, -0.05, 0.0, 0.0, 1.0)], strength=1.1)
sc['devlog'] = json.dumps(DEVLOG)

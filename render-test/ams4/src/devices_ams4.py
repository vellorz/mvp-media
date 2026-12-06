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
        sz = sz * (30.0 / bpy.data.objects['cam_' + shot].data.lens)   # sth8: same apparent size whatever the shot's lens, so both sides of a cut match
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
# ===== sth8 join devices (rule 474'): each join is hidden inside a device that covers the frame on BOTH sides of the cut with the SAME card
# (owner Dec 4 item 6: no join mismatch, e.g. blinds turning into a pane). joincheck.py renders both sides of every cut and compares them.
def pair(tag, img, sa, sb, fa, fcut, fb, size=1.1, strength=1.0, soft=False, dz_in=0.0, out=(0.0, 0.0)):
    """outgoing card grows from small to frame-filling at the cut; incoming starts identical (same dist/size, camera-relative) and flies off by `out`"""
    dev(tag + 'a', img, sa, [(fa, 0.9, 0.0, dz_in, 0.15), (fcut - 2, 0.3, 0.0, 0.0, size * 0.85), (fcut + 6, 0.25, 0.0, 0.0, size)], strength=strength, soft=soft)
    dev(tag + 'b', img, sb, [(fcut - 6, 0.25, 0.0, 0.0, size), (fcut + 2, 0.25, 0.0, 0.0, size), (fb, 0.32, out[0], out[1], size)], strength=strength, soft=soft)

# ===== ams4 joins (SHOTLIST_V4): 24 joins = 18 devices carried by the story's own objects + 5 continuous flights inside one set + 1 planned hard cut ("Then", 834) =====
# no device twice in a row (527/528); continuous joins (S03>S04, S08>S09, S17>S18, S21>S22, S23>S24) share the camera keys across the cut (velocity continuous, 474)
pair('J1', 'winglow', 'S01', 'S02', 74, 80, 92, size=1.2, strength=0.9, out=(1.6, 0.2))           # the drone flies into his lit schoolroom window
pair('J2', 'book_steamboat', 'S02', 'S03', 148, 156, 168, size=1.1, strength=0.8, out=(0.0, 1.6))   # the drawn steamer comes alive: dive through the page
puffs('J4a', 'S04', 310, 318, True, img='fx_puff'); puffs('J4b', 'S05', 318, 330, False, img='fx_puff')   # funnel smoke thrown at the lens
dev('J5a', 'fx_speed', 'S05', [(440, 0.5, 0.0, 0.0, 0.9), (444, 0.4, 0.0, 0.0, 1.2), (450, 0.4, 0.0, 0.0, 1.2)], strength=1.0)   # he stands and walks off: lateral whip that follows him
dev('J5b', 'fx_speed', 'S06', [(438, 0.4, 0.0, 0.0, 1.2), (444, 0.4, 0.0, 0.0, 1.2), (450, 0.5, 0.0, 0.0, 0.9)], strength=1.0)
pair('J6', 'winglow', 'S06', 'S07', 490, 496, 508, size=1.2, strength=0.9, out=(-1.4, 0.3))       # through the school door
pair('J7', 'book_steamboat', 'S07', 'S08', 587, 595, 607, size=1.1, strength=0.8, out=(0.0, -1.6))  # into the open book's coloured page
pair('J9', 'flags', 'S09', 'S10', 752, 760, 772, size=1.3, strength=0.8, out=(1.6, 0.0))           # the camera rises to the flags; they carry across
# J10 S10>S11 "Then" (834): the one planned hard cut
pair('J11', 'sky_nightA', 'S11', 'S12', 890, 898, 910, size=1.25, strength=0.8, out=(0.0, 1.6))     # through the night window over the rooftops
puffs('J12a', 'S12', 964, 972, True, img='fx_soot'); puffs('J12b', 'S13', 966, 980, False, img='fx_soot')   # down the flue in a soot cloud
pair('J13', 'winglow', 'S13', 'S14', 1033, 1041, 1053, size=1.2, strength=0.9, out=(-1.5, 0.2))    # out through the window to the snowy street
pair('J14', 'book_cover', 'S14', 'S15', 1109, 1117, 1129, size=1.1, strength=0.8, out=(1.4, 0.6))   # the book handed at the lens
puffs('J15a', 'S15', 1175, 1183, True, img='fx_notes'); puffs('J15b', 'S16', 1183, 1195, False, img='fx_notes')   # the notes float out of the window
dev('J16a', 'fx_speed', 'S16', [(1230, 0.5, 0.0, 0.0, 0.9), (1234, 0.4, 0.0, 0.0, 1.2), (1240, 0.4, 0.0, 0.0, 1.2)], strength=1.0)   # 4 f lateral whip back to 1850
dev('J16b', 'fx_speed', 'S17', [(1228, 0.4, 0.0, 0.0, 1.2), (1234, 0.4, 0.0, 0.0, 1.2), (1240, 0.5, 0.0, 0.0, 0.9)], strength=1.0)
pair('J18', 'dev_watch', 'S18', 'S19', 1354, 1362, 1374, size=1.1, strength=0.8, out=(0.0, 1.5))   # the pocket-watch face fills the frame
puffs('J19a', 'S19', 1428, 1436, True, img='fx_dust'); puffs('J19b', 'S20', 1436, 1448, False, img='fx_dust')   # debris at the lens
puffs('J20a', 'S20', 1480, 1488, True, img='fx_steam'); puffs('J20b', 'S21', 1488, 1500, False, img='fx_steam')   # the whistle steam wipes the frame
pair('J22', 'cal4', 'S22', 'S23', 1637, 1645, 1657, size=1.1, strength=0.8, out=(0.0, 0.0))        # a kid's paper calendar on the wall
pair('J24', 'sky_nightA', 'S24', 'S25', 1790, 1798, 1810, size=1.25, strength=0.8, out=(1.6, 0.0))  # out of the window, along the canal to the bookshop
sc['devlog'] = json.dumps(DEVLOG)

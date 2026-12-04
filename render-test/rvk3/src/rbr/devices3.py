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

# ===== rvk3 joins (27 scenes, rule 532): hard cuts on words (11) and 15 devices, each carried by the story's own objects; no device twice in a row (527/528) =====
# J1 S01->S02 "kid" (58): hard cut from the aerial to street level
pair('J2', 'win_night', 'S02', 'S03', 118, 126, 136, size=1.2, strength=0.9, out=(1.8, 0.0))   # push through the toy-window glass
puffs('J3a', 'S03', 174, 182, True, img='fx_dust'); puffs('J3b', 'S04', 182, 194, False, img='fx_dust')   # shelf dust blown into the lens
# J4 S04->S05 "and strict" (232): hard cut
dev('J5a', 'crate_toys', 'S05', [(303, 0.5, 1.0, 0.0, 0.9), (311, 0.5, 0.0, 0.0, 0.95), (314, 0.5, -0.1, 0.0, 0.95)], strength=0.9)   # crane crate wipe
dev('J5b', 'crate_toys', 'S06', [(311, 0.5, 0.05, 0.0, 0.95), (314, 0.5, 0.0, 0.0, 0.95), (322, 0.5, -1.1, 0.0, 0.9)], strength=0.9)
# J6 S06->S07 "fisherman" (370): hard cut; J7 S07->S08 "But" (495): hard cut
pair('J8', 'book0', 'S08', 'S09', 532, 540, 552, size=1.1, strength=0.8, out=(0.0, -1.4))   # match cut: book stack -> paper stack
# J9 S09->S10 "the Journal" (646): hard cut into the macro
pair('J10', 'cat1944', 'S10', 'S11', 680, 690, 700, size=1.0, strength=0.6, out=(-1.6, -0.6))   # tossed Journal carried into the postman's bag
pair('J11', 'dev_slot', 'S11', 'S12', 763, 771, 781, size=1.25, strength=0.8, out=(0.0, 1.8))   # through the mailbox slot
# J12 S12->S13 "and picked out" (835): hard cut
puffs('J13a', 'S13', 890, 898, True, img='fx_smoke'); puffs('J13b', 'S14', 898, 910, False, img='fx_smoke')   # the farmer blows the lamp out: lamp smoke into the night sky
pair('J14', 'win_night', 'S14', 'S15', 940, 948, 958, size=1.2, strength=0.9, out=(-1.6, 0.2))   # the drone flies into one glowing window
pair('J15', 'wrap_red', 'S15', 'S16', 1000, 1009, 1018, size=1.15, strength=0.8, out=(1.4, 0.9))   # torn wrap thrown at the lens
# J16 S16->S17 "books stayed" (1067): hard cut
dev('J17a', 'fx_speed', 'S17', [(1113, 0.5, 0.0, 0.0, 0.9), (1118, 0.4, 0.0, 0.0, 1.2)], strength=1.0)   # 4-frame lateral whip
dev('J17b', 'fx_speed', 'S18', [(1118, 0.4, 0.0, 0.0, 1.2), (1126, 0.5, 0.0, 0.0, 0.9)], strength=1.0)
pair('J18', 'dev_porthole', 'S18', 'S19', 1163, 1171, 1182, size=1.3, strength=0.8)   # porthole zoom
pair('J19', 'sea', 'S19', 'S20', 1253, 1261, 1272, size=1.15, strength=0.7)   # dive into the framed harbour photo
# J20 S20->S21 "but the rules" (1340): hard cut; J21 S21->S22 "Paper could" (1415): hard cut on the stamp's bang
pair('J22', 'dev_roll', 'S22', 'S23', 1440, 1448, 1458, size=1.2, strength=0.8, out=(0.0, 1.5))   # a paper roll rolls into the lens
puffs('J23a', 'S23', 1499, 1507, True, img='book1'); puffs('J23b', 'S24', 1507, 1519, False, img='book2')   # a wave of books over the lens
# J24 S24->S25 "is the day" (1555): hard cut; J25 S25->S26 "and they call it" (1600): hard cut
pair('J26', 'book3', 'S26', 'S27', 1658, 1666, 1676, size=1.0, strength=0.8, out=(-0.2, 1.6))   # one book from the flood flies at the bookshop window
sc['devlog'] = json.dumps(DEVLOG)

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

# ===== rvk3 v2 joins (owner Dec 5, rules 533/541): 23 scenes. A join either passes through a real, recognisable story object
# (book, Journal, mailbox slot, dust, crane crate) or is a hard cut on a word. The flat colour cards that read as blue/orange slabs
# (win_night J2/J14, wrap_red J15, sea J19, dev_roll J22, porthole J18, book-wave J23) are gone. =====
# J1 S01->S02 "kid" (58): hard cut; J2 S02->S03 "but" (126): hard cut into the bare toy shop
puffs('J3a', 'S03', 166, 174, True, img='fx_dust'); puffs('J3b', 'S04', 174, 186, False, img='fx_dust')   # v4: cut moved to 174   # shelf dust blown into the lens
dev('J5a', 'crate_toys', 'S04', [(298, 0.5, 1.0, 0.0, 0.9), (306, 0.5, 0.0, 0.0, 0.95), (309, 0.5, -0.1, 0.0, 0.95)], strength=0.9)   # v4: cut 306   # the crane's toy crate swings across the lens
dev('J5b', 'crate_toys', 'S06', [(306, 0.5, 0.05, 0.0, 0.95), (309, 0.5, 0.0, 0.0, 0.95), (317, 0.5, -1.1, 0.0, 0.9)], strength=0.9)
# J6 S06->S07 "fisherman" (370): hard cut; J7 S07->S08 "But" (495): hard cut; J8 S08->S09 "Then" (540): hard cut onto the mounted 1944 calendar (534)
# J9 S09->S10 "the Journal" (646): hard cut into the macro
pair('J10', 'cat1944', 'S10', 'S11', 680, 690, 700, size=1.0, strength=0.6, out=(-1.6, -0.6))   # tossed Journal carried into the postman's bag
# v3 (rvk3d preview, rule 541): the slot card read as a flat red slab for 0.6 s -> J11 is now a hard cut on "Families" (771)
# pair('J11', 'dev_slot', 'S11', 'S12', 763, 771, 781, size=1.25, strength=0.8, out=(0.0, 1.8))   # through the mailbox slot
# J12 S12->S14 "That night" (898): hard cut (the family's lamp clicks off first); J14 S14->S15 "tore" (948): hard cut; J15 S15->S16 "It worked" (1009): hard cut
# J16 S16->S17 "books stayed" (1067): hard cut; J18 S17->S19 "But here's the thing" (1171): hard cut; J19 S19->S20 "Back then" (1261): hard cut
# J20 S20->S21 "but the rules" (1340): hard cut; J22 S21->S23 "so books" (1448): hard cut on the stamp; J23 S23->S24 "Today" (1507): hard cut
# J24 S24->S25 "is the day" (1555): hard cut; J25 S25->S26 "and they call it" (1600): hard cut
pair('J26', 'book3', 'S26', 'S27', 1658, 1666, 1669, size=1.0, strength=0.8, out=(-0.2, 1.6))   # v4b: the book covered 'Not bad' for 10 f   # one book from the flood flies at the bookshop window
sc['devlog'] = json.dumps(DEVLOG)

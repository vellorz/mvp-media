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
# J1 S01->S02 BOOM on "died": flash then smoke over the lens; the reading opens out of the same smoke
dev('J1f', 'dev_flash', 'S01', [(42, 0.3, 0.0, 0.0, 0.2), (44, 0.25, 0.0, 0.0, 1.0), (50, 0.2, 0.0, 0.0, 1.4)], strength=7.0, soft=True)
puffs('J1a', 'S01', 42, 50, True, img='fx_smoke'); puffs('J1b', 'S02', 44, 58, False, img='fx_smoke')
dev('J1g', 'dev_flash', 'S02', [(44, 0.2, 0.0, 0.0, 1.4), (47, 0.3, 0.0, 0.0, 0.6), (50, 0.4, 0.0, 0.0, 0.1)], strength=7.0, soft=True)
# J2 S02->S03 the will sheet flips up into the lens; the harbour opens as the same sheet whips away upward ("total" f133)
pair('J2', 'will0', 'S02', 'S03', 124, 135, 146, size=1.0, out=(0.0, 1.6))
# J3 S03->S04 a banknote flutters into the lens; its oval portrait becomes the portrait on the lab wall ("Alfred" f190)
pair('J3', 'banknote', 'S03', 'S04', 164, 175, 184, size=1.3, out=(-1.5, 0.3))
# J4 S04->S05 the red folder opens into the lens; the terrace opens under the red striped parasol
pair('J4', 'dev_redcloth', 'S04', 'S05', 304, 315, 324, size=1.2, out=(0.0, 1.8))
# J5 S05->S06 whip pan (both camera paths move fast sideways across the cut) + speed lines
dev('J5a', 'fx_speed', 'S05', [(454, 0.5, 0.0, 0.0, 0.9), (462, 0.4, 0.0, 0.0, 1.2)], strength=1.0)
dev('J5b', 'fx_speed', 'S06', [(456, 0.4, 0.0, 0.0, 1.2), (466, 0.5, 0.0, 0.0, 0.9)], strength=1.0)
# J6 S06->S07 a passer-by's coat crosses the lens; the court steps continue the wipe
dev('J6a', 'dev_wipe', 'S06', [(550, 0.5, 0.9, -0.1, 0.8), (559, 0.5, 0.0, -0.1, 0.8), (562, 0.5, -0.05, -0.1, 0.8)], strength=0.9)
dev('J6b', 'dev_wipe', 'S07', [(556, 0.5, 0.05, -0.1, 0.8), (559, 0.5, 0.0, -0.1, 0.8), (568, 0.5, -1.0, -0.1, 0.8)], strength=0.9)
# J7 S07->S08 "thrown out": the will flies over the camera and fills it; the street sprint starts as it blows away
pair('J7', 'will0', 'S07', 'S08', 634, 647, 656, size=1.0, out=(1.6, 0.4))
# J8 S08->S09 into the dark bank doorway; the vault opens out of the dark
pair('J8', 'dev_black', 'S08', 'S09', 716, 725, 736, size=1.6, soft=True, strength=0.0)
# J9 S09->S10 the round vault door face fills the lens; the talks room starts dark and the lamp switches on
pair('J9', 'dev_vault', 'S09', 'S10', 770, 777, 778, size=1.4, strength=0.6)
dev('J9c', 'dev_black', 'S10', [(778, 0.25, 0.0, 0.0, 1.6), (782, 0.3, 0.0, 0.0, 1.5), (788, 0.6, 0.0, 0.0, 0.2)], strength=0.0, soft=True)
# J10 S10->S11 the 1900 calendar page tears off into the lens; the ministry opens as it flies past
pair('J10', 'cal1900', 'S10', 'S11', 894, 903, 912, size=1.1, out=(-1.4, 0.6))
# J11 S11->S12 the money bag jumps into the lens; the night room racks focus from the bag to the reader
pair('J11', 'moneybag', 'S11', 'S12', 974, 983, 994, size=1.0, out=(-0.3, -0.2))
_c12 = bpy.data.objects['cam_S12'].data; _c12.dof.use_dof = True; _c12.dof.aperture_fstop = 1.6
for f_, d_ in ((980, 0.35), (988, 0.4), (998, 2.4), (1090, 2.4)): _c12.dof.focus_distance = d_; _c12.dof.keyframe_insert('focus_distance', frame=f_)
# J12 S12->S13 the scroll unrolls down over the lens; the hall opens tilting up off the same paper
pair('J12', 'scroll', 'S12', 'S13', 1078, 1087, 1098, size=0.95, out=(0.0, -0.9))
# J13 S13->S14 one continuous move (identical keys across the overlap)
# J14 S14->S15 the dove flies into the lens; the evening parlour opens as it flies off
pair('J14', 'fx_dove', 'S14', 'S15', 1284, 1293, 1304, size=1.3, strength=1.4, out=(1.2, 0.9))
# J15 S15->S16 lights out on the family (iris to black); the royal study opens as red curtains part
pair('J15', 'dev_black', 'S15', 'S16', 1334, 1343, 1348, size=1.6, soft=True, strength=0.0)
dev('J15L', 'curtain', 'S16', [(1340, 0.3, -0.12, 0.0, 0.5), (1346, 0.3, -0.12, 0.0, 0.5), (1356, 0.3, -0.5, 0.0, 0.5)], strength=0.8)
dev('J15R', 'curtain', 'S16', [(1340, 0.3, 0.12, 0.0, 0.5), (1346, 0.3, 0.12, 0.0, 0.5), (1356, 0.3, 0.5, 0.0, 0.5)], strength=0.8)
# J16 S16->S17 the stamp lifts into the lens; the hall opens as it lifts off the 1901 banner
pair('J16', 'stamp', 'S16', 'S17', 1392, 1401, 1410, size=1.0, strength=0.9, out=(0.0, 1.2))
# J17 S17->S18 a magnesium flash goes off at the lens; the map opens out of the white
dev('J17a', 'dev_flash', 'S17', [(1559, 0.3, 0.0, 0.0, 0.2), (1563, 0.25, 0.0, 0.0, 1.0), (1568, 0.2, 0.0, 0.0, 1.5)], strength=7.0, soft=True)
dev('J17b', 'dev_flash', 'S18', [(1562, 0.2, 0.0, 0.0, 1.5), (1568, 0.2, 0.0, 0.0, 1.5), (1574, 0.4, 0.0, 0.0, 0.1)], strength=7.0, soft=True)
# J18 S18->S19 the PARIS pin head fills the frame on "Paris"; the club opens out of the red
dev('J18a', 'dev_red', 'S18', [(1706, 0.3, 0.0, 0.0, 0.2), (1711, 0.25, 0.0, 0.0, 0.8), (1714, 0.25, 0.0, 0.0, 0.85)], strength=1.0)
dev('J18b', 'dev_red', 'S19', [(1708, 0.25, 0.0, 0.0, 0.85), (1711, 0.25, 0.0, 0.0, 0.8), (1716, 0.4, 0.0, 0.0, 0.5), (1721, 0.5, 0.0, -0.9, 0.3)], strength=1.0)
# J19 S19->S20 a snow flurry blows against the club window; the winter square opens out of the same flurry (no pane, no blinds on either side)
puffs('J19a', 'S19', 1768, 1780, True, img='fx_snowpuff'); puffs('J19b', 'S20', 1774, 1790, False, img='fx_snowpuff')
sc['devlog'] = json.dumps(DEVLOG)
# ---- tug-of-war grip (owner Dec 4 item 2): the will is keyed every 2 f between the MEASURED mitten tips of the two pulling arms ----
import numpy as _np
_MIT = {}
def _mitten_uv(img):
    if img.name in _MIT: return _MIT[img.name]
    W_, H_ = img.size; a_ = _np.array(img.pixels[:], dtype=_np.float32).reshape(H_, W_, 4)[..., 3]
    rows = _np.where(a_.max(1) > 0.5)[0]; lo = rows.min(); band = a_[lo:lo + max(4, int(0.08 * (rows.max() - lo))), :] > 0.5
    ys, xs = _np.nonzero(band); uv = ((xs.mean() + 0.5) / W_, (lo + ys.mean() + 0.5) / H_); _MIT[img.name] = uv; return uv
def _hand(ch, sx, f):
    sc.frame_set(f); cards = ch['A'][sx]['cards']; vis_ = [c for c in cards.values() if not c.hide_render]; o = vis_[0] if vis_ else (cards.get('arm') or list(cards.values())[0])   # the card drawn at f (armS swaps in past 70 deg)
    img = next(n.image for n in o.active_material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image)
    u, v = _mitten_uv(img); mw = o.matrix_world; vs = [mw @ vv.co for vv in o.data.vertices]
    return vs[0] + (vs[1] - vs[0]) * u + (vs[3] - vs[0]) * v
def tug(T):
    w = T['will']; cam_ = bpy.data.objects['cam_' + T['shot']]
    for f in range(T['f0'], T['f1'] + 1, 2):
        ha = _hand(T['a'], 1, f); hb = _hand(T['b'], -1, f); mid = (ha + hb) / 2
        sc.frame_set(f); back = (mid - cam_.matrix_world.translation).normalized() * 0.03   # just behind the arm cards: mittens draw over the paper edges
        w.location = mid + back - Vector((0, 0, 0.13)); w.keyframe_insert('location', frame=f)
        q = cam_.matrix_world.to_quaternion(); w.rotation_mode = 'QUATERNION'
        w.rotation_quaternion = q @ _Q((1, 0, 0), -math.pi / 2 + math.pi) @ _Q((0, 0, 1), 0.14 * math.sin(2 * math.pi * (f - T['f0']) / 24.0)); w.keyframe_insert('rotation_quaternion', frame=f)
        sx_ = max(0.6, min(1.4, (ha - hb).length / 0.26)); w.scale = (sx_, 1, sx_)   # rule 505: the held sheet stays rigid (uniform size to span the mittens, no squash); w.keyframe_insert('scale', frame=f)
    # yank on "thrown": the sheet flies up and over the camera (J7 takes it over at the lens)
    f = T['f1'] + 2; sc.frame_set(f); p0 = w.location.copy()
    for k_, (dz, dy) in enumerate(((0.4, -0.3), (1.0, -0.9), (1.5, -1.8))):
        w.location = p0 + Vector((0, dy, dz)); w.keyframe_insert('location', frame=f + 4 * (k_ + 1))
    print('TUG', T['shot'], 'keys', (T['f1'] - T['f0']) // 2 + 1)
tug(TUG7)

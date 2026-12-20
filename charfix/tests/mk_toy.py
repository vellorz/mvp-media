"""mk_toy.py: a toy .blend with the build's naming (S01_<ch> root empty, <ch>_btop torso card, <ch>_body_blegs legs,
<ch>_d_<key>[@ang] face drawings swapped by hide_render) to test bl_turnsync / turnsync / facealive / facesanity in the cloud.
   python3.11 mk_toy.py OUT.blend FACEDIR BODYDIR KIND MODE      MODE = legacy (old turnpass result) | plain (front only)
"""
import sys, os, json
import bpy

out, FD, BD, KIND, MODE = sys.argv[1:6]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 60
sc['shots'] = json.dumps({'S01': [1, 60]})
sc.render.engine = 'CYCLES'; sc.cycles.samples = 4; sc.cycles.device = 'CPU'
sc.render.resolution_x, sc.render.resolution_y = 360, 640
sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.75, 0.82, 0.77, 1)

cam_d = bpy.data.cameras.new('cam'); cam_d.type = 'ORTHO'; cam_d.ortho_scale = 3.5
cam = bpy.data.objects.new('cam_S01', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -10, 1.62); cam.rotation_euler = (1.5708, 0, 0)

root = bpy.data.objects.new('S01_' + KIND, None); sc.collection.objects.link(root)


def card(name, path, w, h, z, y=0.0):
    im = bpy.data.images.load(path, check_existing=True)
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new();
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.parent = root
    ob.location = (0, y, z)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = im
    em = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    o = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(t.outputs['Color'], em.inputs['Color']); nt.links.new(t.outputs['Alpha'], mx.inputs['Fac'])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    m.blend_method = 'CLIP' if hasattr(m, 'blend_method') else None
    ob.data.materials.append(m)
    return ob


def key_vis(ob, ranges, f0=1, f1=61):
    ad = ob.animation_data_create(); ad.action = bpy.data.actions.new(ob.name + 'A')
    fc = ad.action.fcurves.new('hide_render')
    for f in range(f0, f1 + 1):
        v = 0.0 if any(a <= f <= b for a, b in ranges) else 1.0
        k = fc.keyframe_points.insert(f, v); k.interpolation = 'CONSTANT'


S = 2.4 / 1050  # body card px -> m
legs = card('S01_%s_body_blegs' % KIND, os.path.join(BD, KIND + '_blegs.png'), 800 * S, 1050 * S, 1050 * S / 2, 0.01)
bt = card('S01_%s_btop' % KIND, os.path.join(BD, KIND + '_btop.png'), 800 * S, 1050 * S, 1050 * S / 2, 0.0)
HS = 1.27 / 1024
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import seat, numpy as _np
_bi = bpy.data.images.load(os.path.join(FD, KIND + '_h_back.png'), check_existing=True)
_bk = _np.array(_bi.pixels[:], _np.float32).reshape(_bi.size[1], _bi.size[0], 4)[::-1, :, 3]   # flip: row 0 = top
_cy = float(_np.nonzero(_bk[:, 500:524].max(1) > .5)[0].max()) - seat.DISC_RY_PX
hz = seat.head_card_centre_z(0.0, S, HS, _cy) if os.environ.get('TOY_FLOAT') != '1' else 1050 * S - 122 * S + 0.04 + 419 * HS   # TOY_FLOAT=1: old floating seat (before)
blink = [(12, 13), (44, 45)]
talk = [(26, 27), (30, 31), (34, 35)]
neutral = [(1, 60)]


def minus(base, holes):
    fr = [f for a, b in base for f in range(a, b + 1) if not any(c <= f <= d for c, d in holes)]
    out = []
    for f in fr:
        if out and out[-1][1] == f - 1: out[-1][1] = f
        else: out.append([f, f])
    return [tuple(x) for x in out]


if MODE == 'legacy':
    # what rvk7 turnpass produced: face turned @R2 at f20-27 and h_back at 36-41, body follows only after MINHOLD and
    # misses the 2-frame flicker: body qR from f22, back body never made for the back of head.
    d_n = card('S01_%s_d_neutral' % KIND, os.path.join(FD, KIND + '_h_neutral@F.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    d_b = card('S01_%s_d_blink' % KIND, os.path.join(FD, KIND + '_h_blink@F.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    d_r = card('S01_%s_d_neutral@R2' % KIND, os.path.join(FD, KIND + '_h_neutral@R2.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    d_k = card('S01_%s_h_back' % KIND, os.path.join(FD, KIND + '_h_back.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    key_vis(d_n, minus([(1, 19), (28, 35), (42, 60)], blink))
    key_vis(d_b, blink)
    key_vis(d_r, [(20, 27)])
    key_vis(d_k, [(36, 41)])
    bq = card('S01_%s_btop_qR' % KIND, os.path.join(BD, KIND + '_btopqR.png'), 800 * S, 1050 * S, 1050 * S / 2, 0.0)
    key_vis(bt, [(1, 21), (28, 60)])
    key_vis(bq, [(22, 27)])
elif MODE == 'static':
    # the old pilot look: one face drawing held for 60 f (listener), no blink; HOLD beat marked at 52-60
    d_n = card('S01_%s_d_neutral' % KIND, os.path.join(FD, KIND + '_h_neutral@F.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    key_vis(d_n, [(1, 60)]); key_vis(bt, [(1, 60)])
    sc['holds'] = json.dumps({'S01_' + KIND: [[52, 60]]})
else:
    d_n = card('S01_%s_d_neutral' % KIND, os.path.join(FD, KIND + '_h_neutral@F.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    d_b = card('S01_%s_d_blink' % KIND, os.path.join(FD, KIND + '_h_blink@F.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    d_t = card('S01_%s_d_talk_o' % KIND, os.path.join(FD, KIND + '_h_talk_o@F.png'), 1024 * HS, 1024 * HS, hz, -0.02)
    key_vis(d_n, minus([(1, 60)], blink + talk))
    key_vis(d_b, blink)
    key_vis(d_t, talk)
    key_vis(bt, [(1, 60)])
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out))
print('TOY_OK', out)

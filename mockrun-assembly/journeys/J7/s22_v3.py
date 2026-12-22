"""S22 final: four of our people ride the tram (driver + three passengers, one watches the tarts go by); two far figures cleaned up. X.blend s22_v3.py OUT"""
import bpy, sys, math
import numpy as np
sys.path.insert(0, '/home/user/j78/code'); from armset import *
a = sys.argv[sys.argv.index('--') + 1:]; T = O['S22_tram']; sc.frame_set(1690); R_, XF = .52, 3.54; SILL = 1.672
def P(s, off):
    """point on the outside of the front glass: s = way along it seen from the queue (0 = middle, + = our left), off = in front of the glass"""
    if abs(s) <= .5: return -XF - off, s
    f = (abs(s) - .5) / R_; sg = 1 if s > 0 else -1; return -3.02 - (R_ + off) * math.cos(f), sg * (.5 + (R_ + off) * math.sin(f))
def recolor(im, name, ref, new, tol=.16):
    n = im.size[0] * im.size[1]; px = np.empty(n * 4, np.float32); im.pixels.foreach_get(px); px = px.reshape(-1, 4); ref = np.array(ref) / 255; new = np.array(new) / 255
    d = px[:, :3]; k = d.max(1) / max(ref.max(), 1e-3); m = (np.abs(d / np.maximum(k, .05)[:, None] - ref).max(1) < tol) & (k > .72) & (k < 1.45); px[m, :3] = np.clip(new * k[m][:, None], 0, 1); print('RECOLOR', name, int(m.sum()))
    o = bpy.data.images.new(name, *im.size, alpha=True); o.colorspace_settings.name = im.colorspace_settings.name; o.alpha_mode = im.alpha_mode; o.pixels.foreach_set(px.ravel()); o.update(); o.pack(); return o
def mats(card, name, ref=None, new=None):
    m = card.data.materials[0].copy(); m.name = name
    if ref:
        done = {}
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image: n.image = done.setdefault(n.image.name, None) or done.__setitem__(n.image.name, recolor(n.image, name, ref, new)) or done[n.image.name]
    return m
def card(name, like, m, s0, z0, w, h, off, zmin=None):
    N = 10; zlo = z0 - h / 2; lo = max(zlo, zmin or -9); V = []; F = []; U = []
    for i in range(N + 1):
        u = i / N; x, y = P(s0 - (u - .5) * w, off)
        for z in (lo, z0 + h / 2): V.append((x, y, z)); U.append((u, (z - zlo) / h))
    F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(N)]; me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); uv = me.uv_layers.new(name=like.data.uv_layers[0].name)
    for l in me.loops: uv.data[l.index].uv = U[l.vertex_index]
    me.materials.append(m); o = bpy.data.objects.new(name, me); twin(o, like); o.parent = T; o.visible_shadow = False; return o
def bob(o, ph, amp=.006):
    for f in range(1640, 1698, 3): o.location.z = amp * math.sin(f * .55 + ph) * (1 if f < 1688 else .4); o.keyframe_insert('location', index=2, frame=f)
def person(k, src, face, s0, z0, hair, body, sz=.92, look=None):
    c = 'S22_crowd_%d' % src; fc = O['%s_d_%s' % (c, face)]; bt = O[c + '_btop']; out = []
    b = card('S22_rider%d_body' % k, bt, mats(bt, 'rider%d_body' % k, *body), s0, z0 - .475 * sz, .80 * sz, 1.14 * sz, .006, SILL); bob(b, k)
    for i, f_ in enumerate([face] + ([look] if look else [])):
        q = O['%s_d_%s' % (c, f_)]; h = card('S22_rider%d_%s' % (k, f_), q, mats(q, 'rider%d_%s' % (k, f_), *hair), s0, z0, .555 * sz, .555 * sz, .012 + .001 * i); bob(h, k)
        if look:
            for fr, hid in ((1585, i == 1), (1674, i == 0)): h.hide_render = hid; h.keyframe_insert('hide_render', frame=fr)
            for cu in h.animation_data.action.fcurves:
                if cu.data_path == 'hide_render':
                    for p in cu.keyframe_points: p.interpolation = 'CONSTANT'
# hair and coats get other colours, so nobody in the queue rides the tram too
person(1, 8, 'content', -.23, 2.09, ((122, 88, 56), (38, 58, 104)), ((203, 184, 132), (46, 52, 74)))
person(2, 7, 'smile~F', .25, 2.06, ((86, 72, 84), (196, 104, 52)), ((250, 130, 40), (70, 150, 130)), look='surprise~QL' if 'S22_crowd_7_d_surprise~QL' in O else 'surprise')
person(3, 6, 'smile~F' if 'S22_crowd_6_d_smile~F' in O else 'happy', .86, 2.05, ((146, 84, 44), (222, 206, 178)), ((44, 52, 88), (150, 60, 86)))
person(4, 5, 'happy', -.86, 2.07, ((116, 74, 46), (150, 150, 156)), ((22, 150, 70), (92, 110, 60)))
# a thin sheet of glass over them: they sit behind the window, not on it
g = O['S22_tram_glass']; m = bpy.data.materials.new('t28_glass_front'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); ou = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); gl = nt.nodes.new('ShaderNodeEmission'); gl.inputs[0].default_value = (.42, .58, .72, 1); gl.inputs[1].default_value = .55; mx.inputs[0].default_value = .20
nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], ou.inputs[0])
V = []; F = []; N = 40
for i in range(N + 1): s = -1.2 + 2.4 * i / N; x, y = P(s, .020); V += [(x, y, 1.665), (x, y, 2.415)]
me = bpy.data.meshes.new('S22_tram_glass_front'); me.from_pydata(V, [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(N)]); me.materials.append(m); o = bpy.data.objects.new(me.name, me); twin(o, g); o.parent = T; o.visible_shadow = False
# far figures: one stood with a foot on the side of the curb, one showed the arm behind his body
w = O['S22_crowd_10_whole']; w.delta_location = (0, -.10, 0)
for o in O:
    if o.name.startswith('S22_crowd_12_') and o.name[13:].startswith(('n31', 'n3cap1', 'h31_hand')) and not o.name.endswith('SHW'):
        for f in range(1630, 1698): o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
        o.hide_render = False; o.keyframe_insert('hide_render', frame=1629)
import json
sc['details'] = json.dumps([{'shot': 'S22', 'what': 'passengers in the tram, one turns wide-eyed to the tarts', 'has': 'S22_rider2_surprise', 'f0': 1676, 'f1': 1696}, {'shot': 'S22', 'what': 'he photographs the tarts', 'has': 'S22_phone', 'f0': 1590, 'f1': 1630}])
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('S22V3_OK')

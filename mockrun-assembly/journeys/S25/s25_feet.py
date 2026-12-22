"""s25_feet.py: one small soft contact shadow under each foot, read from the feet that are really drawn, so the shadows always have
the same gap as the feet (owner Dec 22 on S02). They shrink when a foot leaves the floor. Run after the leg steps, before shadowfix.
  bpyrun.py -- X.blend s25_feet.py OUT.blend"""
import bpy, sys
import numpy as np
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects; A, B, GONE = 1876, 1975, 1944
m = bpy.data.materials.new('foot_contact'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new
out, mix, tr, df = N('ShaderNodeOutputMaterial'), N('ShaderNodeMixShader'), N('ShaderNodeBsdfTransparent'), N('ShaderNodeEmission')
df.inputs['Color'].default_value = (.012, .005, .004, 1)
tc, mp, gr, mr = N('ShaderNodeTexCoord'), N('ShaderNodeMapping'), N('ShaderNodeTexGradient'), N('ShaderNodeMapRange')
gr.gradient_type = 'SPHERICAL'; mr.inputs['From Max'].default_value = .75; mr.inputs['To Max'].default_value = .62; mr.interpolation_type = 'SMOOTHSTEP'
L = nt.links.new
L(tc.outputs['Object'], gr.inputs['Vector']); L(gr.outputs['Fac'], mr.inputs['Value']); L(mr.outputs['Result'], mix.inputs['Fac'])
L(tr.outputs[0], mix.inputs[1]); L(df.outputs[0], mix.inputs[2]); L(mix.outputs[0], out.inputs['Surface']); nt.nodes.remove(mp)
me = bpy.data.meshes.new('foot_contact'); me.from_pydata([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [], [(0, 1, 2, 3)]); me.materials.append(m)


def feet(card):
    """centre of each foot in card metres, from the painted pixels of the lowest rows"""
    im = next(n.image for s in card.material_slots for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE'); w, h = im.size
    a = np.array(im.pixels[:], np.float32).reshape(h, w, 4)[..., 3] > .5; low = np.flatnonzero(a.any(1))[0]
    cols = np.flatnonzero(a[low:low + 14].any(0)); parts = np.split(cols, np.flatnonzero(np.diff(cols) > 8) + 1)
    parts = sorted(parts, key=len)[-2:]; x0, z0 = card.bound_box[0][0], card.bound_box[0][2]; W, H = card.dimensions.x / abs(card.scale.x), card.dimensions.z / abs(card.scale.z)
    return [Vector((x0 + p.mean() / w * W, 0, z0 + low / h * H)) for p in sorted(parts, key=lambda p: p.mean())]


for ch, walk in (('S25_shopman', []), ('S25_monk', ['S25_monk_wleg+1F', 'S25_monk_wleg-1F'])):
    cards = [o for o in O if o.name.startswith(ch + '_body_blegs') and '_SHW' not in o.name and '_blegswk' not in o.name]
    known = {o.name: feet(o) for o in cards}
    tips = [bpy.data.objects.new('%s_contact%d' % (ch, i), me) for i in (0, 1)]
    for t in tips: sc.collection.objects.link(t); t.visible_shadow = False
    for f in range(A, B):
        sc.frame_set(f); pts = []
        for w in walk:
            if not O[w].hide_render: q = [O[w].matrix_world @ p.co.to_3d() for p in O[w].data.splines[0].points]; pts.append((sum(q, Vector()) / len(q), min(p.z for p in q) - .012))
        if not pts:
            c = next((o for o in cards if not o.hide_render), None)
            if c: base = c.parent.matrix_world.translation.z; pts = [(c.matrix_world @ v, max(0, base)) for v in known[c.name]]
        for i, t in enumerate(tips):
            on = len(pts) == 2 and f < GONE; t.hide_render = t.hide_viewport = not on
            if on:
                p, up = pts[i]; k = max(.35, 1 - max(0, up) / .10); t.location = (p.x, p.y - .012, .004); t.scale = (.115 * k, .066 * k, 1)
                t.rotation_euler.z = O[ch].matrix_world.to_euler().z
                for pth in ('location', 'scale', 'rotation_euler'): t.keyframe_insert(pth, frame=f)
            t.keyframe_insert('hide_render', frame=f)
        if f in (1895, 1925): print('FEET', ch, f, [(tuple(round(v, 3) for v in p), round(u, 3)) for p, u in pts])
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S25_FEET_OK')

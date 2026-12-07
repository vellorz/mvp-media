"""C16 hat props (costume thread, Dec 7 2026). fn(name, D) -> root; origin = hat band bottom centre (hat3d convention), +Z up,
front faces -Y. Parent the root to the hat root.

sunglasses_on_crown: Rick #24 27 s sheriff (in the cruiser): gold-rimmed AVIATORS with amber lenses resting on the crown front, rolled
~22 deg (right lens lower), leaning back on the crown, one temple arm running back along the crown side, two parallel diagonal white
glints per lens. The old hats_brims.sheriff shades were two level round tori, no arm, no glint.
sheriff_shades: hats_brims.sheriff with its round shades swapped for this prop (SEAT as sheriff)."""
import bpy, bmesh, math
from mathutils import Vector, Matrix
from hats_soft import M, _tube, _obj, stripe_mat

SEAT = dict(sheriff_shades=0.32)


def _lens_outline(a, b, n=48, inner=1):
    """aviator teardrop in the local XZ plane: flat-ish top, bottom bulging down toward the nose (inner side = -inner*x)"""
    P = []
    for k in range(n):
        t = 2 * math.pi * k / n; x = a * math.cos(t); z = b * math.sin(t)
        if z < 0:
            z *= 1.25; x += -inner * 0.18 * a * (-math.sin(t)) * (1 - abs(math.cos(t)))
        else:
            z *= 0.85
        P.append((x, z))
    return P


def sunglasses_on_crown(name='shades', D=0.40, loc=(-0.02, -0.42, 0.15), roll=-20.0, lean=-12.0, crown_r=0.36):
    gold = M(name + '_gold', (226, 176, 70), rough=0.25, spec=0.7, metal=0.8)
    # amber lens with two-three thin diagonal white glints baked into the material (geometry glints picked up Freestyle ink = dark blobs)
    amb = stripe_mat(name + '_amber', (236, 150, 40), (255, 246, 226), 'lin', 1 / (0.11 * D), 0.10, rough=0.08, spec=0.8, axis=(1.0, 0.0, -1.0))
    glint = M(name + '_glint', (255, 250, 236), rough=0.3, spec=0.2)
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    a, bb = 0.15 * D, 0.115 * D; gap = 0.33 * D
    R = Matrix.Rotation(math.radians(lean), 3, 'X') @ Matrix.Rotation(math.radians(roll), 3, 'Y')
    o = Vector((loc[0] * D, loc[1] * D, loc[2] * D))
    def W(p): return tuple(R @ Vector(p) + o)
    tops = []
    for sx in (-1, 1):
        cx = sx * gap / 2
        out = _lens_outline(a, bb, inner=sx)
        bm = bmesh.new(); c = bm.verts.new(W((cx, 0, 0))); vs = [bm.verts.new(W((cx + x, 0, z))) for x, z in out]
        for k in range(len(vs)): bm.faces.new((c, vs[k], vs[(k + 1) % len(vs)]))
        _obj(name + f'_lens{sx}', bm, [amb], root)
        ring = [W((cx + x, -0.004 * D, z)) for x, z in out] + [W((cx + out[0][0], -0.004 * D, out[0][1]))]
        _tube(name + f'_rim{sx}', ring, [0.018 * D] * len(ring), gold, root, segs=10, cap=False)
        tops.append((cx - sx * a * 0.85, 0.78 * bb))
    # double bridge: a straight top bar + a lower arched brow bar between the inner tops
    (xl, zt), (xr, _) = tops
    _tube(name + '_br1', [W((xl, -0.004 * D, zt)), W((xr, -0.004 * D, zt))], [0.010 * D] * 2, gold, root, segs=10, cap=True)
    arc = [W((xl + (xr - xl) * t, -0.004 * D, zt - 0.045 * D + 0.03 * D * math.sin(math.pi * t))) for t in [k / 10 for k in range(11)]]
    _tube(name + '_br2', arc, [0.009 * D] * len(arc), gold, root, segs=10, cap=True)
    # temple arm: from the right lens' outer top back round the crown side (one arm shows in Rick #24 27 s)
    x0 = gap / 2 + a * 0.98; p0 = Vector(W((x0, 0, 0.5 * bb)))
    r0 = math.hypot(p0.x, p0.y); a0 = math.atan2(p0.y, p0.x); rr = max(r0, crown_r * D * 1.05)
    arm = [tuple(p0)] + [(rr * math.cos(a0 + (0.15 - a0) * t), rr * math.sin(a0 + (0.15 - a0) * t), p0.z - 0.03 * D * t) for t in [k / 12 for k in range(1, 13)]]
    _tube(name + '_arm', arm, [0.010 * D] * len(arm), gold, root, segs=10, cap=True)
    return root


def sheriff_shades(name='sheriff_shades', D=0.40):
    import hats_brims
    ob = hats_brims.sheriff(name, D)
    for ch in list(ob.children):
        if any(k in ch.name for k in ('_ring', '_glass', '_bridge')): bpy.data.objects.remove(ch, do_unlink=True)
    sh = sunglasses_on_crown(name + '_shades', D)
    sh.parent = ob
    return ob

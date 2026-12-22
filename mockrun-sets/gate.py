"""gate.py: monastery gate street, early morning (track S, mock run 2026-12-19, fix 8; lead OUTLINE GATE).
Generic Manueline-flavoured limestone gate (rope moulding, pinnacles, a blank shield): NOT a copy of a real facade.
Early morning: low warm sun from screen-left, long shadows, cool sky fill. FX: leaves blowing, pigeons, a dust burst
on the gate slam (frame = env GATE_SLAM_F, default 40), the nailed notice flaps (time-driven wave).

Layout: the monastery wall stands at y = WY (3.0) facing -Y; the gateway (3.2 m wide, 4.6 m high arch) is centred on
x = 0. Gate leaves GATE_leafL / GATE_leafR have their ORIGIN ON THE HINGE (x = -/+1.6), closed at rotation 0; they open
inward (+Y) with rotation_euler.z = -/+ angle. Lock plate + keyhole on the right leaf (MARK_lock), key object KEY_big
(origin = bit end, parented to nothing; place it at MARK_lock for S02). Notice paper NOTICE_paper on the left leaf.
Marks: MARK_gate_center, MARK_monk (0, 0.6), MARK_soldier_L (-1.1, 2.6), MARK_soldier_R (1.1, 2.6), MARK_lock,
MARK_march_end (8, -0.5). Cams: CAM_gate_wide_low, CAM_gate_medium, CAM_lock_close, CAM_gate_high.
usage: blender -b -P gate.py -- OUT.blend [--still OUT.png CAMS PCT SPP]
"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'kit'))
import mats as M, envfx as FX, street as S, rick_paving

WY = 3.0; GW = 3.2; GH = 4.6   # wall plane, gateway width, arch apex height
RC = 0.55   # gate leaves recessed into the arch (Rick #22 tunnel read: deep dark soffit, set-detail setmatch Dec 21)

def arch_cutter(name, w, h, depth, y):
    r = w / 2; spring = h - r
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    pts = [(-r, 0), (-r, spring)] + [(-r * math.cos(math.pi * k / 24), spring + r * math.sin(math.pi * k / 24)) for k in range(1, 24)] + [(r, spring), (r, 0)]
    front = [bm.verts.new((x, -depth / 2, z)) for x, z in pts]; back = [bm.verts.new((x, depth / 2, z)) for x, z in pts]
    bm.faces.new(front); bm.faces.new(list(reversed(back)))
    n = len(pts)
    for i in range(n): bm.faces.new((front[i], front[(i + 1) % n], back[(i + 1) % n], back[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); o.location = (0, y, 0); S.link(o); o.hide_render = True; o.hide_viewport = True
    return o

def leaf(name, side, wood, iron):
    """one gate leaf: planks + iron straps + studs; mesh offset so the object origin is the hinge."""
    lw = GW / 2 - 0.006; r = GW / 2; spring = GH - r   # leaves meet with a 1 cm gap (a 4 cm gap showed a black slit, seamcheck)
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    # leaf outline follows the arch: x from 0 (hinge) to lw*(-side)... build in leaf-local coords, hinge at x=0
    prof = []
    for k in range(13):
        t = k / 12; xx = t * lw
        xa = (r - xx) if side < 0 else (r - xx)   # distance from the centre line
        zt = spring + math.sqrt(max(0.0, r * r - (r - xx) ** 2)) - 0.03
        prof.append((xx, zt))
    ZB = 0.13   # clears the 12 cm threshold: at 0.02 the open leaf cut through the step (set-look, Dec 22; setcheck.leaves)
    vf = [bm.verts.new((0, -0.06, ZB))] + [bm.verts.new((x_, -0.06, z_)) for x_, z_ in prof] + [bm.verts.new((lw, -0.06, ZB))]
    vb = [bm.verts.new((v.co.x, 0.06, v.co.z)) for v in vf]
    bm.faces.new(vf); bm.faces.new(list(reversed(vb)))
    n = len(vf)
    for i in range(n): bm.faces.new((vf[i], vf[(i + 1) % n], vb[(i + 1) % n], vb[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if side > 0:   # mirror for the right leaf: hinge at x=0, leaf extends to -x
        for v in bm.verts: v.co.x = -v.co.x
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free(); me.materials.append(wood)
    o = bpy.data.objects.new(name, me); o.location = (side * r, WY + RC, 0); S.link(o)
    o['hinge_x'] = side * r; o['open_sign'] = -side   # rotation_euler.z = open_sign * angle opens inward (+Y)
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.01; bv.segments = 2
    sgn = -side
    for zz in (0.6, 1.9, 3.2):   # iron straps with studs, parented to the leaf
        st = S.box(f'{name}_strap', (sgn * lw / 2, -0.075, zz), (lw - 0.1, 0.02, 0.12), iron, 0.004); st.parent = o
        for k in range(6):
            sd = S.cyl(f'{name}_stud', (sgn * (0.12 + k * (lw - 0.24) / 5), -0.09, zz), 0.022, 0.02, iron, 8, rot=(math.radians(90), 0, 0)); sd.parent = o
    groove = M.flat('gt_groove', (0.016, 0.012, 0.01), 0.9)   # dark board joints between the planks (setmatch rich/strong_edge)
    for k in range(1, int(lw / 0.32) + 1):   # every other board, thin: softer (setmatch weak_edge)
        xx = k * 0.32
        if xx > lw - 0.04: break
        zt = spring + math.sqrt(max(0.0, r * r - (r - xx) ** 2)) - 0.08
        g_ = S.box(f'{name}_groove', (sgn * xx, -0.0625, (zt + ZB + 0.01) / 2), (0.008, 0.003, zt - ZB - 0.01), groove); g_['crevice'] = True; g_.parent = o
    if side > 0:   # meeting batten over the 1.2 cm leaf gap (real double-door astragal): no tunnel/backdrop shows through
        zt = spring + math.sqrt(max(0.0, r * r - (r - lw) ** 2)) - 0.10
        bt = S.box(f'{name}_batten', (-(lw + 0.006), -0.072, (zt + 0.04 + ZB + 0.005) / 2), (0.08, 0.02, zt + 0.035 - ZB), wood, 0.004); bt.parent = o
    return o

def meadow_mat():
    """grass field: two greens in soft patches (Rick: green against grey stone in most exterior frames)."""
    m = bpy.data.materials.new('gt_meadow'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.3; nz.inputs['Detail'].default_value = 5
    L.new(N.new('ShaderNodeTexCoord').outputs['Object'], nz.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 0.35; r.color_ramp.elements[1].position = 0.65
    r.color_ramp.elements[0].color = (0.10, 0.27, 0.04, 1); r.color_ramp.elements[1].color = (0.22, 0.45, 0.07, 1)
    L.new(nz.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.95
    return m

def courtyard(limew, lime, roof):
    """cloister behind the gate, seen while the leaves stand open (S01 f0-45). The old floor began 4 m behind the wall and
    floated over nothing, with the hill's cut edge beside it (draft fault R6)."""
    CY = WY + 14.6                                             # face of the arcade across the court
    S.box('gt_court', (3.0, (WY + 0.66 + CY + 4) / 2, -0.05), (28, CY + 4 - WY - 0.66, 0.1), rick_paving.slabs(bpy.data.materials.new('gt_courtflags')))
    # two lawns with stone kerbs either side of the middle path, a stone well with a wooden frame in line with the gate
    for sx in (-1, 1):
        S.box('gt_lawn', (sx * 3.0, WY + 9.6, 0.04), (3.2, 5.6, 0.10), bpy.data.materials['gt_meadow'])
        for ky in (-1, 1): S.box('gt_lawnkerb', (sx * 3.0, WY + 9.6 + ky * 2.88, 0.06), (3.56, 0.17, 0.16), lime, 0.02)
        for kx in (-1, 1): S.box('gt_lawnkerb2', (sx * 3.0 + kx * 1.69, WY + 9.6, 0.0595), (0.17, 5.58, 0.157), lime, 0.02)
    WX, Wy = 0.0, WY + 9.6
    w_ = S.lathe('gt_well', [(0.74, 0.0), (0.74, 0.12), (0.62, 0.14), (0.62, 0.72), (0.72, 0.76), (0.72, 0.88), (0.50, 0.88), (0.50, 0.40), (0.002, 0.38)], (WX, Wy, 0.0), lime, 32)
    wd = M.planks('gt_wellwood', (0.30, 0.17, 0.08), axis='Z'); iron_ = M.flat('gt_iron', (0.07, 0.075, 0.075), 0.45, 0.7)
    wk = [S.box('gt_well_post', (WX + sx * 0.61, Wy, 1.62), (0.10, 0.10, 1.50), wd, 0.008) for sx in (-1, 1)]
    wk += [S.box('gt_well_beam', (WX, Wy, 2.42), (1.52, 0.13, 0.13), wd, 0.008), S.cyl('gt_well_rope', (WX, Wy, 1.95), 0.012, 0.86, M.cloth('st_rope', (0.50, 0.38, 0.22)), 8),
           S.cyl('gt_well_bucket', (WX, Wy, 1.39), 0.13, 0.27, wd, 16, r2=0.16), S.cyl('gt_well_hoop', (WX, Wy, 1.47), 0.162, 0.03, iron_, 20)]
    S.adopt(w_, *wk)
    # arcade: wall with five round arches on a low plinth, dark walk behind, storey with windows, tiled roof
    wall = S.box('gt_cloister', (1.0, CY + 0.25, 3.0), (18.0, 0.5, 6.0), limew); r_ = 0.95; sp_ = 2.05
    for q in range(5):
        ax = (q - 2) * 3.0
        me = bpy.data.meshes.new('gt_cloistercut'); bm = bmesh.new(); pts = [(-r_, -0.2), (r_, -0.2)] + [(r_ * math.cos(math.pi * t / 20), sp_ + r_ * math.sin(math.pi * t / 20)) for t in range(21)]
        f = [bm.verts.new((ax + x, CY - 0.4, z)) for x, z in pts]; b = [bm.verts.new((ax + x, CY + 0.9, z)) for x, z in pts]; n = len(pts)
        bm.faces.new(f); bm.faces.new(list(reversed(b)))
        for t in range(n): bm.faces.new((f[t], b[t], b[(t + 1) % n], f[(t + 1) % n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('gt_cloistercut', me); S.link(o); o.hide_render = True; o.hide_viewport = True
        md = wall.modifiers.new('arch', 'BOOLEAN'); md.object = o; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
        for t in range(9):   # arch ring stones, 3 cm proud
            a0, a1 = math.pi * t / 9 + 0.008, math.pi * (t + 1) / 9 - 0.008; me = bpy.data.meshes.new('gt_cloisterring')
            vs = [(ax - rr * math.cos(a), y, sp_ + rr * math.sin(a)) for y in (CY - 0.03, CY + 0.10) for a, rr in ((a0, r_ - 0.015), (a1, r_ - 0.015), (a1, r_ + 0.24), (a0, r_ + 0.24))]
            me.from_pydata(vs, [], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); me.materials.append(lime); S.link(bpy.data.objects.new('gt_cloisterring', me))
    fr = M.flat('gt_cloisterframe', (0.80, 0.77, 0.68), 0.8); gl = M.flat('gt_cloisterglass', (0.12, 0.16, 0.20), 0.25); sh = M.planks('gt_cloistershut', (0.06, 0.20, 0.12), board=0.09)
    for q in range(5):
        x = (q - 2) * 3.0; g = S.box('gt_cwin', (x, CY - 0.012, 4.55), (0.80, 0.030, 1.10), gl); gk = [S.box('gt_cwin_bar', (x, CY - 0.034, 4.55), (0.05, 0.022, 1.10), fr), S.box('gt_cwin_bar2', (x, CY - 0.0335, 4.62), (0.80, 0.020, 0.05), fr)]
        for sx in (-1, 1):
            gk.append(S.box('gt_cwin_side', (x + sx * 0.45, CY - 0.03, 4.55), (0.11, 0.07, 1.12), fr, 0.006)); gk.append(S.box('gt_cwin_shutter', (x + sx * 0.76, CY - 0.024, 4.55), (0.46, 0.045, 1.12), sh, 0.004))
        gk.append(S.box('gt_cwin_head', (x, CY - 0.032, 5.17), (1.06, 0.075, 0.12), fr, 0.006)); gk.append(S.box('gt_cwin_sill', (x, CY - 0.06, 3.93), (1.10, 0.13, 0.11), fr, 0.006)); S.adopt(g, *gk)
    S.box('gt_cloisterband', (1.0, CY - 0.04, 3.45), (18.0, 0.10, 0.14), lime, 0.01); S.box('gt_cloistercorn', (1.0, CY + 0.18, 6.08), (18.2, 0.86, 0.18), lime, 0.02)
    S.box('gt_cloisterback', (1.0, CY + 3.2, 1.7), (18.0, 0.2, 3.4), M.plaster('gt_cloisterin', (0.46, 0.33, 0.20))); S.box('gt_cloisterceil', (1.0, CY + 1.85, 3.42), (18.0, 2.6, 0.12), M.flat('gt_cloisterbeam', (0.16, 0.10, 0.06), 0.9))
    me = bpy.data.meshes.new('gt_cloisterroof'); me.from_pydata([(-8.2, -0.35, 0), (10.2, -0.35, 0), (10.2, 4.2, 1.9), (-8.2, 4.2, 1.9)], [], [(0, 1, 2, 3)]); me.materials.append(roof)
    o = bpy.data.objects.new('gt_cloisterroof', me); o.location = (0, CY, 6.22); S.link(o); o.modifiers.new('sol', 'SOLIDIFY').thickness = 0.06
    # left side of the court: the gate block's end wall runs on to the arcade
    S.box('gt_courtside', (-6.6, (WY + 6.0 + CY) / 2, 3.0), (0.6, CY - WY - 6.0 + 0.2, 6.0), limew); S.box('gt_courtsidecap', (-6.6, (WY + 6.0 + CY) / 2, 6.06), (0.8, CY - WY - 6.0 - 0.6, 0.14), lime, 0.02)
    S.box('gt_courtreturn', (-5.6, WY + 5.95, 3.0), (1.5, 0.5, 5.98), limew)

def dress_lawns():
    """runs after gate_look.apply, which makes the shared grass tuft."""
    rl = random.Random(77); tuft = bpy.data.meshes.get('gt_tuft')   # the front strip's grass, flowers and bushes on the lawns too
    for sx in (-1, 1):
        for q in range(150):
            t = bpy.data.objects.new('gt_lawn_clumptuft', tuft); t.location = (sx * 3.0 + rl.uniform(-1.5, 1.5), WY + 9.6 + rl.uniform(-2.7, 2.7), 0.092); t.rotation_euler[2] = rl.uniform(0, 6.28); t.scale = (rl.uniform(0.8, 1.3),) * 3; S.link(t)
        for q in range(9): S.blossoms('gt_lawn_clumpflower', (sx * 3.0 + rl.uniform(-1.3, 1.3), WY + 9.6 + rl.uniform(-2.5, 2.0), 0.092), q % 3, r=rl.uniform(0.09, 0.13))
        for bx, by, br_ in ((sx * 3.9, WY + 11.6, 0.42), (sx * 2.2, WY + 11.7, 0.30)): S.shrub('gt_lawnbush', (bx, by, 0.09), br_, seed=int(bx * 10) + 60)

def open_side(limew, lime, roof):
    """left of the gate block the high wall stops at a low parapet: town on a green hill and sky behind it, so a
    three-quarter camera has depth behind the monk instead of 12 s of gate wood (draft fault L5)."""
    # gable end of the gate block (the wall alone would show its 1.2 m thickness and the roof from below)
    S.box('gt_side', (-4.55, WY + 3.75, 3.1), (0.9, 5.1, 6.2), limew)
    me = bpy.data.meshes.new('gt_gable')   # triangle under the pitched roof
    y0, y1, z0 = WY + 1.3, WY + 6.3, 6.2
    vs = [(x, y, z) for x in (-5.0, -4.1) for (y, z) in ((y0, z0), (y1, z0), (y1, z0 + 2.38))]
    me.from_pydata(vs, [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]); me.materials.append(limew)
    S.link(bpy.data.objects.new('gt_gable', me))
    # parapet with coping, end pier and flower urns
    S.box('gt_parapet', (-12.6, WY + 0.45, 0.36), (15.2, 0.5, 0.80), limew)
    S.box('gt_parapetcap', (-12.6, WY + 0.45, 0.82), (15.2, 0.66, 0.12), lime, 0.02)
    tc = M.flat('gt_urn', (0.55, 0.22, 0.09), 0.8)
    for k, ux in enumerate((-6.2, -9.0, -11.8)):
        S.lathe('gt_urn', [(0.13, 0.0), (0.15, 0.04), (0.09, 0.10), (0.19, 0.24), (0.24, 0.38), (0.26, 0.42), (0.21, 0.42), (0.20, 0.36)], (ux, WY + 0.45, 0.88), tc, 24)
        S.shrub('gt_urnplant', (ux, WY + 0.45, 1.30), 0.30, seed=40 + k)
    # hill terrain in polar rings round the forecourt, rising away; houses in rows facing us, trees, a church on top
    prof = [(9, -1.5), (25, -0.5), (40, 1.5), (55, 5.0), (72, 10.0), (92, 16.5), (120, 23.0), (150, 25.0)]
    def hz(d):
        for (a, za), (b, zb) in zip(prof, prof[1:]):
            if d <= b: t = max(0.0, (d - a) / (b - a)); return za + (zb - za) * t
        return prof[-1][1]
    A0, A1 = 27, 112; vs, fs = [], []; n = A1 - A0 + 1
    def pt(a, d): r_ = math.radians(a); return (-math.sin(r_) * d, WY + math.cos(r_) * d)
    ds = [9, 16, 25, 32, 40, 48, 55, 63, 72, 82, 92, 106, 120, 150]
    for d in ds:
        for a in range(A0, A1 + 1): x, y = pt(a, d); vs.append((x, y, hz(d) + 0.6 * math.sin(a * 0.31 + d * 0.1)))
    for i in range(len(ds) - 1):
        for q in range(n - 1): fs.append((i * n + q, i * n + q + 1, (i + 1) * n + q + 1, (i + 1) * n + q))
    me = bpy.data.meshes.new('gt_hill'); me.from_pydata(vs, [], fs); me.materials.append(bpy.data.materials['gt_meadow'])
    for p in me.polygons: p.use_smooth = True
    S.link(bpy.data.objects.new('gt_hill', me))
    cols = ((0.72, 0.46, 0.18), (0.66, 0.30, 0.20), (0.80, 0.70, 0.48), (0.72, 0.52, 0.48), (0.82, 0.80, 0.74), (0.50, 0.60, 0.64))
    hm = [M.window_grid(M.plaster(f'gt_town{k}', c), w=1.9, h=2.6, mortar=0.62, frame=(0.86, 0.84, 0.78)) for k, c in enumerate(cols)]
    rf = M.flat('gt_townroof', (0.56, 0.17, 0.06), 0.8); tr = M.flat('gt_towntree', (0.08, 0.20, 0.07), 0.9)
    rt = random.Random(21)
    for d in (46, 59, 73, 88, 104):
        a = 30.0 + rt.uniform(0, 4)
        while a < 106:
            w = rt.choice((3.8, 7.6, 7.6)) + 0.3; h = rt.choice((5.2, 7.8)) + 0.25; da = math.degrees(w / d); dd = d + rt.uniform(-0.6, 0.6); x, y = pt(a + da / 2, dd); z = hz(dd)   # whole windows only (grid 1.9 x 2.6 from the box centre)
            rz = math.radians(a + da / 2)
            S.box('gt_townhouse', (x, y, z + h - 5.2), (w - 0.3, 5, 10.4), hm[rt.randrange(len(hm))], rot=(0, 0, rz))
            me = bpy.data.meshes.new('gt_townroof'); hw = w / 2 + 0.05   # gable prism, ridge along the row
            me.from_pydata([(-hw, -2.9, 0), (hw, -2.9, 0), (hw, 2.9, 0), (-hw, 2.9, 0), (-hw, 0, 1.9), (hw, 0, 1.9)], [], [(0, 3, 2, 1), (0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)]); me.materials.append(rf)
            o = bpy.data.objects.new('gt_townroof', me); o.location = (x, y, z + h + 0.002); o.rotation_euler.z = rz; S.link(o)
            a += da
            if rt.random() < 0.42:
                g = rt.uniform(2.0, 5.0); gx, gy = pt(a + g / 2, d - 2)
                for q in range(2): S.ico('gt_towntree', (gx + rt.uniform(-1.5, 1.5), gy, hz(d) + 1.4 + q), rt.uniform(1.8, 2.7), tr, 2, (1.0, 1.0, 1.25))
                a += g
    x, y = pt(52, 118); tw = M.window_grid(M.plaster('gt_townchurch', (0.86, 0.84, 0.78)), w=2.6, h=5.0, mortar=1.4); rz = math.radians(52)
    S.box('gt_townhouse_nave', (x, y, hz(118) + 5), (16, 9, 12), tw, rot=(0, 0, rz))
    for sx in (-1, 1):
        tx, ty = x + sx * 7.2 * math.cos(rz), y + sx * 7.2 * math.sin(rz)
        tx += math.sin(rz) * 5; ty -= math.cos(rz) * 5
        S.box('gt_townhouse_tower', (tx, ty, hz(118) + 9), (4.2, 4.2, 20), tw, rot=(0, 0, rz))
        S.cyl('gt_townroof_spire', (tx, ty, hz(118) + 19 + 2.6), 3.2, 5.2, rf, 4, r2=0.0, rot=(0, 0, rz + math.pi / 4))

def build():
    rnd = random.Random(3)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.render.fps = 30
    sc.render.resolution_x, sc.render.resolution_y = 1440, 2560
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    sc.cycles.samples = 64; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 48
    sc['set_name'] = 'GATE'
    S.SET = S.coll('SET_GATE'); SET = S.SET; S.coll('LIGHTS'); S.coll('MARKS'); fxc = S.coll('FX')
    for n in ('LL_chr_only', 'LL_chr_cards', 'LL_twins'): S.coll(n)
    lime = M.stone('gt_lime', (0.66, 0.62, 0.53)); limew = M.plaster('gt_whitewash', (0.50, 0.44, 0.35))
    wood = M.planks('gt_gatewood', (0.32, 0.18, 0.07), board=0.16)   # weathered brown, not orange (setmatch close cams)
    iron = M.flat('gt_iron', (0.07, 0.075, 0.075), 0.45, 0.7)   # painted iron (setcheck.dark_slabs)
    roof = M.tiles_roof('gt_roof')
    setts = M.scan('gt_setts', 'PavingStones138_2K-JPG', (0.34, 0.31, 0.25),   # warm limestone like the streets (setmatch Dec 21: grey went colourless under the deeper shade)
                     tile=5.0, keep_hue=0.12, normal=0.1, flatten=0.5, fallback=lambda: M.cobbles('gt_setts_p'))   # bigger, softer joints (setmatch weak_edge/calm)   # 2.5x bigger, cool grey, calm (setmatch weak_edge)
    # ground: street + a stone threshold step under the gate
    # forecourt: one paving (Rick #22 terrace slabs), its top at z 0 where the characters stand, meadow around it. The old
    # 2.6 m path on scanned setts showed a hard line between two pavings in shot (draft fault Q63)
    S.box('gt_path', (2.25, -4.3, -0.05), (14.5, 13.7, 0.1), rick_paving.slabs(bpy.data.materials.new('gt_pathflags')), 0.0)   # x -5.0..9.5
    S.box('gt_street', (0, -4, -0.09), (60, 16, 0.1), meadow_mat())   # 4 cm lower: the paving edge reads as a kerb
    S.box('gt_threshold', (0, WY - 0.35 + RC / 2, 0.06), (GW + 1.4, 0.9 + RC, 0.12), lime, 0.02)
    # behind the gate: an open sunny courtyard (Rick #22: every opening shows something behind it); the leaf gap is
    # covered by the right leaf's batten, and the leaves can swing inward without hitting a back plate
    courtyard(limew, lime, roof)
    gp = S.box('gt_sillgap', (0, WY + RC - 0.075, 0.125), (GW - 0.1, 0.03, 0.012), M.flat('gt_gapdark', (0.02, 0.018, 0.015), 0.9)); gp['crevice'] = True   # dark line where the leaves meet the sill
    # monastery wall with the arch cut, crenel-less coping, buttresses
    wall = S.box('gt_wall', (7.5, WY + 0.6, 3.1), (25, 1.2, 6.2), limew)   # 6.2 m (was 8): far mountains show over it (Rick #22)
    cut = arch_cutter('gt_archcut', GW, GH, 2.0, WY + 0.6)
    b = wall.modifiers.new('arch', 'BOOLEAN'); b.object = cut; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
    S.box('gt_coping', (7.5, WY + 0.55, 6.25), (25.2, 1.4, 0.18), lime, 0.02)
    open_side(limew, lime, roof)
    for bx in (-4.4, 4.4, 9):
        S.box('gt_buttress', (bx, WY - 0.25, 2.6), (0.9, 0.7, 5.2), lime, 0.03)
        # square cap slab with an even 7 cm overhang and a sloped weathering on top (the tipped box read as a pale diamond stuck on the corner)
        S.box('gt_buttcap', (bx, WY - 0.265, 5.27), (1.04, 0.81, 0.16), lime, 0.02)
        me = bpy.data.meshes.new('gt_buttslope'); y0, y1, z0, z1 = WY - 0.61, WY + 0.08, 5.34, 5.74
        me.from_pydata([(-0.46, y0, z0), (0.46, y0, z0), (0.46, y1, z0), (-0.46, y1, z0), (-0.46, y0, z0 + 0.05), (0.46, y0, z0 + 0.05), (0.46, y1, z1), (-0.46, y1, z1)], [],
                       [(3, 2, 1, 0), (0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); me.materials.append(lime)
        o = bpy.data.objects.new('gt_buttslope', me); o.location = (bx, 0, 0); S.link(o)
    # arch surround: voussoirs, rope moulding (Manueline flavour), pinnacles, a blank shield + cross-less niche
    r = GW / 2; spring = GH - r
    # arch surround, Rick stone-arch read (owner Dec 21: the old tumbling cubes + bead rope looked off): true wedge
    # voussoirs on one ring with a proud keystone, quoined jambs (long/short blocks), 1 cm recessed dark mortar
    # joints (Rick's dark contact crevices), a smooth roll moulding outside, slight per-stone tint.
    mortar = M.plaster('gt_mortar', (0.018, 0.016, 0.014))   # Rick's joints go near-black (setmatch set_ink)
    def wedge(name, a0, a1, r0, r1, y0, y1, mat):
        me = bpy.data.meshes.new(name); bm = bmesh.new(); vs = []
        for yy in (y0, y1):
            for (aa, rr) in ((a0, r0), (a1, r0), (a1, r1), (a0, r1)):
                vs.append(bm.verts.new((-rr * math.cos(aa), yy, spring + rr * math.sin(aa))))
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): bm.faces.new([vs[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(mat)
        o = bpy.data.objects.new(name, me); S.link(o); bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.012; bv.segments = 2; return o
    tints = [M.stone(f'gt_lime{k}', c) for k, c in enumerate(((0.68, 0.63, 0.53), (0.64, 0.58, 0.47), (0.70, 0.66, 0.57)))]
    NV = 13; gap = 0.010 / (r + 0.2)   # 1 cm joint, as an angle at the ring's mid radius
    for k in range(NV):
        a0 = math.pi * k / NV + gap / 2; a1 = math.pi * (k + 1) / NV - gap / 2
        key = k == NV // 2
        wedge('gt_vous', a0, a1, r + 0.01, r + (0.50 if key else 0.40), WY - (0.24 if key else 0.20), WY + 0.02, lime if key else tints[k % 3])
    # mortar ring behind the stones (shows in the joints), set back 1 cm from the stones' face
    me = bpy.data.meshes.new('gt_mortar_ring'); bm = bmesh.new(); NS = 48; rows = []
    for i in range(NS + 1):
        aa = math.pi * i / NS
        rows.append([bm.verts.new((-rr * math.cos(aa), yy, spring + rr * math.sin(aa))) for (rr, yy) in ((r + 0.02, WY - 0.19), (r + 0.39, WY - 0.19), (r + 0.39, WY + 0.02), (r + 0.02, WY + 0.02))])
    for i in range(NS):
        for j in range(4): bm.faces.new((rows[i][j], rows[i][(j + 1) % 4], rows[i + 1][(j + 1) % 4], rows[i + 1][j]))
    bm.faces.new(rows[0]); bm.faces.new(list(reversed(rows[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(mortar)
    mr_ = bpy.data.objects.new('gt_mortar_ring', me); mr_['crevice'] = True; S.link(mr_)
    # quoined jambs: alternating long/short blocks with mortar joints
    z = 0.0; k = 0; hb = spring / 7
    for side in (-1, 1):
        S.box('gt_jamb_mortar', (side * (r + 0.22), WY - 0.06, spring / 2), (0.40, 0.14, spring), mortar)['crevice'] = True
    while z < spring - 0.01:
        for side in (-1, 1):
            wq = 0.42   # full width: the short quoins left the black mortar backing open as slots (draft S05 whip, API SR5)
            S.box('gt_jamb', (side * (r + 0.01 + wq / 2), WY - 0.09, z + hb / 2), (wq, 0.22, hb - 0.01), tints[(k + (side > 0)) % 3], 0.012)
        z += hb; k += 1
    # stone lining of the arch tunnel, joints in line with the front stones (the wall's brick pattern projected onto the
    # curved soffit gave thick doubled black bars, API SR5); 1.2 cm proud of the opening, ends 10 cm before the leaves
    y0_, y1_ = WY + 0.025, WY + RC - 0.10
    for k in range(NV):
        wedge('gt_soffit', math.pi * k / NV + gap / 2, math.pi * (k + 1) / NV - gap / 2, r - 0.012, r + 0.03, y0_, y1_, tints[k % 3])
    for k in range(7):
        for side in (-1, 1): S.box('gt_sidestone', (side * (r + 0.009), (y0_ + y1_) / 2, k * hb + hb / 2), (0.042, y1_ - y0_, hb - 0.01), tints[(k + (side > 0)) % 3], 0.004)
    # continuous stone edge at the mouth and at the back of the lining: the joints between the lining stones ended there as a
    # row of short black dashes that read as stitching (set-look by eye, Dec 21)
    for ye0, ye1 in ((y0_ - 0.034, y0_ + 0.010), (y1_ - 0.016, y1_ + 0.014)):   # deep enough to bury the bevelled joint ends of the jamb stones (black dashes)
        me = bpy.data.meshes.new('gt_lining_edge'); bm = bmesh.new(); rows = []
        path = []
        prof = [(-1, 0.13)] + [(-1, spring * q / 6) for q in range(1, 6)]
        for sx, z in prof: path.append((sx * (r - 0.018), z, sx * (r + 0.032), z))
        for q in range(49):
            a = math.pi * q / 48; path.append((-(r - 0.018) * math.cos(a), spring + (r - 0.018) * math.sin(a), -(r + 0.032) * math.cos(a), spring + (r + 0.032) * math.sin(a)))
        for sx, z in reversed([(1, z) for _, z in prof]): path.append((sx * (r - 0.018), z, sx * (r + 0.032), z))
        for xi, zi, xo, zo in path: rows.append([bm.verts.new(v) for v in ((xi, ye0, zi), (xo, ye0, zo), (xo, ye1, zo), (xi, ye1, zi))])
        for u, v in zip(rows, rows[1:]):
            for j in range(4): bm.faces.new((u[j], u[(j + 1) % 4], v[(j + 1) % 4], v[j]))
        bm.faces.new(rows[0]); bm.faces.new(list(reversed(rows[-1])))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(tints[0])
        S.link(bpy.data.objects.new('gt_lining_edge', me))
    # smooth roll moulding outside the voussoirs (replaces the beaded rope)
    rp = [(-(r + 0.47) * math.cos(math.pi * t / 32), WY - 0.16, spring + (r + 0.47) * math.sin(math.pi * t / 32)) for t in range(33)]
    rp = [(-(r + 0.47), WY - 0.16, 0.0)] + rp + [((r + 0.47), WY - 0.16, 0.0)]
    cu = bpy.data.curves.new('gt_roll', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(len(rp) - 1)
    for p_, c_ in zip(sp.points, rp): p_.co = (*c_, 1)
    cu.bevel_depth = 0.06; cu.bevel_resolution = 3; cu.materials.append(lime)
    ro = bpy.data.objects.new('gt_roll', cu); S.link(ro)
    for side in (-1, 1):
        # turned stone finial on a moulded block (a bare cone on a cube had no clear purpose, API SR6)
        S.box('gt_pinbase', (side * (r + 0.6), WY - 0.1, GH + 0.2), (0.32, 0.32, 0.3), lime, 0.02)
        S.box('gt_pincap', (side * (r + 0.6), WY - 0.1, GH + 0.375), (0.40, 0.40, 0.07), lime, 0.015)
        S.lathe('gt_pinnacle', [(0.13, 0), (0.15, 0.05), (0.09, 0.10), (0.07, 0.16), (0.13, 0.28), (0.15, 0.38), (0.11, 0.50), (0.05, 0.60), (0.045, 0.64), (0.075, 0.70), (0.06, 0.77), (0.002, 0.82)],
                (side * (r + 0.6), WY - 0.1, GH + 0.408), lime)
    # carved medallion over the keystone with the Order of Christ cross (was a blank ball)
    MZ = GH + 0.86
    sh = S.lathe('gt_shield', [(0.33, 0.0), (0.33, 0.07), (0.30, 0.10), (0.27, 0.10), (0.25, 0.07), (0.002, 0.07)], (0, WY - 0.0, MZ), lime, 40); sh.rotation_euler = (math.radians(90), 0, 0)
    cr_ = M.flat('gt_crossred', (0.55, 0.05, 0.04), 0.7)
    def flared(horizontal):
        me = bpy.data.meshes.new('gt_cross'); bm = bmesh.new(); pts = [(-0.085, -0.21), (0.085, -0.21), (0.035, 0.0), (0.085, 0.21), (-0.085, 0.21), (-0.035, 0.0)]
        if horizontal: pts = [(-b_, a_) for a_, b_ in pts]
        d0 = 0.0015 if horizontal else 0.0   # the two bars never share a face plane
        fr = [bm.verts.new((x_, WY - 0.095 - d0, MZ + z_)) for x_, z_ in pts]; bk = [bm.verts.new((x_, WY - 0.06 + d0, MZ + z_)) for x_, z_ in pts]
        bm.faces.new(fr); bm.faces.new(list(reversed(bk)))
        for q in range(6): bm.faces.new((fr[q], bk[q], bk[(q + 1) % 6], fr[(q + 1) % 6]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(cr_)
        S.link(bpy.data.objects.new('gt_cross', me))
    flared(False); flared(True)
    # gate leaves (origin on hinges), lock, key, notice
    lL = leaf('GATE_leafL', -1, wood, iron); lR = leaf('GATE_leafR', 1, wood, iron)
    lock = S.box('GATE_lockplate', (-0.25, -0.1, 1.25), (0.22, 0.03, 0.3), iron, 0.006); lock.parent = lR
    kh = S.box('GATE_keyhole', (-0.25, -0.118, 1.22), (0.025, 0.01, 0.07), M.flat('gt_black', (0.0, 0.0, 0.0), 0.9)); kh.parent = lR
    # riveted plate with a raised escutcheon and a round-topped keyhole (a flat slab with a slot looked unfinished, SR8)
    for rx_ in (-1, 1):
        for rz_ in (-1, 1):
            rv = S.cyl('GATE_lockrivet', (-0.25 + rx_ * 0.085, -0.119, 1.25 + rz_ * 0.125), 0.014, 0.012, iron, 10, rot=(math.radians(90), 0, 0), r2=0.008); rv.parent = lR
    br_ = M.flat('gt_brass', (0.50, 0.33, 0.10), 0.35, 1.0)
    es = S.lathe('GATE_escutcheon', [(0.062, 0.0), (0.062, 0.006), (0.050, 0.012), (0.040, 0.006), (0.002, 0.005)], (-0.25, -0.1145, 1.235), br_, 28); es.rotation_euler = (math.radians(90), 0, 0); es.scale = (1, 1.25, 1); es.parent = lR
    kt = S.cyl('GATE_keyhole_top', (-0.25, -0.1225, 1.255), 0.018, 0.006, bpy.data.materials['gt_black'], 16, rot=(math.radians(90), 0, 0)); kt.parent = lR
    S.empty('MARK_lock', (r - 0.25 - 0.0 + -r * 0 + 0.0 - 0.0 + (1.6 - 0.25 - 1.6) + 0.0, WY - 0.13, 1.22))
    bpy.data.objects['MARK_lock'].location = (1.6 - 0.25, WY + RC - 0.13, 1.22)
    key = S.lathe('KEY_big', [(0.0, 0.0), (0.018, 0.0), (0.018, 0.16), (0.012, 0.17), (0.012, 0.0)], (3.0, 1.85, 0.52), iron)
    key.rotation_euler = (0, math.radians(90), math.radians(25))  # rests on the bench until a character picks it up
    bow = S.lathe('KEY_bow', [(0.04, -0.01), (0.06, -0.01), (0.06, 0.01), (0.04, 0.01)], (0, 0, 0.19), iron); bow.parent = key
    bit = S.box('KEY_bit', (0.03, 0, 0.02), (0.05, 0.012, 0.04), iron); bit.parent = key
    key['note'] = 'origin = shaft end; rests on gt_bench; animate to MARK_lock with rotation (90,0,0) for the insert shot'
    # notice paper on the left leaf, flapping via a time-driven wave (lower corner lifts in the wind)
    me = bpy.data.meshes.new('notice'); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=8, y_segments=10, size=0.5); bm.to_mesh(me); bm.free()
    nt = bpy.data.objects.new('NOTICE_paper', me); S.link(nt); nt.scale = (0.42, 0.55, 1); nt.rotation_euler = (math.radians(90), 0, 0)
    nt.location = (0.75, -0.12, 1.75); nt.parent = lL   # studs reach y -0.10: paper 2 cm proud, flap 1.2 cm
    pm = M.cloth('gt_paper', (0.80, 0.76, 0.62), 0.9); me.materials.append(pm)
    txt = S.text('EDITAL', (0.75, -0.124, 1.92), 0.09, M.flat('gt_ink', (0.03, 0.03, 0.03), 0.9), name='NOTICE_word', extrude=0.0); txt.parent = lL
    wv = nt.modifiers.new('flap', 'WAVE'); wv.use_normal = True; wv.use_x = False; wv.use_y = False; wv.height = 0.004; wv.width = 0.4; wv.speed = 0.15
    wv.start_position_x = -0.5; wv.start_position_y = -0.5; wv.falloff_radius = 0.6   # word area (top) stays flat: no flicker under the text
    # the notice has a body text, wax seal and two nails (a blank card at the focal point, API SR6/SR8). 1834: convents closed by decree
    ink_ = bpy.data.materials['gt_ink']
    for q, ln in enumerate(('POR DECRETO DE 1834', 'FICA EXTINTO ESTE', 'CONVENTO E TODOS', 'OS SEUS BENS')):
        t_ = S.text(ln, (0.75, -0.1265, 1.835 - q * 0.052), 0.032, ink_, name='NOTICE_line', extrude=0.0); t_.parent = lL
    wx_ = S.lathe('NOTICE_seal', [(0.034, 0.0), (0.036, 0.006), (0.026, 0.010), (0.022, 0.007), (0.002, 0.007)], (0.86, -0.1245, 1.56), M.flat('gt_wax', (0.50, 0.03, 0.03), 0.35), 18); wx_.rotation_euler = (math.radians(90), 0, 0); wx_.parent = lL
    for nx_ in (0.57, 0.93):
        n_ = S.cyl('NOTICE_nail', (nx_, -0.125, 2.0), 0.010, 0.012, iron, 10, rot=(math.radians(90), 0, 0)); n_.parent = lL
    # bell tower behind the wall + monastery roofs
    S.box('gt_tower', (5.5, WY + 4.0, 7.5), (3.2, 3.2, 15.0), limew)
    # belfry: arched stone opening with a dark warm interior, the bell hangs from a wooden yoke; overhanging cornice and a
    # full pyramid roof (the old roof was narrower than the tower: only a crooked corner showed, API SR1/SR8)
    TF = WY + 2.4; BZ_ = 12.3
    S.box('gt_belfry', (5.5, TF - 0.012, BZ_), (1.3, 0.024, 1.7), M.flat('gt_dark', (0.12, 0.08, 0.06), 0.9))
    ar = S.cyl('gt_belfry_arch', (5.5, TF - 0.0135, BZ_ + 0.85), 0.65, 0.027, bpy.data.materials['gt_dark'], 40, rot=(math.radians(90), 0, 0))
    for sx in (-1, 1): S.box('gt_belfry_jamb', (5.5 + sx * 0.76, TF - 0.12, BZ_), (0.22, 0.26, 1.7), lime, 0.015)
    S.box('gt_belfry_sill', (5.5, TF - 0.16, BZ_ - 0.94), (2.0, 0.34, 0.18), lime, 0.02)
    for q in range(9):
        a0 = math.pi * q / 9 + 0.008; a1 = math.pi * (q + 1) / 9 - 0.008
        w_ = wedge('gt_belfry_vous', a0, a1, 0.65, 0.87, TF - 0.25, TF + 0.01, tints[q % 3]); w_.location = (5.5, 0, BZ_ + 0.85 - spring)
    S.box('gt_bellyoke', (5.5, TF - 0.10, BZ_ + 0.72), (1.34, 0.14, 0.14), wood, 0.01)
    S.lathe('gt_bell', [(0.36, 0.0), (0.37, 0.04), (0.30, 0.16), (0.24, 0.36), (0.21, 0.52), (0.14, 0.62), (0.06, 0.65), (0.05, 0.75)], (5.5, TF - 0.42, BZ_ - 0.09), M.flat('gt_bronze', (0.45, 0.28, 0.09), 0.35, 1.0))
    S.box('gt_bellhanger', (5.5, TF - 0.27, BZ_ + 0.70), (0.10, 0.42, 0.08), iron, 0.005)
    S.box('gt_towercorn', (5.5, WY + 4.0, 15.08), (3.7, 3.7, 0.26), lime, 0.03)
    S.cyl('gt_spire', (5.5, WY + 4.0, 15.21 + 1.2), 2.5, 2.4, roof, 4, r2=0.0, rot=(0, 0, math.radians(45)))
    S.lathe('gt_spireknob', [(0.05, 0), (0.05, 0.12), (0.14, 0.2), (0.14, 0.3), (0.002, 0.42)], (5.5, WY + 4.0, 17.52), lime, 16)
    me = bpy.data.meshes.new('gt_roofm'); me.from_pydata([(-5.2, 0, 0), (20, 0, 0), (20, 5, 2.2), (-5.2, 5, 2.2)], [], [(0, 1, 2, 3)])
    ro = bpy.data.objects.new('gt_roof', me); ro.location = (0, WY + 1.3, 6.4); me.materials.append(roof); S.link(ro); ro.modifiers.new('sol', 'SOLIDIFY').thickness = 0.06
    # cypress trees behind the wall (dark green cones) + an olive tree in a stone planter + a bench (props per frame)
    leafm = M.cloth('gt_cypress', (0.03, 0.08, 0.03), 0.9)
    for k, tx in enumerate((-12.5, -10.6, 11.5)):
        o = S.cyl('gt_cypress', (tx, WY + 3, 6.5), 1.0, 9.0, leafm, 12, r2=0.15); o.modifiers.new('sub', 'SUBSURF').levels = 1
    # olive tree in a stone planter with a moulded rim, corner posts and soil (the plain box read as a blank white block)
    pl = S.box('gt_planter', (-5.7, 1.6, 0.36), (1.0, 1.0, 0.72), lime, 0.02)
    pk = [S.box('gt_planter_rim', (-5.7, 1.6 + sy * 0.5, 0.75), (1.16, 0.16, 0.12), lime, 0.025) for sy in (-1, 1)]
    pk += [S.box('gt_planter_rim2', (-5.7 + sx * 0.5, 1.6, 0.7485), (0.152, 0.85, 0.114), lime, 0.02) for sx in (-1, 1)]
    pk += [S.box('gt_planter_foot', (-5.7, 1.6, 0.045), (1.12, 1.12, 0.13), lime, 0.02)]
    tl_ = M.flat('gt_plantertile', (0.05, 0.16, 0.42), 0.35)
    for sx, sy in ((0, -1), (1, 0), (-1, 0)):   # blue tile panel on the seen faces
        pk.append(S.box('gt_planter_tile', (-5.7 + sx * 0.503, 1.6 + sy * 0.503, 0.40), (0.014 if sx else 0.66, 0.014 if sy else 0.66, 0.36), tl_, 0.003))
        pk.append(S.box('gt_planter_tilein', (-5.7 + sx * 0.511, 1.6 + sy * 0.511, 0.40), (0.010 if sx else 0.50, 0.010 if sy else 0.50, 0.20), lime, 0.003))
    pk.append(S.box('gt_planter_soil', (-5.7, 1.6, 0.735), (0.90, 0.90, 0.04), M.flat('gt_soil', (0.10, 0.06, 0.035), 0.95)))
    S.adopt(pl, *pk)
    import rick_tree
    rick_tree.tree(base=(-5.7, 1.6, 0.755), coll=S.SET)   # leafy crown measured from Rick #24 (set-look thread)
    [rnd.random() for _ in range(68)]   # keep the draws the old crown used, later dressing stays put
    S.box('gt_bench', (3.4, 1.9, 0.45), (1.8, 0.45, 0.1), lime, 0.02)
    for sx in (-0.7, 0.7): S.box('gt_benchleg', (3.4 + sx, 1.9, 0.2), (0.2, 0.4, 0.4), lime, 0.02)
    # dressing to Rick's ~8 props per frame: wall lanterns either side, potted plants, barrel + crates, a cart wheel
    for side in (-1, 1): S.lantern(f'gt_lantern{side}', (side * (r + 1.05), WY - 0.25, 2.9), 0.0, wall_y=WY - 0.0)
    pot = M.flat('gt_terracotta', (0.50, 0.20, 0.08), 0.85); green = M.cloth('gt_potleaf', (0.10, 0.22, 0.06))
    for px in (-(r + 1.95), (r + 1.95)):   # clear of the barrel and the leaning cart wheel (setcheck.collisions)
        pt_ = S.cyl('gt_pot', (px, WY - 0.6, 0.25), 0.26, 0.5, pot, 16, r2=0.2)
        S.adopt(pt_, S.shrub('gt_potplant', (px, WY - 0.6, 0.48), 0.42, seed=int(px * 10)))
    bw_ = M.planks('gt_barrelwood', (0.30, 0.16, 0.07), board=0.11); hp_ = M.flat('gt_hoop', (0.09, 0.09, 0.085), 0.45, 0.7)
    S.barrel((-2.6, WY - 0.7, 0.0), bw_, hp_)   # was -3.3: it passed through the potted plant (owner Dec 21)
    cm = M.planks('gt_crate', (0.42, 0.28, 0.13), board=0.1)
    cd_ = M.flat('gt_crategap', (0.12, 0.075, 0.045), 0.9)
    def crate(loc, w, d, h):   # corner posts and spaced boards over a dark inside (a plain cube read as a cardboard box)
        x, y, z = loc
        core = S.box('crate', (x, y, z + h / 2), (w - 0.07, d - 0.07, h - 0.02), cd_)
        kids = [S.box('crate_post', (x + sx * (w / 2 - 0.035), y + sy * (d / 2 - 0.035), z + h / 2), (0.06, 0.06, h), cm, 0.004) for sx in (-1, 1) for sy in (-1, 1)]
        n = 4; bh = h / n
        for q in range(n):
            zc = z + bh * (q + 0.5)
            for sy in (-1, 1): kids.append(S.box('crate_slat', (x, y + sy * (d / 2 + 0.004), zc), (w + 0.012, 0.022, bh - 0.022), cm, 0.004))
            for sx in (-1, 1): kids.append(S.box('crate_slat', (x + sx * (w / 2 + 0.003), y, zc), (0.02, d - 0.02, bh - 0.022), cm, 0.004))
        for q in range(4): kids.append(S.box('crate_top', (x + (q - 1.5) * w / 4, y, z + h + 0.006), (w / 4 - 0.018, d + 0.02, 0.02), cm, 0.004))
        S.adopt(core, *kids)
    crate((-3.0, WY - 1.45, 0.0), 0.6, 0.5, 0.5); crate((-3.05, WY - 1.44, 0.518), 0.5, 0.42, 0.42)
    wh = S.spoked_wheel('gt_cartwheel', (2.55, WY - 0.25, 0.55), 0.55, (math.radians(90), math.radians(12), 0), M.planks('gt_wheel', (0.28, 0.16, 0.07), axis='Z'), iron)   # spoked (a solid disc read as a blank wooden disc)
    wh['grounded'] = False; wh['hangs'] = True   # leans on the wall
    # houses across the street edge (left/right) to close the frame in wide shots
    for k, (hx, w_, c) in enumerate(((15.5, 7, (0.58, 0.30, 0.24)),)):   # the left one is gone: that side is open to the town (L5)
        S.box(f'gt_house{k}', (hx, 1.0, 4.5), (w_, 6, 9), M.plaster(f'gt_house{k}', c))
    # foreground occluder for low wides (owner Dec 21: the trough "looks off"): a monastery handcart, Rick-style dressing
    # with a readable silhouette (two big spoked wheels, slatted bed, shafts on a prop stick) and a colour accent
    # (a basket of oranges + a flour sack). One assembly: empty root on the ground, every part its child.
    cart = bpy.data.objects.new('gt_cart', None); cart.location = (-2.7, -2.5, 0.0); cart.rotation_euler.z = math.radians(-24); S.link(cart)
    cw_ = M.planks('gt_cartwood', (0.42, 0.27, 0.13), board=0.12); cw2 = M.planks('gt_cartwood2', (0.34, 0.20, 0.09), board=0.1)
    parts = []
    WR = 0.42; BZ = WR + 0.06                                  # wheel radius, bed underside height
    parts.append(S.box('gt_cart_bed', (0, 0, BZ + 0.025), (1.25, 0.78, 0.05), cw_, 0.006))
    for sy in (-1, 1):
        parts.append(S.box('gt_cart_side', (0, sy * 0.372, BZ + 0.05 + 0.13), (1.24, 0.03, 0.26), cw_, 0.004))
        for k in range(4): parts.append(S.box('gt_cart_stake', (-0.55 + k * 0.367, sy * 0.395, BZ + 0.05 + 0.15), (0.04, 0.012, 0.32), cw2, 0.003))
        parts.append(S.box('gt_cart_shaft', (-1.05, sy * 0.30, BZ - 0.02), (0.95, 0.05, 0.05), cw2, 0.004))
        w_ = S.spoked_wheel('gt_cart_wheel', (0.12, sy * 0.47, WR + 0.012), WR, (math.radians(90), 0, 0), cw2, iron); parts.append(w_)
    parts.append(S.box('gt_cart_end', (0.605, 0, BZ + 0.05 + 0.13), (0.03, 0.70, 0.26), cw_, 0.004))
    parts.append(S.box('gt_cart_end', (-0.605, 0, BZ + 0.05 + 0.10), (0.03, 0.70, 0.20), cw_, 0.004))
    parts.append(S.box('gt_cart_axle', (0.12, 0, WR + 0.002), (0.06, 0.88, 0.06), iron, 0.004))
    parts.append(S.box('gt_cart_prop', (-1.40, 0, (BZ - 0.045) / 2 + 0.001), (0.05, 0.62, BZ - 0.047), cw2, 0.004))   # stick under the shafts
    bk = M.planks('gt_cartbasket', (0.48, 0.32, 0.14), board=0.03, axis='X')
    parts.append(S.cyl('gt_cart_basket', (0.22, -0.10, BZ + 0.05 + 0.14 + 0.001), 0.20, 0.28, bk, 16, r2=0.23))
    orm = M.flat('gt_orange', (0.85, 0.32, 0.02), 0.5); lfm = M.flat('gt_orangeleaf', (0.08, 0.30, 0.05), 0.6)
    rr = random.Random(11)
    for k in range(9):
        a_ = k * 2.4; rad = 0.0 if k == 0 else 0.15 + 0.03 * (k % 2)
        o_ = S.cyl('gt_cart_orange', (0.22 + rad * math.cos(a_), -0.10 + rad * math.sin(a_), BZ + 0.05 + 0.29 + (0.05 if k == 0 else 0.0) + 0.01 * rr.random()), 0.055, 0.11, orm, 12, r2=0.055)
        o_.modifiers.new('sub', 'SUBSURF').levels = 2; parts.append(o_)
    parts.append(S.box('gt_cart_leaf', (0.24, -0.10, BZ + 0.05 + 0.40), (0.09, 0.04, 0.012), lfm))
    sk = S.cyl('gt_cart_sack', (-0.25, 0.10, BZ + 0.05 + 0.15), 0.21, 0.30, M.cloth('gt_burlap', (0.50, 0.38, 0.22)), 16, r2=0.15)   # squat burlap sack (a pale smooth one read as an egg)
    sk.modifiers.new('sub', 'SUBSURF').levels = 1; parts.append(sk)
    parts.append(S.cyl('gt_cart_sacktie', (-0.25, 0.10, BZ + 0.05 + 0.31), 0.05, 0.05, M.cloth('st_rope', (0.50, 0.38, 0.22)), 10))
    parts.append(S.cyl('gt_cart_sacktop', (-0.25, 0.10, BZ + 0.05 + 0.355), 0.07, 0.05, M.cloth('gt_burlap', (0.50, 0.38, 0.22)), 10, r2=0.03))
    for p_ in parts: p_.parent = cart                          # local coords (parent without inverse, like the gate straps)
    # wicker basket heaped with apples, rim + arched handle (API review SR6: the bare tan cylinder read as a featureless block)
    wk_ = M.planks('gt_wicker', (0.40, 0.28, 0.12), board=0.04, axis='X')
    bkt = S.cyl('gt_basket', (2.8, -2.2, 0.22), 0.3, 0.44, wk_, 16, r2=0.36)
    kids = [S.cyl('gt_basket_rim', (2.8, -2.2, 0.44), 0.375, 0.035, wk_, 20)]
    am_ = [M.flat('gt_apple_r', (0.62, 0.06, 0.04), 0.45), M.flat('gt_apple_g', (0.40, 0.55, 0.08), 0.45)]
    for j in range(9):
        rr = 0.0 if j == 0 else 0.2; a_ = j * 0.785
        kids.append(S.ico('gt_basket_apple', (2.8 + rr * math.cos(a_), -2.2 + rr * math.sin(a_), 0.47 + (0.08 if j == 0 else 0.0)), 0.075, am_[j % 3 == 1], 1))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.33, minor_radius=0.018, location=(2.8, -2.2, 0.44), rotation=(math.pi / 2, 0, 0.6))
    hd = bpy.context.active_object; hd.name = 'gt_basket_handle'; hd.data.materials.append(wk_)
    bm_h = __import__('bmesh').new(); bm_h.from_mesh(hd.data)
    __import__('bmesh').ops.delete(bm_h, geom=[v for v in bm_h.verts if v.co.y < -0.02], context='VERTS'); bm_h.to_mesh(hd.data); bm_h.free()
    for c_ in list(hd.users_collection): c_.objects.unlink(hd)
    S.link(hd); kids.append(hd)
    S.adopt(bkt, *kids)
    # ---- light: low warm morning sun from screen-left, cool sky; _CHR twin (lightlink.apply enables it)
    import rickset as RS
    sun_dir = Vector((0.85, -0.32, 0.42)).normalized()   # Rick side key from screen-right (set-detail thread setmatch: L10 .36 -> band; was frontal-left)
    RS.sky_grad(zen=(0.07, 0.18, 0.48), hor=(0.95, 0.78, 0.60), strength=1.0, sun_glow=(sun_dir, 0.9))
    M.rick_sky(sun_dir)   # Rick-pop: Nishita blue + white clouds (replaces the gradient world)
    hdr = os.path.join(M.PH, 'hdri', 'kloofendal_48d_partly_cloudy_puresky_2k.hdr')
    sd = bpy.data.lights.new('GT_sun', 'SUN'); sd.energy = 4.2; sd.color = (1.0, 0.80, 0.58); sd.angle = math.radians(1.0)
    so = bpy.data.objects.new('GT_sun', sd); S.link(so, S.coll('LIGHTS')); so.rotation_euler = sun_dir.to_track_quat('Z', 'Y').to_euler()
    fd = bpy.data.lights.new('GT_fill', 'AREA'); fd.energy = 480; fd.color = (0.62, 0.74, 1.0); fd.size = 30
    fo = bpy.data.objects.new('GT_fill', fd); fo.location = (6, -25, 14); fo.rotation_euler = (math.radians(65), 0, math.radians(10)); S.link(fo, S.coll('LIGHTS'))
    t = so.copy(); t.data = so.data.copy(); t.name = 'GT_sun_CHR'; S.link(t, S.coll('LIGHTS')); t.hide_render = True; so['chr_twin'] = t.name
    # the low sun would leave the whole courtyard in the shade of parts that are never in frame with it: tower, roof
    # (the right house and cypress keep theirs: without them the front lost its dark, L10 .30 -> .34)
    for o in SET.objects:
        if o.name.startswith(('gt_tower', 'gt_spire', 'gt_belfry', 'gt_roof')): o.visible_shadow = False
    # ---- FX
    # leaves and dust stay behind the actors (y > 0.9): one near the lens read as a kite in the sky, a white lump (Q62) and a leaf on
    # the monk's face (Q72)
    FX.leaves('fx_leaves', (-10, 1.0, 0.05), (10, WY - 0.3, 3.0), count=24, wind=(1.4, 0.15, -0.25), coll=fxc)
    FX.birds('fx_pigeons', (-18, -1, 6.5), (18, 1, 9.0), count=3, span=0.55, flap_hz=5.0, rgb=(0.45, 0.47, 0.50), period=3.5, coll=fxc, seed=4)
    # Rick's #1 env FX (Q4/S-A2): soft sun shafts slanting down past the bell tower onto the gate (S02)
    FX.light_rays('fx_rays', (3.2, WY + 0.6, 5.2), tuple(-sun_dir), length=6.0, width=1.6, count=4, coll=fxc, rgb=(1.0, 0.86, 0.62), strength=0.16); bpy.data.objects['fx_rays']['source'] = 'GT_sun'
    FX.motes('fx_dust', (-6, 0.9, 0.2), (6, WY - 0.3, 3.0), count=130, size=0.005, vel=(0.10, 0.02, 0.01), turb=0.2, coll=fxc, rgb=(1.0, 0.9, 0.75), emit=0.05)
    # ---- marks + cams
    S.empty('MARK_gate_center', (0, WY - 0.1, 0.06)); S.empty('MARK_monk', (0, 0.6, 0.06))
    S.empty('MARK_soldier_L', (-1.1, WY - 0.4, 0.06)); S.empty('MARK_soldier_R', (1.1, WY - 0.4, 0.06)); S.empty('MARK_march_end', (8, -0.5, 0.06))
    cams = {'CAM_gate_wide_low': ((0.4, -8.6, 0.7), (97, 0, 0), 18), 'CAM_gate_medium': ((0.3, -2.6, 1.45), (88, 0, 4), 32),
            'CAM_lock_close': ((1.62, WY + RC - 1.35, 1.38), (82, 0, 10), 40), 'CAM_gate_high': ((-2.0, -9.0, 4.5), (70, 0, -10), 24),
            # three-quarter view: monk (MARK_monk) in front of the gate edge with the town and sky behind him (draft fault L5)
            'CAM_gate_town': ((2.0, -0.6, 1.0), (92, 0, 62), 24)}
    for n, (loc, rot, lens) in cams.items():
        cd = bpy.data.cameras.new(n); cd.lens = lens; co = bpy.data.objects.new(n, cd); co.location = loc
        co.rotation_euler = tuple(math.radians(a) for a in rot); S.link(co, S.coll('MARKS'))
    sc.camera = bpy.data.objects['CAM_gate_wide_low']
    # puff cards of the slam burst face the wide camera (they follow whichever camera object is passed)
    slam = int(os.environ.get('GATE_SLAM_F', '40'))
    FX.burst('fx_slamdust', (0, WY + RC - 0.45, 0.12), frame=slam, count=30, speed=1.8, r0=0.12, r1=0.6, coll=fxc,
             cam=bpy.data.objects['CAM_gate_wide_low'], rgb=(0.78, 0.70, 0.56))
    return sc

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    outb = a[0]; build()
    import gate_look; gate_look.apply('SET_GATE')   # Rick set look (ashlar, varied stone, banners, verges, AO, rickify)
    dress_lawns()
    import rick_props; rick_props.install_gate()   # lock, keyhole and key as one matched part (set-look thread, owner note 26)
    import setcheck; setcheck.all_sets('SET_GATE')   # coplanar, floating props, black slabs, light sources (owner Dec 20)
    import foliage_pass; print('FOLIAGE', foliage_pass.apply())   # Rick-like bushes, trees and grass (owner Dec 22), after the gates: they judge the props
    try: bpy.ops.file.pack_all()
    except Exception as e: print('PACK_WARN', e)
    bpy.ops.wm.save_as_mainfile(filepath=outb, compress=True)
    if '--still' in a:
        i = a.index('--still'); bpy.context.scene.frame_set(int(os.environ.get('FRAME', '46')))
        for cam in a[i + 2].split(','): S.still(a[i + 1].replace('.png', f'_{cam}.png'), cam, int(a[i + 3]), int(a[i + 4]))
    print('GATE_OK', outb)

"""S257 v5sets: Thursday set tells from the v4 blind test (AG T225 12/12 tellable; AG T218 props; Codex T221 day fill).
  blender -b <blend> -P sets-kit/v5sets.py -- [SAVE=out.blend] [V5INK=1] [V5FLAKE=.4] [V5FILL=1.5]
A) V5INK=1: set/prop inverted-hull ink (*_ink meshes NOT in character collections CHR_/SHC_/LL_chr*) render off. Rick's newest
   semi-real tier (owner card Dec 14: no ink on sets) has no outlines on sets or props (AG T218: our mailboxes have one).
B) V5FLAKE=k: falling snow flakes (S##_fl<n>, 4-5 cm spheres) scaled x k: read as "floating white orbs" (T225, 2/33/53 s).
C) V5FILL=k (day blends only, filename has 'day'): world lighting key at frame 0 x k (Codex T221: fill/sun .25 vs Rick .39);
   sun unchanged. 0/1 = off.
Idempotent (stored originals). Restores the current frame. Prints V5SETS_OK."""
import bpy, sys, re, os
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
E = lambda k, d: a.get(k, d)
sc = bpy.context.scene; F = sc.frame_current; O = bpy.data.objects
nink = nfl = 0
if E("V5INK", "1") == "1":
    for o in O:
        if o.type != "MESH" or not o.name.endswith("_ink"): continue
        if any(c.name.startswith(("CHR_", "SHC_", "LL_chr")) for c in o.users_collection): continue
        if not o.hide_render:
            o.hide_render = True; nink += 1
        ad = o.animation_data
        if ad and ad.action:
            fc = ad.action.fcurves.find("hide_render")
            if fc and ad.action.users <= 1: ad.action.fcurves.remove(fc)
k = float(E("V5FLAKE", ".4"))
for o in O:
    if re.match(r"^S\d\d_fl\d+$", o.name):
        if "v5s" not in o: o["v5s"] = list(o.scale)
        o.scale = [v * k for v in o["v5s"]]; nfl += 1
fill = float(E("V5FILL", "1.5"))
if fill not in (0, 1) and "day" in os.path.basename(bpy.data.filepath).lower():
    wa = sc.world.node_tree.animation_data
    for fc in (wa.action.fcurves if wa and wa.action else []):
        k0 = fc.keyframe_points[0]
        if "v5fill0" not in sc: sc["v5fill0"] = k0.co[1]
        d = sc["v5fill0"] * fill - k0.co[1]; k0.co[1] += d; k0.handle_left[1] += d; k0.handle_right[1] += d; fc.update()
        print("V5FILL world key0", round(sc["v5fill0"], 3), "->", round(k0.co[1], 3))
# D) S27 bookshop window: M_shopshelf0-2 are solid 1 x .3 x 2.2 m boxes = "blank brown monolith slabs" behind the payoff poster
#    (T225, 58 s). Turn each into a filled bookcase: 5 shelf boards + rows of books (seeded, Rick muted spines), one mesh per case.
import bmesh, random
def _mat(name, rgb, rough=.7):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = rgb + (1,); b.inputs["Roughness"].default_value = rough
    return m
nbk = 0
if E("V5BOOKS", "1") == "1":
    SPINE = [(.42, .08, .06), (.10, .22, .14), (.08, .12, .30), (.55, .38, .12), (.30, .10, .18), (.62, .55, .42), (.18, .16, .14)]
    mats = [_mat("v5_spine%d" % i, c) for i, c in enumerate(SPINE)] + [_mat("v5_board", (.20, .11, .06), .8)]
    for i in range(3):
        sh = O.get("M_shopshelf%d" % i)
        if not sh or ("v5books_%d" % i) in O: continue
        from mathutils import Vector
        bb = [sh.matrix_world @ Vector(c) for c in sh.bound_box]
        x0, x1 = min(v.x for v in bb), max(v.x for v in bb); y0 = min(v.y for v in bb); z1 = max(v.z for v in bb)
        rnd = random.Random(27 + i); bm = bmesh.new(); mi = []
        def box(xa, xb, ya, yb, za, zb, m):
            vs = [bm.verts.new((x, y, z)) for x in (xa, xb) for y in (ya, yb) for z in (za, zb)]
            for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
                bm.faces.new([vs[j] for j in f]); mi.append(m)
        rows = [0.08 + r * (z1 - 0.2) / 5 for r in range(5)]
        for z in rows:
            box(x0, x1, y0 - .04, y0 + .25, z - .03, z, 7)                       # board, a little proud of the case
            x = x0 + .03
            while x < x1 - .05:
                if rnd.random() < .07: x += rnd.uniform(.04, .12); continue      # gaps
                w = rnd.uniform(.025, .06); h = rnd.uniform(.17, .30) * min(1, (z1 - .2) / 5 / .32)
                lean = 0
                box(x, x + w, y0 - .01 - rnd.uniform(0, .02), y0 + .2, z, z + h, rnd.randrange(7)); x += w + .003; nbk += 1
        me = bpy.data.meshes.new("v5books_%d" % i); bm.to_mesh(me); bm.free()
        for m in mats: me.materials.append(m)
        for f, m in zip(me.polygons, mi): f.material_index = m
        ob = bpy.data.objects.new("v5books_%d" % i, me)
        for c in sh.users_collection: c.objects.link(ob)
        sh.data.materials[0] = mats[7] if sh.data.materials else None
    print("V5BOOKS", nbk)
# E) flat painted booth (T225 "untextured red booth" 8/43 s): vertical painted planks with dark seams (~.04 HW) + broad tonal
#    patches (.2-.6 HW, AG T211), multiplied into the base colour before the set saturation node. V5PLANK="mat:plank_m,...".
def planks(mt, w):
    nt = mt.node_tree; N, L = nt.nodes, nt.links
    if any(n.get("v5plank") for n in N): return False
    p = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None); bc = p.inputs["Base Color"] if p else None
    if bc is None or not bc.is_linked: return False
    src = bc.links[0].from_socket
    tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"
    wv.wave_profile = "SAW"; wv.inputs["Scale"].default_value = 1.0 / w; wv.inputs["Distortion"].default_value = .6
    wv.inputs["Detail"].default_value = 0.0
    mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = .90; mr.inputs[2].default_value = .97; mr.inputs[3].default_value = 1.0; mr.inputs[4].default_value = .45
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.2; nz.inputs["Detail"].default_value = 1.0
    mr2 = N.new("ShaderNodeMapRange"); mr2.inputs[3].default_value = .78; mr2.inputs[4].default_value = 1.12
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.0; mx["v5plank"] = 1
    L.new(tc.outputs["Object"], wv.inputs["Vector"]); L.new(wv.outputs["Fac"], mr.inputs[0])
    L.new(tc.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs["Fac"], mr2.inputs[0])
    L.new(mr.outputs[0], mul.inputs[0]); L.new(mr2.outputs[0], mul.inputs[1])
    L.new(src, mx.inputs[6]); L.new(mul.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], bc)
    return True
for t in [x for x in E("V5PLANK", "hutred:.13").split(",") if ":" in x]:
    n_, w_ = t.split(":"); mt = bpy.data.materials.get(n_)
    if mt and mt.use_nodes and planks(mt, float(w_)): print("V5PLANK", n_, w_)
# F) flat yellow window fills on the painted facade cards (fac*.png; T225 23/53 s): per window a warm top-lit gradient,
#    side curtains and a darker lower band (Rick lit windows read as lit rooms, not flat yellow). V5WIN=0 off.
import numpy as np
def runpos(m, axis):
    if axis == 0: return runpos(m.T, 1).T
    H, W = m.shape; idx = np.broadcast_to(np.arange(W), (H, W))
    prev = np.zeros_like(m); prev[:, 1:] = m[:, :-1]; nxt = np.zeros_like(m); nxt[:, :-1] = m[:, 1:]
    st = np.maximum.accumulate(np.where(m & ~prev, idx, -1), axis=1)
    en = np.minimum.accumulate(np.where(m & ~nxt, idx, W + 1)[:, ::-1], axis=1)[:, ::-1]
    return np.clip((idx - st) / np.maximum(en - st, 1), 0, 1)
def litwin(a):   # a: HxWx3 float 0..1 (sRGB), row 0 = TOP
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r > .72) & (g > .55) & (b < .62) & (r - b > .25) & (g < r + .02)
    # open small gaps (speckle inside panes) by a 3x3 majority
    def mx(x, r, ax, op):
        p = np.pad(x, [(r, r) if i == ax else (0, 0) for i in (0, 1)], constant_values=(op is np.logical_and))
        o = x.copy()
        for d in range(-r, r + 1):
            sl = [slice(None), slice(None)]; sl[ax] = slice(r + d, r + d + x.shape[ax]); o = op(o, p[tuple(sl)])
        return o
    R = 5
    for ax in (0, 1): m = mx(m, R, ax, np.logical_or)
    for ax in (0, 1): m = mx(m, R, ax, np.logical_and)
    u = runpos(m, 1); v = runpos(m, 0)
    m &= (r - b > .12) & (b < .7)   # shade only warm pane pixels (specks inside panes keep the run, frames stay white)
    f = (0.72 + 0.38 * (1 - v)) * (1 - 0.30 * (2 * u - 1) ** 2)
    cur = (u < .16) | (u > .84); f = np.where(cur, f * .62, f)
    low = v > .80; f = np.where(low, f * .62, f)
    out = a.copy(); tint = np.stack([np.ones_like(f), np.where(cur | low, .86, .97), np.where(cur | low, .70, .90)], -1)
    out[m] = np.clip(a[m] * (f[m, None] * tint[m]), 0, 1)
    return out, int(m.sum())

nwin = 0
if E("V5WIN", "1") == "1":
    for im in bpy.data.images:
        if not re.match(E("V5WINIMG", r"^fac"), im.name) or im.get("v5win") or im.size[0] == 0: continue
        W_, H_ = im.size; px = np.empty(W_ * H_ * 4, np.float32); im.pixels.foreach_get(px); px = px.reshape(H_, W_, 4)
        rgb = px[::-1, :, :3].astype(np.float64); out, c = litwin(rgb)
        if c < 2000 or c > .30 * W_ * H_:   # specks only, or a YELLOW-PAINTED facade (facR1/facRN1): leave the image alone
            print("V5WIN skip", im.name, c); continue
        px[::-1, :, :3] = out; im.pixels.foreach_set(px.ravel())
        if im.packed_file is not None: im.pack()
        im["v5win"] = 1; nwin += 1; print("V5WIN", im.name, c)
sc.frame_set(F)
if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
print("V5SETS_OK ink_off", nink, "flakes", nfl)

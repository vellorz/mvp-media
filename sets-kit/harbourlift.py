"""S222 harbourlift: post-pass for built pilot blends, Codex T113 section 1 (harbour exteriors merge into black).
Per harbour shot (set letter W by camera-ray majority, or SHOTS=S04,S07):
  1) camera-side sky fill: AREA light riding with the shot camera (0.4 m above, aimed down the view axis),
     blue-white, energy HLFILL W, visible only inside that shot (hide_render keyed, CONSTANT).
  2) depth haze: compositor Mist pass -> mix toward the horizon colour HLHZ by HLMIST (0.30) between
     HLM0 (12 m) and HLM0+HLMD (100 m); factor keyed per shot so other shots are untouched.
Usage: blender -b X.blend -P sets-kit/harbourlift.py -- [SAVE=X.blend] [SHOTS=..] [HLFILL=450] [HLSIZE=6] [HLUP=1.0] [HLCHARS=0]
       [HLBACK=0 plate light, opt-in] [HLPLATE=1.0 plate material value lift, opt-in: ray can hit water/mountain]
       [HLMIST=0.30] [HLM0=12] [HLMD=88] [HLHZ=.72,.80,.90] [HLSET=W]
Idempotent: removes earlier rkHL_* lights and the rkHL mist nodes first. Prints HARBOURLIFT_OK n."""
import bpy, sys, json, math
from mathutils import Vector
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
E = lambda k, d: a.get(k, d)
sc = bpy.context.scene
shots = json.loads(sc["shots"]) if isinstance(sc.get("shots"), str) else dict(sc["shots"])
SET = E("HLSET", "W")

def set_letter(shot):
    cam = bpy.data.objects.get("cam_" + shot)
    if cam is None: return None
    f0, f1 = shots[shot]; sc.frame_set((f0 + f1) // 2); dg = bpy.context.evaluated_depsgraph_get()
    mw = cam.matrix_world; o = mw.translation; fr = [mw @ v for v in cam.data.view_frame(scene=sc)]
    cnt = {}
    for u in (.2, .35, .5, .65, .8):
        for v in (.2, .35, .5, .65, .8):
            p = fr[2].lerp(fr[1], u).lerp(fr[3].lerp(fr[0], u), v)
            hit, loc, n, i, ob, m = sc.ray_cast(dg, o, (p - o).normalized(), distance=300)
            if hit and ob and ob.name[:1].isupper() and not (ob.name[:1] == "S" and ob.name[1:3].isdigit()) and not ob.name.startswith("CS_"):
                cnt[ob.name[0]] = cnt.get(ob.name[0], 0) + 1
    return max(cnt, key=cnt.get) if cnt else None

want = [s for s in E("SHOTS", "").split(",") if s] or [s for s in shots if set_letter(s) == SET]
print("HARBOURLIFT shots", want)
for ob in [o for o in bpy.data.objects if o.name.startswith("rkHL_")]: bpy.data.objects.remove(ob, do_unlink=True)

def key_vis(ob, f0, f1):
    ob.hide_render = True; ob.keyframe_insert("hide_render", frame=0)
    ob.hide_render = False; ob.keyframe_insert("hide_render", frame=f0)
    ob.hide_render = True; ob.keyframe_insert("hide_render", frame=f1 + 1)
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

fill = float(E("HLFILL", "450")); size = float(E("HLSIZE", "6"))
import re as _re
_cp = _re.compile(r"^S\d\d_")
_chars = bpy.data.collections.get("rkHL_chars") or bpy.data.collections.new("rkHL_chars")
for o in list(_chars.objects): _chars.objects.unlink(o)
def _is_char(o):
    p = o
    while p is not None:
        if _cp.match(p.name): return True
        p = p.parent
    return False
for o in sc.objects:
    if o.type in ("MESH", "CURVE", "FONT", "SURFACE") and _is_char(o): _chars.objects.link(o)
print("HARBOURLIFT char objects excluded", len(_chars.objects))
for s in want:
    cam = bpy.data.objects["cam_" + s]; f0, f1 = shots[s]
    ld = bpy.data.lights.new("rkHL_fill_" + s, "AREA"); ld.energy = fill; ld.size = size; ld.color = (0.85, 0.92, 1.0)
    try: ld.cycles.cast_shadow = False
    except Exception: pass
    lo = bpy.data.objects.new("rkHL_fill_" + s, ld); sc.collection.objects.link(lo)
    lo.parent = cam; lo.location = (0, float(E("HLUP", "1.0")), 0.3); lo.rotation_euler = (0, 0, 0)   # camera local: area light faces -Z = view axis
    lo.visible_camera = False; lo.visible_glossy = False
    if E("HLCHARS", "0") != "1":   # light linking: the fill never touches character cards (they keep their drawn values)
        lo.light_linking.receiver_collection = _chars
        for it in _chars.collection_objects: it.light_linking.link_state = "EXCLUDE"
    key_vis(lo, f0, f1)
    bk = float(E("HLBACK", "0"))   # S223 plate fill: lights the background behind the actor (faces: Rick keeps the plate behind a character mid-value)
    sc.frame_set((f0 + f1) // 2); _dg = bpy.context.evaluated_depsgraph_get(); _mw = cam.matrix_world
    _dir = (_mw.to_3x3() @ Vector((0, 0, -1))).normalized(); _o = _mw.translation.copy(); _d = 0.0
    for _k in range(12):   # skip character cards / their shadows: we want the set plate behind the actor
        _hit, _loc, _n, _i, _ob, _m = sc.ray_cast(_dg, _o, _dir, distance=200)
        if not _hit: _d = 0.0; break
        _oo = _ob.original if hasattr(_ob, "original") else _ob
        _solid = any(sl.material and sl.material.use_nodes and any(n.type == "BSDF_PRINCIPLED" for n in sl.material.node_tree.nodes) for sl in getattr(_oo, "material_slots", []))
        if _is_char(_oo) or _oo.name.startswith("CS_") or _oo.name.startswith("rkSP_") or "fog" in _oo.name.lower() or not _solid: _o = _loc + _dir * 0.02; continue
        _d = (_loc - _mw.translation).length; break
    _plate = _oo if _d > 0 else None
    if _plate is not None and _d >= 6.0 and float(E("HLPLATE", "1.0")) != 1.0:   # S224 lift the plate material behind the actor (very dark hull albedo ignores fill light)
        for _sl in getattr(_plate, "material_slots", []):
            _mt = _sl.material
            if not _mt or not _mt.use_nodes or _mt.get("rkHL_plate"): continue
            _bs = next((n for n in _mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if _bs is None: continue
            _in = _bs.inputs["Base Color"]; _hs = _mt.node_tree.nodes.new("ShaderNodeHueSaturation"); _hs.name = "rkHL_plate"
            _hs.inputs["Value"].default_value = float(E("HLPLATE", "1.0"))
            if _in.links: _mt.node_tree.links.new(_in.links[0].from_socket, _hs.inputs["Color"])
            else: _hs.inputs["Color"].default_value = _in.default_value
            _mt.node_tree.links.new(_hs.outputs["Color"], _in); _mt["rkHL_plate"] = 1
            print("HARBOURLIFT plate", s, _plate.name, _mt.name)
    if _d < 6.0: bk = 0.0   # background already close (S07 ship): no plate light
    _pos = _d * 0.6; bk = bk * max(1.0, ((_d - _pos) / 4.0) ** 2)
    print("HARBOURLIFT back", s, "plate dist", round(_d, 1), "light at", round(_pos, 1), "W", round(bk))
    if bk > 0:
        bd = bpy.data.lights.new("rkHL_back_" + s, "AREA"); bd.energy = bk; bd.size = 8; bd.color = (0.9, 0.94, 1.0)
        try: bd.cycles.cast_shadow = False
        except Exception: pass
        bo = bpy.data.objects.new("rkHL_back_" + s, bd); sc.collection.objects.link(bo)
        bo.parent = cam; bo.location = (0, 1.2, -_pos)
        bo.visible_camera = False; bo.visible_glossy = False
        if E("HLCHARS", "0") != "1": bo.light_linking.receiver_collection = _chars
        key_vis(bo, f0, f1)

# depth haze
mist = float(E("HLMIST", "0.30"))
if mist > 0 and want:
    for vl in sc.view_layers: vl.use_pass_mist = True
    w = sc.world; w.mist_settings.start = float(E("HLM0", "12")); w.mist_settings.depth = float(E("HLMD", "88")); w.mist_settings.falloff = "QUADRATIC"
    sc.use_nodes = True; nt = sc.node_tree; N, L = nt.nodes, nt.links
    rl = next((n for n in N if n.type == "R_LAYERS" and n.layer == bpy.context.view_layer.name), None) or next(n for n in N if n.type == "R_LAYERS")
    comp = next(n for n in N if n.type == "COMPOSITE")
    _old = N.get("rkHL_mix")   # S228 idempotency fix: a re-run must re-attach to what fed the OLD mix (the rickfinish grade), not the raw render
    src = (_old.inputs[1].links[0].from_socket if _old and _old.inputs[1].links else
           comp.inputs["Image"].links[0].from_socket if comp.inputs["Image"].links else rl.outputs["Image"])
    for n in [n for n in N if n.name.startswith("rkHL")]: N.remove(n)
    mul = N.new("CompositorNodeMath"); mul.name = "rkHL_mistfac"; mul.operation = "MULTIPLY"; mul.use_clamp = True
    L.new(rl.outputs["Mist"], mul.inputs[0]); mul.inputs[1].default_value = 0.0
    mix = N.new("CompositorNodeMixRGB"); mix.name = "rkHL_mix"; mix.blend_type = "MIX"
    hz = [float(x) for x in E("HLHZ", ".72,.80,.90").split(",")]; mix.inputs[2].default_value = (*hz, 1)
    L.new(mul.outputs[0], mix.inputs[0]); L.new(src, mix.inputs[1])
    for tgt in [n for n in N if n.type in ("COMPOSITE", "VIEWER")]:
        if tgt.inputs["Image"].links and tgt.inputs["Image"].links[0].from_socket == src or not tgt.inputs["Image"].links:
            L.new(mix.outputs[0], tgt.inputs["Image"])
    # per-shot factor keys (CONSTANT): mist only inside the harbour shots
    sk = mul.inputs[1]; sk.default_value = 0.0; sk.keyframe_insert("default_value", frame=0)
    for s in want:
        f0, f1 = shots[s]
        sk.default_value = mist; sk.keyframe_insert("default_value", frame=f0)
        sk.default_value = 0.0; sk.keyframe_insert("default_value", frame=f1 + 1)
    if nt.animation_data and nt.animation_data.action:
        for fc in nt.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
# S228 set-only saturation (Reykjavik audit: harbour sat .24-.30 vs Rick .51-.63; cloud stills median .22 vs Rick .27-.42).
# Applied in the MATERIALS of set objects with the harbour letter (W*) only, so character cards/skin are never recoloured (rule 355).
# Materials shared with any non-W object are skipped. HLSETSAT=1.0 turns it off. Idempotent (rkHL_sat tag holds the value).
_sat = float(E("HLSETSAT", "1.6")); _users = {}   # S229: 1.45 and 2.0 both won 6/6 two-order reads vs off; 2.0 reads orange-cast on S07
for _o in bpy.data.objects:
    if _o.type != "MESH": continue
    for _sl in _o.material_slots:
        if _sl.material: _users.setdefault(_sl.material.name, set()).add(_o.name[:1] if not _is_char(_o) else "#")
_nsat = 0
for _mn, _ls in _users.items():
    if not _ls or not _ls <= set(E("HLSATSETS", "WD")): continue   # S234: other set letters opt-in (e.g. WD = harbour + street)
    _mt = bpy.data.materials[_mn]
    if not _mt.use_nodes: continue
    _bs = next((n for n in _mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if _bs is None: continue
    _hs = _mt.node_tree.nodes.get("rkHL_sat")
    if _hs is None:
        if _sat == 1.0: continue
        _in = _bs.inputs["Base Color"]; _hs = _mt.node_tree.nodes.new("ShaderNodeHueSaturation"); _hs.name = "rkHL_sat"
        if _in.links: _mt.node_tree.links.new(_in.links[0].from_socket, _hs.inputs["Color"])
        else: _hs.inputs["Color"].default_value = _in.default_value
        _mt.node_tree.links.new(_hs.outputs["Color"], _in)
    _hs.inputs["Saturation"].default_value = _sat; _nsat += 1
print("HARBOURLIFT setsat", _sat, "materials", _nsat)
# S231 HLQUAY=flags: the pilot quay's hex tiles with thick dark-purple joints read as a game asset (Reykjavik audit). Rick's
# dock/yard ground (r22_019, r23_007) = large rectangular stone flags, thin joints only a little darker than the stone, soft
# value variation. Swaps the material of HLQUAYOBJ (default W_quay) for a procedural flagstone; HLQUAY=0 keeps the original.
if E("HLQUAY", "flags") == "flags" and bpy.data.objects.get(E("HLQUAYOBJ", "W_quay")):
    _q = bpy.data.objects[E("HLQUAYOBJ", "W_quay")]
    _m = bpy.data.materials.get("rkHL_flags")
    if _m is None:
        _m = bpy.data.materials.new("rkHL_flags"); _m.use_nodes = True; _N, _L = _m.node_tree.nodes, _m.node_tree.links; _p = _N["Principled BSDF"]
        _tc = _N.new("ShaderNodeTexCoord"); _br = _N.new("ShaderNodeTexBrick"); _br.offset = 0.5; _br.squash = 1.0
        _c1 = [float(x) for x in E("HLQC1", ".46,.43,.39").split(",")]; _c2 = [float(x) for x in E("HLQC2", ".36,.34,.31").split(",")]
        _br.inputs["Color1"].default_value = (*_c1, 1); _br.inputs["Color2"].default_value = (*_c2, 1)
        _br.inputs["Mortar"].default_value = (*[c * 0.62 for c in _c2], 1); _br.inputs["Scale"].default_value = 1.0
        _br.inputs["Mortar Size"].default_value = float(E("HLQJOINT", "0.012")); _br.inputs["Brick Width"].default_value = float(E("HLQW", "1.1"))
        _br.inputs["Row Height"].default_value = float(E("HLQH", "0.7")); _br.inputs["Mortar Smooth"].default_value = 0.3
        _L.new(_tc.outputs["Object"], _br.inputs["Vector"])
        _nz = _N.new("ShaderNodeTexNoise"); _nz.inputs["Scale"].default_value = 2.5; _nz.inputs["Detail"].default_value = 8; _L.new(_tc.outputs["Object"], _nz.inputs["Vector"])
        _mr = _N.new("ShaderNodeMapRange"); _mr.inputs["To Min"].default_value = 0.82; _mr.inputs["To Max"].default_value = 1.15; _L.new(_nz.outputs["Fac"], _mr.inputs["Value"])
        _mx = _N.new("ShaderNodeMixRGB"); _mx.blend_type = "MULTIPLY"; _mx.inputs["Fac"].default_value = 1.0
        _L.new(_br.outputs["Color"], _mx.inputs["Color1"]); _L.new(_mr.outputs["Result"], _mx.inputs["Color2"])
        _L.new(_mx.outputs["Color"], _p.inputs["Base Color"]); _p.inputs["Roughness"].default_value = 0.85
        _bm = _N.new("ShaderNodeBump"); _bm.inputs["Strength"].default_value = 0.25; _L.new(_br.outputs["Fac"], _bm.inputs["Height"]); _L.new(_bm.outputs["Normal"], _p.inputs["Normal"])
    for _sl in _q.material_slots: _sl.material = _m
    print("HARBOURLIFT quay flags", _q.name)
# S234 HLRECOL="mat:r,g,b[:fac];..." recolour grey set materials (COLOR blend keeps the texture's values, sets hue/chroma).
# Rick's Reykjavik-like streets have painted coloured houses, never a blank grey wall (pilot S11 D_h1_wall).
for _spec in [x for x in E("HLRECOL", "D_h1_wall:.70,.20,.14:.75").split(";") if x]:
    _parts = _spec.split(":"); _mt = bpy.data.materials.get(_parts[0])
    if not _mt or not _mt.use_nodes: continue
    _col = [float(x) for x in _parts[1].split(",")]; _fac = float(_parts[2]) if len(_parts) > 2 else 0.75
    _bs = next((n for n in _mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if _bs is None: continue
    _mx = _mt.node_tree.nodes.get("rkHL_recol")
    if _mx is None:
        _in = _bs.inputs["Base Color"]; _mx = _mt.node_tree.nodes.new("ShaderNodeMixRGB"); _mx.name = "rkHL_recol"; _mx.blend_type = "COLOR"
        if _in.links: _mt.node_tree.links.new(_in.links[0].from_socket, _mx.inputs["Color1"])
        else: _mx.inputs["Color1"].default_value = _in.default_value
        _mt.node_tree.links.new(_mx.outputs["Color"], _in)
    _mx.inputs["Fac"].default_value = _fac; _mx.inputs["Color2"].default_value = (*_col, 1)
    print("HARBOURLIFT recol", _mt.name, _col, _fac)
# S235 HLVAL="mat:value;..." lift/lower a set material's albedo value (HueSat Value), e.g. the near-black pilot coffee table.
for _spec in [x for x in E("HLVAL", "").split(";") if x]:
    _mn, _v = _spec.split(":"); _mt = bpy.data.materials.get(_mn)
    if not _mt or not _mt.use_nodes: continue
    _bs = next((n for n in _mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if _bs is None: continue
    _hv = _mt.node_tree.nodes.get("rkHL_val")
    if _hv is None:
        _in = _bs.inputs["Base Color"]; _hv = _mt.node_tree.nodes.new("ShaderNodeHueSaturation"); _hv.name = "rkHL_val"
        if _in.links: _mt.node_tree.links.new(_in.links[0].from_socket, _hv.inputs["Color"])
        else: _hv.inputs["Color"].default_value = _in.default_value
        _mt.node_tree.links.new(_hv.outputs["Color"], _in)
    _hv.inputs["Value"].default_value = float(_v); print("HARBOURLIFT val", _mn, _v)
# S239 HLSHIP=1 opt-in (S239 visual: weak hull change, gold band streaks on S07 deck; not baked) (AG T135: Rick ships = chunky painted-band hulls, cream/ochre matte sails, bright turquoise water,
# lifted blacks). Material passes only (the galleon's masts live in its rigging mesh, so rigging stays; asset thread asked
# for an own-built Rick ship). Hull: object-Z band ramp (charcoal wood / terracotta / gold trim) OVERLAY-mixed over the
# texture + value lift; sails: cream COLOR blend + value lift; water (HLWATER objects' materials): turquoise COLOR blend.
def _mixin(mt, tag, build):
    if not mt or not mt.use_nodes: return False
    bs = next((n for n in mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if bs is None or mt.node_tree.nodes.get(tag): return False
    N, L = mt.node_tree.nodes, mt.node_tree.links; inp = bs.inputs["Base Color"]
    src = inp.links[0].from_socket if inp.links else None
    out = build(N, L, src, tuple(inp.default_value)); out.node.name = tag if out.node.name != tag else out.node.name
    L.new(out, inp); return True
if E("HLSHIP", "0") == "1":
    for _o in [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith(("W_ship", "W_boat"))]:
        _hull = _o.name.endswith(("_hull", "_aft", "_deck")); _sail = _o.name.endswith("_sails")
        if not (_hull or _sail): continue
        _bb = [_o.matrix_world @ Vector(c) for c in _o.bound_box]; _z0, _z1 = min(v.z for v in _bb), max(v.z for v in _bb)
        for _sl in _o.material_slots:
            _mt = _sl.material
            if _hull:
                def _b(N, L, src, dv, _z0=_z0, _z1=_z1):
                    tc = N.new("ShaderNodeNewGeometry"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Position"], sep.inputs[0])
                    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = _z0; mr.inputs["From Max"].default_value = _z1; L.new(sep.outputs["Z"], mr.inputs["Value"])
                    cr = N.new("ShaderNodeValToRGB"); e = cr.color_ramp; e.interpolation = "CONSTANT"
                    e.elements[0].position = 0.0; e.elements[0].color = (.42, .12, .07, 1)          # terracotta below the wale
                    e.elements[1].position = 0.30; e.elements[1].color = (.80, .62, .22, 1)         # gold trim stripe
                    e.elements.new(0.34).color = (.24, .15, .09, 1)                                  # warm wood upper hull
                    e.elements.new(0.80).color = (.80, .62, .22, 1); e.elements.new(0.83).color = (.30, .18, .10, 1)
                    L.new(mr.outputs["Result"], cr.inputs["Fac"])
                    mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "OVERLAY"; mx.inputs["Fac"].default_value = float(E("HLSHIPF", "0.85"))
                    if src: L.new(cr.outputs["Color"], mx.inputs["Color1"]); hv = N.new("ShaderNodeHueSaturation"); hv.inputs["Value"].default_value = float(E("HLSHIPV", "2.2")); L.new(src, hv.inputs["Color"]); L.new(hv.outputs["Color"], mx.inputs["Color2"])
                    else: L.new(cr.outputs["Color"], mx.inputs["Color1"]); mx.inputs["Color2"].default_value = (.5, .5, .5, 1)
                    mx.name = "rkHL_ship"; return mx.outputs["Color"]
                _mixin(_mt, "rkHL_ship", _b)
            else:
                def _b(N, L, src, dv):
                    mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "COLOR"; mx.inputs["Fac"].default_value = 0.8; mx.inputs["Color2"].default_value = (.86, .74, .52, 1)
                    hv = N.new("ShaderNodeHueSaturation"); hv.inputs["Value"].default_value = 1.35
                    if src: L.new(src, mx.inputs["Color1"])
                    else: mx.inputs["Color1"].default_value = dv
                    L.new(mx.outputs["Color"], hv.inputs["Color"]); hv.name = "rkHL_ship"; return hv.outputs["Color"]
                _mixin(_mt, "rkHL_ship", _b)
        print("HARBOURLIFT ship", _o.name)
    for _wn in [x for x in E("HLWATER", "W_water").split(",") if x]:
        _wo = bpy.data.objects.get(_wn)
        if not _wo: continue
        for _sl in _wo.material_slots:
            def _b(N, L, src, dv):
                mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "COLOR"; mx.inputs["Fac"].default_value = float(E("HLWATERF", "0.8"))
                mx.inputs["Color2"].default_value = tuple(float(x) for x in E("HLWATERC", ".10,.62,.72").split(",")) + (1,)
                if src: L.new(src, mx.inputs["Color1"])
                else: mx.inputs["Color1"].default_value = dv
                hv = N.new("ShaderNodeHueSaturation"); hv.inputs["Value"].default_value = float(E("HLWATERV", "1.4")); L.new(mx.outputs["Color"], hv.inputs["Color"]); hv.name = "rkHL_ship"
                return hv.outputs["Color"]
            if _mixin(_sl.material, "rkHL_ship", _b): print("HARBOURLIFT water", _wn, _sl.material.name)
print("HARBOURLIFT_OK", len(want))
if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))

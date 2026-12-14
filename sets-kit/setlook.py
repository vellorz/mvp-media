"""S201 setlook.py: Codex T095 rows 3 + 7 as a post-pass on built blends (A/B before baking).
QUIETBG: busy backdrop materials (wallpaper etc., regex QBRE) get saturation x QBSAT and value x QBVAL so the
         background stops out-shouting the characters (Codex: wallpaper sat x.55, -0.5 EV).
MATTE:   set materials (objects not belonging to a shot/character) get roughness >= MROUGH and
         Specular IOR Level <= MSPEC (Codex: upholstery/painted wood rough .75-.9, spec .1-.2).
usage: blender -b x.blend -P sets-kit/setlook.py -- QUIETBG=1 MATTE=1 [SAVE=y.blend]   (idempotent: tags materials)
"""
import bpy, sys, os, re
ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
SETOBJ = lambda o: o.type == "MESH" and not re.match(r"^(S\d\d|CS_|rkSP_)", o.name)

def set_mats():
    ms = set()
    for o in bpy.data.objects:
        if SETOBJ(o):
            for s in o.material_slots:
                if s.material and s.material.use_nodes: ms.add(s.material)
    return ms

def quiet(m, sat, val):
    if m.get("rk_quiet"): return False
    p = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not p: return False
    sock = p.inputs["Base Color"]; N, L = m.node_tree.nodes, m.node_tree.links
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat; hs.inputs["Value"].default_value = val
    if sock.is_linked:
        src = sock.links[0].from_socket; L.new(src, hs.inputs["Color"])
    else:
        hs.inputs["Color"].default_value = sock.default_value
    L.new(hs.outputs["Color"], sock); m["rk_quiet"] = 1; return True

def matte(m, rough, spec):
    if m.get("rk_matte"): return False
    hit = False
    for p in [n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"]:
        r = p.inputs["Roughness"]
        if not r.is_linked and r.default_value < rough: r.default_value = rough; hit = True
        s = p.inputs.get("Specular IOR Level")
        if s and not s.is_linked and s.default_value > spec: s.default_value = spec; hit = True
        if p.inputs["Metallic"].default_value > 0.5: return False   # keep brass/iron as metal
    m["rk_matte"] = 1; return hit

def main():
    ms = set_mats(); nq = nm = 0
    if E("QUIETBG", "1") == "1":
        rx = re.compile(E("QBRE", r"^(wp_|wallpaper|pillow|cushion)"), re.I)
        for m in ms:
            if rx.search(m.name):
                sat = float(E("QBSAT", "0.55")) if not re.search("pillow|cushion", m.name, re.I) else float(E("QBPSAT", "0.65"))
                nq += quiet(m, sat, float(E("QBVAL", "0.72")))
    if E("MATTE", "1") == "1":
        for m in ms: nm += matte(m, float(E("MROUGH", "0.75")), float(E("MSPEC", "0.15")))
    print("SETLOOK_OK quiet", nq, "matte", nm)
    if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
main()

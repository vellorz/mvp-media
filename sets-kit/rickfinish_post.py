"""Rick finish as a POST-PASS on an existing .blend (Dec 9 2026, sets thread).
  blender -b scene.blend -P rickfinish_post.py -- [KEY=VAL ...]      (then render / save as usual)
  blender -b scene.blend -P rickfinish_post.py -- SAVE=out.blend MODE=day
Does, for every scene (or SCENES=a,b): painted cloud layer in the world (PSKY=1 default; needs a world whose
Background colour comes from a node, e.g. a gradient; a plain colour gets a gradient first), warm-key/cool-fill
split + vignette + bloom inserted just before the Composite node. MODE=day|night|interior picks Rick-measured
defaults (env/args still override). Idempotent: nodes are tagged rkfin and replaced on a re-run."""
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
kv = dict(a.split("=", 1) for a in args if "=" in a)
MODES = {   # S105 tuning on presets vs Rick #21/#23/#25
    "day": dict(PSKY="1", PSKYCOV="0.5", PSKYSTR="1.0,1.3", PSKYSC="1.3", PSKYL="1.0,.97,.93", PSKYB=".55,.60,.72", FINVIG="0.15", GLOWMIX="-0.6", GLOWSIZE="7"),
    "night": dict(PSKY="1", PSKYCOV="0.55", PSKYL=".30,.34,.46", PSKYB=".07,.09,.16", FINVIG="0.4", FINLIFT=".96,.98,1.06", FINGAIN="1.07,1.0,.92", GLOWMIX="0.0", GLOWSIZE="9", GLOWTH="0.5"),
    "interior": dict(PSKY="0", FINVIG="0.15", FINLIFT="1.05,1.0,.95", FINGAIN="1.10,1.0,.86", GLOWMIX="-0.3", GLOWSIZE="8", GLOWTH="0.7"),
}
for k, v in MODES.get(kv.get("MODE", "day"), {}).items(): os.environ.setdefault(k, v)
for k, v in kv.items(): os.environ[k] = v
import rickfinish as RF

def world_ready(w):
    w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links
    for n in [n for n in N if n.get("rkfin")]: N.remove(n)
    bg = next((n for n in N if n.type == "BACKGROUND"), None)
    if bg and not bg.inputs["Color"].is_linked:   # plain colour -> rgb node so the painted layer has a source
        c = N.new("ShaderNodeRGB"); c["rkfin"] = 1; c.outputs[0].default_value = bg.inputs["Color"].default_value; L.new(c.outputs[0], bg.inputs["Color"])
    return bg

def comp(sc):
    sc.use_nodes = True; N, L = sc.node_tree.nodes, sc.node_tree.links
    for n in [n for n in N if n.get("rkfin")]: N.remove(n)
    cp = next((n for n in N if n.type == "COMPOSITE"), None)
    if cp is None:
        rl = N.new("CompositorNodeRLayers"); cp = N.new("CompositorNodeComposite"); L.new(rl.outputs["Image"], cp.inputs["Image"])
    src = cp.inputs["Image"].links[0].from_socket
    before = set(N)
    img = RF.comp_finish(N, L, src)
    gl = N.new("CompositorNodeGlare"); gl.glare_type = "FOG_GLOW"; gl.quality = "MEDIUM"
    gl.threshold = float(os.environ.get("GLOWTH", "0.85")); gl.size = int(os.environ.get("GLOWSIZE", "7")); gl.mix = float(os.environ.get("GLOWMIX", "-0.7"))
    L.new(img, gl.inputs["Image"]); L.new(gl.outputs["Image"], cp.inputs["Image"])
    for n in set(N) - before: n["rkfin"] = 1
    for v in [n for n in N if n.type == "VIEWER"]: L.new(gl.outputs["Image"], v.inputs[0])

names = kv.get("SCENES")
for sc in bpy.data.scenes:
    if names and sc.name not in names.split(","): continue
    if os.environ.get("PSKY") == "1" and sc.world and kv.get("SKY", "1") == "1":
        w = sc.world
        if world_ready(w): 
            nb = set(w.node_tree.nodes); RF.painted_sky(w)
            for n in set(w.node_tree.nodes) - nb: n["rkfin"] = 1
    sc.cycles.light_sampling_threshold = float(os.environ.get("LIGHTTHR", "0.01"))
    comp(sc); print("RKFIN post-pass applied to", sc.name, kv.get("MODE", "day"))
if "SAVE" in kv: bpy.ops.wm.save_as_mainfile(filepath=kv["SAVE"])

"""PP3 (proposed, props round 2 G42): 2D marks on 3D surfaces like Rick's: impact CRACKS on floors/walls (02, 25),
taped paper SIGNS and sticky NOTES (12), TALLY marks and handwritten numbers (02, 23). All thin meshes laid 2 mm off the
surface, flat dark or paper materials, 'noink'. crack(loc, normal, r, seed, f_on) can pop on at an impact frame."""
import bpy, bmesh, math, random, os
from mathutils import Vector
def _m(name, rgb, rough=0.8, emit=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough
    if emit: p.inputs["Emission Color"].default_value = (*rgb, 1); p.inputs["Emission Strength"].default_value = emit
    return m
def _orient(o, loc, normal):
    n = Vector(normal).normalized(); o.location = Vector(loc) + n * 0.002; o.rotation_euler = n.to_track_quat("Z", "Y").to_euler(); o["noink"] = 1; return o
def _link(name, bm, mat):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o
def crack(loc, normal=(0, 0, 1), r=0.8, seed=1, branches=7, width=0.012, f_on=None, col=(0.06, 0.04, 0.04), name="crack"):
    rnd = random.Random(seed); bm = bmesh.new()
    def seg(a, b, w):
        d = (b - a); n = Vector((-d.y, d.x, 0)).normalized() * w / 2
        vs = [bm.verts.new(a + n), bm.verts.new(b + n), bm.verts.new(b - n), bm.verts.new(a - n)]; bm.faces.new(vs)
    def walk(p, ang, length, w, depth):
        steps = max(3, int(length / 0.06))
        for i in range(steps):
            ang += rnd.uniform(-0.45, 0.45); q = p + Vector((math.cos(ang), math.sin(ang), 0)) * (length / steps)
            seg(p, q, w * (1 - i / steps * 0.7)); p = q
            if depth < 2 and rnd.random() < 0.18: walk(p, ang + rnd.choice((-1, 1)) * rnd.uniform(0.5, 1.0), length * 0.45, w * 0.6, depth + 1)
    for k in range(branches):
        walk(Vector((0, 0, 0)), k / branches * 2 * math.pi + rnd.uniform(-0.3, 0.3), r * rnd.uniform(0.55, 1.0), width, 0)
    o = _orient(_link(name, bm, _m("crack_ink", col)), loc, normal)
    if f_on is not None:
        o.hide_render = True; o.keyframe_insert("hide_render", frame=f_on - 1); o.hide_render = False; o.keyframe_insert("hide_render", frame=f_on)
        o.scale = (0.3, 0.3, 1); o.keyframe_insert("scale", frame=f_on); o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f_on + 3)   # spreads on ones in 3 f
    return o
def _textimg(lines, w=512, h=384, bg=(250, 248, 240), fg=(30, 30, 35), font="a.ttf", accent=None):
    """Draws the label with PIL in the system python (Blender's python has no PIL)."""
    import subprocess, json, shutil
    fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", font)
    p = f"/tmp/decal_{abs(hash(str((lines, bg, accent)))) % 10**8}.png"
    code = """import json,sys
from PIL import Image, ImageDraw, ImageFont
a=json.loads(sys.argv[1]); w,h=a['w'],a['h']; im=Image.new('RGB',(w,h),tuple(a['bg'])); d=ImageDraw.Draw(im); y=h*0.12
if a['accent']: d.rectangle([0,0,w,int(h*0.2)],fill=tuple(a['accent'])); y=h*0.26
for s,rel in a['lines']:
    f=ImageFont.truetype(a['font'],int(h*0.22*rel)); tw=d.textlength(s,font=f); d.text(((w-tw)/2,y),s,font=f,fill=tuple(a['fg'])); y+=h*0.25*rel
im.save(a['out'])"""
    py = shutil.which("python3") or "/usr/local/bin/python3"
    subprocess.run([py, "-c", code, json.dumps(dict(w=w, h=h, bg=bg, fg=fg, font=fp, accent=accent, lines=lines, out=p))], check=True,
                   env={k: v for k, v in os.environ.items() if not k.startswith("PYTHON")})
    return p
def _imgmat(name, path):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
    L.new(t.outputs["Color"], N["Principled BSDF"].inputs["Base Color"]); N["Principled BSDF"].inputs["Roughness"].default_value = 0.85; return m
def _quad(name, w, h, mat):
    bm = bmesh.new(); vs = [bm.verts.new(v) for v in ((-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0))]; bm.faces.new(vs)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = c
    return _link(name, bm, mat)
def paper_sign(loc, normal, lines, w=0.42, h=0.3, tilt=-3.0, accent=(40, 90, 200), name="papersign"):
    """Rick 12 'CAREER DEVELOPMENT ROOM': paper sheet, coloured header, tape on two corners, slightly crooked."""
    o = _quad(name, w, h, _imgmat(name + "_m", _textimg(lines, accent=accent))); _orient(o, loc, normal); o.rotation_euler.rotate_axis("Z", math.radians(tilt))
    for sx in (-1, 1):
        t = _quad(name + "_tape", 0.07, 0.025, _m("tape", (0.93, 0.88, 0.62), rough=0.4)); t.parent = o; t.location = (sx * w / 2 * 0.9, h / 2 * 0.92, 0.001); t.rotation_euler = (0, 0, sx * 0.6); t["noink"] = 1
    return o
def sticky(loc, normal, text="CALL!", col=(250, 225, 90), name="sticky"):
    o = _quad(name, 0.08, 0.08, _imgmat(name + "_m", _textimg([(text, 1.0)], 256, 256, bg=col))); _orient(o, loc, normal); o.rotation_euler.rotate_axis("Z", math.radians(random.uniform(-8, 8))); return o
def tally(loc, normal, n=13, h=0.16, name="tally"):
    """Rick 02: chalk tally groups (4 strokes + a slash)."""
    bm = bmesh.new(); x = 0.0
    def bar(a, b, w=0.008):
        d = (b - a); nn = Vector((-d.y, d.x, 0)).normalized() * w / 2; bm.faces.new([bm.verts.new(a + nn), bm.verts.new(b + nn), bm.verts.new(b - nn), bm.verts.new(a - nn)])
    for g in range(0, n, 5):
        k = min(5, n - g)
        for i in range(min(k, 4)): bar(Vector((x + i * 0.025, 0, 0)), Vector((x + i * 0.025 + 0.004, h, 0)))
        if k == 5: bar(Vector((x - 0.015, h * 0.2, 0)), Vector((x + 0.09, h * 0.75, 0)))
        x += 0.14
    return _orient(_link(name, bm, _m("chalk", (0.92, 0.92, 0.9), rough=0.9)), loc, normal)

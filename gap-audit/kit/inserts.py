"""PP1 (proposed, props round 2 G42): hero-prop INSERT shots like Rick's (paint can + marker note 02, phone payroll 12,
$100 bill + gold plate 23, fuse spool 25). About 1 shot in 6, on the word that names the prop, >= 1.0 s (rule 78).
  cam = insert_cam(prop, f0, f1, fill=0.6, pitch=35, yaw=0, push=0.05)  -> camera object keyed f0..f1
Framing measured from the R2 frames: prop centred slightly below middle (0.45-0.55 H), filling 45-70 % of frame height,
camera 25-45 deg down, shallow DOF on the prop, slow push-in 3-6 %. A hand may enter; no faces."""
import bpy, math
from mathutils import Vector
def _bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type in ("MESH", "CURVE", "FONT") for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi
def insert_cam(prop, f0, f1, fill=0.6, pitch=35.0, yaw=0.0, push=0.05, lens=40.0, name="INS", fstop=2.0, aspect=9 / 16):
    objs = [prop] + list(prop.children_recursive) if hasattr(prop, "children_recursive") else [prop]
    lo, hi = _bbox(objs); c = (lo + hi) / 2; size = max((hi - lo).length, 0.05)
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 24 / aspect * aspect * 1.0
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    cam = bpy.data.objects.new(name, cd); bpy.context.scene.collection.objects.link(cam)
    vfov = 2 * math.atan(cd.sensor_height / (2 * lens))
    dist = (size / fill) / (2 * math.tan(vfov / 2))
    p, y = math.radians(pitch), math.radians(yaw)
    d = Vector((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p)))   # from prop toward camera
    aim = c + Vector((0, 0, -0.04 * size))                                              # prop sits a touch below centre
    for f, k in ((f0, 1.0), (f1, 1.0 - push)):
        cam.location = aim + d * dist * k; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cd.dof.focus_distance = dist * k
        cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f); cd.dof.keyframe_insert("focus_distance", frame=f)
    if cam.animation_data and cam.animation_data.action:
        for fc in cam.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "SINE"
    cam["insert"] = 1; print(f"INSERT {prop.name} f{f0}-{f1} dist {dist:.2f} m fill {fill} pitch {pitch}"); return cam

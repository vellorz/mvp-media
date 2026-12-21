"""handworld.py (J1): re-solve hand targets that touch world things (gate leaf push, key in the lock) in WORLD space, per frame,
after camfollow (roots LOCKED_TRACK the camera, so build-time parent-space keys drift when the camera moves; same idea as
knockfix). HANDWORLD.json: {hand_obj: [[ [f, 'cur' | [x,y,z] | ['head', char, dx, dz]], ... ], ...]} - each list is one span; 'cur' = where the hand
target already is at f (read before overwriting). One key per frame from first to last waypoint, eased between waypoints.
  blender -b X.blend -P handworld.py -- HANDWORLD.json OUT.blend"""
import bpy, sys, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; HW = json.load(open(a[0])); OUT = a[1]
sc = bpy.context.scene; O = bpy.data.objects
def ease(u): return u * u * (3 - 2 * u)
def PW(h): return h.parent.matrix_world @ h.matrix_parent_inverse
n = 0
for on in HW.pop('__faces_camera__', []):   # objects keyed as a tilt about world Y: turn their base with the camera's yaw
    o = O[on]
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); z = sc.camera.matrix_world.to_euler('XYZ').z; o.rotation_euler.z = z; o.keyframe_insert('rotation_euler', index=2, frame=f)
for hn, spans in HW.items():
    h = O[hn]
    for wp in spans:
        pts = []
        for f, v in wp:
            if v == 'cur':
                sc.frame_set(f); bpy.context.view_layer.update(); v = PW(h) @ h.location
            elif v[0] == 'head':   # [ 'head', character, dx, dz ]: offset from the centre of the head card on screen at f
                sc.frame_set(f); bpy.context.view_layer.update()
                d = next(o for o in O if o.name.startswith(v[1] + '_d_') and o.type == 'MESH' and '_SHW' not in o.name and not o.hide_render)
                c_ = sc.camera.matrix_world.to_3x3()   # screen right / up / toward the camera: the hand stays in FRONT of a head that is turned (Q60)
                v = sum((d.matrix_world @ Vector(c) for c in d.bound_box), Vector()) / 8 + c_.col[0] * v[2] + c_.col[1] * v[3] + c_.col[2] * 0.07
            pts.append((f, Vector(v)))
        f0, f1 = pts[0][0], pts[-1][0]
        fc = [c for c in (h.animation_data.action.fcurves if h.animation_data and h.animation_data.action else []) if c.data_path == 'location']
        for c in fc:
            for kp in [k for k in c.keyframe_points if f0 <= k.co[0] <= f1][::-1]: c.keyframe_points.remove(kp)
        for f in range(f0, f1 + 1):
            for i in range(len(pts) - 1):
                if pts[i][0] <= f <= pts[i + 1][0]:
                    (fa, va), (fb, vb) = pts[i], pts[i + 1]; u = 0 if fb == fa else ease((f - fa) / float(fb - fa)); w = va.lerp(vb, u); break
            sc.frame_set(f); bpy.context.view_layer.update()
            h.location = PW(h).inverted() @ w; h.keyframe_insert('location', frame=f); n += 1
print('HANDWORLD keys', n)
bpy.ops.wm.save_as_mainfile(filepath=OUT)

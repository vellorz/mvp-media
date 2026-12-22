"""camzoom.py - fast camera zooms of a built blend, counted the way rickfollow.py counts them in the video, without rendering (track K, Dec 22).

What the camera sees on frame f (an even grid of ray casts) is held still and seen again through the camera of frame f+1; a similarity fit gives
the camera's own zoom in % a frame. A fast zoom is a run of |zoom| >= 2.5, merged within 6 frames (rickfollow's crash_zooms).
People and doors are left out, so an event here is the camera's, while one that shows only in the video comes from something moving.
usage: python -I camzoom.py IN.blend f0 f1 [--curve]      prints: first frame, frames, total zoom %, peak % a frame"""
import json, sys
import bpy, cv2, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def cam_at(sc, f):
    m = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
    return max(m, key=lambda m: m.frame).camera if m else sc.camera


def static_tree(f):
    """One search tree of everything that never moves; doors, people and props are left out."""
    sc = bpy.context.scene; sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); V, T, n = [], [], 0
    moving = lambda o: o and ((o.animation_data and (o.animation_data.action or o.animation_data.drivers)) or o.constraints or o.type == "ARMATURE" or moving(o.parent))
    for o in sc.objects:
        if o.type != "MESH" or o.hide_render or not o.visible_get() or moving(o): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); k = len(me.vertices)
        if k and len(me.loop_triangles):
            co = np.empty(k * 3, np.float32); me.vertices.foreach_get("co", co); t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", t)
            m = np.array(o.matrix_world); V.append(co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]); T.append(t.reshape(-1, 3) + n); n += k
        e.to_mesh_clear()
    return BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(T).tolist(), all_triangles=True)


def visible_points(sc, cam, tree, nx=20, ny=34):
    """World points of the set that the camera sees on this frame, on an even grid (nothing behind a wall counts)."""
    m = cam.matrix_world; fr = cam.data.view_frame(scene=sc); o = m.translation; R = m.to_quaternion(); P = []
    x0, x1 = min(v.x for v in fr), max(v.x for v in fr); y0, y1 = min(v.y for v in fr), max(v.y for v in fr); z = fr[0].z
    for j in range(ny):
        for i in range(nx):
            p = tree.ray_cast(o, R @ Vector((x0 + (x1 - x0) * (i + .5) / nx, y0 + (y1 - y0) * (j + .5) / ny, z)))[0]
            if p: P.append(p[:])
    return np.array(P, np.float64).reshape(-1, 3)


def project(sc, cam, P):
    c = cam.data; m = np.linalg.inv(np.array(cam.matrix_world)); q = P @ m[:3, :3].T + m[:3, 3]; z = -q[:, 2]
    r = sc.render; asp = r.resolution_x / r.resolution_y; big = c.sensor_width if c.sensor_fit != "VERTICAL" else c.sensor_height
    k = c.lens / big * (1 if c.sensor_fit == "VERTICAL" or asp < 1 and c.sensor_fit == "AUTO" else 1 / asp)       # picture height = 1
    if c.sensor_fit == "HORIZONTAL": k = c.lens / c.sensor_width / 1 * asp
    s = 1.0 if c.sensor_fit != "HORIZONTAL" else asp
    with np.errstate(all="ignore"): uv = np.stack([q[:, 0] / z * k - c.shift_x * s, q[:, 1] / z * k - c.shift_y * s], 1)
    return uv, (z > .05) & (np.abs(uv[:, 1]) < .5) & (np.abs(uv[:, 0]) < .5 * asp), z


def similarity(a, b):
    """The same fit rickfollow.py makes in the video, on a picture 480 px high."""
    M, _ = cv2.estimateAffinePartial2D((a * 480).astype(np.float32), (b * 480).astype(np.float32), method=cv2.RANSAC, ransacReprojThreshold=0.5)
    return (float(np.hypot(M[0, 0], M[1, 0])) - 1) * 100 if M is not None else 0.0


def curve(f0, f1):
    sc = bpy.context.scene; out = []; P = None; tree = static_tree(f0)
    for f in range(f0, f1):
        sc.frame_set(f); cam = cam_at(sc, f)
        if P is not None:
            now = project(sc, cam, P)
            z = similarity(last, now[0]) if len(P) > 20 else 0.0; out.append(0.0 if abs(z) > 25 or np.median(np.abs(now[0] - last)) > .12 else z)
        P = visible_points(sc, cam, tree); last = project(sc, cam, P)[0] if len(P) else None
    return out       # out[i] = change from f0+i to f0+i+1


def events(z, f0, lim=2.5, gap=6):
    ev = []
    for i, v in enumerate(z):
        if abs(v) < lim: continue
        if ev and i - ev[-1][1] <= gap: ev[-1][1] = i
        else: ev.append([i, i])
    return [(f0 + a, b - a + 1, round(sum(z[a:b + 1])), round(max(map(abs, z[a:b + 1])), 1)) for a, b in ev]


if __name__ == "__main__":
    a = sys.argv[1:]; f0, f1 = int(a[1]), int(a[2]); bpy.ops.wm.open_mainfile(filepath=a[0]); z = curve(f0, f1)
    for e in events(z, f0): print("ZOOM f%d %d frames total %+d%% peak %.1f" % e)
    if "--curve" in a: print("CURVE", json.dumps([round(v, 1) for v in z]))
    print("CAMZOOM", len(events(z, f0)), "events f%d-%d" % (f0, f1))

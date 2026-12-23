"""viewscene.py - what one built SCENE FILE really shows: far distance, a wall filmed straight on, depth. (Q, Dec 23)

usage: python3.11 -I viewscene.py FILE.blend [FRAME ...] [--indoor]       reads ONE SCENE FILE (default frame: the middle). Inside a kit: report(frame)
Shoots 24 x 40 rays from the camera. Things smaller than 3 m are left out (people, props), only the set counts.
  far     share of rays that reach sky or go beyond 40 m. Under 8 % = no distance (not judged with --indoor)
  wall    angle between the lens and straight-at-the-wall, for a flat wall that fills a quarter of the picture or more. Under 10 degrees = straight on
  depth   how many of the distance zones 0-2, 2-5, 5-12, 12-40, 40+ m fill at least 3 % of the picture
Rick films 1 scene in 20 straight on and shows no distance in 1 of 4, so a scene that fails needs a written reason in the plan.
Last line: SCENEVIEW OK | SCENEVIEW FAIL n | SCENEVIEW NOT RUN why. Exit code 0 only for OK."""
import math, os, sys


def report(f, sc=None):
    import bpy
    from mathutils import Vector
    sc = sc or bpy.context.scene; sc.frame_set(f); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); c = sc.camera.evaluated_get(dg); M = c.matrix_world; R = M.to_3x3().normalized(); fr = [Vector(v) for v in c.data.view_frame(scene=sc)]; far = 0; Z = [0] * 5; W = {}; n = 0; size = {}
    for j in range(40):
        for i in range(24):
            u, v = (i + .5) / 24, (j + .5) / 40; p = fr[2].lerp(fr[1], u).lerp(fr[3].lerp(fr[0], u), v); d = (R @ p).normalized(); o = M.translation.copy(); left = 3000.; went = 0.; n += 1; hit = None
            for _ in range(40):
                ok, q, nn, _, ob, _ = sc.ray_cast(dg, o, d, distance=left)
                if not ok: break
                went += (q - o).length; o = q + d * .002; k = ob.name
                if k not in size: size[k] = max(ob.evaluated_get(dg).dimensions)
                if ob.hide_render or not ob.visible_camera or (size[k] < 3 and went < 40): continue
                hit = (q, nn); break
            if hit is None or went > 40: far += 1; Z[4] += 1; continue
            Z[0 if went < 2 else 1 if went < 5 else 2 if went < 12 else 3] += 1; nn = hit[1]
            if abs(nn.z) < .25:
                h = Vector((nn.x, nn.y)).normalized(); h = -h if h.dot(Vector((d.x, d.y))) > 0 else h; a = round(math.degrees(math.atan2(h.y, h.x)) / 5) * 5 % 360; W[a] = W.get(a, 0) + 1
    fw = R @ Vector((0, 0, -1)); L = math.degrees(math.atan2(-fw.y, -fw.x)); wall = None
    if W:
        a = max(W, key=W.get); s = sum(W.get((a + k) % 360, 0) for k in (-5, 0, 5)) / n
        if s >= .25: wall = (abs((a - L + 180) % 360 - 180), s)
    return dict(frame=f, far=far / n, wall=wall, zones=sum(z / n >= .03 for z in Z))


def main(a):
    import bpy
    p = a[0]
    if not os.path.exists(p): print("SCENEVIEW NOT RUN no file " + p); return 2
    bpy.ops.wm.open_mainfile(filepath=p); sc = bpy.context.scene; F = [int(x) for x in a[1:] if x.lstrip("-").isdigit()] or [(sc.frame_start + sc.frame_end) // 2]; bad = 0
    if not sc.camera: print("SCENEVIEW NOT RUN no camera"); return 2
    for f in F:
        r = report(f); w = r["wall"]; print("frame %d: far %.0f %%, %s, %d depth zones" % (f, r["far"] * 100, "main wall at %.0f degrees, %.0f %% of the picture" % (w[0], w[1] * 100) if w else "no wall that large", r["zones"]))
        if r["far"] < .08 and "--indoor" not in a: bad += 1; print("SCENEVIEW FAIL no far distance (frames %d-%d)" % (f, f))
        if w and w[0] < 10: bad += 1; print("SCENEVIEW FAIL the wall is filmed straight on, turn the camera 20 to 45 degrees (frames %d-%d)" % (f, f))
    print("SCENEVIEW FAIL %d" % bad if bad else "SCENEVIEW OK"); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("SCENEVIEW NOT RUN no input"); sys.exit(2)
    r = main(sys.argv[1:]); sys.stdout.flush(); os._exit(int(r))

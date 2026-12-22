"""S24, f1852-1876: push in on the burnt tarts once the tray is out (the tray filled 7 % of the picture, Rick's props 10 % or more).
Last camera step. usage: python -I s24cam.py IN.blend OUT.blend"""
import bpy, math, sys


def apply(f0=1852, f1=1868, lens=1.32, yaw=1.4, pitch=-2.2):
    sc = bpy.context.scene; c = bpy.data.objects["cam_S24"]; P = {}
    for f in range(f0, 1877): sc.frame_set(f); P[f] = (c.rotation_euler.copy(), c.data.lens)
    for f, (r, n) in P.items():
        u = min(1.0, (f - f0) / (f1 - f0)); u = u * u * (3 - 2 * u)
        c.rotation_euler = (r[0] + math.radians(pitch) * u, r[1], r[2] + math.radians(yaw) * u); c.data.lens = P[f][1] * (1 + (lens - 1) * u)
        c.keyframe_insert("rotation_euler", frame=f); c.data.keyframe_insert("lens", frame=f)


if __name__ == "__main__":
    bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); apply(); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])

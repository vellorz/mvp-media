"""S15 -> S16 (f1151): the whip swung left, jumped 61 degrees back and swung left again on the same boy. Now one move from the old view to
the new one. Last camera step on the S14-S16 blend. usage: python -I j4join.py IN.blend OUT.blend"""
import os, sys
import bpy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import travel


def apply(f0=1144, f1=1160, f=1151, n=18):
    sc = bpy.context.scene
    for name in ("cam_S13", "cam_S12"):
        c = bpy.data.objects[name]
        for fc in c.animation_data.action.fcurves:
            if fc.data_path != "delta_rotation_euler": continue
            for k in fc.keyframe_points:
                if f0 <= k.co.x <= f1: k.co.y = k.handle_left.y = k.handle_right.y = 0.0
            fc.update()
    sc.frame_set(f); return travel.travel(f, n)


if __name__ == "__main__":
    bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); print("JOIN", apply()); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])

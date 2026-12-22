"""bpyrun.py -- X.blend j2cam_apply.py : K's last camera step, saved in place."""
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import j2cam
if not bpy.context.scene.get('j2cam'): j2cam.apply(); bpy.context.scene['j2cam'] = 1
print('J2CAM_OK'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)

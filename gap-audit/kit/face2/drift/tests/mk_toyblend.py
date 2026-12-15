import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1440, 2560, 100
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('cam_S04', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = 'AUTO'; cd.lens = 35
cam.location = (0, -6, 1.2); cam.rotation_euler = (1.5708, 0, 0)
cam.keyframe_insert('location', frame=1); cam.location = (0, -4, 1.2); cam.keyframe_insert('location', frame=40)
def plane(name, w, h, loc, parent=None):
    me = bpy.data.meshes.new(name); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)])
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
root = bpy.data.objects.new('S04_guard', None); sc.collection.objects.link(root); root.location = (0.5, 0, 0)
hp = bpy.data.objects.new('S04_guard_hp', None); sc.collection.objects.link(hp); hp.parent = root; hp.location = (0, 0, 1.5)
plane('S04_guard_d_F', .55, .55, (0, 0, 0), hp)          # face card 0.55 m -> HW .435
plane('S04_guard_body', .5, 1.3, (0, 0, .65), root)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/kf/t.blend')

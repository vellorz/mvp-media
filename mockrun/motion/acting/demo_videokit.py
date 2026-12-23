"""demo_videokit.py KITDIR OUTPREFIX FRAMES: three lines acted by the people of the new videos (videokit), on an empty floor. Run with the python that has bpy."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [sys.argv[1], HERE]
import bpy, rig, actline; from mathutils import Vector
P = {'chars': {'guard': dict(head='soldier', body='soldier', dir=1, x=-.45, y=1.5, size=1.08, face='stern'), 'tramp': dict(head='extra2', body='oldcoat', dir=-1, x=.36, y=1.5, face='determined')}, 'props': {}, 'lines': [
  dict(text='A guard grabbed him.', w=30, type='catch', who='guard', other='tramp', thing='tramp', why='he takes him for a tramp, so he wants him off the street'),
  dict(text='"I am Beethoven!"', w=75, type='argue', who='tramp', other='guard', thing='guard', why='nobody believes him, so he gets loud'),
  dict(text='"Of course you are," said the guard.', w=125, type='mock', who='guard', other='tramp', thing='tramp', why='he thinks it is a joke, so he plays along', joke='he bows to a tramp')]}
bad, note = actline.check(P); print('ACTLINE', bad, note)
sc = rig.scene(1, 170, (1080, 1920), 4); T = actline.tracks(P, 1, 170); S = actline.perform(P, T, None, 1, 170, kit=rig); eye = Vector((0, -1.0, 1.05))
for s in S.values(): s.bake(1, 170, lambda f: eye)
bpy.ops.mesh.primitive_plane_add(size=30); c = bpy.data.cameras.new('c'); c.lens = 30; o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); o.location = eye; o.rotation_euler = (1.52, 0, 0); sc.camera = o
l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'SUN')); l.data.energy = 3; l.rotation_euler = (.7, .4, 0); sc.collection.objects.link(l); sc.world = sc.world or bpy.data.worlds.new('w'); sc.render.resolution_percentage = 22; sc.render.image_settings.file_format = 'JPEG'
for f in sys.argv[3].split(','): sc.frame_set(int(f)); sc.render.filepath = '%s_%03d.jpg' % (sys.argv[2], int(f)); bpy.ops.render.render(write_still=True)
sys.stdout.flush(); os._exit(0)

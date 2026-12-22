"""boychew.py: IN boychew.py OUT - S15: the chewing face had a round cheek line that reads as a nose, and it stood still for 12 frames.
Two mouths without that line, swapped every 3 frames (cards/boyL_h_chewA, chewB)."""
import bpy, os, sys
out = sys.argv[sys.argv.index('--') + 1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards'); O = bpy.data.objects; sc = bpy.context.scene
def pic(o, im):
    for sl in o.material_slots:
        mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
        for t in mt.node_tree.nodes:
            if t.type == 'TEX_IMAGE' and t.image: t.image = im
def keys(o, vis):
    ad = o.animation_data; c = ad.action.fcurves.find('hide_render')
    if c: ad.action.fcurves.remove(c)
    c = ad.action.fcurves.new('hide_render'); last = None
    for f in range(sc.frame_start - 1, sc.frame_end + 2):
        v = f not in vis
        if v != last: k = c.keyframe_points.insert(f, float(v)); k.interpolation = 'CONSTANT'; last = v
im = {}
for n in 'AB': im[n] = bpy.data.images.load(os.path.join(D, 'boyL_h_chew%s@F.png' % n)); im[n].pack()
src = O['S13_boy_d_chew~F']; c = src.animation_data.action.fcurves.find('hide_render')
on = [f for f in range(sc.frame_start, sc.frame_end + 1) if c.evaluate(f) < .5]; B = {f for i, f in enumerate(on) if i // 3 % 2}; A = set(on) - B
for x in ('', '_SHW'):
    a = O.get(src.name + x)
    if not a: continue
    b = a.copy(); b.name = 'S13_boy_d_chewB~F' + x; b.animation_data.action = a.animation_data.action.copy()
    for c in a.users_collection:
        st = dict(zip(c.objects.keys(), [k.light_linking.link_state for k in c.collection_objects])).get(a.name)
        c.objects.link(b); c.collection_objects[c.objects.keys().index(b.name)].light_linking.link_state = st
    pic(a, im['A']); pic(b, im['B']); keys(a, A); keys(b, B)
print('BOYCHEW_OK', on[0], on[-1], sorted(B)); bpy.ops.wm.save_as_mainfile(filepath=out)

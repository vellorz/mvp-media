import bpy, sys
h=bpy.data.objects['S05_monk_h31']; n=0
def w(f):  # bump weight: full 406-414, taper 3 f
    if 406<=f<=414: return 1.0
    if 403<=f<406: return (f-403)/3
    if 414<f<=417: return (417-f)/3
    return 0
for fc in h.animation_data.action.fcurves:
    if fc.data_path=='location' and fc.array_index==2:
        for f in range(403,418): fc.keyframe_points.insert(f, fc.evaluate(f))
        for k in fc.keyframe_points:
            d=0.08*w(k.co[0])
            if d: k.co[1]+=d; k.handle_left[1]+=d; k.handle_right[1]+=d; k.interpolation='LINEAR'; n+=1
print('PATKEYS', n); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])

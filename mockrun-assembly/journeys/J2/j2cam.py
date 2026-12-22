"""J2 (S06-S09), last camera step: the talking faces were 27 and 31 % of the picture (Rick 14-25 %) and five lines in a row had one size.
Lens only, eased. usage: python -I j2cam.py IN.blend OUT.blend"""
import bpy, sys
K = [(562, 1.0), (569, .70), (580, .70), (584, 1.0), (662, 1.0), (676, .77), (692, .77), (696, .74), (712, .74), (725, 1.0)]     # frame, lens factor

PAN = .13        # share of the picture width


def at(f):
    if f <= K[0][0] or f >= K[-1][0]: return 1.0
    for (a, x), (b, y) in zip(K, K[1:]):
        if a <= f <= b: u = (f - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u


def apply():
    sc = bpy.context.scene; o = bpy.data.objects["cam_S06"]; c = o.data; L = {}
    for f in range(K[0][0], 732): sc.frame_set(f); L[f] = (c.lens, o.rotation_euler.copy())
    for f, (n, r) in L.items():
        c.lens = n * at(f); c.keyframe_insert("lens", frame=f)
        if f <= 584:       # "I can bake.": the shop man beside him whole, not cut in half at the edge
            o.rotation_euler = (r[0], r[1], r[2] - PAN * (1 - at(f)) / .30 * 20.25 / c.lens); o.keyframe_insert("rotation_euler", frame=f)

        if False and 700 <= f <= 729:      # B: j2_details.py frames both men itself, with the lens shift
        #       # end of "From a monk?": he was half out of the picture again
            u = min(1.0, (f - 700) / 9, (729 - f) / 9); u = u * u * (3 - 2 * u)
            o.rotation_euler = (r[0], r[1], r[2] - 1.35 * PAN * u * 20.25 / c.lens); o.keyframe_insert("rotation_euler", frame=f)


if __name__ == "__main__":
    bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); apply(); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])

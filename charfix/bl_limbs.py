"""bl_limbs.py: arms as thick as legs (owner Dec 22: "the soldiers' arms look thin compared to their legs"). Rick: arm = leg = about .06 head
widths, arm/leg .83-1.23 on 5 people in 4 videos (research/Q24; to be firmed up with 60+). Finished blends; poses stay.
  python bpyrun.py -- X.blend bl_limbs.py OUT.blend [--check]        --check = limbratio: arm .05-.07 HW and arm/leg .8-1.25, nothing written"""
import bpy, sys, os, re
import numpy as np
argv = sys.argv[sys.argv.index('--') + 1:]; OUT, CHECK = argv[0], '--check' in argv; O = bpy.data.objects; T, HWPX = .062, 804 / 1024
bpy.context.view_layer.update(); scale = lambda o: sum(abs(v) for v in o.matrix_world.to_scale()) / 3; bad, n = [], 0


def leg_px(im):
    """thickness of one leg in card px: median run of opaque pixels between hip and shoe"""
    w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); m = a.reshape(h, w, 4)[..., 3] > .5; ys = np.nonzero(m.any(1))[0]; lo, hi = ys[0], ys[-1]; r = []
    for y in range(int(lo + .3 * (hi - lo)), int(lo + .8 * (hi - lo)), 6):
        d = np.flatnonzero(np.diff(np.r_[0, m[y].astype(int), 0])); r += [q - p for p, q in zip(d[::2], d[1::2])]
    return float(np.median(r)) if r else 0


for r in [o for o in O if o.type == 'EMPTY' and o.get('kind')]:
    ch = r.name; hd = next((o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH'), None)
    if not hd: continue
    xs = [v.co.x for v in hd.data.vertices]; hw = (max(xs) - min(xs)) * scale(hd) * HWPX; arm = [o for s in ('', '_SHW') for sd in ('-1', '1') for o in [O.get(f'{ch}_n3{sd}{s}')] if o and o.type == 'CURVE']
    if not arm: print('LIMBS no arms on', ch); continue
    if CHECK:
        lg = O.get(ch + '_body_blegs'); im = next((x.image for x in lg.material_slots[0].material.node_tree.nodes if x.type == 'TEX_IMAGE' and x.image), None) if lg else None
        leg = leg_px(im) / 498 if im else 0                                         # leg cards: 498 px = one head width
        t = max(2 * o.data.bevel_depth * scale(o) for o in arm) / hw; ok = .05 <= t <= .07 and (not leg or .8 <= t / leg <= 1.25)
        print('LIMB', ch, 'arm %.3f leg %.3f ratio %.2f' % (t, leg, t / leg if leg else 0), 'ok' if ok else 'BAD'); bad += [] if ok else [ch]; continue
    for o in arm:
        want = T * hw / 2 / scale(o); k = want / o.data.bevel_depth; n += 1
        if abs(k - 1) < .03: continue
        o.data = o.data.copy() if o.data.users > 1 else o.data; o.data.bevel_depth = want
        c = O.get(o.name.replace('_n3', '_n3cap'))
        if c:                                                                       # the round shoulder end grows with the arm
            R = max(v.co.length for v in c.data.vertices) * scale(c); g = T * hw / 2 / R if R else 1
            if .2 < g < 8: c.delta_scale = [v * g for v in c.delta_scale]
    print('LIMBS', ch, 'arm set to %.3f head widths' % T)
if CHECK: print('LIMBRATIO', 'FAIL' if bad else 'PASS', bad); sys.stdout.flush(); os._exit(1 if bad else 0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT)); print('LIMBS_OK', n, 'arms'); sys.stdout.flush()

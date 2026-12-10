# vendored from ygfz4h b9642cde gap-audit/kit/face2/headpass.py (faces thread owns it; re-vendor on update)
"""headpass (faces thread, Dec 10 2026; owner v4 note: only the postman bobbed, hasty): ONE head-motion pass for every standing or
seated character on a BUILT blend, so all heads live the same way (Rick FM1: the head drifts/bobs on most face-frames).
Split with the motion thread: this pass owns <inst>_hp (head pivot: hair, hats, face cards ride it); idlefloor.py owns _lean/hands
and skips _hp when the action carries act['headbob'] = 1; walkers keep walkbob (frames where the root travels are skipped here).

Motion: a slow quadrature ellipse (x and z 90 deg apart, so speed never hits zero -> rule 461 floor) at 0.45-0.55 Hz,
x +-AX m, z +-AZ m, roll +-AR deg, phase/freq seeded per character so heads never move in sync. Defaults AX .010 AZ .007 m
(.023/.016 HW at the 0.43 m head: inside Rick's 0.02-0.04 HW talk bob, above his 0.005-0.02 drift), AR 1.2 deg.
Implemented as additive SIN F-modifiers restricted to each still segment (>= 12 f, 4 f blend in/out) on hp location x/z +
rotation y; existing keys (react, eyeline, sit) stay underneath.
   blender -b X.blend -P headpass.py -- OUT.blend      env HEADPASS=0 off; HP_AX/HP_AZ/HP_AR/HP_HZ override; HP_WALK=.05 m/16 f
Talk bob on spoken lines (rule 635) is not in the pilot (narration only); add facemotion R8 keys via headbob.key() when a
character speaks."""
import bpy, sys, os, math, re, zlib

E = lambda k, d: float(os.environ.get(k, d))
AX, AZ, AR, HZ = E('HP_AX', .010), E('HP_AZ', .007), E('HP_AR', 1.2), E('HP_HZ', .50)
WALK = E('HP_WALK', .05)


def _fc(ob, path, i):
    if not ob.animation_data: ob.animation_data_create()
    if not ob.animation_data.action: ob.animation_data.action = bpy.data.actions.new(ob.name + '_hpA')
    act = ob.animation_data.action
    fc = act.fcurves.find(path, index=i)
    if fc is None:
        ob.keyframe_insert(path, index=i, frame=bpy.context.scene.frame_start)
        fc = act.fcurves.find(path, index=i)
    return act, fc


def still_segments(root, f0, f1):
    sc = bpy.context.scene; P = {}
    for f in range(f0, f1 + 1):
        sc.frame_set(f); P[f] = root.matrix_world.translation.copy()
    mov = {f: (P[min(f1, f + 8)] - P[max(f0, f - 8)]).length > WALK for f in P}
    segs = []; s = None
    for f in range(f0, f1 + 2):
        still = f <= f1 and not mov[f]
        if still and s is None: s = f
        if not still and s is not None:
            if f - s >= 12: segs.append((s, f - 1))
            s = None
    return segs


def run():
    if os.environ.get('HEADPASS', '1') == '0': print('HEADPASS off'); return
    sc = bpy.context.scene; f0, f1 = sc.frame_start, sc.frame_end; O = bpy.data.objects
    done = []; seen = set()
    for hp in [o for o in O if re.search(r'_hp$', o.name)]:
        inst = hp.name[:-3]; root = O.get(inst)
        if root is None: continue
        twins = [hp] + ([O[inst + '_hp_SHW']] if O.get(inst + '_hp_SHW') else [])
        segs = still_segments(root, f0, f1)
        rnd = zlib.crc32(inst.encode()) / 2**32
        hz = HZ * (0.9 + 0.2 * rnd); ph = rnd * 2 * math.pi
        for ob in twins:
            for path, i, amp, off in (('location', 0, AX, 0.0), ('location', 2, AZ, math.pi / 2), ('rotation_euler', 1, math.radians(AR), math.pi / 3)):
                act, fc = _fc(ob, path, i)
                if (act.name, path, i) in seen: continue
                seen.add((act.name, path, i))
                for m in [m for m in fc.modifiers if m.type == 'FNGENERATOR' and getattr(m, 'name', '').startswith('headpass')]:
                    fc.modifiers.remove(m)
                for a, b in segs:
                    m = fc.modifiers.new('FNGENERATOR'); m.name = 'headpass'
                    m.function_type = 'SIN'; m.use_additive = True; m.amplitude = amp
                    m.phase_multiplier = 2 * math.pi * hz / sc.render.fps; m.phase_offset = ph + off; m.value_offset = 0.0
                    m.use_restricted_range = True; m.frame_start = a; m.frame_end = b; m.blend_in = 4; m.blend_out = 4
                act['headbob'] = 1
        done.append((inst, len(segs)))
    print('HEADPASS_OK', len(done), done[:8])


if __name__ == '__main__':
    run()
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    if a and a[0].endswith('.blend'): bpy.ops.wm.save_as_mainfile(filepath=a[0])

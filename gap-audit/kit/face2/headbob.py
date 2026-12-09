"""headbob (faces thread, Dec 9 2026): key facemotion's head channel (R1 idle sway, R8 talk bob on stressed words) on the
character's head pivot ch['hp'], ADDED on top of the keys already there (react147 / roll), so hair, hats and face cards that
ride hp all move together. No rickpack.py edit: install() wraps rickpack._finish_face2 and captures the head list from
facemotion.plan.

usage (after rp.apply(L, face2=True)):  import headbob; headbob.install(rickpack)
   HEADBOB=0 turns it off; HEADBOB_GAIN scales it (1.0 = FM1/G151 numbers).
Units: facemotion px are face2 card px (HW_PX 754 of a 1024 card); the face card is 0.75*HS m wide -> 1 px = 0.75*HS/1024 m.
Card y grows downward, Blender z grows upward. r is degrees (small roll about the depth axis)."""
import math, os


def _val(ob, path, i, f):
    ad = ob.animation_data
    fc = ad.action.fcurves.find(path, index=i) if ad and ad.action else None
    return fc.evaluate(f) if fc else getattr(ob, path)[i]


def key(L, ch, head, gain=None):
    if os.environ.get('HEADBOB', '1') == '0' or not head: return 0
    g = float(os.environ.get('HEADBOB_GAIN', '1.0')) if gain is None else gain
    hp = ch['hp']; m = 0.75 * L.HS / 1024.0 * g
    base = {f: (_val(hp, 'location', 0, f), _val(hp, 'location', 2, f), _val(hp, 'rotation_euler', 1, f)) for f, *_ in head}
    for f, dx, dy, r in head:
        bx, bz, br = base[f]
        hp.location[0] = bx + dx * m; hp.location[2] = bz - dy * m; hp.rotation_euler[1] = br + math.radians(r * g)
        hp.keyframe_insert('location', index=0, frame=f); hp.keyframe_insert('location', index=2, frame=f)
        hp.keyframe_insert('rotation_euler', index=1, frame=f)
    return len(head)


def install(RP):
    if getattr(RP, '_headbob', False): return
    orig = RP._finish_face2

    def _finish_face2(ch):
        import facemotion as FM
        cap = {}; po = FM.plan

        def plan(*a, **k):
            fr, hd = po(*a, **k); cap['head'] = hd; cap['frames'] = fr; return fr, hd
        FM.plan = plan
        try: out = orig(ch)
        finally: FM.plan = po
        n = key(RP._S['L'], ch, cap.get('head'))
        # per-frame face angle runs on the head pivot, for post-passes that turn head-worn 3D items (hat3d_rick.py)
        runs = []
        for f, k, P in cap.get('frames') or []:
            a = k.split('@')[1] if '@' in k and not ch.get('rp', {}).get('listen') else 'F'   # listeners are drawn front (rickpack G110)
            if not runs or runs[-1][1] != a: runs.append([f, a])
        import json as _j; ch['hp']['f2ang'] = _j.dumps(runs)
        print('HEADBOB', ch['inst'], n, 'frames keyed', flush=True)
        return out
    RP._finish_face2 = _finish_face2; RP._headbob = True

"""kf_export (faces thread, Dec 15 2026): writes facedrift.py's CHARS.json for one generated clip, straight from the keyframe blend.

  blender -b X.blend -P kf_export.py -- SHOT F_START F_END OUT.json [RES_X RES_Y]

Characters = objects named <SHOT>_<name> that have a <SHOT>_<name>_hp head pivot (same rule as lightside.py).
  head box = head disc (face card <inst>_d_* width x 810/1024, square) centred on _hp, projected with the shot camera
  body box = projected bounding box of every render-visible MESH/CURVE under the character root (cards, legs, tubes, hats)
Boxes are in keyframe pixels (render resolution x percentage, or RES_X RES_Y if given = size of the stills fed to the
generator). Characters off-screen (< 20 % of the head inside the frame) are left out at that end; a character present at only
one end gets that end's box for both (facedrift then tracks it from there)."""
import bpy, sys, re, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c


def cam_for(sc, S, f):
    o = bpy.data.objects.get('cam_' + S) or bpy.data.objects.get('cam_' + S.lower())
    if o: return o
    ms = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
    return max(ms, key=lambda m: m.frame).camera if ms else sc.camera


def visible(o):
    while o:
        if o.hide_render: return False
        o = o.parent
    return True


def desc(o):
    for c in o.children:
        yield c
        yield from desc(c)


def boxes(sc, S, f, RX, RY):
    sc.frame_set(f); cam = cam_for(sc, S, f); O = bpy.data.objects; dg = bpy.context.evaluated_depsgraph_get(); out = {}
    R = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized(); U = (cam.matrix_world.to_3x3() @ Vector((0, 1, 0))).normalized()
    px = lambda p: (lambda u: (u.x * RX, (1 - u.y) * RY, u.z))(w2c(sc, cam, p))
    for n in sorted(k for k in O.keys() if re.match(re.escape(S) + r'_[^_]+$', k) and (k + '_hp') in O):
        root = O[n]
        if not visible(root): continue
        cards = [o for o in O if o.name.startswith(n + '_d_') and o.type == 'MESH']
        hw = (cards[0].dimensions.x * 810 / 1024) if cards else .435
        c = O[n + '_hp'].matrix_world.translation
        pts = [px(c + R * a * hw / 2 + U * b * hw / 2) for a in (-1, 1) for b in (-1, 1)]
        if min(p[2] for p in pts) <= 0: continue
        hb = [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)]
        ix = max(0, min(hb[2], RX) - max(hb[0], 0)) * max(0, min(hb[3], RY) - max(hb[1], 0))
        if ix < .2 * (hb[2] - hb[0]) * (hb[3] - hb[1]): continue
        bp = []
        for o in [root] + list(desc(root)):
            if o.type not in ('MESH', 'CURVE') or not visible(o): continue
            ev = o.evaluated_get(dg)
            bp += [px(ev.matrix_world @ Vector(v)) for v in ev.bound_box]
        bp = [p for p in bp if p[2] > 0] or pts
        bb = [min(p[0] for p in bp), min(p[1] for p in bp), max(p[0] for p in bp), max(p[1] for p in bp)]
        bb = [max(0, bb[0]), max(0, bb[1]), min(RX, bb[2]), min(RY, bb[3])]
        out[n] = dict(head=[round(v, 1) for v in hb], body=[round(v, 1) for v in bb])
    return out


def main(argv):
    S, f0, f1, outp = argv[0], int(argv[1]), int(argv[2]), argv[3]
    sc = bpy.context.scene; pc = sc.render.resolution_percentage / 100
    RX, RY = (int(argv[4]), int(argv[5])) if len(argv) > 5 else (round(sc.render.resolution_x * pc), round(sc.render.resolution_y * pc))
    a, b = boxes(sc, S, f0, RX, RY), boxes(sc, S, f1, RX, RY); chars = {}
    for n in sorted(set(a) | set(b)):
        chars[n] = dict(start=a.get(n) or b[n], end=b.get(n) or a[n], present=[n in a, n in b])
    json.dump(dict(shot=S, frames=[f0, f1], size=[RX, RY], chars=chars), open(outp, 'w'), indent=1)
    print('KF_EXPORT', S, f0, f1, len(chars), 'chars ->', outp)


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])

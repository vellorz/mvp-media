"""lightside (faces thread, Dec 15 2026): which screen side each shot's key light comes from, so the skin shade (skinpass SIDES) and the
heavy outline (inkshadow sign) sit on the SHADOW side together. Rick: the heavy outline is on the character's dark side and the side
changes between shots (Codex T115 n=52 lit .022 / shadow .058 HW; faces thread probes #34 f_031 .031/.075, #35 f_015 ~.027/.05,
#35 f_023 thick on the LEFT under a right-hand window).
sides(sc) -> {shot: +1 shadow on screen-right | -1 shadow on screen-left}. Key = strongest lamp (energy x luminance; sun x50, point
lamps / distance^2 to the shot's characters). Camera = cam_<shot>, else the marker camera at the shot start, else scene.camera.
   blender -b X.blend -P lightside.py      prints LIGHTSIDE S06:+1,S07:-1,...  (paste as SIDES= for skinpass / INKSH_KEYS for inkshadow)"""
import bpy, json, os, re
from mathutils import Vector


def lights_chars(o):
    """False when light linking keeps this lamp OFF the character cards (sets harbourlift rkHL_* fills/backs exclude rkHL_chars):
    such a lamp lights the set only, so it must not pick the face shade side or the skin key colour."""
    ll = getattr(o, 'light_linking', None); rc = ll.receiver_collection if ll else None
    if rc is None: return True
    states = [it.light_linking.link_state for it in rc.collection_objects] + [it.light_linking.link_state for it in rc.collection_children]
    if not states: return True
    return not all(st == 'EXCLUDE' for st in states)   # receivers listed only to EXCLUDE them = the characters (harbourlift)


def _shots(sc):
    raw = sc.get('shots')
    if raw is None: return {'ALL': (sc.frame_start, sc.frame_end)}
    sh = json.loads(raw) if isinstance(raw, str) else {k: list(v) for k, v in raw.items()}
    return {k: (int(v[0]), int(v[1])) for k, v in sh.items()}


def _cam(sc, S, f):
    o = bpy.data.objects.get('cam_' + S) or bpy.data.objects.get('cam_' + S.lower())
    if o: return o
    ms = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
    return max(ms, key=lambda m: m.frame).camera if ms else sc.camera


def _centroid(S, f):
    O = bpy.data.objects
    pts = [O[n].matrix_world.translation.copy() for n in O.keys() if re.match(re.escape(S) + r'_[^_]+$', n) and (n + '_hp') in O]
    return sum(pts, Vector()) / len(pts) if pts else None


def sides(sc=None):
    sc = sc or bpy.context.scene; out = {}
    for S, (a, b) in sorted(_shots(sc).items()):
        f = (a + b) // 2; sc.frame_set(f)
        cam = _cam(sc, S, f)
        if cam is None: continue
        c = _centroid(S, f) or (cam.matrix_world @ Vector((0, 0, -5)))
        best, bw = None, 0.0
        for o in sc.objects:
            if o.type != 'LIGHT' or o.hide_render or not lights_chars(o): continue
            d = o.data; col = d.color; lum = .2126 * col[0] + .7152 * col[1] + .0722 * col[2]
            if d.type == 'SUN':
                w = d.energy * lum * 50; v = (o.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
            else:
                dv = c - o.matrix_world.translation; dist2 = max(dv.length_squared, .25)
                w = d.energy * lum / dist2; v = dv.normalized()
            if w > bw: best, bw = v, w
        if best is None: continue
        right = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
        out[S] = 1 if best.dot(right) > 0 else -1   # light travels to screen-right = comes from the left = shadow on the right
    return out


if __name__ == '__main__':
    s = sides(); print('LIGHTSIDE', ','.join('%s:%+d' % kv for kv in sorted(s.items())))


def head_px(sc=None):
    """{shot: median on-screen head width in px at 100 % (render resolution_x)} at each shot's middle frame. HW = the face card's
    world width x 810/1024 (head disc of the 1024 px face card), projected along the camera's right axis."""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    import statistics
    sc = sc or bpy.context.scene; O = bpy.data.objects; out = {}
    for S, (a, b) in sorted(_shots(sc).items()):
        f = (a + b) // 2; sc.frame_set(f); cam = _cam(sc, S, f)
        if cam is None: continue
        R = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized(); ws = []
        for n in [n for n in O.keys() if re.match(re.escape(S) + r'_[^_]+$', n) and (n + '_hp') in O]:
            cards = [o for o in O if o.name.startswith(n + '_d_') and o.type == 'MESH']
            if not cards: continue
            c = cards[0]; hw = c.dimensions.x * 810 / 1024
            p = O[n + '_hp'].matrix_world.translation
            u0 = w2c(sc, cam, p - R * hw / 2); u1 = w2c(sc, cam, p + R * hw / 2)
            if u0.z <= 0 or not (-.2 < (u0.x + u1.x) / 2 < 1.2): continue
            ws.append(abs(u1.x - u0.x) * sc.render.resolution_x)
        if ws: out[S] = statistics.median(ws)
    return out

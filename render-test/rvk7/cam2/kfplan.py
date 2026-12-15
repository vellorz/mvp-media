# kfplan (camera thread, generator pivot, Dec 15): turn camrick's planned camera path into KEYFRAMES + per-clip camera
# prompt wording for an image-to-video model (LTX-Video / LTX-2 / Wan FLF). camrick already splits every shot into
# move/hold segments (Rick: moves 15-18 f, holds ~4-15 f); each segment boundary becomes a keyframe, so the generator
# only has to interpolate ONE move between two stills that Blender framed exactly (head sizes, pair slots, no lens block).
#   blender -b X_camrick.blend -P kfplan.py -- OUT.json [SHOTS]
# OUT.json: per shot: keyframes [frames], clips [{a, b, move, size, phrase}] ; size = zoom x / pan, tilt in frame widths.
import bpy, sys, json, math, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
A = sys.argv[sys.argv.index('--') + 1:]; OUT = A[0]; WANT = A[1].split(',') if len(A) > 1 else None
sc = bpy.context.scene; O = bpy.data.objects
plan = json.load(open(bpy.data.filepath + '.camrick.json'))
MINL = int(os.environ.get('KF_MINL', '8'))   # merge segments shorter than this into the next


def pose(S, f):
    sc.frame_set(f); c = O['cam_' + S].matrix_world.translation.copy(); t = O['tgt_' + S].matrix_world.translation.copy()
    return c, t


def heads(S):
    return [o for o in O if o.name.startswith(S + '_') and o.name.endswith('_hp')]


def lead_w(S, f):
    # lead (nearest visible) head width as a fraction of frame width, HEADW .35 m (camrick v16 calibration)
    cam = O['cam_' + S]; sc.frame_set(f); sc.camera = cam
    vfov = 2 * math.atan(cam.data.sensor_width / 2 / cam.data.lens); asp = sc.render.resolution_x / sc.render.resolution_y
    best = None
    for h in heads(S):
        v = w2c(sc, cam, h.matrix_world.translation)
        if v.z > 0 and 0 <= v.x <= 1 and 0 <= v.y <= 1:
            d = (h.matrix_world.translation - cam.matrix_world.translation).length
            w = 0.35 / (2 * d * math.tan(vfov / 2) * asp)
            if best is None or w > best[0]: best = (w, h.name[len(S) + 1:-3])
    return best


def classify(S, a, b):
    c0, t0 = pose(S, a); c1, t1 = pose(S, b)
    d0, d1 = (t0 - c0).length, (t1 - c1).length
    f0, f1 = (t0 - c0).normalized(), (t1 - c1).normalized()
    # zoom proxy: distance to the aim point; pan/tilt: aim direction change in degrees
    yaw = math.degrees(math.atan2(f1.y, f1.x) - math.atan2(f0.y, f0.x)); yaw = (yaw + 180) % 360 - 180
    pitch = math.degrees(math.asin(max(-1, min(1, f1.z))) - math.asin(max(-1, min(1, f0.z))))
    lat = (c1 - c0) - f0 * (c1 - c0).dot(f0); latm = lat.length
    zoom = d0 / max(d1, 1e-6)
    hw0, hw1 = lead_w(S, a), lead_w(S, b)
    hz = (hw1[0] / hw0[0]) if hw0 and hw1 and hw0[1] == hw1[1] else None
    big = hz if hz else zoom
    if abs(math.log(max(big, 1e-6))) < 0.06 and abs(yaw) < 2 and abs(pitch) < 2 and latm < 0.05: return 'hold', dict(zoom=1.0), hw0, hw1
    cand = {'push' if big > 1 else 'pull': abs(math.log(big)) * 40, 'pan': abs(yaw) + latm * 15, 'tilt': abs(pitch)}
    mv = max(cand, key=cand.get)
    if mv == 'push' and big >= 2.5: mv = 'dive'
    return mv, dict(zoom=round(big, 2), yaw=round(yaw, 1), pitch=round(pitch, 1), lateral_m=round(latm, 2)), hw0, hw1


SPEED = {'snap': 'quickly', 'build': '', 'inout': 'smoothly', None: ''}


def phrase(mv, sz, shape, hw1):
    who = ('the ' + hw1[1]) if hw1 else 'the subject'
    sp = SPEED.get(shape, '')
    if mv == 'hold': return 'static camera, no camera movement'
    if mv == 'dive': return f'the camera {sp} dives in to a close-up of {who}\'s face'.replace('  ', ' ')
    if mv == 'push': return f'the camera {sp} pushes in toward {who}'.replace('  ', ' ')
    if mv == 'pull': return f'the camera {sp} pulls back to reveal the scene around {who}'.replace('  ', ' ')
    if mv == 'pan': return f'the camera {sp} pans {"left" if sz["yaw"] > 0 else "right"}, following {who}'.replace('  ', ' ')
    if mv == 'tilt': return f'the camera {sp} tilts {"up" if sz["pitch"] > 0 else "down"}'.replace('  ', ' ')
    return 'the camera moves'


res = {}
for p in plan:
    S = p['shot']
    if WANT and S not in WANT: continue
    segs = [list(s) for s in p['segs']]
    merged = []
    for s in segs:   # [kind, a, b, shape]
        if merged and (s[2] - s[1] < MINL): merged[-1][2] = s[2]; continue
        merged.append(s)
    clips, kfs = [], []
    for kind, a, b, shape in merged:
        b = min(b, p['b']);
        if b <= a: continue
        mv, sz, hw0, hw1 = classify(S, a, b)
        ph = phrase(mv, sz, shape, hw1); tail = ''
        if ', following' in ph: ph, tail = ph.split(', following', 1); tail = ', following' + tail
        if mv in ('pan', 'push', 'pull') and abs(sz.get('pitch', 0)) >= 4 and abs(sz.get('pitch', 0)) >= 0.4 * max(abs(sz.get('yaw', 0)), 1):
            ph += ' and tilts ' + ('up' if sz['pitch'] > 0 else 'down')   # combined moves (tilt-follow on a pan) are said in one phrase
        if mv in ('tilt', 'push', 'pull') and abs(sz.get('yaw', 0)) >= 6:
            ph += ' while panning ' + ('left' if sz['yaw'] > 0 else 'right')
        ph += tail + (', gathering speed' if shape == 'build' and mv != 'hold' else '')
        clips.append(dict(a=a, b=b, frames=b - a, move=mv, size=sz, shape=shape, lead_w_start=hw0 and round(hw0[0], 3),
                          lead_w_end=hw1 and round(hw1[0], 3), lead=hw1 and hw1[1], phrase=ph))
        kfs += [a, b]
    # merge consecutive pushes that add up to a DIVE (>= 2.5x) into one clip: Rick dives are one continuous 20-37 f move
    out = []
    for c in clips:
        if out and c['move'] in ('push', 'dive') and out[-1]['move'] in ('push', 'dive') and (out[-1]['size']['zoom'] * c['size']['zoom'] >= 2.5 or c['move'] == 'dive'):
            pz = out[-1]['size']['zoom'] * c['size']['zoom']; o = out[-1]
            o.update(b=c['b'], frames=c['b'] - o['a'], move='dive', lead_w_end=c['lead_w_end'], lead=c['lead'], shape='build')
            o['size'] = dict(zoom=round(pz, 2)); o['phrase'] = phrase('dive', o['size'], 'snap', (c['lead_w_end'], c['lead']) if c['lead'] else None)
        else: out.append(c)
    for c in out:   # LTX can take extra guide frames at 8n indexes: eased/accelerating moves need a mid keyframe so the timing is not linear
        c['mid'] = (c['a'] + round(0.6 * (c['b'] - c['a']))) if c['move'] in ('dive', 'tilt') or c['shape'] in ('build', 'snap') and c['move'] != 'hold' else None
    clips = out; kfs = sorted(set([c['a'] for c in clips] + [c['b'] for c in clips] + [c['mid'] for c in clips if c['mid']]))
    res[S] = dict(mode=p['mode'], keyframes=kfs, clips=clips)
    print('KFPLAN', S, p['mode'], [(c['a'], c['b'], c['move'], c['size'].get('zoom'), c['mid']) for c in clips])
json.dump(res, open(OUT, 'w'), indent=1)
print('KFPLAN_OK', OUT)

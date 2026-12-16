"""facefront.py - v4 drop-in (faces thread, Dec 16). Run after headseat/headpass, before v4ink/render:
  blender -b X.blend -P facefront.py [-- SAVE]     env FF_MIN=.02 (m face ahead of torso), FF_MAX=.15 (skip bigger), FF_SHOTS=S17,S25 (default all), FF_SAVE=1
FAULT (owner 36/37 s): face cards sat up to .1-.28 m BEHIND the torso card (camera depth); the torso's
  shadow twin (_SHW, hashed alpha) then threw a noisy grey veil over the face, and a torso in front could
  cover it. FIX: per frame of the char's shot, where face depth - torso depth < FF_MIN, slide the head pivot
  <inst>_hp toward the camera ALONG THE VIEW RAY (screen position unchanged) and scale it by the distance
  ratio (screen size unchanged). Push is eased (max over +-3 f, 5-f average). Keys delta_location/delta_scale.
  Idempotent: stores hp['ff_orig'] and restores it before re-running.
"""
import bpy, os, re, sys, json
from mathutils import Vector
S = bpy.context.scene
MIN = float(os.environ.get('FF_MIN', '.02'))
MAXP = float(os.environ.get('FF_MAX', '.15'))  # bigger need = card-origin offset (turned/side rigs, S25 .3 m): no veil seen, skip
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SAVE = os.environ.get('FF_SAVE') == '1' or 'SAVE' in argv
want = [x for x in os.environ.get('FF_SHOTS', '').split(',') if x]
sh = json.loads(S['shots']) if isinstance(S['shots'], str) else {k: list(v) for k, v in S['shots'].items()}
F0 = S.frame_current
insts = [o.name[:-6] for o in bpy.data.objects if o.name.endswith('_whole')]
def cards(i):
    v = [o for o in bpy.data.objects if o.name.startswith(i + '_') and o.type == 'MESH' and o.visible_camera and not o.hide_render]
    fc = [o for o in v if re.match(re.escape(i) + r'_d_', o.name) and not o.name.endswith('_SHW')]
    bt = [o for o in v if re.match(re.escape(i) + r'_(btop|body)', o.name) and 'blegs' not in o.name and not o.name.endswith('_SHW')]
    return fc, bt
def restore(hp):
    o = hp.get('ff_orig')
    if not o: return
    ad = hp.animation_data
    if ad and ad.action:
        for fc in list(ad.action.fcurves):
            if fc.data_path in ('delta_location', 'delta_scale'): ad.action.fcurves.remove(fc)
    d = json.loads(o)
    hp.delta_location = d['dl']; hp.delta_scale = d['ds']
    if d['keys'] and ad and ad.action:
        for path, idx, pts in d['keys']:
            fc = ad.action.fcurves.new(path, index=idx)
            for fr, v, ip in pts:
                k = fc.keyframe_points.insert(fr, v); k.interpolation = ip
def snapshot(hp):
    keys = []
    ad = hp.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path in ('delta_location', 'delta_scale'):
                keys.append((fc.data_path, fc.array_index, [(k.co[0], k.co[1], k.interpolation) for k in fc.keyframe_points]))
    hp['ff_orig'] = json.dumps({'dl': list(hp.delta_location), 'ds': list(hp.delta_scale), 'keys': keys})
tot = 0
for shot, (a, b) in sorted(sh.items()):
    if want and shot not in want: continue
    cam = bpy.data.objects.get('cam_' + shot)
    if not cam: continue
    mine = [i for i in insts if i.startswith(shot + '_') and bpy.data.objects.get(i + '_hp')]
    for i in mine: restore(bpy.data.objects[i + '_hp'])
    C = {i: cards(i) for i in mine}   # candidate cards (visibility keyed per frame -> re-filtered below)
    allc = {i: [o for o in bpy.data.objects if o.name.startswith(i + '_') and o.type == 'MESH' and o.visible_camera and not o.name.endswith('_SHW')
                and (re.match(re.escape(i) + r'_d_', o.name) or (re.match(re.escape(i) + r'_(btop|body)', o.name) and 'blegs' not in o.name))] for i in mine}
    need = {i: {} for i in mine}; rec = {i: {} for i in mine}
    for f in range(a, b + 1):
        S.frame_set(f); ci = cam.matrix_world.inverted(); c = cam.matrix_world.translation.copy()
        for i in mine:
            v = [o for o in allc[i] if not o.hide_render]
            fc = [o for o in v if re.match(re.escape(i) + r'_d_', o.name)]
            bt = [o for o in v if not re.match(re.escape(i) + r'_d_', o.name)]
            hp = bpy.data.objects[i + '_hp']
            rec[i][f] = (hp.matrix_world.translation.copy(), hp.parent.matrix_world.copy() if hp.parent else None, c)
            if not fc or not bt: need[i][f] = 0.0; continue
            d = (ci @ fc[0].matrix_world.translation).z - max((ci @ o.matrix_world.translation).z for o in bt)
            need[i][f] = max(0.0, MIN - d)
    for i in mine:
        nd = need[i]
        if max(nd.values() or [0]) <= .003: continue
        if max(nd.values()) > MAXP: print('FF skip', i, 'need %.3f > FF_MAX' % max(nd.values()), flush=True); continue
        hp = bpy.data.objects[i + '_hp']
        fr = sorted(nd)
        mx = {f: max(nd.get(g, 0) for g in range(f - 3, f + 4)) for f in fr}
        sm = {f: sum(mx.get(g, mx[f]) for g in range(f - 2, f + 3)) / 5 for f in fr}
        # base delta values per frame (evaluated before keying)
        base = {}
        for f in fr:
            base[f] = (Vector([hp.animation_data.action.fcurves.find('delta_location', index=k).evaluate(f) if hp.animation_data and hp.animation_data.action and hp.animation_data.action.fcurves.find('delta_location', index=k) else hp.delta_location[k] for k in range(3)]),
                       Vector([hp.animation_data.action.fcurves.find('delta_scale', index=k).evaluate(f) if hp.animation_data and hp.animation_data.action and hp.animation_data.action.fcurves.find('delta_scale', index=k) else hp.delta_scale[k] for k in range(3)]))
        snapshot(hp)
        for f in fr:
            p, par, c = rec[i][f]; dist = (p - c).length; r = (dist - sm[f]) / dist
            off = (par.inverted().to_3x3() @ ((c + (p - c) * r) - p)) if par else ((c + (p - c) * r) - p)
            hp.delta_location = base[f][0] + off; hp.delta_scale = base[f][1] * r
            hp.keyframe_insert('delta_location', frame=f); hp.keyframe_insert('delta_scale', frame=f)
        print('FF', i, 'max push %.3f' % max(nd.values()), 'frames', sum(1 for v in nd.values() if v > 0), flush=True); tot += 1
S.frame_set(F0)
print("FF done chars", tot, flush=True)
if SAVE: bpy.ops.wm.save_mainfile(); print('FF saved')

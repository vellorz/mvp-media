# feetlock (motion thread, Dec 10): feet stay ON the floor and no squash/stretch, like Rick.
# Contact probe (/root/footprobe*.py, gap AX.20) on the pilot: S04 sailor f244-248 and S06 fishwife f334-337 HOP 6 cm with a
# 1.06 / 0.94 squash-stretch on _whole (the arms-up combo); S10 printer feet SINK 4-8 cm while _whole eases down/up around the crouch
# card (the standard legs card is shown at a lowered body). Rick: no squash/stretch, no anticipation (guide l.874), poses SNAP
# (1-5 f), feet planted (rule 372).
# Per character, per frame of its shot: _whole scale z -> 1 (x keeps its sign: S11 postman is mirrored with scale.x -1);
# _whole location z -> 0 whenever the visible legs card is an ordinary standing/walk card (not a P* pose card, not a sit card);
# so a lowered pose snaps on the frame its pose card shows. Only touched curves are rebaked (per-frame CONSTANT keys).
#   blender -b X.blend -P feetlock.py -- OUT.blend      env FEETLOCK=0 off, SHOTS (default all), KEEPHOP (characters to skip)
import bpy, sys, os, json
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]
O = bpy.data.objects; sc = bpy.context.scene; SH = json.loads(sc['shots'])
keep = set(filter(None, os.environ.get('KEEPHOP', '').split(',')))
n_fix = []
if os.environ.get('FEETLOCK', '1') != '0':
    shots = os.environ.get('SHOTS', ','.join(SH)).split(',')
    seen = set()
    for s in shots:
        if s not in SH: continue
        f1, f2 = SH[s]
        roots = [o for o in O if o.name.startswith(s + '_') and o.parent is None and o.type == 'EMPTY' and not o.name.endswith('_SHW')]
        J = []
        for r in roots:
            if r.name in keep: continue
            w = O.get(r.name + '_whole')
            if not (w and w.animation_data and w.animation_data.action): continue
            act = w.animation_data.action
            if act.name in seen: continue
            fz = next((c for c in act.fcurves if c.data_path == 'location' and c.array_index == 2), None)
            sz = next((c for c in act.fcurves if c.data_path == 'scale' and c.array_index == 2), None)
            sx = next((c for c in act.fcurves if c.data_path == 'scale' and c.array_index == 0), None)
            if not (fz or sz or sx): continue
            legs = [o for o in r.children_recursive if o.type == 'MESH' and 'blegs' in o.name]
            J.append(dict(r=r, act=act, fz=fz, sz=sz, sx=sx, legs=legs, newz={}, news={}, newx={}))
        if not J: continue
        for f in range(f1, f2 + 1):          # ONE frame loop per shot (frame_set per character timed out)
            sc.frame_set(f)
            for j in J:
                fz, sz, sx = j['fz'], j['sz'], j['sx']
                vis = [o.name for o in j['legs'] if not o.hide_render]
                pose = any(('blegsP' in n) for n in vis) or not vis
                if fz:   # zero only SINKS (z<0 on a standing card) and squash HOPS (z>0 while scale z != 1); walk bounces stay
                    z = fz.evaluate(f); squash = bool(sz) and abs(sz.evaluate(f) - 1) > .005
                    j['newz'][f] = 0.0 if (not pose and (z < 0 or (z > 0 and squash))) else z
                j.setdefault('cards', {})[f] = tuple(vis)
                if sz: j['news'][f] = sz.evaluate(f) if pose else 1.0   # pose cards (crouch) may be built on a scaled body: keep
                if sx: j['newx'][f] = 1.0 if sx.evaluate(f) >= 0 else -1.0
        for j in J:
            # pose cards SNAP (Rick: no in-betweens into a pose): each run of one P* card holds its deepest z (crouch 619-629: the
            # 4 f ease at -.084..-.156 floated the crouch feet up to 8 cm)
            if j['fz'] and j.get('cards'):
                fr_ = sorted(j['cards']); run = []
                for i, f in enumerate(fr_ + [None]):
                    c = j['cards'].get(f) if f is not None else None
                    isp = c is not None and any('blegsP' in n for n in c)
                    if run and (f is None or not isp or c != j['cards'][run[0]]):
                        zz = [j['newz'][g] for g in run]; hold = min(zz) if min(zz) < 0 else max(zz)
                        for g in run: j['newz'][g] = hold
                        run = []
                    if isp: run.append(f)
            changed = False
            for fc, new in ((j['fz'], j['newz']), (j['sz'], j['news']), (j['sx'], j['newx'])):
                if not fc or not new: continue
                if max(abs(fc.evaluate(f) - v) for f, v in new.items()) < 1e-4: continue
                keep_keys = [(k.co[0], k.co[1]) for k in fc.keyframe_points if not (f1 - .5 <= k.co[0] <= f2 + .5)]
                fc.keyframe_points.clear()
                for fr, v in sorted(list(new.items()) + keep_keys):
                    k = _kins(fc, fr, v); k.interpolation = 'CONSTANT'
                changed = True
            if changed: seen.add(j['act'].name); n_fix.append(j['r'].name)
print('FEETLOCK fixed', len(n_fix), n_fix)
bpy.ops.wm.save_as_mainfile(filepath=OUT)

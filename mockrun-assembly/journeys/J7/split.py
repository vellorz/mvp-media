"""split.py: one self-contained blend per J7 shot (S22 / S23 / S24), so every pass and check runs on a small scene.
  python split.py J7/j7_build.blend SHOT OUTBASE CAMPLAN.json"""
import bpy, sys, json, os
src, S, base, cp = sys.argv[1:5]; bpy.ops.wm.open_mainfile(filepath=src); sc = bpy.context.scene; D = bpy.data
TAG = {'S22': 'NOW', 'S23': 'VAULT', 'S24': 'SHOP'}
kill = set()
for s, t in TAG.items():
    if s == S: continue
    kill |= set(D.collections['SET_%s_ALL' % t].all_objects) | {D.objects['SETROOT_' + t], D.objects['cam_' + s]}   # sets are there also in a one-shot build
    kill |= {o for o in D.objects if o.name.startswith(s + '_') or (o.name.startswith('LL_') and False)}
    for c in ('CHR_' + s, 'SHC_' + s): kill |= set(D.collections[c].all_objects) if c in D.collections else set()
D.batch_remove(list(kill))
for s, t in TAG.items():
    if s != S:
        for c in ('CHR_' + s, 'SHC_' + s, 'SET_%s_ALL' % t):
            if c in D.collections: D.collections.remove(D.collections[c])
for m in list(sc.timeline_markers):
    if m.name != S: sc.timeline_markers.remove(m)
sh = json.loads(sc['shots']); a, b = sh[S]; sc['shots'] = json.dumps({S: [a, b]}); sc.frame_start, sc.frame_end = a, b - 1; sc.camera = D.objects['cam_' + S]; sc.frame_set(a)
C = [c for c in json.loads(sc['mt_contacts']) if c['shot'] == S]; sc['mt_contacts'] = json.dumps(C)
T = {k: v for k, v in json.load(open(os.path.splitext(src)[0] + '.turnplan.json')).items() if k.startswith(S)}
P = json.load(open(cp)); P['shots'] = [s for s in P['shots'] if s['shot'] == S]
os.makedirs(os.path.dirname(base), exist_ok=True); l = S.lower()
json.dump(C, open(base + '_build.contacts.json', 'w'), indent=1); json.dump(T, open(base + '_build.turnplan.json', 'w'), indent=1)
json.dump(P, open(os.path.join(os.path.dirname(base), 'camplan_%s.json' % l), 'w'), indent=1)
for _ in range(3): D.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=base + '_build.blend'); print('SPLIT_OK', S, len(D.objects), 'objects')

"""j4_split.py (J4): cut the full J4 build into independent parts, so chain + gates + render run in parallel.
  bpyrun.py -- j4_build.blend j4_split.py OUTBASE PART      PART = a (S12-S13) | b (S14-S16) | c (S17-S18)
Joins at the cuts: S13|S14 is a cut, S16|S17 becomes a cut (S17 opens on the day -> dusk time-lapse). Characters with no visible frame
in the part are removed. Writes OUTBASE.blend + .turnplan.json + .contacts.json."""
import bpy, sys, json, os
A = sys.argv[sys.argv.index('--') + 1:]; OUT, PART = A[0], A[1]
P = {'a': (['S12', 'S13'], {'S12': [931, 1078], 'S13': [1002, 1078]}), 'b': (['S14', 'S15', 'S16'], {'S12': [1078, 1211], 'S13': [1121, 1151]}),
     'c': (['S17', 'S18'], {'S12': [1211, 1357]})}[PART]
shots, js = P; f0 = min(v[0] for v in js.values()); f1 = max(v[1] for v in js.values())
sc = bpy.context.scene; src = os.path.splitext(bpy.data.filepath)[0]
sc.frame_start, sc.frame_end = f0, f1 - 1; sc['shots'] = json.dumps(js)
for m in list(sc.timeline_markers):
    if m.name not in shots: sc.timeline_markers.remove(m)
def seen(o):
    return any(a < f1 and b >= f0 for a, b in json.loads(o['vis'])) if 'vis' in o else False
def family(r):
    return [o for o in bpy.data.objects if o == r or o.name.startswith(r.name + '_')]
gone = []
for r in [o for o in bpy.data.objects if o.get('chr') == o.name]:
    objs = family(r)
    if any(seen(o) for o in objs if o.type == 'MESH'): continue
    gone.append(r.name)
    for o in objs: bpy.data.objects.remove(o)
props = [o for o in bpy.data.objects if o.name.startswith('J4_') and o.type == 'MESH' and 'vis' in o and not seen(o)]
for o in props: bpy.data.objects.remove(o)
for o in [o for o in bpy.data.objects if '_body_blegswk' in o.name and not seen(o)]: bpy.data.objects.remove(o)   # no walk in this part
if PART == 'a': [bpy.data.objects.remove(o) for o in [bpy.data.objects.get('queue_tracker')] if o]
T = {k: v for k, v in json.load(open(src + '.turnplan.json')).items() if k in bpy.data.objects}
for v in T.values():      # keep the pose held at the part's first frame
    pre = [k for k in v['keys'] if k[0] <= f0]; v['keys'] = ([[f0, pre[-1][1]]] if pre else []) + [k for k in v['keys'] if f0 < k[0] <= f1]
C = [c for c in json.load(open(src + '.contacts.json')) if c['char'] in bpy.data.objects and c['prop'] in bpy.data.objects
     and c.get('grab', c.get('f0', 0)) < f1 and c.get('release', c.get('land', c.get('f0', 0))) >= f0]
for c in C:
    if 'grab' in c: c['grab'] = max(c['grab'], f0); c['release'] = min(c['release'], f1 - 1)
sc['mt_contacts'] = json.dumps(C)
json.dump(T, open(OUT + '.turnplan.json', 'w'), indent=1); json.dump(C, open(OUT + '.contacts.json', 'w'), indent=1)
bpy.data.orphans_purge(do_recursive=True)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT + '.blend'); print('J4_SPLIT_OK', PART, f0, f1, 'removed', gone, 'contacts', len(C), flush=True)

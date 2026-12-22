"""bl_queue.py: gives every person in a queue his own head, outfit and stance (queuecast.CAST). Runs on a FINISHED blend; nothing is rebuilt.
  FACEDIR=kit_draft/face2cards BODYDIR=kit_draft/bodycards python bpyrun.py -- X.blend bl_queue.py OUT.blend OLD|NOW PLAN.json
OLD = the 1830s street (S12-S18), NOW = today's queue (S22). A character is a queue person when his name ends in crowdN or crowd_N; N picks
the row of CAST, so the same person looks the same in every part of a journey. PLAN.json goes to bl_stance.py straight after:
  BODYDIRS=... python bpyrun.py -- OUT.blend bl_stance.py OUT2.blend PLAN.json      then armpose.py (it reads scene['arm_rest']).
The torso images get names of their own (q_<costume>_btop...), so a later recard.py run cannot put the old outfit back."""
import bpy, sys, os, re, json, shutil, tempfile, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
argv = sys.argv[sys.argv.index('--') + 1:]; OUT, MODE, PLAN = argv[:3]
PY = os.environ.get('CARDPY') or shutil.which('python3') or shutil.which('python')      # needs PIL + cv2 (Blender's own python has neither)
FD, BD = os.environ['FACEDIR'], os.environ['BODYDIR']
CAST = json.loads(subprocess.check_output([PY, '-c', f'import sys;sys.path.insert(0,{HERE!r});import queuecast,json;print(json.dumps(queuecast.CAST[{MODE!r}]))']))
O, sc = bpy.data.objects, bpy.context.scene
ALT = {'laugh': 'happy', 'look_down': 'content', 'annoyed': 'skeptical', 'look_up': 'surprise', 'eager': 'happy', 'side_eye': 'neutral', 'deadpan': 'neutral', 'grin': 'happy'}      # heads with glasses have fewer faces
TMP = tempfile.mkdtemp(); people = {}
for o in O:
    m = re.search(r'crowd_?(\d+)$', o.name)
    if o.type == 'EMPTY' and o.get('kind') and m: people[o.name] = CAST[(int(m[1]) - 1) % len(CAST)]
if not people: print('QUEUE_FAIL no queue people'); sys.stdout.flush(); os._exit(1)


def face(new, rest):
    rs = [rest, *(rest.replace(k, v, 1) for k, v in ALT.items() if rest.startswith(k))]
    for r in (*rs, *(re.sub(r'\+[A-Za-z]+', '', x) for x in rs)):                             # no blink drawn for this head: the plain face
        for n in (r, r.replace('.png', '@F.png')):
            p = os.path.join(FD, f'{new}_h_{n}')
            if os.path.exists(p): return p


def img(name, path):
    im = bpy.data.images.get(name)
    if not im or im.get('src') != path:
        im = bpy.data.images.load(path); im.name = name; im['src'] = path; im.pack()
    return im


def fit(o, im):
    """tall heads (a bun, a cap) grow upwards from the same chin line; on the square plate they were squashed"""
    x = [v.co.x for v in o.data.vertices]; z = [v.co.z for v in o.data.vertices]
    if len(z) != 4: return
    o.data = o.data.copy(); lo, top = min(z), min(z) + (max(x) - min(x)) * im.size[1] / im.size[0]
    for v in o.data.vertices:
        if v.co.z > lo + 1e-4: v.co.z = top


todo, jobs, miss = [], {}, []                            # todo = (object, node owner slot, new image name, path)
for ch, (kind, cos, st) in people.items():
    for o in O:
        if not o.name.startswith(ch + '_'): continue
        for i, s in enumerate(o.material_slots):
            if not s.material or not s.material.use_nodes: continue
            im = next((n.image for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
            if not im: continue
            m = re.match(r'[A-Za-z0-9]+_(h(?=_)|btop)(.*\.png)', im.name)
            if not m: continue
            if m[1] == 'h':
                p = face(kind, m[2][1:])
                if p: todo.append((o, i, os.path.basename(p), p))
                else: miss.append((ch, kind, im.name))
            else:
                src = 'crowd1_btop' + m[2]; name = f'q_{cos}_btop{m[2]}'; p = os.path.join(TMP, name)
                if os.path.exists(os.path.join(BD, src)): jobs[name] = [src, cos, name]; todo.append((o, i, name, p))
                else: miss.append((ch, cos, im.name))
json.dump(list(jobs.values()), open(os.path.join(TMP, 'jobs.json'), 'w'))
r = subprocess.run([PY, os.path.join(HERE, 'queuecast.py'), BD, TMP, os.path.join(TMP, 'jobs.json')], capture_output=True, text=True); print(r.stdout, r.stderr[-400:])
if r.returncode or miss: print('QUEUE_FAIL', 'missing cards', miss[:12]); sys.stdout.flush(); os._exit(1)
for o, i, name, path in todo:
    s = o.material_slots[i]; s.material = s.material.copy(); nt = s.material.node_tree
    if '_h_' in name: fit(o, img(name, path))
    for n in nt.nodes:
        if n.type == 'TEX_IMAGE' and n.image: n.image = img(name, path)
        if n.type == 'HUE_SAT' and '_btop' in name:                    # an older pass coloured one shirt twelve ways: back to neutral
            for k, v in (('Hue', .5), ('Saturation', 1.), ('Value', 1.)):
                for l in list(n.inputs[k].links): nt.links.remove(l)
                n.inputs[k].default_value = v
plan = {}
for ch, (kind, cos, st) in people.items():
    O[ch]['kind'] = kind; O[ch]['costume'] = cos; plan[ch] = [[sc.frame_start, st]]; print('QUEUE', ch, kind, cos, st)
json.dump(plan, open(PLAN, 'w'))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT)); print('QUEUE_OK', len(people), 'people', len(todo), 'cards'); sys.stdout.flush()

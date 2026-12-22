"""bl_stance.py: gives every standing character his own resting legs (see stancecards.py) and never the same stance twice in a shot.
Run on a chained blend, after turnsync (it reads the view per frame) and before the leg gates. Walks are untouched.
  python bpyrun.py -- X.blend bl_stance.py OUT.blend [PLAN.json]        env BODYDIRS=dir1:dir2 (kits first, then the source library)
PLAN.json (optional): {"S01_monk": [[0, "tired"], [272, "proud"]]}: from that frame on, a mood of stances.json, a leg stance name or [legs, left arm, right arm].
Without a plan a character keeps his kind's "rest"; if someone in the same shot already stands that way he takes the first free spare.
A change of stance is moved to the nearest cut, body turn or walk, so nobody's legs swap in the middle of a hold.
Writes root['stance'] = [[from frame, legs, left arm, right arm], ...] for checks/stancevary.py and scene['arm_rest'] =
[[char, side, first frame, last frame, rest], ...] for armpose.py (track M); side 1 = the viewer's right from the front."""
import bpy, sys, os, re, json, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stancecards as SC
argv = sys.argv[sys.argv.index('--') + 1:]
OUT, PLAN = argv[0], json.load(open(argv[1])) if len(argv) > 1 else {}
DIRS = [d for d in os.environ.get('BODYDIRS', '').split(':') if d]
TAB = json.load(open(os.path.join(HERE, 'stances.json'))); KINDS, ALIAS, SPARE = TAB['kinds'], TAB['alias'], TAB['spare']
O, sc = bpy.data.objects, bpy.context.scene
FACE = {'QR': 'R', 'PR': 'R', 'QL': 'L', 'PL': 'L'}
TMP = tempfile.mkdtemp()


def base(kind):
    k = ALIAS.get(kind, kind)
    return KINDS.get(k) or KINDS.get(re.sub(r'\d+$', '', k)) or {}


def card(kind, legs, face):
    name = f"{kind}_blegsS{legs}{'face' + face if face else ''}.png"
    if name in bpy.data.images: return bpy.data.images[name]
    src = next((p for p in (os.path.join(d, kind + '_blegs.png') for d in DIRS) if os.path.exists(p)), None)
    if not src: return None
    p = os.path.join(TMP, name); SC.save(p, SC.draw(SC.spec(src), SC.STANCES[legs], face))
    im = bpy.data.images.load(p); im.name = name; im.pack(); return im


def hidden(o):
    fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    return (lambda f: fc.evaluate(f) > .5) if fc else (lambda f, v=o.hide_render: v)


def setimg(o, im):
    for s in o.material_slots:
        if not s.material: continue
        s.material = s.material.copy()
        for n in s.material.node_tree.nodes if s.material.use_nodes else ():
            if n.type == 'TEX_IMAGE': n.image = im


def join(c, o, t):
    """t goes into c with o's light-link state: one plain 'include' member in an exclude list turns that light off for the whole set"""
    c.objects.link(t); L = c.collection_objects if hasattr(c, 'collection_objects') else ()
    names = [x.name for x in c.objects]; src, dst = names.index(o.name), names.index(t.name)
    if len(L) == len(names):
        for k in ('link_state',): setattr(L[dst].light_linking, k, getattr(L[src].light_linking, k))


def runs(fr):
    out = []
    for f in fr:
        if out and f == out[-1][1] + 1: out[-1][1] = f
        else: out.append([f, f])
    return out


chars = [o for o in O if o.type == 'EMPTY' and o.get('kind') and O.get(o.name + '_body_blegs')]
a, b = sc.frame_start, sc.frame_end
on = {}
for r in chars:
    h = hidden(O[r.name + '_body_blegs']); on[r.name] = [f for f in range(a, b + 1) if not h(f)]
marks = sorted({m.frame for m in sc.timeline_markers if a <= m.frame <= b} | {a}); shot = lambda f: max((m for m in marks if m <= f), default=a)
used, miss, rests = {}, [], []                         # shot start -> stances taken; the plan goes first, then the leads, then name order
for r in sorted(chars, key=lambda r: (r.name not in PLAN, r['kind'] not in ('monk', 'shopman', 'boyL'), r.name)):
    ch, kind, frames = r.name, r['kind'], on[r.name]
    if not frames: continue
    look = base(kind); shots = {shot(f) for f in frames}
    if ch in PLAN:
        segs = [[f, *(m if isinstance(m, list) else look.get(m) or [m, 'down', 'down'])] for f, m in PLAN[ch]]
    else:
        taken = [s for t in shots for s in used.get(t, [])]
        want = [look['rest']] if look else []
        new = lambda s: all(s[0] != t[0] and s[1:] != t[1:] for t in taken)       # other legs and other arms than anyone near him
        pick = next((s for s in want + SPARE if new(s)), next((s for s in want + SPARE if s not in taken), SPARE[0])); segs = [[a, *pick]]
    for t in shots: used.setdefault(t, []).extend(s[1:] for s in segs)
    try: view = {int(k): v for k, v in json.loads(r.get('turnsync', '{}')).items()}
    except (TypeError, ValueError): view = {}
    ok = set(marks) | {x for x, _ in runs(frames)} | {f for f in view if f - 1 in view and view[f] != view[f - 1]}
    for g in segs[1:]: g[0] = min(sorted(ok), key=lambda f: abs(f - g[0]))
    segs = [g for g, nxt in zip(segs, segs[1:] + [[b + 1]]) if nxt[0] > g[0]]
    segs[0][0] = min(segs[0][0], a); need = {}
    for f in frames: need.setdefault((next(s[1] for s in reversed(segs) if s[0] <= f), FACE.get(view.get(f, 'F'))), []).append(f)
    if any(card(kind, *k) is None for k in need): miss.append(ch); continue
    top = next((x for x in r.children_recursive if '_btop' in x.name and '_SHW' not in x.name), None)
    for suf in ('', '_SHW'):
        o = O.get(ch + '_body_blegs' + suf)
        if not o: continue
        if top and o.scale.x * top.scale.x < 0 and not (suf and o.parent == O[ch + '_body_blegs']): o.scale.x *= -1     # one-way feet run the way the coat does (bl_facedir.py)
        hid = hidden(o); shown = {f for f in range(a, b + 1) if not hid(f)}
        for i, (k, fr) in enumerate(sorted(need.items(), key=lambda kv: -len(kv[1]))):
            t = o
            if i:
                t = o.copy(); t.data = o.data.copy(); t.name = f'{ch}_body_blegs_st{i}{suf}'
                if o.animation_data and o.animation_data.action: t.animation_data.action = o.animation_data.action.copy()
                for c in o.users_collection: join(c, o, t)
            t['stance_new'] = i; setimg(t, card(kind, *k)); keep = sorted(shown & set(fr))
            ad = t.animation_data
            if ad and ad.action:
                fc = ad.action.fcurves.find('hide_render')
                if fc: ad.action.fcurves.remove(fc)
            t.hide_render = True; t.keyframe_insert('hide_render', frame=a)
            for x, y in runs(keep):
                t.hide_render = False; t.keyframe_insert('hide_render', frame=x)
                t.hide_render = True; t.keyframe_insert('hide_render', frame=y + 1)
            for kp in t.animation_data.action.fcurves.find('hide_render').keyframe_points: kp.interpolation = 'CONSTANT'
    r['stance'] = json.dumps(segs)
    for g, nxt in zip(segs, [s[0] for s in segs[1:]] + [b + 1]):
        if nxt > g[0]: rests += [[ch, -1, g[0], nxt - 1, g[2]], [ch, 1, g[0], nxt - 1, g[3]]]
    print('STANCE', ch, kind, segs, {('%s/%s' % k): len(v) for k, v in need.items()})
done = {q[0] for q in rests}; rests += [q for q in json.loads(sc.get('arm_rest', '[]')) if q[0] not in done]      # keep what bl_act.py planned for others
sc['arm_rest'] = json.dumps(rests)
for ch in miss: print('STANCE MISS', ch, 'no', O[ch]['kind'] + '_blegs.png in BODYDIRS')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT))
print('STANCE_FAIL' if miss else 'STANCE_OK', len(chars) - len(miss), 'characters, missing', len(miss)); sys.stdout.flush()
if miss: os._exit(1)

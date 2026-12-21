"""facekey.py (track M): the face half of a mannerism. Every one of Rick's 263 beats has a face change and in 90 of them the face moves
first, so a body move without it reads as a puppet. Reads "faces" from mannerplan's CUES.json ({who, f0, f1, cards: "a" or "a>b"}) and
swaps the drawing for those frames, in whatever view the head shows (F, ~QR, ~PR ...); "a>b" changes to b for the last 40 % of the beat.
Cards the blend lacks are loaded from the kit. Talking frames stay with the lip-sync pass (mouths move only on spoken words, rule 635).
Run after narract, BEFORE talk/lipflap, facealive and turnsync; on a finished blend it also works (view twins are found by suffix).
  python bpyrun.py -- X.blend facekey.py CUES.json KIT/face2cards OUT.blend [--shots S06]"""
import bpy, sys, os, re, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from linklike import link_like
a = sys.argv[sys.argv.index('--') + 1:]; CUES, KIT, OUT = a[:3]; SH = a[a.index('--shots') + 1].split(',') if '--shots' in a else None
O = bpy.data.objects; sc = bpy.context.scene; miss = set(); n = made = kept = 0
def fcu(o, make=False):
    ad = o.animation_data
    if not make: return ad.action.fcurves.find('hide_render') if ad and ad.action else None
    ad = ad or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
    return ad.action.fcurves.find('hide_render') or ad.action.fcurves.new('hide_render')
def hid(o, f): fc = fcu(o); return fc.evaluate(f) > .5 if fc and len(fc.keyframe_points) else o.hide_render
def image(o):
    for s in o.material_slots:
        for x in (s.material.node_tree.nodes if s.material and s.material.use_nodes else []):
            if x.type == 'TEX_IMAGE' and x.image: return os.path.basename(x.image.filepath) or x.image.name
    return ''
def twin(src, name, path):
    global made
    if name in O: return O[name]
    if not os.path.exists(path): miss.add(os.path.basename(path)); return None
    im = bpy.data.images.load(path, check_existing=True); im.pack()
    for tw in ('', '_SHW'):
        so = O.get(src.name + tw)
        if not so: continue
        no = so.copy(); no.name = name + tw; no.animation_data_clear(); no.hide_render = True
        link_like(no, so)
        for sl in no.material_slots:
            if not sl.material: continue
            mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
            for x in mt.node_tree.nodes:
                if x.type == 'TEX_IMAGE': x.image = im
    made += 1; return O[name]
def span(o, vals):
    """key hide_render of o to vals {f: hidden} and put the old value back on the frame after each run."""
    for t in ('', '_SHW'):
        x = O.get(o.name + t)
        if not x: continue
        after = {f + 1: hid(x, f + 1) for f in vals if f + 1 not in vals}; before = {f - 1: hid(x, f - 1) for f in vals if f - 1 not in vals}
        fc = fcu(x, True)
        for f, v in {**before, **after, **vals}.items():
            k = next((k for k in fc.keyframe_points if abs(k.co.x - f) < .01), None)
            if k: k.co.y = float(v)
            else: k = fc.keyframe_points.insert(f, float(v), options={'FAST'})
            k.interpolation = 'CONSTANT'
        fc.update()
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else sc.get('shots')
def rng(v): return (int(v.get('start', v.get('f0', 0))), int(v.get('end', v.get('f1', 0)))) if hasattr(v, 'get') else (int(v[0]), int(v[1]))
shots = {s['id']: rng(s) for s in shots} if isinstance(shots, list) else {k: rng(v) for k, v in dict(shots).items()}
for c in json.load(open(CUES))['faces']:
    if not c.get('cards'): continue
    A, B = (c['cards'].split('>') * 2)[:2]; cut = c['f0'] + .6 * (c['f1'] - c['f0'])
    for s, (s0, s1) in shots.items():
        ch = s + '_' + c['who']; f0, f1 = max(c['f0'], s0), min(c['f1'], s1)
        if SH and s not in SH or ch not in O or f1 < f0: continue
        faces = [o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW')]; on = {}; off = {}
        for f in range(f0, f1 + 1):
            v = next((o for o in faces if not hid(o, f)), None)
            if not v: continue
            m = re.match(re.escape(ch) + r'_d_([^~+]+)((?:\+[^~]+)?)(~\w+)?$', v.name)
            if not m or m.group(1) == 'back' or m.group(1).startswith('talk') or '+t' in m.group(2): kept += 1; continue
            key = A if f < cut else B; view = m.group(3) or ''
            if m.group(1) == key: continue
            kind = image(v).split('_h_')[0]
            t = twin(v, '%s_d_%s%s' % (ch, key, view), os.path.join(KIT, '%s_h_%s@%s.png' % (kind, key, view[1:] or 'F')))
            if t: on.setdefault(t.name, []).append(f); off.setdefault(v.name, []).append(f); n += 1
        vals = {}
        for nm, fs in off.items(): vals.setdefault(nm, {}).update({f: True for f in fs})
        for nm, fs in on.items(): vals.setdefault(nm, {}).update({f: False for f in fs})
        for nm, d in vals.items(): span(O[nm], d)
        if vals: print('  FACE %s f%d-%d %s (%s)' % (ch, f0, f1, c['cards'], c['move']))
print('FACEKEY %s %d frames changed, %d cards added, %d talking or turned-away frames left alone%s' % ('MISSING' if miss else 'OK', n, made, kept, ' | not in kit: ' + ', '.join(sorted(miss)) if miss else ''))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FACEKEY_SAVED', OUT)

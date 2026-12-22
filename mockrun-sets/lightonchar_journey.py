#!/usr/bin/env python3
# lightonchar_journey.py (track S, Dec 21) -- run the rule 723 checker on a FINISHED journey blend, several shots in one file.
# usage: python(bpy) lightonchar_journey.py BLEND OUTDIR [frames=60,150,...] [px=540] [spp=16]
#   No frames: three per shot marker (20 / 50 / 80 % of the shot; n=2: 30 / 75 %).
# Renders each frame three times (as is, card shade off, character shadows hidden), probes the characters and prints one line
# per shot. The blend is never saved. Exit code 1 if a shot fails or no character could be measured in it.
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lightonchar_check as lc

def measure(out, shot):
    pr = json.load(open(os.path.join(out, f'probe_{shot}.json'))); rows = []
    for f in json.load(open(os.path.join(out, f'shot_{shot}.json')))['frames']:
        p = os.path.join(out, f'f_{f:04d}')
        for r in lc.measure_frame(p + '.png', pr['frames'][str(f)], p + '_noshw.png', p + '_lcoff.png', day=pr['day']):
            r['frame'] = f; rows.append(r)
            bits = [r.get('skip', '')] + ['%s %s %s' % (k, 'ok' if r[k].get('pass') else 'FAIL', {q: r[k][q] for q in ('ratio', 'angle', 'lit_luma', 'area_px', 'ray', 'ray_back') if q in r[k]})
                                          for k in ('face', 'body', 'shadow') if r.get(k)]
            print(f'  f{f} {r["char"]}: ' + ' | '.join(x for x in bits if x))
    v = lc.verdict(rows); json.dump({'verdict': v, 'rows': rows}, open(os.path.join(out, f'report_{shot}.json'), 'w'), indent=1)
    print(f'LIGHTONCHAR {shot} {"PASS" if v["PASS"] else "FAIL"} {v}', flush=True)
    return v['PASS']

if sys.argv[1] == 'MEASURE': sys.exit(0 if measure(sys.argv[2], sys.argv[3]) else 1)
import bpy

blend, out = sys.argv[1], sys.argv[2]
kv = dict(a.split('=', 1) for a in sys.argv[3:])
os.makedirs(out, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend))
sc = bpy.context.scene
marks = sorted((m for m in sc.timeline_markers if m.camera), key=lambda m: m.frame)
spans = [(m.name, m.frame, (marks[i + 1].frame - 1 if i + 1 < len(marks) else sc.frame_end), m.camera) for i, m in enumerate(marks)]
if not spans:   # single-shot file without camera markers
    n = next((c.name[4:] for c in bpy.data.collections if c.name.startswith('CHR_')), 'S00'); spans = [(n, sc.frame_start, sc.frame_end, sc.camera)]
if 'frames' in kv: frames = [int(x) for x in kv['frames'].split(',')]
else: frames = [int(a + (b - a) * t) for _, a, b, _ in spans for t in ((.2, .5, .8) if kv.get('n', '3') == '3' else (.3, .75))]
ratio = sc.render.resolution_y / sc.render.resolution_x
sc.render.resolution_x = int(kv.get('px', 540)); sc.render.resolution_y = int(sc.render.resolution_x * ratio)
sc.render.resolution_percentage = 100
sc.cycles.samples = int(kv.get('spp', 16)); sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
sc.render.use_motion_blur = False; sc.render.image_settings.file_format = 'PNG'
sc.render.use_compositing = False

cards = [o for o in bpy.data.objects if 'lc_on' in o]
on = {o.name: float(o['lc_on']) for o in cards}
shc = [c for c in bpy.data.collections if c.name.startswith('SHC_')]
twins = [o for c in shc for o in c.all_objects if o.visible_shadow]   # they are linked in other collections too, so hiding SHC_ does nothing
if not cards: print('LIGHTONCHAR_JOURNEY FAIL no card carries the light pass'); sys.exit(1)
if not shc: print('LIGHTONCHAR_JOURNEY WARN no SHC_ collection: shadow test compares nothing')

def shoot(name):
    if os.path.exists(os.path.join(out, name)): return   # resume an interrupted run (use a new OUTDIR for a new blend)
    sc.render.filepath = os.path.join(out, name); bpy.ops.render.render(write_still=True)

bad = 0
for shot, a, b, cam in spans:
    fs = [f for f in frames if a <= f <= b]
    if not fs: continue
    sc.camera = cam
    for f in fs:
        sc.frame_set(f); shoot(f'f_{f:04d}.png')
        for o in cards: o['lc_on'] = 0.0; o.update_tag()
        bpy.context.view_layer.update(); shoot(f'f_{f:04d}_lcoff.png')
        for o in cards: o['lc_on'] = on[o.name]; o.update_tag()
        for o in twins: o.visible_shadow = False
        bpy.context.view_layer.update(); shoot(f'f_{f:04d}_noshw.png')
        for o in twins: o.visible_shadow = True
    # characters of this shot: every CHR_ collection that renders (journeys reuse the cast of an earlier shot, also under the
    # name of a shot that is not in this file); hidden cards are dropped by the probe, the same root is measured once
    cols = [c.name[4:] for c in bpy.data.collections if c.name.startswith('CHR_')]
    pr = None; seen = {}
    for cn in ([shot] if shot in cols else []) + [c for c in cols if c != shot]:
        p = lc.probe(cn, fs, os.path.join(out, f'probe_{shot}.json'))
        if pr is None: pr = {**p, 'frames': {f: [] for f in p['frames']}}
        for f, ents in p['frames'].items():
            for e in ents:
                if e['char'] not in seen.setdefault(f, set()): seen[f].add(e['char']); pr['frames'][f].append(e)
    if pr is None: print(f'LIGHTONCHAR {shot} FAIL no CHR_ collection'); bad += 1; continue
    pr['shot'] = shot; json.dump(pr, open(os.path.join(out, f'probe_{shot}.json'), 'w'), indent=1)
    json.dump(dict(shot=shot, frames=fs), open(os.path.join(out, f'shot_{shot}.json'), 'w'))
    # the image half needs numpy + PIL, which Blender's python lacks: run it with the system python
    sys.stdout.flush(); bad += bool(subprocess.run([os.environ.get('PYEXE', 'python3'), os.path.abspath(__file__), 'MEASURE', out, shot]).returncode)
print('LIGHTONCHAR_JOURNEY', 'FAIL %d shots' % bad if bad else 'PASS'); sys.stdout.flush()
os._exit(1 if bad else 0)

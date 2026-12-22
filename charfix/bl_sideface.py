"""bl_sideface.py: nobody shows a blank cheek from the side (draft fault 11). The body stays in side view, the head keeps its three-quarter face,
as Rick's walkers do (#07, #10, #12, read by eye). Runs on a finished blend; timings, turns and card objects stay, only the picture changes.
  FACEDIRS=kit_lisbon/face2cards:kit_cast2/face2cards:kit_draft/face2cards python bpyrun.py -- X.blend bl_sideface.py OUT.blend all|kind[,kind] [--check]
--check changes nothing and fails when a side head is on screen in any frame."""
import bpy, sys, os, re
a = sys.argv[sys.argv.index('--') + 1:]; OUT, WHO, CHECK = a[0], a[1].split(','), '--check' in a
DIRS = [d for d in os.environ.get('FACEDIRS', '').split(':') if d]; sc = bpy.context.scene


def find(kind, key, v):
    for k in (key, key.split('+')[0]):                    # the talking or raised-brow version first, then the plain face
        for d in DIRS:
            p = os.path.join(d, f'{kind}_h_{k}@{v}.png')
            if os.path.exists(p): return p, k != key


def seen(o):
    fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    return sum(fc.evaluate(f) < .5 for f in range(sc.frame_start, sc.frame_end + 1)) if fc else (0 if o.hide_render else sc.frame_end - sc.frame_start + 1)


n, plain, miss, bad = 0, set(), set(), {}
for o in bpy.data.objects:
    for s in o.material_slots:
        if not s.material or not s.material.use_nodes: continue
        for t in s.material.node_tree.nodes:
            m = t.type == 'TEX_IMAGE' and t.image and re.match(r'([A-Za-z0-9]+)_h_(.+)@(PR|PL)\.png', t.image.name)
            if not m or (WHO != ['all'] and m[1] not in WHO): continue
            if CHECK:
                k = 0 if o.name.endswith('_SHW') else seen(o)
                if k: bad[o.name.split('_d_')[0]] = bad.get(o.name.split('_d_')[0], 0) + k
                continue
            hit = find(m[1], m[2], 'QR' if m[3] == 'PR' else 'QL')
            if not hit: miss.add(t.image.name); continue
            name = os.path.basename(hit[0]); im = bpy.data.images.get(name)
            if not im or tuple(im.size) != tuple(t.image.size): im = bpy.data.images.load(hit[0]); im.name = name; im.pack()
            if tuple(im.size) != tuple(t.image.size): miss.add(t.image.name + ' (other size)'); continue
            if s.material.users > 1: s.material = s.material.copy(); t = s.material.node_tree.nodes[t.name]
            t.image = im; n += 1
            if hit[1]: plain.add(name)
if CHECK: print('SIDEFACE', 'FAIL side heads on screen (frames)' if bad else 'PASS', bad); sys.stdout.flush(); os._exit(1 if bad else 0)
print('SIDEFACE_FAIL' if miss else 'SIDEFACE_OK', n, 'cards; plain face used for', sorted(plain), 'missing', sorted(miss))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT)); sys.stdout.flush()
if miss: os._exit(1)

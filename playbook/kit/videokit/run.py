"""run.py PART still f f ... | sheet n | render a b [outdir]   (parts live in scenes/*.py)"""
import sys, os, time, glob, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + '/scenes']
import places, rig
from rig import *
for p in sorted(glob.glob(H + '/scenes/p*.py')): s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
try: from cams import CAMS
except ImportError: CAMS = {}
def build(n, res=(1080, 1920), spp=4):
    rig.Cam.CFG = CAMS.get(n, {}) if not os.environ.get('NOCAM') else {}; places.HILL[0] = None; a, b, fn = places.PARTS[n]; sc = rig.scene(a, b, res, spp); c = sc.cycles; c.denoising_prefilter = 'FAST'; fn(a, b); import standing; sc.frame_set((a + b) // 2); standing.settle(); bad_ = standing.floats(); sc['floating'] = str(bad_ or ''); standing.stop(bad_) if 'save' in sys.argv else None; import rk; rk.grade(.92, 1.05, .40); return sc
if __name__ == '__main__':
    n, mode, *r = sys.argv[1:]; a, b, _ = places.PARTS[n]; low = mode in ('still', 'sheet'); t = time.time(); sc = build(n, (1080, 1920), 4)
    if low: sc.render.resolution_percentage = int(os.environ.get('PCT', 40))
    print('BUILT', n, a, b, round(time.time() - t, 1), flush=True); out = f'{H}/out/{n}'; os.makedirs(out, exist_ok=True)
    for t_, fr in rig.Hand.LOG.items(): print('FLOATING PROP: arm hidden behind the body', t_, min(fr), max(fr), len(fr), flush=True)
    bad = [i.name for i in bpy.data.images if i.source == 'FILE' and (not i.has_data and not i.size[0])]; print('BAD IMAGE', bad, flush=True) if bad else None
    if mode == 'save': import json; C_ = rig.contacts(n); sc['gate_contacts'] = json.dumps(C_); json.dump(C_, open(f'{out}/contacts.json', 'w')); sc['gate_touch'] = json.dumps(rig.touchrows(C_, sc.get('gate_touch'))); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=f'{out}/{n}.blend', compress=True); sys.stdout.flush(); os._exit(0)
    F = [int(x) if not x.startswith('+') else a + int(x) for x in r] if mode == 'still' else [a + round((b - 1 - a) * i / (int(r[0]) - 1)) for i in range(int(r[0]))] if mode == 'sheet' else range(int(r[0]), int(r[1]))
    sc.render.image_settings.file_format = 'JPEG' if low else 'PNG'; ps = []
    for f in F:
        p = f'{out}/{"s" if low else "f"}{f:05d}.{"jpg" if low else "png"}'; ps.append(p)
        if not low and os.path.exists(p): continue
        sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    if low:
        from PIL import Image, ImageDraw
        I = [Image.open(p) for p in ps]; w, h = I[0].size; c = min(len(I), 5); S = Image.new('RGB', (c * w, -(-len(I) // c) * h))
        for i, (im, f) in enumerate(zip(I, F)): ImageDraw.Draw(im).text((6, 6), str(f), (255, 255, 0)); S.paste(im, (i % c * w, i // c * h))
        S.save(f'{out}/sheet.jpg', quality=88)
    print('DONE', round(time.time() - t, 1)); sys.stdout.flush(); os._exit(0)

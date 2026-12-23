"""farm.py : cloud render of the Dec 22 mock-run videos (1080x1920). Each call renders for up to 8.5 minutes, then stops.
  python3 farm.py HELPER_NUMBER          work through queue.json; run again until it prints ALL DONE
Prints RUN AGAIN (more to do), ALL DONE, or FAILED. Frames that exist are kept, two helpers never take the same chunk (claim files)."""
import json, os, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)) + '/'; T0 = time.time(); LIMIT = float(os.environ.get('LIMIT', 510)); me = sys.argv[1]
W = '/home/user/farm'; os.makedirs(W, exist_ok=True); py = W + '/env/bin/python'
if not os.path.exists(py): py = '/home/user/bpyenv/bin/python' if os.path.exists('/home/user/bpyenv/bin/python') else py
if not os.path.exists(py):
    subprocess.check_call(['python3.11', '-m', 'venv', W + '/env']); subprocess.check_call([py, '-m', 'pip', '-q', 'install', 'bpy==4.2.0', 'numpy<2', 'pillow'])
CHILD = r'''
import bpy, sys, os, time, shutil, json
from PIL import Image
blend, out, t_end, frames = sys.argv[1], sys.argv[2], float(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')]; O = json.loads(sys.argv[6]); ext = O.get('ext', 'png')
bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene; r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = O.get('w', 1080), O.get('h', 1920), int(sys.argv[5])
if O.get('spp'): sc.cycles.samples = O['spp']
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.use_persistent_data = True; r.use_file_extension = True
last = 60
for f in frames:
    dst = f'{out}/f{f:05d}.{ext}'
    if os.path.exists(dst): continue
    if time.time() + last * 1.15 > t_end: break
    t = time.time(); tmp = f'/tmp/farm_f{f:05d}.png'; sc.frame_set(f); r.filepath = tmp; bpy.ops.render.render(write_still=True)
    if ext == 'jpg': Image.open(tmp).convert('RGB').save(dst + '.part', 'JPEG', quality=96, subsampling=0)
    else: shutil.copyfile(tmp, dst + '.part')
    os.replace(dst + '.part', dst); os.remove(tmp); last = time.time() - t; print('FRAME', f, round(last, 1), flush=True)
sys.stdout.flush(); os._exit(0)
'''
open(W + '/child.py', 'w').write(CHILD); fails = 0
while True:
    Q = json.load(open(H + 'queue.json')); todo = None     # [{"id","blend","out","frames":[...]}], in order of importance
    if Q.get('stop'): print('STOPPED by the lead: end your turn'); sys.exit(0)
    left = 0
    for c in Q['chunks']:
        out = H + 'frames/' + c['out']; os.makedirs(out, exist_ok=True); x_ = c.get('ext', 'png'); have = set(os.listdir(out)); miss = [f for f in c['frames'] if f'f{f:05d}.{x_}' not in have]
        if not miss: continue
        left += 1; cl = H + 'claims/' + c['id']; os.makedirs(H + 'claims', exist_ok=True)
        if os.path.exists(cl):
            who = open(cl).read().strip(); newest = max([os.path.getmtime(cl)] + [os.path.getmtime(f'{out}/f{f:05d}.{x_}') for f in c['frames'] if f'f{f:05d}.{x_}' in have])
            if who != me and time.time() - newest < 1500: continue      # somebody else is on it (25 minutes of silence frees it)
        open(cl, 'w').write(me); time.sleep(14)
        if open(cl).read().strip() != me: continue
        todo = (c, out, miss); break
    if not todo: print('ALL DONE' if not left else f'NOTHING FREE: {left} chunks are with other helpers. RUN AGAIN once in 5 minutes, or end your turn'); break
    c, out, miss = todo; loc = W + '/' + c['blend'].replace('/', '_'); src = H + c['blend']
    if not os.path.exists(loc) or os.path.getmtime(loc) < os.path.getmtime(src): open(loc, 'wb').write(open(src, 'rb').read())
    if T0 + LIMIT - time.time() < 60: print('RUN AGAIN'); break
    p = subprocess.run([py, W + '/child.py', loc, out, str(T0 + LIMIT), ','.join(map(str, miss)), str(c.get('pct', 100)), json.dumps({k: c[k] for k in ('w', 'h', 'spp', 'ext') if k in c})], capture_output=True, text=True); fr = [l for l in p.stdout.splitlines() if l.startswith('FRAME')]
    print(c['id'], len(fr), 'frames', ('mean %.1f s' % (sum(float(l.split()[2]) for l in fr) / len(fr))) if fr else '', flush=True)
    if not fr:
        fails += 1
        if T0 + LIMIT - time.time() < 100: print('RUN AGAIN'); break
        if fails > 2: print('FAILED', c['id'], p.stdout[-600:], p.stderr[-600:]); break

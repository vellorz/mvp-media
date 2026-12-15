"""batch capture: for every catalogued span -> frames, SAM2 masks, track, export, QA sheet.  python3 batch.py [minq]"""
import json, glob, os, sys, subprocess, cv2, numpy as np, time
sys.path.insert(0, '/home/user/rickcap')
from track import analyse
import qa
VD = '/home/user/mvp-bridge/reference/rick-new/full/'; B = '/home/user/cap/b/'
minq = int(sys.argv[1]) if len(sys.argv) > 1 else 1
J = []
for f in sorted(glob.glob('/home/user/cap/jobs/v*.json')): J += json.load(open(f))
J.sort(key=lambda j: (-j['quality'], j['f1'] - j['f0']))
for j in J:
    if j['quality'] < minq: continue
    d = B + j['id'] + '/'; done = d + 'clip.json'
    if os.path.exists(done) or os.path.exists(d + 'FAIL'): continue
    os.makedirs(d, exist_ok=True); t0 = time.time()
    try:
        V = VD + j['video']; f0, f1 = j['f0'], j['f1']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-vf', f'select=between(n\\,{f0}\\,{f1})', '-vsync', '0', '-q:v', '2',
                        '-start_number', str(f0), d + 'f_%04d.jpg'], check=True)
        pos = ';'.join('%d,%d' % tuple(p) for p in j['pos']); neg = ';'.join('%d,%d' % tuple(p) for p in j.get('neg', []))
        sc = '0.4' if j.get('hw_px', 200) > 150 else '0.6'
        subprocess.run(['python3', '/home/user/rickcap/segment.py', V, str(f0), str(f1), d, pos, neg, sc], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        R = {}; hw = float(j.get('hw_px', 150))
        for f in range(f0, f1 + 1):
            im = cv2.imread(d + 'f_%04d.jpg' % f); m = cv2.imread(d + 'mask_%05d.png' % f, 0)
            if im is None or m is None: R[f] = dict(ok=False); continue
            try: r = analyse(im, m, hw)
            except Exception as e: r = dict(ok=False, err=str(e))
            R[f] = r
            if r.get('ok'): hw = 0.7 * hw + 0.3 * r['hw']
        json.dump(R, open(d + 'track.json', 'w'))
        subprocess.run(['python3', '/home/user/rickcap/export.py', d + 'track.json', d + 'f_%04d.jpg', d + 'mask_%05d.png', str(f0), str(f1),
                        d + 'clip', j['label'], j.get('facing', '')], check=True, stdout=subprocess.DEVNULL)
        fr = list(range(f0, f1 + 1)); step = max(1, len(fr) // 18)
        qa.sheet(R, d + 'f_%04d.jpg', fr[::step], d + 'qa.jpg', W=240, H=420, per=6)
        json.dump(j, open(d + 'job.json', 'w'))
        for p in glob.glob(d + 'frames/*'): os.remove(p)
        print('OK', j['id'], len(fr), 'frames', round(time.time() - t0), 's', flush=True)
    except Exception as e:
        open(d + 'FAIL', 'w').write(str(e)); print('FAIL', j['id'], e, flush=True)

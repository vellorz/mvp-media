#!/usr/bin/env python3
"""Build the Rick reference-frame index used by lookcheck.py for the style-frame sheet and calibration.
Usage: python3 rick_index.py RICK_VIDEO_DIR OUT_DIR [--every-s 2] [--jobs 4]
Writes OUT_DIR/frames/<vid>_<frame>.jpg (360x640) and OUT_DIR/index.jsonl (one line per frame: frame_metrics + colour-blind
dE histograms). Rick frames never go in the public repo: OUT_DIR lives on the project mount."""
import sys, os, json, argparse, numpy as np, cv2
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookcore as lc

BINS = np.arange(0, 80.5, 0.5)

def one(args):
    path, out, every_s = args
    vid = os.path.basename(path)[:2]
    info = lc.video_info(path); step = max(1, int(round(info['fps'] * every_s)))
    rows = []
    for i, a in lc.video_frames(path, every=step, start=int(info['fps'])):  # skip the first second (logo/hook blur)
        m = lc.frame_metrics(a)
        de = lc.cb_de_values(a)
        m['cb_hist'] = {k: np.histogram(v, BINS)[0].tolist() for k, v in de.items()}
        m['vid'] = vid; m['frame'] = i; m['t'] = round(i / info['fps'], 2)
        fn = f'{vid}_{i:05d}.jpg'
        cv2.imwrite(os.path.join(out, 'frames', fn), cv2.cvtColor(cv2.resize(a, (360, 640), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
        m['jpg'] = fn
        rows.append(m)
    return rows

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('vdir'); ap.add_argument('out')
    ap.add_argument('--every-s', type=float, default=2.0); ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args()
    os.makedirs(os.path.join(a.out, 'frames'), exist_ok=True)
    vids = sorted(os.path.join(a.vdir, f) for f in os.listdir(a.vdir) if f.endswith('.mp4'))
    with Pool(a.jobs) as p, open(os.path.join(a.out, 'index.jsonl'), 'w') as fo:
        for rows in p.imap_unordered(one, [(v, a.out, a.every_s) for v in vids]):
            for r in rows: fo.write(json.dumps(r) + '\n')
            fo.flush(); print(rows[0]['vid'] if rows else '?', len(rows), flush=True)

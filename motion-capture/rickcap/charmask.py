#!/usr/bin/env python3
"""charmask.py - segment every cartoon character in a generated clip (SAM2.1 small, CPU), soft alpha that keeps the ink outline,
plus an anomaly check of everything OUTSIDE the characters against a Blender plate/preview.

usage:
  python3 charmask.py CLIP.mp4 OUTDIR [--key0 KEY0.png] [--key1 KEY1.png] [--mask0 M0.png] [--mask1 M1.png]
                      [--plate PLATE.mp4|DIR] [--feather 2] [--grow 2] [--shadow]
seeds:
  --mask0/--mask1: Blender character-alpha masks at the first/last key (8-bit, >127 = character, one connected blob per
                   character; or a label image with a different grey value per character). Preferred.
  otherwise auto: round white low-chroma heads with a dark ink ring (Rick heads) are found on the clip's first and last
                   frame; each head seeds SAM with a head point + a torso point below it.
  Pass 1 seeds frame 0 and propagates forward; pass 2 seeds the last frame and propagates backward (catches characters
  that walk in or are revealed by the camera). Masks are the per-frame union.
outputs (OUTDIR):
  alpha_%04d.png  soft alpha 0-255 (mask grown by --grow px for the ink line, feathered by --feather px)
  ids_%04d.png    hard label per object (1..N) for debugging
  preview.mp4     clip with masks tinted + outline, contact.jpg (every 8th frame)
  anomaly.json / anomaly.mp4 (with --plate): plate aligned to each frame by a homography fitted OUTSIDE the mask
                  (camera moves differ between AI and Blender), then |clip - plate| outside the mask; blobs that are
                  big and persistent = AI anomalies (a buoy that starts walking, props that morph, extra people).
"""
import argparse, os, glob, json, subprocess, tempfile, numpy as np, cv2, torch

def heads(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    w = ((hsv[..., 2] > 205) & (hsv[..., 1] < 35)).astype(np.uint8)
    w = cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(w)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); out = []
    for i in range(1, n):
        x, y, ww, hh, a = st[i]
        if a < 150 or ww < 14 or hh < 14 or not .6 < ww / hh < 1.6: continue
        if a / (np.pi * ww * hh / 4) < .75: continue
        m = (lab == i).astype(np.uint8)
        ring = cv2.dilate(m, np.ones((9, 9), np.uint8)) - cv2.dilate(m, np.ones((3, 3), np.uint8))
        if np.mean(g[ring > 0] < 90) < .7: continue
        out.append(dict(cx=float(cen[i][0]), cy=float(cen[i][1]), w=int(ww), h=int(hh)))
    out.sort(key=lambda h: -h['w'])
    keep = []
    for h in out:   # eyes inside a bigger head are not heads
        if any(abs(h['cx'] - k['cx']) < k['w'] / 2 and abs(h['cy'] - k['cy']) < k['h'] / 2 for k in keep): continue
        keep.append(h)
    return keep

def seeds_from_heads(H, shape):
    S = []
    for h in H:
        ty = min(shape[0] - 2, h['cy'] + 1.1 * h['h'])
        S.append(dict(points=np.array([[h['cx'], h['cy']], [h['cx'], ty]], np.float32), labels=np.array([1, 1], np.int32)))
    return S

def seeds_from_mask(path, shape):
    m = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if m.ndim == 3: m = m[..., 3] if m.shape[2] == 4 else cv2.cvtColor(m, cv2.COLOR_BGR2GRAY)
    m = cv2.resize(m, (shape[1], shape[0]), interpolation=cv2.INTER_NEAREST)
    vals = [v for v in np.unique(m) if v > 0]
    if len(vals) > 2:   # label image
        comps = [(m == v) for v in vals]
    else:
        n, lab = cv2.connectedComponents((m > 127).astype(np.uint8))
        comps = [(lab == i) for i in range(1, n) if (lab == i).sum() > 50]
    return [dict(mask=c) for c in comps]

def run_sam(frames_dir, n, seeds, frame_idx, reverse):
    from sam2.build_sam import build_sam2_video_predictor
    pred = build_sam2_video_predictor('configs/sam2.1/sam2.1_hiera_s.yaml', '/home/user/models/sam2.1_hiera_small.pt', device='cpu')
    res = {}
    with torch.inference_mode():
        st = pred.init_state(video_path=frames_dir, offload_video_to_cpu=True)
        for k, s in enumerate(seeds, 1):
            if 'mask' in s: pred.add_new_mask(st, frame_idx=frame_idx, obj_id=k, mask=s['mask'])
            else: pred.add_new_points_or_box(st, frame_idx=frame_idx, obj_id=k, points=s['points'], labels=s['labels'])
        for fi, ids, logits in pred.propagate_in_video(st, reverse=reverse):
            res[fi] = {int(o): (logits[j, 0] > 0).cpu().numpy() for j, o in enumerate(ids)}
            print(('rev ' if reverse else 'fwd ') + str(fi), flush=True)
    return res

def shadow_of(img, m):
    """character's own contact shadow: darker-than-surroundings pixels in a band just below the mask's lowest rows"""
    ys, xs = np.nonzero(m)
    if len(ys) == 0: return np.zeros_like(m)
    y1 = ys.max(); x0, x1 = xs.min(), xs.max(); h = ys.max() - ys.min()
    band = np.zeros_like(m); y_a = max(0, y1 - int(.05 * h)); y_b = min(m.shape[0], y1 + int(.08 * h) + 2)
    pad = int(.25 * (x1 - x0)); band[y_a:y_b, max(0, x0 - pad):x1 + pad] = True
    v = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[..., 2].astype(np.float32)
    ref = cv2.blur(v, (61, 61))
    sh = (band & (v < ref * .72) & ~m).astype(np.uint8)
    sh = cv2.morphologyEx(sh, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))   # drops thin dark lines (tile grout, ink)
    feet = cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8))
    n, lab = cv2.connectedComponents(sh)
    keep = [i for i in range(1, n) if (feet[lab == i] > 0).any()]   # only blobs touching the character
    return np.isin(lab, keep) & (sh > 0)

def load_frames(path):
    cap = cv2.VideoCapture(path); F = []
    while True:
        ok, f = cap.read()
        if not ok: break
        F.append(f)
    return F

def anomaly(F, A, plate, outdir, fps):
    P = load_frames(plate) if os.path.isfile(plate) else [cv2.imread(p) for p in sorted(glob.glob(os.path.join(plate, '*.png')) + glob.glob(os.path.join(plate, '*.jpg')))]
    orb = cv2.ORB_create(3000); bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    H, W = F[0].shape[:2]; rep = []; vw = cv2.VideoWriter(os.path.join(outdir, 'anomaly.mp4'), cv2.VideoWriter_fourcc(*'mp4v'), fps, (W * 2, H))
    acc = np.zeros((H, W), np.float32)
    for i, f in enumerate(F):
        p = cv2.resize(P[round(i * (len(P) - 1) / max(1, len(F) - 1))], (W, H))
        keep = (cv2.dilate((A[i] > 20).astype(np.uint8), np.ones((15, 15), np.uint8)) == 0).astype(np.uint8)
        g1, g2 = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.cvtColor(p, cv2.COLOR_BGR2GRAY)
        k1, d1 = orb.detectAndCompute(g1, keep * 255); k2, d2 = orb.detectAndCompute(g2, None)
        Hm = None
        if d1 is not None and d2 is not None:
            mt = bf.match(d2, d1)
            if len(mt) > 12:
                Hm, inl = cv2.findHomography(np.float32([k2[m.queryIdx].pt for m in mt]), np.float32([k1[m.trainIdx].pt for m in mt]), cv2.RANSAC, 4.0)
        pw = cv2.warpPerspective(p, Hm, (W, H)) if Hm is not None else p
        valid = cv2.warpPerspective(np.ones((H, W), np.uint8), Hm, (W, H)) if Hm is not None else np.ones((H, W), np.uint8)
        d = cv2.absdiff(cv2.GaussianBlur(f, (7, 7), 0), cv2.GaussianBlur(pw, (7, 7), 0)).max(2).astype(np.float32)
        d[(keep == 0) | (valid == 0)] = 0
        bad = (d > 60).astype(np.uint8); bad = cv2.morphologyEx(bad, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        acc = acc * .8 + bad
        n, lab, st, cen = cv2.connectedComponentsWithStats(bad)
        blobs = [dict(x=int(st[j][0]), y=int(st[j][1]), w=int(st[j][2]), h=int(st[j][3]), area=int(st[j][4])) for j in range(1, n) if st[j][4] > 0.0015 * H * W]
        rep.append(dict(frame=i, aligned=Hm is not None, outside_diff_mean=round(float(d[keep > 0].mean()), 2), blobs=blobs))
        vis = f.copy(); vis[bad > 0] = (0, 0, 255)
        for b in blobs: cv2.rectangle(vis, (b['x'], b['y']), (b['x'] + b['w'], b['y'] + b['h']), (0, 255, 255), 2)
        vw.write(np.hstack([vis, pw]))
    vw.release()
    persistent = (acc > 2.5).astype(np.uint8)
    json.dump(dict(frames=rep, persistent_px=int(persistent.sum()), note='blobs = clip differs from the aligned plate outside the characters; compare the anomaly.mp4 halves (left clip + red diff, right aligned plate)'),
              open(os.path.join(outdir, 'anomaly.json'), 'w'), indent=1)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('clip'); ap.add_argument('out')
    for k in ('key0', 'key1', 'mask0', 'mask1', 'plate'): ap.add_argument('--' + k)
    ap.add_argument('--from-ids', action='store_true', help='reuse OUTDIR/ids_*.png from an earlier run (skip SAM)')
    ap.add_argument('--feather', type=float, default=2); ap.add_argument('--grow', type=int, default=2); ap.add_argument('--shadow', action='store_true')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    torch.set_num_threads(os.cpu_count())
    fps = cv2.VideoCapture(a.clip).get(cv2.CAP_PROP_FPS) or 16
    td = tempfile.mkdtemp(prefix='cmf_')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.clip, '-q:v', '2', '-start_number', '0', os.path.join(td, '%05d.jpg')], check=True)
    F = [cv2.imread(p) for p in sorted(glob.glob(os.path.join(td, '*.jpg')))]; n = len(F); shp = F[0].shape[:2]
    s0 = seeds_from_mask(a.mask0, shp) if a.mask0 else seeds_from_heads(heads(F[0]), shp)
    s1 = seeds_from_mask(a.mask1, shp) if a.mask1 else seeds_from_heads(heads(F[-1]), shp)
    print('seeds first/last:', len(s0), len(s1), flush=True)
    if a.from_ids:
        R0 = {i: {k: (cv2.imread(os.path.join(a.out, 'ids_%04d.png' % i), 0) == k) for k in range(1, 16)} for i in range(n)}; R1 = {}
    else:
        R0 = run_sam(td, n, s0, 0, False) if s0 else {}
        R1 = run_sam(td, n, s1, n - 1, True) if s1 else {}
    A = []; meta = []
    for i in range(n):
        ids = np.zeros(shp, np.uint8); m = np.zeros(shp, bool); k = 0
        for R in (R0, R1):
            for o, mm in sorted(R.get(i, {}).items()):
                k += 1; new = mm & ~m; ids[new] = k; m |= mm
        if a.shadow: m |= shadow_of(F[i], m)
        mg = cv2.dilate(m.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * a.grow + 1, 2 * a.grow + 1))) if a.grow else m.astype(np.uint8) * 255
        al = cv2.GaussianBlur(mg, (0, 0), a.feather) if a.feather > 0 else mg
        al = np.maximum(al, m.astype(np.uint8) * 255)   # keep the core fully opaque
        cv2.imwrite(os.path.join(a.out, 'alpha_%04d.png' % i), al); cv2.imwrite(os.path.join(a.out, 'ids_%04d.png' % i), ids)
        A.append(al); meta.append(dict(frame=i, coverage=round(float((al > 127).mean()), 4)))
    H, W = shp; vw = cv2.VideoWriter(os.path.join(a.out, 'preview.mp4'), cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H)); tiles = []
    for i, f in enumerate(F):
        v = f.copy(); t = A[i].astype(np.float32)[..., None] / 255
        v = (v * (1 - .45 * t) + np.array([60, 200, 60]) * .45 * t).astype(np.uint8)
        cs, _ = cv2.findContours((A[i] > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(v, cs, -1, (0, 0, 255), 1)
        vw.write(v)
        if i % 8 == 0 or i == n - 1: tiles.append(cv2.resize(v, (W // 2, H // 2)))
    vw.release(); cv2.imwrite(os.path.join(a.out, 'contact.jpg'), np.hstack(tiles))
    json.dump(dict(clip=a.clip, frames=n, seeds_first=len(s0), seeds_last=len(s1), seed_mode='mask' if a.mask0 else 'auto-heads', per_frame=meta), open(os.path.join(a.out, 'charmask.json'), 'w'), indent=1)
    if a.plate: anomaly(F, A, a.plate, a.out, fps)
    print('done', a.out)

if __name__ == '__main__':
    main()

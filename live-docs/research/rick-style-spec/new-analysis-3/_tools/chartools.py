#!/usr/bin/env python3
"""chartools.py - shared helpers for the v4 characters track (frames, head discs, captions).

Head disc detector (scale-free; used by char_select.py at half res and by charA.py at full res):
  A head = a FLAT bright region (local std of luma < STD_MAX) that is the brightest
  plateau around it, roughly convex (solidity >= 0.88), extent >= 0.62 of its bbox,
  aspect h/w 0.35..1.45, surrounded by a dark ring (>= 45 % of the ring pixels at
  1..r px outside are darker than 0.55 x the fill luma).  Thresholds are tried at
  several luma levels (lit/tinted heads), the best-scoring non-overlapping
  components are kept.
"""
import os, subprocess, json, math
import numpy as np
import cv2
from scipy import ndimage as ndi

SRC = '/root/work/src'
VIDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
NA2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
FCACHE = '/root/work/scratch_characters/frames/full'
W, H = 1080, 1920
CAP0, CAP1 = 0.60, 0.80


def luma(img):
    b, g, r = [img[..., i].astype(np.float32) for i in range(3)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def read_range(vid, f0, f1, step=1, w=540, h=960):
    """frames f0..f1 (1-based, inclusive) every `step`, scaled to w x h; returns dict n->BGR"""
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', '%.4f' % ((f0 - 1) / 30.0), '-i', os.path.join(SRC, vid + '.mp4'),
           '-frames:v', str(f1 - f0 + 1), '-vf', 'scale=%d:%d' % (w, h), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    p = subprocess.run(cmd, stdout=subprocess.PIPE, check=True)
    a = np.frombuffer(p.stdout, np.uint8)
    n = a.size // (w * h * 3)
    a = a[:n * w * h * 3].reshape(n, h, w, 3)
    return {f0 + i: a[i] for i in range(0, n, step)}


def full_frame(vid, n):
    """exact frame n (1-based) at full res, via select filter (exact) and cached"""
    os.makedirs(os.path.join(FCACHE, vid), exist_ok=True)
    pth = os.path.join(FCACHE, vid, 'f%04d.png' % n)
    if not os.path.exists(pth):
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', os.path.join(SRC, vid + '.mp4'),
                        '-vf', "select=eq(n\\,%d)" % (n - 1), '-vsync', '0', '-frames:v', '1', pth], check=True)
    return cv2.imread(pth)


def local_std(L, k):
    m = cv2.blur(L, (k, k)); m2 = cv2.blur(L * L, (k, k))
    return np.sqrt(np.maximum(m2 - m * m, 0))


def detect_heads(img, min_w=14, std_max=7.0, levels=None, scale=1.0):
    """returns list of dict(x0,y0,x1,y1,w,h,cx,cy,fill,ring,score,mask_bbox) in img pixels"""
    L = luma(img)
    k = max(3, int(round(5 * scale)) | 1)
    flat = local_std(L, k) < std_max * (1 if scale <= 1 else 1)
    if levels is None:
        levels = [235, 215, 195, 175, 155, 135]
    cands = []
    hh, ww = L.shape
    for lv in levels:
        m = (L > lv) & flat
        m = ndi.binary_opening(m, np.ones((3, 3), bool))
        lab, n = ndi.label(m)
        if n == 0:
            continue
        objs = ndi.find_objects(lab)
        for i, sl in enumerate(objs):
            ys, xs = sl
            bw, bh = xs.stop - xs.start, ys.stop - ys.start
            if bw < min_w or bh < 0.3 * min_w or bw > 0.95 * ww:
                continue
            comp = lab[sl] == (i + 1)
            area = int(ndi.binary_fill_holes(comp).sum())
            ext = area / float(bw * bh)
            if ext < 0.52:
                continue
            asp = bh / float(bw)
            if not (0.33 <= asp <= 1.5):
                continue
            filled = ndi.binary_fill_holes(comp)
            c8 = filled.astype(np.uint8)
            cnts, _ = cv2.findContours(c8, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cnt = max(cnts, key=cv2.contourArea)
            hull = cv2.convexHull(cnt)
            sol = cv2.contourArea(cnt) / max(1.0, cv2.contourArea(hull))
            if sol < 0.86:
                continue
            fillL = float(np.median(L[sl][comp]))
            if len(cnt) >= 5:
                el = cv2.fitEllipse(cnt)
                em = np.zeros_like(c8)
                cv2.ellipse(em, el, 1, -1)
                iou = float((em.astype(bool) & filled).sum()) / max(1, (em.astype(bool) | filled).sum())
            else:
                iou = 0.0
            # round chin: the two bottom corner patches of the bbox are mostly empty
            cw, ch_ = max(2, int(0.18 * bw)), max(2, int(0.18 * bh))
            bl = filled[-ch_:, :cw].mean(); br = filled[-ch_:, -cw:].mean()
            if max(bl, br) > 0.35 or ext > 0.93:
                continue
            # dark ring
            r = max(2, int(round(0.05 * bw)))
            Y0, Y1 = max(0, ys.start - r - 1), min(hh, ys.stop + r + 1)
            X0, X1 = max(0, xs.start - r - 1), min(ww, xs.stop + r + 1)
            big = np.zeros((Y1 - Y0, X1 - X0), bool)
            big[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0] = filled
            ring = ndi.binary_dilation(big, np.ones((2 * r + 1, 2 * r + 1), bool)) & ~big
            if ring.sum() == 0:
                continue
            Lmin = ndi.minimum_filter(L[Y0:Y1, X0:X1], size=3)
            rl = Lmin[ring]
            dark = float((rl < 0.55 * fillL).mean())
            if dark < 0.40:
                continue
            # chroma flatness: head fill is a single colour
            sub = img[sl][comp].astype(np.float32)
            cstd = float(np.median(np.std(sub, 0)))
            score = dark * sol * min(1.0, ext / 0.75)
            cands.append(dict(x0=int(xs.start), y0=int(ys.start), x1=int(xs.stop), y1=int(ys.stop), w=int(bw), h=int(bh),
                              cx=float(xs.start + bw / 2), cy=float(ys.start + bh / 2), fill=round(fillL, 1),
                              ring=round(dark, 3), sol=round(sol, 3), ext=round(ext, 3), cstd=round(cstd, 2),
                              score=round(score, 3), iou=round(iou, 3), level=lv, area=int(area)))
    # non-max suppression: prefer larger area among strongly overlapping candidates of the same head
    cands.sort(key=lambda c: (-c['score'] * math.sqrt(c['area'])))
    keep = []
    for c in cands:
        ok = True
        for k_ in keep:
            ix = max(0, min(c['x1'], k_['x1']) - max(c['x0'], k_['x0']))
            iy = max(0, min(c['y1'], k_['y1']) - max(c['y0'], k_['y0']))
            if ix * iy > 0.3 * min(c['w'] * c['h'], k_['w'] * k_['h']):
                ok = False
                break
        if ok:
            keep.append(c)
    return keep


def caption_mask(img, heads=()):
    """white caption text pixels with black edge in the caption band (img scale)"""
    L = luma(img)
    hh, ww = L.shape
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    white = (L > 238) & (hsv[..., 1] < 25)
    blk = cv2.dilate((L < 45).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    m = white & blk
    band = np.zeros_like(m)
    band[int(CAP0 * hh):int(CAP1 * hh)] = True
    m &= band
    for hd in heads:
        m[max(0, hd['y0'] - 4):hd['y1'] + 4, max(0, hd['x0'] - 4):hd['x1'] + 4] = False
    m = cv2.dilate(m.astype(np.uint8), np.ones((9, 25), np.uint8)) > 0
    return m


def shots(vid):
    p = json.load(open(NA2 + vid + '/pacing.json'))
    out = []
    S = p['shots']
    for i, s in enumerate(S):
        a, b = s['start_f'], s['end_f']
        ji = s.get('join_in')
        blend_in = set()
        if ji and ji.get('len_f'):
            blend_in = set(range(ji['first_blend_frame'], ji['first_blend_frame'] + ji['len_f']))
        blend_out = set()
        if i + 1 < len(S) and S[i + 1].get('join_in') and S[i + 1]['join_in'].get('len_f'):
            j = S[i + 1]['join_in']
            blend_out = set(range(j['first_blend_frame'], j['first_blend_frame'] + j['len_f']))
        out.append(dict(n=s['n'], start_f=a, end_f=b, blend=sorted(blend_in | blend_out)))
    return out


def extract_frames(vid, ns):
    """exact frames (1-based, select filter on n) for many frames in one decode pass, cached as PNG"""
    import tempfile
    os.makedirs(os.path.join(FCACHE, vid), exist_ok=True)
    ns = sorted(set(int(n) for n in ns))
    todo = [n for n in ns if not os.path.exists(os.path.join(FCACHE, vid, 'f%04d.png' % n))]
    if not todo:
        return
    expr = '+'.join('eq(n\\,%d)' % (n - 1) for n in todo)
    tdir = tempfile.mkdtemp(dir=os.path.join(FCACHE, vid))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', os.path.join(SRC, vid + '.mp4'), '-vf', "select='%s'" % expr,
                    '-vsync', '0', '-start_number', '0', os.path.join(tdir, 't_%04d.png')], check=True)
    for i, n in enumerate(todo):
        os.replace(os.path.join(tdir, 't_%04d.png' % i), os.path.join(FCACHE, vid, 'f%04d.png' % n))
    os.rmdir(tdir)

# Lyon VIDEO post (lyn1): the round-16 style-frame grade (post_stills_lyn.py) on every rendered frame.
# Per frame: character ID masks (pcmask PNG: R = IndexOB * 2^EXPO[shot] under the Raw view, A = card alpha) are decoded to the
# part-coded ID map, per-frame character boxes are rebuilt from those silhouettes (head card box mapped from the head-part bbox with
# the style frame's own mapping), then the exact still grade runs with the style frames' REUSE params (tone gain, vignette, g2).
# python3 post_lyn.py CLIPDIR MASKDIR OUTDIR SHOT [SHOT ...]      -> OUTDIR/<shot>/<frame>.png (graded + captioned)
import sys, os, json, glob, re, shutil, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CLIPD, MASKS, OUTD = sys.argv[1], sys.argv[2], sys.argv[3]; SHOTS = sys.argv[4:]
TMP = os.path.join(OUTD, '_tmp_' + '_'.join(SHOTS)); os.makedirs(TMP, exist_ok=True)
shutil.copy(os.path.join(MASKS, 'ids.json'), os.path.join(TMP, 'ids.json'))
IDS = json.load(open(os.path.join(MASKS, 'ids.json')))
# the still grade's module body, run once with its own globals (everything above its main loop)
src = open(os.path.join(HERE, 'post_stills_lyn.py')).read(); src = src[:src.index('CAPS_OUT = []')]
sys.argv = ['post_stills_lyn.py', '/nonexistent', os.path.join(TMP, 'x'), '/root/cc/boxes_r16r.json']
os.environ['MASKD'] = TMP; os.environ['REUSE'] = '/root/cc/graded_r16/grade_params.json'
G = {'__name__': 'post_stills_lyn', '__file__': os.path.join(HERE, 'post_stills_lyn.py')}; exec(compile(src, 'post_stills_lyn.py', 'exec'), G)
BOX0 = json.load(open('/root/cc/boxes_r16r.json'))
EXPO = eval(re.search(r'^EXPO = (\{.*?\})', open(os.path.join(HERE, 'scene_lyn.py')).read(), re.M).group(1))
STYLE_MASK = '/root/cc/mask_r16'

def bbox(m):
    ys, xs = np.where(m)
    return None if not ys.size else (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)

def head_map():
    """per shot+character: head card box relative to the head-part bbox at the style frame (4 coefficients); global median as fallback"""
    M = {}; allv = []
    for sid, d in BOX0.items():
        if not isinstance(d, dict) or not d.get('chars'): continue
        p = glob.glob(f'{STYLE_MASK}/{sid}_*_id.npy')
        if not p: continue
        idm = np.load(p[0]); H, W = idm.shape; inv = {v: int(k) for k, v in IDS.get(sid, {}).items()}
        for c in d['chars']:
            k = inv.get(c['name'].split('_')[-1])
            if not k: continue
            b = bbox(idm == 20 + 3 * (k - 1) + 2)
            if b is None or (b[2] - b[0]) < 6: continue
            bw, bh = b[2] - b[0], b[3] - b[1]; h = c['head']
            v = [(h[0] * W - b[0]) / bw, (h[1] * H - b[1]) / bh, (h[2] * W - b[0]) / bw, (h[3] * H - b[1]) / bh]
            M[(sid, c['name'].split('_')[-1])] = v; allv.append(v)
    return M, list(np.median(np.array(allv), 0))
HMAP, HMED = head_map()
from contour_lyn import fill_holes
MASK_RAW = {'S15', 'S01', 'S05', 'S18'}   # re-rendered with the exposure fcurve removed (pcmask Dec 3 fix)
LIMIT = int(os.environ.get('LIMIT', '0'))

def run_at(row, cx, reach=0):
    if not row[cx]:
        lo, hi = max(0, cx - reach), min(row.size, cx + reach + 1); nz = np.where(row[lo:hi])[0]
        if not nz.size: return None
        cx = lo + int(nz[np.argmin(np.abs(lo + nz - cx))])
    l = cx
    while l > 0 and row[l - 1]: l -= 1
    r = cx
    while r < row.size - 1 and row[r + 1]: r += 1
    return l, r

def torso_of(s, hb, H, W):   # refine_boxes_lyn's torso rule on this frame's silhouette
    ys, xs = np.where(s)
    if not ys.size: return None
    bot = ys.max() + 1; hh = (hb[3] - hb[1]) * H; hcy = 0.5 * (hb[1] + hb[3]) * H; top = int(hcy + 0.39 * hh); cx = int(0.5 * (hb[0] + hb[2]) * W)
    L, R = [], []; wmax = 0
    for y in range(max(top, 0), min(top + int(0.6 * (bot - top)), H)):
        rr = run_at(s[y], min(max(cx, 0), W - 1), int(0.35 * (hb[2] - hb[0]) * W))
        if rr is None:
            if y > top + 6: break
            continue
        w = rr[1] - rr[0] + 1; wmax = max(wmax, w)
        if y > top + 10 and w < 0.45 * wmax: break
        L.append(rr[0]); R.append(rr[1]); cx = (rr[0] + rr[1]) // 2
    if len(L) < 6: return None
    Wd = np.array(R) - np.array(L); ok = np.where(Wd >= 0.7 * Wd.max())[0]
    y0 = top + ok.min(); y1 = top + ok.max() + 1
    l, r = np.median(np.array(L)[ok]), np.median(np.array(R)[ok]); tw = r - l; l += 0.03 * tw; r -= 0.03 * tw
    return [round(l / W, 4), round(y0 / H, 4), round(r / W, 4), round(y1 / H, 4)]

def frame_boxes(sid, idm, al):
    H, W = idm.shape; K = W / 1080.0; out = []; st = {c['name'].split('_')[-1]: c for c in BOX0.get(sid, {}).get('chars', [])}
    for k, n in IDS.get(sid, {}).items():
        k = int(k); hp = idm == 20 + 3 * (k - 1) + 2; tp = idm == 20 + 3 * (k - 1) + 1
        sil = ((idm >= 20 + 3 * (k - 1)) & (idm <= 22 + 3 * (k - 1)) & al)
        if sil.sum() < 50: continue
        nl, lab, sts, _ = cv2.connectedComponentsWithStats(sil.astype(np.uint8), 8)
        big = 1 + int(np.argmax(sts[1:, cv2.CC_STAT_AREA])); keep = [i for i in range(1, nl) if sts[i, cv2.CC_STAT_AREA] >= 0.02 * sts[big, cv2.CC_STAT_AREA]]
        s = fill_holes(np.isin(lab, keep)).astype(bool)
        b = bbox(s); hb_ = bbox(hp)
        c = dict(name=st[n]['name'] if n in st else n, area=float(s.sum()) / (H * W))
        c['box'] = [round(b[0] / W, 4), round(b[1] / H, 4), round(b[2] / W, 4), round(b[3] / H, 4)]
        if hb_ is None or (hb_[2] - hb_[0]) < 4:
            c['hidden'] = True; c['head'] = c['box'][:2] + c['box'][:2]; c['torso'] = c['head']; out.append(c); continue
        v = HMAP.get((sid, n), HMED); bw, bh = hb_[2] - hb_[0], hb_[3] - hb_[1]
        c['head'] = [round((hb_[0] + v[0] * bw) / W, 4), round((hb_[1] + v[1] * bh) / H, 4), round((hb_[0] + v[2] * bw) / W, 4), round((hb_[1] + v[3] * bh) / H, 4)]
        c['torso'] = torso_of(s, c['head'], H, W) or (st[n]['torso'] if n in st else [c['box'][0], c['box'][1], c['box'][0], c['box'][1]])
        if hp.sum() < 3000 * K * K and tp.sum() < 6000 * K * K: c['hidden'] = True
        for kk in ('head', 'torso', 'box'): c[kk] = [min(1.0, max(0.0, float(v_))) for v_ in c[kk]]   # head mapped past the frame edge broke faces() slices
        out.append(c)
    return dict(frame=0, chars=out, sky=BOX0.get(sid, {}).get('sky'))

def clip_frames(sid):
    for p in sorted(glob.glob(f'{CLIPD}/{sid}_*_.mp4'), key=lambda q: int(q.rsplit('_', 2)[1])):
        f0 = int(p.rsplit('_', 2)[1]); cap = cv2.VideoCapture(p); i = 0
        while True:
            ok, im = cap.read()
            if not ok: break
            yield f0 + i, cv2.cvtColor(im, cv2.COLOR_BGR2RGB); i += 1

def grade(x, sid, fr, name):
    """post_stills_lyn main-loop body, REUSE branch, captions only while the line is spoken"""
    tone, vig, vratio, vratio_lc, spike, spike_protect, safe = G['tone'], G['vig'], G['vratio'], G['vratio_lc'], G['spike'], G['spike_protect'], G['safe']
    H, W = x.shape[:2]; K = W / 1080; G['RAW'][0] = x.copy(); R_ = G['REUSE']; bt = G['BEATC'][sid]; VC = G['VCLASS']
    x = tone(x, bt, R_[sid]['g'])
    for kk in R_[sid]['k']: x = vig(x, kk)
    g2 = R_[sid].get('g2', 1.0)
    if g2 > 1.0: x = np.clip(x * g2, 0, 1)
    x = spike(x)
    if VC[sid] == 'daylight' and vratio(x) < 0.70: x = vig(x, -0.25)
    if sid == 'S06b' and vratio(x) > 0.88: x = vig(x, 0.45)
    x = G['deliver'](x.astype(np.float32)); x = G['grain'](x, bt, fr); x = G['floor'](x, bt); x = G['contour_pass'](x, name, sid); x = G['rims'](x, name, sid, bt); x = spike(x)
    x = G['faces'](x.astype(np.float32), sid, bt); x = spike_protect(x)
    for _ in range(6):
        if sid != 'S06b' or vratio_lc(x) <= 0.86: break
        x = vig(x, 0.25)
    if VC[sid] == 'daylight' and vratio(x) < 0.71: x = np.clip(vig(x, -0.15), 0, 1)
    if bt == 'day':
        y709_ = x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722; p2_ = float(np.percentile(y709_, 2))
        if p2_ < 0.066: d_ = 0.074 - p2_; x = np.clip(x + d_ * np.clip(1 - y709_ / 0.25, 0, 1)[..., None], 0, 1)
    x = safe(x)
    a = (np.clip(x, 0, 1) * 255).astype(np.uint8)
    cap = next((c for c in G['CAPS'] if c[0] <= fr < c[2]), None)
    if cap:
        from PIL import Image, ImageDraw
        txt = cap[1]; F = G['font'](int(76 * K)); base = int(0.717 * H); stroke = int(round(5 * K))
        l, t, r, b = F.getbbox(txt, anchor='ls'); x0 = (W - (r - l)) // 2 - l
        mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).text((x0, base), txt, font=F, fill=255, anchor='ls')
        m = np.asarray(mask); ring = cv2.dilate(m, np.ones((2 * stroke + 1, 2 * stroke + 1), np.uint8))
        a = a.copy(); a[ring > 127] = (0, 0, 0)
        sh = cv2.GaussianBlur(cv2.dilate((ring > 127).astype(np.uint8), np.ones((int(8 * K) | 1,) * 2, np.uint8)).astype(np.float32), (0, 0), 5 * K)
        a = (a.astype(np.float32) * (1 - 0.6 * np.clip(sh * 1.3, 0, 1)[..., None])).astype(np.uint8); a[m > 127] = (255, 255, 255)
    return a

for sid in SHOTS:
    os.makedirs(f'{OUTD}/{sid}', exist_ok=True); E = 1.0 if sid in MASK_RAW else 2.0 ** EXPO.get(sid, 0.0); nfr = 0
    for fr, rgb in clip_frames(sid):
        op = f'{OUTD}/{sid}/{fr:04d}.png'
        if os.path.exists(op): continue
        if LIMIT and fr % LIMIT: continue
        mp = f'{MASKS}/{sid}/m_{fr:04d}.png'; name = f'{sid}_{fr:04d}.png'; mk = cv2.imread(mp, -1)
        H, W = rgb.shape[:2]
        if mk is not None:
            al = mk[..., 3] > 127; idm = np.where(al, np.rint(mk[..., 2].astype(np.float32) / E), 0).astype(np.uint8)
            cv2.imwrite(f'{TMP}/{name}', mk); np.save(f'{TMP}/{name[:-4]}_id.npy', idm)
            G['BOXES'][sid] = frame_boxes(sid, idm, al)
        else:
            G['BOXES'][sid] = BOX0.get(sid, {'chars': []})
        x = rgb.astype(np.float32) / 255
        out = grade(x, sid, fr, name)
        cv2.imwrite(op, cv2.cvtColor(out, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_PNG_COMPRESSION, 1])
        for q in (f'{TMP}/{name}', f'{TMP}/{name[:-4]}_id.npy'):
            if os.path.exists(q): os.remove(q)
        nfr += 1
    print('POST_DONE', sid, nfr, flush=True)

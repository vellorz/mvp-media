"""lookcore.py: frame-level measurers for lookcheck.py (rules 397-436, STYLE_ENFORCEMENT_MATRIX rows 1-27).
Every measurer takes an RGB uint8 frame at 1080x1920 (portrait). Masters at 1440x2560 are scaled to 1080 first,
so every px number in the rules (stated @1080) compares directly.
Tiers of evidence are printed by lookcheck.py next to each number; INFERRED definitions are marked here too.
2026-11-30, Lyon builder thread (first coder of lookcheck, rule 434 last paragraph)."""
import numpy as np, cv2, subprocess, json

W, H = 1080, 1920

# ---------- io ----------
def load_rgb(path):
    a = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if a is None: raise FileNotFoundError(path)
    a = cv2.cvtColor(a, cv2.COLOR_BGR2RGB)
    return to1080(a)

def to1080(a):
    if a.shape[1] != W or a.shape[0] != H:
        a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA if a.shape[1] > W else cv2.INTER_CUBIC)
    return a

def video_frames(path, every=1, start=0, end=None, w=W, h=H):
    """yield (frame_index, rgb uint8) scaled to w x h (bicubic, same as spotcheck/lap1080.py)."""
    p = subprocess.Popen(['ffmpeg', '-v', 'quiet', '-i', str(path), '-vf', f'scale={w}:{h}:flags=bicubic',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=w * h * 3 * 2)
    n = w * h * 3; i = -1
    try:
        while True:
            b = p.stdout.read(n)
            if len(b) < n: break
            i += 1
            if i < start: continue
            if end is not None and i >= end: break
            if (i - start) % every: continue
            yield i, np.frombuffer(b, np.uint8).reshape(h, w, 3)
    finally:
        p.kill()

def video_info(path):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate,nb_frames:format=duration', '-of', 'json', str(path)],
                       capture_output=True, text=True).stdout
    j = json.loads(o); s = j['streams'][0]; num, den = s['r_frame_rate'].split('/')
    return dict(w=int(s['width']), h=int(s['height']), fps=float(num) / float(den), dur=float(j['format']['duration']))

def gop_max(path):
    """largest distance in frames between keyframes (rule 434c: <= 15)."""
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=flags',
                        '-of', 'csv=p=0', str(path)], capture_output=True, text=True).stdout.split()
    k = [i for i, f in enumerate(o) if 'K' in f]
    if len(k) < 2: return len(o)
    k.append(len(o))
    return int(max(np.diff(k)))

# ---------- basic colour ----------
def f01(a): return a.astype(np.float32) / 255.0
def luma(a): f = f01(a); return 0.2126 * f[..., 0] + 0.7152 * f[..., 1] + 0.0722 * f[..., 2]
def hsv(a):
    h = cv2.cvtColor(a, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    return h[..., 0] * 360 / 256, h[..., 1] / 255, h[..., 2] / 255

def srgb_to_lin(f): return np.where(f <= 0.04045, f / 12.92, ((f + 0.055) / 1.055) ** 2.4)
def lin_to_srgb(f): f = np.clip(f, 0, 1); return np.where(f <= 0.0031308, f * 12.92, 1.055 * f ** (1 / 2.4) - 0.055)
def rel_lum(f):  # WCAG relative luminance, f in 0..1 sRGB
    l = srgb_to_lin(f); return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]

def lab(f):
    l = srgb_to_lin(f)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]], np.float32)
    xyz = l @ M.T / np.array([0.95047, 1.0, 1.08883], np.float32)
    e = 216 / 24389; k = 24389 / 27
    fx = np.where(xyz > e, np.cbrt(xyz), (k * xyz + 16) / 116)
    return np.stack([116 * fx[..., 1] - 16, 500 * (fx[..., 0] - fx[..., 1]), 200 * (fx[..., 1] - fx[..., 2])], -1)

# ---------- row 1, 3, 5, 15: tone, saturation, vignette, highlights (same maths as new-analysis-8 spotcheck/tone.py) ----------
_yy, _xx = np.mgrid[0:H, 0:W]
CORNER = (((_yy < H * 0.1) | (_yy > H * 0.9)) & ((_xx < W * 0.1) | (_xx > W * 0.9)))
CENTRE = ((abs(_yy - H / 2) < H * 0.15) & (abs(_xx - W / 2) < W * 0.15))
def tone(a):
    y = luma(a); _, s, _ = hsv(a)
    return dict(luma=float(y.mean()), p2=float(np.percentile(y, 2)), p98=float(np.percentile(y, 98)),
                sat=float(s.mean()), vig=float(y[CORNER].mean() / max(y[CENTRE].mean(), 1e-3)))

# ---------- row 2: chromatic black floor ----------
def black_floor(a):
    """darkest 0.5 % of pixels: median RGB, chroma, hue. INFERRED test (397e, one measurer): neutral = chroma < 6/255;
    pure black share = pixels exactly <= (2,2,2)."""
    y = luma(a); keep = np.ones(y.shape, bool); keep[int(H * 0.64):int(H * 0.82)] = False  # caption band (black stroke) excluded
    t = np.percentile(y[keep], 0.5); m = (y <= t) & keep
    px = a[m].astype(np.float32)
    med = np.median(px, 0) if len(px) else np.zeros(3)
    chroma = float(med.max() - med.min())
    hue = float(cv2.cvtColor(np.uint8([[med]]), cv2.COLOR_RGB2HSV_FULL)[0, 0, 0].astype(float) * 360 / 256)
    pure = float((a.max(2)[keep] <= 2).mean())
    return dict(rgb=[int(v) for v in med], chroma=chroma, hue=hue, pure_black=pure)

def black_pass(b):
    tinted = b['chroma'] >= 6 and (200 <= b['hue'] <= 345 or 10 <= b['hue'] <= 50)  # indigo/plum or umber
    return tinted and b['pure_black'] < 0.001

# ---------- row 4: sky gradient ----------
def sky_gradient(a, y0=0.0, y1=0.30):
    """hue shift and luma step between the top 5 % strip of the sky band and its bottom (horizon) 5 % strip."""
    r0, r1 = int(H * y0), int(H * y1); band = max(4, int(H * 0.05))
    top = a[r0:r0 + band].reshape(-1, 3); hor = a[r1 - band:r1].reshape(-1, 3)
    def mh(px):
        m = np.median(px, 0).astype(np.uint8)
        hh = cv2.cvtColor(np.uint8([[m]]), cv2.COLOR_RGB2HSV_FULL)[0, 0].astype(float)
        return hh[0] * 360 / 256, hh[1] / 255, luma(np.uint8([[m]]))[0, 0]
    ht, st, lt = mh(top); hh, sh, lh = mh(hor)
    d = abs(ht - hh); d = min(d, 360 - d)
    if min(st, sh) < 0.08: d = 0.0  # grey sky: hue meaningless
    return dict(hue_shift=float(d), luma_step=float(abs(lt - lh)), top_sat=float(st))

# ---------- rows 7, 10 (ink): ink line widths ----------
def ink_mask(a):
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    return ((bh > 45) & (g < 90)).astype(np.uint8)

def ink_width(a, box=None, exclude=None):
    """median stroke width (px @1080) of dark ink lines = 2*distance-transform on the ridge, and ink coverage.
    INFERRED measurer (Claude), compared with Rick frames by lookcheck --calibrate."""
    m = ink_mask(a)
    sel = np.ones(m.shape, bool)
    if box is not None:
        x0, y0, x1, y1 = box_px(box); sel[:] = False; sel[y0:y1, x0:x1] = True
    if exclude:
        for b in exclude:
            x0, y0, x1, y1 = box_px(b); sel[y0:y1, x0:x1] = False
    m = m * sel.astype(np.uint8)
    cov = float(m[sel].mean()) if sel.any() else 0.0
    if m.sum() < 50: return dict(width=0.0, coverage=cov)
    d = cv2.distanceTransform(m, cv2.DIST_L2, 3)
    ridge = (d >= cv2.dilate(d, np.ones((3, 3), np.uint8))) & (d > 0.5)
    w = 2 * d[ridge] - 1
    return dict(width=float(np.median(w)), coverage=cov)

def box_px(b):
    x0, y0, x1, y1 = b
    return int(x0 * W), int(y0 * H), max(int(x1 * W), int(x0 * W) + 1), max(int(y1 * H), int(y0 * H) + 1)

# ---------- row 8: detail (exactly spotcheck/lap1080.py per frame) + Sobel share ----------
def lap1080(a):
    f = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32)
    lap = -4 * f[1:-1, 1:-1] + f[:-2, 1:-1] + f[2:, 1:-1] + f[1:-1, :-2] + f[1:-1, 2:]
    return float(lap.var())

def lap_at_width(a, w):
    h = int(round(w * H / W)); s = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA)
    f = cv2.cvtColor(s, cv2.COLOR_RGB2GRAY).astype(np.float32)
    lap = -4 * f[1:-1, 1:-1] + f[:-2, 1:-1] + f[2:, 1:-1] + f[1:-1, :-2] + f[1:-1, 2:]
    return float(lap.var())

def sobel_share(a, w=W, thr=60):
    s = a if w == W else cv2.resize(a, (w, int(round(w * H / W))), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(s, cv2.COLOR_RGB2GRAY).astype(np.float32)
    e = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)) / 4.0  # /4 = scipy.ndimage.sobel scale used in detail_metrics.py
    return float((e > thr).mean())

# ---------- row 10: torso shading, head flatness ----------
def _modal_mask(px, tol=60.0):
    """pixels whose colour is within tol (sum abs RGB) of the region's modal colour (coarse 3-D histogram peak).
    Keeps one material (the skin, or the outer garment) and drops eyes, mouth, hair, ink and pattern of a second colour."""
    q = (px // 32).astype(np.int32); key = q[:, 0] * 64 + q[:, 1] * 8 + q[:, 2]
    mode = np.bincount(key).argmax(); ref = np.median(px[key == mode], 0)
    return np.abs(px - ref).sum(1) <= tol, ref

def _modal_chroma(px, tol=0.045):
    """Dec 1 (Lyon): one MATERIAL = one chromaticity (r, g share of r+g+b); its shading changes luma, not chroma. The RGB mode
    (tol 90) split a lit and a shadowed robe into two colours, so a 30-40 % falloff left a white collar stripe as the 'dominant
    garment' (falloff 0). Coarse 2-D chroma histogram peak, pixels within tol of it.
    Dec 1 later (Stockholm's cases), only when that peak is NEUTRAL (chroma within ~0.02 of grey): (a) a coloured garment wins if
    its hue, summed over 3x3 neighbouring bins, holds >= 60 % of the neutral bin's count (a magenta plaid spread over several
    bins lost to its thin white lines and read 1 %); (b) otherwise a grey or black coat and a white shirt share the neutral bin,
    so it is split on luma (_neutral_split) and the larger part kept. Coloured peaks are measured exactly as before."""
    s_ = np.maximum(px.sum(1, keepdims=True), 1.0); c = px[:, :2] / s_
    q = np.clip((c / 0.03).astype(np.int32), 0, 40); key = q[:, 0] * 41 + q[:, 1]
    h = np.bincount(key, minlength=41 * 41); mode = int(h.argmax()); ref = np.median(c[key == mode], 0)
    if np.abs(ref - 1.0 / 3.0).max() > 0.02:
        return np.abs(c - ref).sum(1) <= tol, ref
    ci, cj = np.meshgrid(np.arange(41), np.arange(41), indexing='ij')
    grey_bin = (np.abs((ci + 0.5) * 0.03 - 1 / 3) <= 0.035) & (np.abs((cj + 0.5) * 0.03 - 1 / 3) <= 0.035)
    hc = cv2.boxFilter(np.where(grey_bin, 0, h.reshape(41, 41)).astype(np.float32), -1, (3, 3), normalize=False, borderType=cv2.BORDER_CONSTANT)
    hc[grey_bin] = 0; k2 = int(hc.argmax())
    if hc.flat[k2] >= 0.6 * h[mode]:
        pi, pj = np.unravel_index(k2, hc.shape)
        near = (np.abs(q[:, 0] - pi) <= 1) & (np.abs(q[:, 1] - pj) <= 1) & ~grey_bin[q[:, 0], q[:, 1]]
        ref = np.median(c[near], 0)
        return near | ((np.abs(c - ref).sum(1) <= tol) & ~grey_bin[q[:, 0], q[:, 1]]), ref
    keep = np.abs(c - ref).sum(1) <= tol
    if keep.sum() >= 50: keep[keep] = _neutral_split(px[keep])
    return keep, ref

def _neutral_split(px):
    """neutral material: a dark coat and a white shirt (or a grey suit and a white collar) are two humps in luma with an empty
    valley; one garment's own shading (cylinder 10-15 %, cel crescent, or even a too-dark 40 % falloff) is ONE connected hump.
    Otsu split, kept only when the class means differ by > 30 % of the brighter AND the valley between them is near-empty
    (density in the middle third < 15 % of the smaller class's mean density); returns the larger class, else everything."""
    l = (0.299 * px[:, 0] + 0.587 * px[:, 1] + 0.114 * px[:, 2]).astype(np.float32)
    hist = np.bincount(np.clip(l, 0, 255).astype(np.int32), minlength=256).astype(np.float64)
    w = np.cumsum(hist); mu = np.cumsum(hist * np.arange(256)); tot = w[-1]
    with np.errstate(divide='ignore', invalid='ignore'):
        sb = (mu[-1] * w / tot - mu) ** 2 / (w * (tot - w))
    if not np.isfinite(sb[:-1]).any(): return np.ones(len(l), bool)
    th = int(np.nanargmax(sb[:-1]))
    lo_, hi_ = l <= th, l > th
    if lo_.sum() < 20 or hi_.sum() < 20: return np.ones(len(l), bool)
    m0, m1 = l[lo_].mean(), l[hi_].mean()
    if (m1 - m0) <= 0.30 * m1: return np.ones(len(l), bool)
    a_, b_ = m0 + (m1 - m0) / 3.0, m1 - (m1 - m0) / 3.0
    mid = ((l > a_) & (l < b_)).sum() / max(b_ - a_, 1.0)
    dens = min(lo_.sum() / max(np.ptp(l[lo_]), 8.0), hi_.sum() / max(np.ptp(l[hi_]), 8.0))
    if mid >= 0.15 * dens: return np.ones(len(l), bool)
    return lo_ if lo_.sum() >= hi_.sum() else hi_

def torso_falloff(a, box, sel=None):
    """light-to-shadow falloff across the torso, on the DOMINANT garment colour only (Amsterdam Nov 30: a vest over a
    shirt or a plaid pattern is costume texture (row 9), not shading). Ink removed, column medians, p90-p10 / p90.
    London Dec 1: with a torso mask (sel), the dominant colour is taken over the torso-card pixels only (a box-wide mode
    was often the background), and only those pixels count."""
    x0, y0, x1, y1 = box_px(box); reg = a[y0:y1, x0:x1]
    if reg.size == 0: return dict(falloff=0.0)
    t = luma(reg); ink = ink_mask(reg).astype(bool)
    if sel is not None:
        sm = sel[y0:y1, x0:x1] & ~ink
        if sm.sum() < 50: return dict(falloff=0.0)
        k_, _ = _modal_chroma(reg[sm].astype(np.float32)); keep = np.zeros(t.shape, bool); keep[sm] = k_   # Dec 1 (Lyon): chroma mode, see _modal_chroma
    else:
        keep, _ = _modal_mask(reg.reshape(-1, 3).astype(np.float32), 90.0)
        keep = keep.reshape(t.shape) & ~ink
    t = np.where(keep, t, np.nan)
    ok = np.sum(~np.isnan(t), 0) >= max(3, (sel[y0:y1, x0:x1].sum(0).max() if sel is not None else t.shape[0]) // 5)
    cols = np.nanmedian(t[:, ok], 0) if ok.any() else np.array([])
    if len(cols) < 6: return dict(falloff=0.0)
    hi, lo = np.percentile(cols, 90), np.percentile(cols, 10)
    return dict(falloff=float((hi - lo) / max(hi, 1e-3)))

def head_flat(a, box):
    """flatness of the head FILL: luma std over skin pixels only (modal colour of the head box, tol 60), so eyes, mouth,
    brows, hair, hats and the ink outline are not counted (Amsterdam Nov 30). Centre half of the box."""
    x0, y0, x1, y1 = box_px(box); cx0, cx1 = x0 + (x1 - x0) // 4, x1 - (x1 - x0) // 4; cy0, cy1 = y0 + (y1 - y0) // 4, y1 - (y1 - y0) // 4
    reg = a[cy0:cy1, cx0:cx1]
    if reg.size == 0: return dict(std=1.0, rgb=[0, 0, 0], cream=False, skin_share=0.0)
    p = reg.reshape(-1, 3).astype(np.float32)
    keep, ref = _modal_mask(p, 60.0); keep &= ~ink_mask(reg).astype(bool).ravel()
    l = luma(reg).ravel()[keep]
    med = np.median(p[keep], 0) if keep.any() else ref
    return dict(std=float(np.std(l)) if l.size else 1.0, rgb=[int(v) for v in med], cream=bool(med[0] >= med[1] >= med[2] - 4),
                skin_share=float(keep.mean()))

# ---------- row 15: specular ----------
def p_hi(a, q=98): return float(np.percentile(luma(a), q))

# ---------- row 16: foreground blur sigma ----------
def edge_sigma(img, pre=1.5, sel=None, q=0.97):
    """Dec 1 (Lyon, for Amsterdam S06): defocus of the occluder's OWN edges, read straight off the edge profiles. At the strongest
    gradient maxima (top 3 % of the box, or of `sel`), sample the pre-smoothed luma (gaussian `pre` px) along the gradient (+-40 px),
    walk the monotone ramp through the edge (cut where its slope falls under 5 % of the peak, so two nearby edges don't merge),
    then take its 10-90 % rise; sigma = sqrt((median width / 2.563)^2 - pre^2) (2.563 = a
    gaussian step's 10-90 % width per sigma). The walk tolerance is 2x the measured noise of the smoothed luma, so grain can't stop
    the ramp early. History: the re-blur gradient ratio (f312797) read 1-3.5 px on Amsterdam's real f/2.8 renders (Cycles' disc
    bokeh plus the grade's unsharp steepen the gradient peak); an unsmoothed walk stopped on grain. Synthetic check: gaussian and
    disc blurs 2-14 px read within 0.5 px, with 0-2 % grain and a 0.8 px unsharp."""
    from scipy.ndimage import map_coordinates
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32); gs = cv2.GaussianBlur(g, (0, 0), pre)
    gx = cv2.Sobel(gs, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(gs, cv2.CV_32F, 0, 1, ksize=3); gm = np.hypot(gx, gy)
    region = sel if (sel is not None and sel.sum() > 50) else np.ones(gm.shape, bool)
    lap = cv2.Laplacian(gs, cv2.CV_32F); flat = region & (gm < np.quantile(gm[region], 0.5))
    nz = 1.4826 * float(np.median(np.abs(lap[flat]))) if flat.sum() > 50 else 0.25
    tol = max(0.5, 2.0 * nz)
    mx = cv2.dilate(gm, np.ones((5, 5), np.uint8)); cand = (gm >= mx) & region & (gm > max(np.quantile(gm[region], q), 4.0))
    ys, xs = np.where(cand)
    if len(ys) < 8: return None
    if len(ys) > 1500: k = np.random.default_rng(0).choice(len(ys), 1500, replace=False); ys, xs = ys[k], xs[k]
    t = np.arange(-40, 40.5, 0.5); c = len(t) // 2; out = []
    for y, x in zip(ys, xs):
        dx, dy = gx[y, x] / gm[y, x], gy[y, x] / gm[y, x]
        p = map_coordinates(gs, [y + dy * t, x + dx * t], order=1, mode='nearest')
        lo = hi = c
        while lo > 0 and p[lo - 1] <= p[lo] + tol: lo -= 1
        while hi < len(p) - 1 and p[hi + 1] >= p[hi] - tol: hi += 1
        d = np.gradient(p); dc = d[c]; l2 = h2 = c   # one edge only: stop where the slope drops under 5 % of this edge's peak slope,
        while l2 > lo and d[l2 - 1] >= 0.05 * dc: l2 -= 1   # so a second edge of the same sign a few sigma away can't lengthen the ramp
        while h2 < hi and d[h2 + 1] >= 0.05 * dc: h2 += 1
        lo, hi = max(lo, l2 - 2), min(hi, h2 + 2)
        seg = p[lo:hi + 1]; tt = t[lo:hi + 1]; a_, b_ = seg.min(), seg.max()
        if b_ - a_ < 20: continue
        w = tt[np.argmax(seg >= a_ + 0.9 * (b_ - a_))] - tt[np.argmax(seg >= a_ + 0.1 * (b_ - a_))]
        out.append(np.sqrt(max((w / 2.563) ** 2 - pre * pre, 0.0)))
    if len(out) < 8: return None
    return float(np.median(out))

from scipy.optimize import curve_fit as _curve_fit
from scipy.special import erfc as _erfc
from scipy.ndimage import map_coordinates
def _half(t, P, A, s): return P + A * 0.5 * _erfc(t / (1.41421 * np.maximum(s, 0.3)))
def occluder_edge_sigma(img, fm, others=None, box=None, pre=1.5, n=600):
    """row 16 mask path (Dec 1, Stockholm S08 coat stand; px @1080). Inside-half fit: the defocused silhouette is centred on the sharp footprint border (alpha 0.5); going INWARD along the
    border normal the luma runs from that midpoint to the occluder's own plateau as P + A*_erfc(t/(sigma*sqrt2))/2, and the set
    behind weighs < 50 % there (falling fast), so in-focus texture behind can't steepen it. Fit P, A, sigma per border point, window 0..max(8, 3.5 sigma) inward.
    Why not the plain edge walk: inside the footprint there is only soft texture (S08 fell back to 30 px), and a 25-30 px dilation
    pulled in the sharp set behind (read 0-2 px). Synthetic coat stand (sigma 3-14, light/dark, textured set behind, grain): reads
    0.87-0.97 x true; Amsterdam S06 books f/2.8 6.0, f/6 4.2 (direct 10-90 widths 6.2 / 3.5). Needs the occluder >= 6 px deep
    along the normal; a very defocused THIN part (half-width < 2 sigma) reads low."""
    g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), pre)
    m = cv2.morphologyEx(fm.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    din = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    sd = cv2.GaussianBlur(din - cv2.distanceTransform(1 - m, cv2.DIST_L2, 5), (0, 0), 2.0)
    nx = cv2.Sobel(sd, cv2.CV_32F, 1, 0, ksize=3); ny = cv2.Sobel(sd, cv2.CV_32F, 0, 1, ksize=3); nn = np.hypot(nx, ny) + 1e-6
    bord = (m > 0) & (din <= 1.0)
    if others is not None and others.any(): bord &= ~cv2.dilate(others.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool)
    if box is not None:
        x0, y0, x1, y1 = box; bb = np.zeros_like(bord); bb[y0:y1, x0:x1] = True; bord &= bb
    H, W = m.shape; bord[:3] = bord[-3:] = False; bord[:, :3] = bord[:, -3:] = False
    ys, xs = np.where(bord)
    if len(ys) < 8: return None
    if len(ys) > n: k = np.random.default_rng(0).choice(len(ys), n, replace=False); ys, xs = ys[k], xs[k]
    t = np.arange(0, 40.01, 0.5); out = []
    for y, x in zip(ys, xs):
        dx, dy = nx[y, x] / nn[y, x], ny[y, x] / nn[y, x]
        dd = map_coordinates(din, [y + dy * t, x + dx * t], order=1, mode='constant')
        k = int(np.argmax(dd)) if dd.max() > 0 else 0
        stop = k if k == len(t) - 1 or dd[k] > dd[min(k + 2, len(t) - 1)] else len(t) - 1   # half-width of the occluder along the normal
        if t[stop] < 6: continue
        pa = map_coordinates(g, [y + dy * t[:stop + 1], x + dx * t[:stop + 1]], order=1, mode='nearest'); s_ = 4.0; q = None
        for _ in range(4):   # window follows the edge: 0..max(8, 3.5 sigma) inward, so print or seams deeper inside don't count
            e_ = min(stop, int(2 * max(8.0, 3.5 * s_))); tt, p = t[:e_ + 1], pa[:e_ + 1]
            try: q, _ = _curve_fit(_half, tt, p, p0=[p[-1], 2 * (p[0] - p[-1]), s_], maxfev=600)
            except Exception: q = None; break
            if abs(q[2] - s_) < 0.25: break
            s_ = abs(q[2])
        if q is None or abs(q[1]) < 15 or not (0.3 < q[2] < 0.9 * t[stop]): continue
        out.append(np.sqrt(max(q[2] ** 2 - pre * pre, 0.0)))
    if len(out) < 8: return None
    return float(np.median(out)) * 1080.0 / W

def blur_sigma(a, fg_box, focus_box, pre=None, fgmask=None, others=None):
    """row 16: occluder blur sigma (px @1080). Dec 1: edge-based (edge_sigma) on the occluder box; the old Laplacian match against the
    in-focus box (kept as fallback when the occluder has no edges at all) depended on content: a flat occluder read 30 px at any f-stop."""
    sc = 1080.0 / a.shape[1]
    x0, y0, x1, y1 = box_px(fg_box); fg = a[y0:y1, x0:x1]
    if fgmask is not None:   # the occluder's sharp ID footprint (shot list fg_mask_id): fit its own defocused border
        e = occluder_edge_sigma(a, fgmask, others, (x0, y0, x1, y1))
        if e is not None: return round(e * 2) / 2   # already px @1080
    e = edge_sigma(fg) if fg.size else None
    if e is not None: return round(e * sc * 2) / 2
    def lv(img):
        f = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32); return cv2.Laplacian(f, cv2.CV_32F).var()
    p = (3.5 if pre is None else pre) * a.shape[1] / 1080.0
    x0, y0, x1, y1 = box_px(focus_box); fo = a[y0:y1, x0:x1]
    if p > 0: fg = cv2.GaussianBlur(fg, (0, 0), p); fo = cv2.GaussianBlur(fo, (0, 0), p)
    t = lv(fg); best = 0.0
    for s in np.arange(0.5, 30.5, 0.5):
        if lv(cv2.GaussianBlur(fo, (0, 0), s)) <= t: best = float(s); break
    else: best = 30.0
    return best

# ---------- row 19: skin ----------
def skin_ratio(a, box, sel=None):
    x0, y0, x1, y1 = box_px(box); p = a[y0:y1, x0:x1].reshape(-1, 3).astype(np.float32)
    h, s, v = [c.reshape(-1) for c in hsv(a[y0:y1, x0:x1])]
    m = ((h < 50) | (h > 345)) & (s > 0.08) & (s < 0.75) & (v > 0.25)
    if sel is not None: m &= sel[y0:y1, x0:x1].reshape(-1)   # mask-assisted: head-card pixels only (no wall behind the head)
    if m.sum() < 30: return None
    q = p[m]; r = np.maximum(q[:, 0], 1)
    return dict(gr=float(np.median(q[:, 1] / r)), br=float(np.median(q[:, 2] / r)))

# ---------- row 23: codec colour ----------
def red_checks(a):
    h, s, v = hsv(a)
    red = ((h < 15) | (h > 345)) & (s > 0.5) & (v > 0.35)
    emis = red & (v > 0.85)
    s_p95 = float(np.percentile(s[emis], 95)) if emis.sum() > 200 else 0.0
    ycc = cv2.cvtColor(a, cv2.COLOR_RGB2YCrCb).astype(np.float32)
    rm = red.astype(np.uint8)
    ring = cv2.dilate(rm, np.ones((9, 9), np.uint8)) - rm  # 4 px outside red objects (INFERRED reading of "red chroma bleed")
    cr = ycc[..., 1] - 128
    cr_p90 = float(np.percentile(np.abs(cr[ring > 0] - np.median(cr[ring > 0])), 90)) if ring.sum() > 200 else 0.0
    clip = float(((a[..., 0] > 250) | (a[..., 2] > 250)).mean())
    return dict(red_emis_s_p95=s_p95, red_cr_p90=cr_p90, clip_br250=clip, red_area=float(red.mean()))

# ---------- row 24: caption plate ----------
def caption_contrast(a, box, w=360):
    """WCAG of white caption text over its surround (stroke + scrim + plate) at w px wide, and the raw plate L."""
    x0, y0, x1, y1 = box_px(box); crop = a[y0:y1, x0:x1]
    sc = w / W; c = cv2.resize(crop, (max(2, int(crop.shape[1] * sc)), max(2, int(crop.shape[0] * sc))), interpolation=cv2.INTER_AREA)
    L = rel_lum(f01(c))
    text = L > 0.75
    if text.sum() < 3: return dict(wcag360=0.0, plate_L=float(rel_lum(f01(crop)).mean()), text=False)
    ring = cv2.dilate(text.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~text
    lt = float(L[text].mean()); lr = float(L[ring].mean()) if ring.any() else lt
    full = rel_lum(f01(crop)); plate = full[(full > 0.08) & (full < 0.75)]
    return dict(wcag360=(max(lt, lr) + 0.05) / (min(lt, lr) + 0.05), plate_L=float(plate.mean()) if plate.size else 0.0, text=True)

# ---------- row 25: colour-blind shift, thumbnail ratio ----------
MACHADO = {  # Machado et al. 2009, severity 1.0, linear RGB
    'protan': np.array([[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]], np.float32),
    'deutan': np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]], np.float32),
    'tritan': np.array([[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]], np.float32)}
CB_DE = 20.0  # dE76 threshold; lookcheck --calibrate sets it so Rick's tritan median matches the reported 6.4 % (see CALIBRATION.json)

CB_SCALE = 1.2  # fitted: Antigravity tritan % / our mean RGB shift % on Rick 01-25 (median ratio 1.20, rank corr 0.56)
def cb_shift(a, de=None):
    """colour-blind shift share = mean |simulated - original| sRGB (Machado 2009, severity 1) x CB_SCALE, as a fraction.
    Antigravity's 'Tritanopia RGB shift %' reading; calibrated, see CALIBRATION.json."""
    f = f01(cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA)); lin = srgb_to_lin(f)
    return {k: float(np.abs(lin_to_srgb(lin @ M.T) - f).mean() * CB_SCALE) for k, M in MACHADO.items()}

def cb_de_values(a):
    s = cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA); f = f01(s); L0 = lab(f); lin = srgb_to_lin(f)
    return {k: np.linalg.norm(lab(lin_to_srgb(lin @ M.T).astype(np.float32)) - L0, axis=-1).ravel() for k, M in MACHADO.items()}

THUMB_SCALE = 0.75  # fitted: Antigravity Rick median 2.16 / our area-resize median 2.89
def thumb_ratio(a):
    l1080 = lap_at_width(a, 1080); l120 = lap_at_width(a, 120)
    return l120 / max(l1080, 1e-3) * THUMB_SCALE

def red_bleed(a):
    """4:2:0 red chroma bleed: |Cr - Cr re-subsampled 2x| p90 on red pixels x 2.16 (fitted median ratio to Antigravity
    RedBleed on Rick 01-25; rank corr only 0.32, so [CAL weak]: Antigravity's number is mostly the codec, and GOP <= 15 is
    the enforceable part)."""
    ycc = cv2.cvtColor(a, cv2.COLOR_RGB2YCrCb).astype(np.float32); cr = ycc[..., 1]
    s = cv2.resize(cv2.resize(cr, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_LINEAR)
    e = np.abs(cr - s); h, sv, v = hsv(a); red = ((h < 20) | (h > 340)) & (sv > 0.45) & (v > 0.3)
    return float(np.percentile(e[red], 90) * 2.16) if red.sum() > 200 else 0.0

# ---------- row 26: palette ----------
def palette(a, k=5):
    s = cv2.resize(a, (135, 240), interpolation=cv2.INTER_AREA).reshape(-1, 3).astype(np.float32)
    _, lab_, cen = cv2.kmeans(s, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab_.ravel(), minlength=k) / len(lab_)
    order = np.argsort(-cnt); out = []
    for i in order:
        c = np.clip(cen[i], 0, 255).astype(np.uint8)
        h = cv2.cvtColor(np.uint8([[c]]), cv2.COLOR_RGB2HSV_FULL)[0, 0].astype(float)
        out.append(dict(hex='#%02x%02x%02x' % tuple(int(v) for v in c), share=float(cnt[i]), hue=float(h[0] * 360 / 256), sat=float(h[1] / 255)))
    return out

def palette_distance(ours, ref):
    """mean hue distance (deg) from each of our 3 largest saturated swatches to the nearest saturated Rick swatch."""
    o = [s for s in ours if s['sat'] >= 0.15][:3]; r = [s for s in ref if s['sat'] >= 0.15]
    if not o or not r: return 0.0 if not o else 180.0
    ds = []
    for s in o:
        d = min(min(abs(s['hue'] - t['hue']), 360 - abs(s['hue'] - t['hue'])) for t in r); ds.append(d)
    return float(np.mean(ds))

# ---------- row 27: grain ----------
def grain_sigma(a):
    """luma noise sigma (% of full scale) in flat patches: residual of a 1 px Gaussian, where the 2 px-blurred gradient is small."""
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32)
    r = g - cv2.GaussianBlur(g, (0, 0), 1.0)
    b = cv2.GaussianBlur(g, (0, 0), 2.0)
    gm = np.hypot(cv2.Sobel(b, cv2.CV_32F, 1, 0), cv2.Sobel(b, cv2.CV_32F, 0, 1))
    flat = gm < np.percentile(gm, 20)
    flat[:int(H * 0.02)] = False
    return float(np.std(r[flat]) / 255 * 100) if flat.sum() > 1000 else 0.0

def seed_noise(a, b):
    """render noise from two renders of the same frame with different Cycles seeds: std(A-B)/sqrt(2) in % of full scale.
    Set texture is identical in both, so it cancels; only sampling/film grain remains (rows 8 vs 27, Amsterdam Nov 30).
    Flat patches only (Stockholm Nov 30): edge pixels (Sobel > 60 on A, dilated 5x5) carry anti-aliasing jitter, not grain."""
    ga = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32); gb = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY).astype(np.float32)
    sx = cv2.Sobel(ga, cv2.CV_32F, 1, 0); sy = cv2.Sobel(ga, cv2.CV_32F, 0, 1)
    edge = cv2.dilate((np.hypot(sx, sy) > 60).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    d = (ga - gb)[~edge] if (~edge).sum() > 1000 else (ga - gb).ravel()
    return float(np.std(d) / np.sqrt(2) / 255 * 100)

def temporal_noise(fr):
    """grain on the moving video: per-pixel frame-to-frame residual where consecutive frames are otherwise static
    (|blurred diff| small), std/sqrt(2) in % of full scale. Needs >= 2 consecutive frames."""
    vals = []
    for (fa, a), (fb, b) in zip(fr, fr[1:]):
        if fb - fa != 1: continue
        ga = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32); gb = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY).astype(np.float32)
        d = ga - gb; still = np.abs(cv2.GaussianBlur(d, (0, 0), 3.0)) < 1.0
        if still.mean() > 0.2: vals.append(float(np.std(d[still] - cv2.GaussianBlur(d, (0, 0), 3.0)[still]) / np.sqrt(2) / 255 * 100))
    return float(np.median(vals)) if vals else None

def sobel_raw(a):
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32)
    e = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3))
    return {str(t): float((e > t).mean()) for t in (60, 120, 240, 480)}

def red_candidates(a):
    h, s, v = hsv(a); red = (((h < 20) | (h > 340)) & (s > 0.45) & (v > 0.3)).astype(np.uint8)
    ycc = cv2.cvtColor(a, cv2.COLOR_RGB2YCrCb).astype(np.float32); cr = ycc[..., 1]
    edge = cv2.dilate(red, np.ones((5, 5), np.uint8)) - cv2.erode(red, np.ones((5, 5), np.uint8))
    hp = np.abs(cr - cv2.GaussianBlur(cr, (0, 0), 1.5))
    gy = np.hypot(cv2.Sobel(cr, cv2.CV_32F, 1, 0), cv2.Sobel(cr, cv2.CV_32F, 0, 1)) / 8
    out = dict(area=float(red.mean()))
    out['hp_edge_p90'] = float(np.percentile(hp[edge > 0], 90)) if edge.sum() > 100 else 0.0
    out['hp_all_p90'] = float(np.percentile(hp, 90)); out['hp_all_p99'] = float(np.percentile(hp, 99))
    out['grad_edge_p90'] = float(np.percentile(gy[edge > 0], 90)) if edge.sum() > 100 else 0.0
    return out

def frame_metrics(a):
    """everything per frame that needs no shot-list data (used for the Rick index and our frames)."""
    t = tone(a); b = black_floor(a); iw = ink_width(a)
    d = dict(t, black=b, ink=iw, lap1080=lap1080(a), sobel60=sobel_share(a), sobel60_120=sobel_share(a, 120),
             thumb=thumb_ratio(a), grain=grain_sigma(a), red=red_checks(a), sobel_raw=sobel_raw(a), red_cand=red_candidates(a), palette=palette(a), sky=sky_gradient(a))
    return d

# ---------- row 7 recalibrated (Nov 30, London + Amsterdam): thin-line set ink at 360 px, outer-silhouette contour ----------
def thin_ink(a, exclude=None):
    """set ink as THIN dark lines only, measured at 360 x 640 (the Rick index resolution, so ours and Rick's are measured alike):
    blackhat ink mask minus its 5x5 opening (drops dark blobs wider than ~5 px @360 = 15 px @1080: windows, doorways, shadows).
    Returns coverage of thin ink over the frame outside the excluded boxes (character boxes, caption band)."""
    s = cv2.resize(a, (360, 640), interpolation=cv2.INTER_AREA) if a.shape[1] != 360 else a
    g = cv2.cvtColor(s, cv2.COLOR_RGB2GRAY)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    m = ((bh > 40) & (g < 90)).astype(np.uint8)
    thin = m & (1 - cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
    sel = np.ones(m.shape, bool)
    for b in (exclude or []):
        x0, y0, x1, y1 = int(b[0] * 360), int(b[1] * 640), int(b[2] * 360), int(b[3] * 640); sel[y0:y1, x0:x1] = False
    return float(thin[sel].mean()) if sel.any() else 0.0

def _ridge_w(comp):
    h, w = comp.shape; mask = np.zeros((h + 2, w + 2), np.uint8)
    inv = (1 - comp).astype(np.uint8); cv2.floodFill(inv, mask, (0, 0), 2)
    fig = ((inv != 2) | (comp == 1)).astype(np.uint8)          # component + its enclosed holes
    dF = cv2.distanceTransform(fig, cv2.DIST_L2, 3); D = cv2.distanceTransform(comp, cv2.DIST_L2, 3)
    ridge = (D >= cv2.dilate(D, np.ones((3, 3), np.uint8))) & (D > 0.5) & (dF <= D + 1.5)
    return ridge, D

def _enclosing(lab, k, pt):
    comp = (lab == k).astype(np.uint8); h, w = comp.shape; inv = np.pad(1 - comp, 1, constant_values=1).astype(np.uint8)
    cv2.floodFill(inv, np.zeros((h + 4, w + 4), np.uint8), (0, 0), 2)
    return inv[pt[1] + 1, pt[0] + 1] != 2

def contour_width(a, box, torso=None, full=None):
    """outer silhouette ink width (px @1080) in a box: the largest ink component, holes filled = the figure; only ridge pixels of strokes
    that touch the figure's outside are kept (eyes, mouth, seams, stick-leg interiors are ignored). Amsterdam Nov 30 (6).
    Lyon Dec 1: with torso + full (the whole character box), the figure is chosen on the FULL box as the ink component whose outline
    ENCLOSES the torso centre (the largest ink component in a half box was often the wall's mortar net, cobble joints or the caption
    stroke); the widths are then read from that component's ridge inside this half only. Falls back to the old rule if nothing encloses."""
    if torso is not None and full is not None:
        fx0, fy0, fx1, fy1 = box_px(full); reg = a[fy0:fy1, fx0:fx1]
        if reg.size:
            m = ink_mask(reg); n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
            tx0, ty0, tx1, ty1 = box_px(torso); cx = min(max((tx0 + tx1) // 2 - fx0, 0), lab.shape[1] - 1); cy = min(max((ty0 + ty1) // 2 - fy0, 0), lab.shape[0] - 1)
            row = lab[cy]; L_ = set(np.unique(row[:cx + 1])) - {0}; R_ = set(np.unique(row[cx:])) - {0}
            cand = sorted(L_ & R_, key=lambda i: -st[i, cv2.CC_STAT_AREA])
            k = next((i for i in cand if lab[cy, cx] != i and _enclosing(lab, i, (cx, cy))), None)
            if k is not None:
                ridge, D = _ridge_w((lab == k).astype(np.uint8))
                hx0, hx1 = box_px(box)[0] - fx0, box_px(box)[2] - fx0
                sel = ridge.copy(); sel[:, :max(hx0, 0)] = False; sel[:, max(hx1, 0):] = False
                if sel.sum() >= 20: return float(np.median(2 * D[sel] - 1))
    x0, y0, x1, y1 = box_px(box); reg = a[y0:y1, x0:x1]
    if reg.size == 0: return 0.0
    m = ink_mask(reg)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n <= 1: return 0.0
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    ridge, D = _ridge_w((lab == k).astype(np.uint8))
    if ridge.sum() < 20: return 0.0
    return float(np.median(2 * D[ridge] - 1))

def limb_width(a, box, torso=None, excl=None, lmask=None):
    """row 28: leg tube width (px @1080) = median horizontal run of dark limb pixels (luma < 0.42, ink + dark trouser fill) in rows
    between the torso box bottom and 92 % down the char box (feet excluded). Runs 8-40 px only (drops joints + background blocks)."""
    x0, y0, x1, y1 = box_px(box); ty = box_px(torso)[3] if torso else y0 + int(0.55 * (y1 - y0)); yb = y0 + int(0.92 * (y1 - y0))
    if yb - ty < 6: return None
    l = luma(a[ty:yb, x0:x1]) < 0.42; runs = []
    if lmask is not None and lmask[ty:yb, x0:x1].any(): l &= cv2.dilate(lmask.astype(np.uint8), np.ones((7, 7), np.uint8))[ty:yb, x0:x1].astype(bool)   # mask-assisted: the limb cards (+3 px ring) only
    for eb in (excl or []):   # London Dec 1: the burned-in caption (5 px black stroke, ~10 px letters) lay across S01's legs and read as the leg width
        ex0, ey0, ex1, ey1 = box_px(eb); l[max(ey0 - 4 - ty, 0):max(ey1 + 4 - ty, 0), max(ex0 - x0, 0):max(ex1 - x0, 0)] = False
    for row in l[::2]:
        d = np.diff(np.concatenate(([0], row.astype(np.int8), [0]))); st = np.where(d == 1)[0]; en = np.where(d == -1)[0]
        runs += [e - s for s, e in zip(st, en) if 8 <= e - s <= 40]   # r5 (Lyon, verifier cross-check): runs < 8 px are cobble/mortar joints, not legs; they pulled a 22 px leg down to 6
    return float(np.median(runs)) if len(runs) >= 6 else None

HEAD_DISC = 0.78   # head box from the face card: the head disc is 0.43 m of the 0.55 m card width (lib.char HS)

# ---------- mask-assisted measures (London Dec 1, INFERRED measurer, Claude) ----------
# A per-scene object-index mask (render the IndexOB pass at 1 spp with the cast tagged: 20+3k limbs/other, 21+3k torso,
# 22+3k head of character k) lets rows 7/10/19/28 read the CHARACTER's pixels instead of everything in a rectangle
# (Lyon/London: mortar, caption strokes, warm walls behind heads and dark garments were read as outline, skin or legs).
MASKS = {}
def cmask(sid, base, part=None, shape=None):
    m = MASKS.get(sid)
    if m is None or base is None: return None
    if part is None: return (m >= base) & (m <= base + 2)
    return m == base + part

def contour_mask(a, S, head_torso, side):
    """outline width (px @1080) on one side of the character: per row through head/torso, start at the silhouette's
    outermost pixel on that side (only rows where that pixel is head/torso, not an arm), count contiguous ink (luma < 0.2)
    inward inside the silhouette plus outward beyond it. Median over rows."""
    y = luma(a); ink = y < 0.2; H_, W_ = y.shape; ws = []
    rows = np.where(head_torso.any(1))[0]
    for r in rows[::2]:
        xs = np.where(S[r])[0]
        if len(xs) < 4: continue
        x = xs.min() if side == 'left' else xs.max()
        if not head_torso[r, x]:
            # the extreme pixel is an arm: use the head/torso's own extreme if it is still on the outside (no arm beyond it within 3 px)
            ht = np.where(head_torso[r])[0]; x = ht.min() if side == 'left' else ht.max()
            nb = S[r, max(x - 3, 0):x] if side == 'left' else S[r, x + 1:x + 4]
            if nb.any(): continue
        st = 1 if side == 'left' else -1; w = 0; xi = x
        # Dec 1 (Lyon): the mask's outermost pixel is often the anti-aliased card edge or the row 11 key rim (1-2 px, lit, by rule
        # OUTSIDE the ink): skip up to 3 non-ink silhouette pixels inward before counting, else the outline reads 0 px
        k_ = 0
        while k_ < 3 and 0 <= xi < W_ and S[r, xi] and not ink[r, xi]: xi += st; k_ += 1
        if not (0 <= xi < W_) or not ink[r, xi]: xi = x
        # Dec 1 (Lyon): at night or on dark garments everything inside is luma < 0.2; the outline is ONE flat ink colour, so the run
        # also stops where the colour leaves the outline's own (sum-abs RGB > 60 from the first ink pixel): a dark coat is not ink
        c0_ = a[r, xi].astype(np.int32) if 0 <= xi < W_ else None
        def _same(px): return c0_ is None or int(np.abs(a[r, px].astype(np.int32) - c0_).sum()) <= 60
        while 0 <= xi < W_ and S[r, xi] and ink[r, xi] and _same(xi) and w < 60: w += 1; xi += st
        xo = x - st; o = 0
        while 0 <= xo < W_ and ink[r, xo] and not S[r, xo] and _same(xo) and o < 40: o += 1; xo -= st
        if w + o > 0: ws.append(w + o)
    return float(np.median(ws)) if len(ws) >= 8 else 0.0

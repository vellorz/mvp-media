"""setlook.py: are light, colour and depth of the settings like Segment Zero's? Limits measured on his own films (limits_setlook.json).
   python -I setlook.py FRAMES_OR_FILM...           last line: SETLOOK OK / SETLOOK FAIL n / SETLOOK NOT RUN why
   python -I setlook.py --limits OUT.json FILM...   measure new limits
A picture may miss one number (night, close-up, white page); a film fails when a number misses in the median, a set when 2 or more numbers miss."""
import sys, os, json, glob, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); NAMES = ('dark', 'middle', 'bright', 'colour', 'shade_blue', 'light_warm', 'soft_far')
def frames(p, n=30):
    if p.lower().endswith(('.png', '.jpg', '.jpeg')): return [cv2.imread(p)]
    c = cv2.VideoCapture(p); N = int(c.get(7)); o = []
    for i in np.linspace(N * .03, N * .95, n).astype(int):
        c.set(1, int(i)); k, f = c.read()
        if k: o.append(f)
    return o
def measure(f):
    f = cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA); L = cv2.cvtColor(f.astype('f') / 255, cv2.COLOR_BGR2LAB); l, a, b = cv2.split(L); sh = l < np.percentile(l, 30); hi = (l > np.percentile(l, 70)) & (l < 92)
    lap = np.abs(cv2.Laplacian(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.CV_32F)).reshape(24, 40, 27, 20).mean((1, 3))      # detail in 648 fields: sharp fields against the softest fifth
    return [np.percentile(l, 5), np.percentile(l, 50), np.percentile(l, 95), np.hypot(a, b).mean(), b[sh].mean(), (b[hi].mean() if hi.any() else 0) - b[sh].mean(), np.percentile(lap, 90) / max(.3, np.percentile(lap, 20))]
def main(a):
    if a and a[0] == '--limits':
        R = np.array([measure(f) for p in a[2:] for f in frames(p, 40)]); json.dump({n: [round(float(np.percentile(R[:, i], q)), 1) for q in (3, 50, 97)] for i, n in enumerate(NAMES)}, open(a[1], 'w'), indent=1); print(open(a[1]).read()); return 0
    fs = [q for p in a for q in (sorted(glob.glob(p + '/*.png')) if os.path.isdir(p) else [p])]
    if not fs: print('SETLOOK NOT RUN no picture given'); return 2
    if not all(os.path.exists(f) for f in fs): print('SETLOOK NOT RUN missing', [f for f in fs if not os.path.exists(f)][0]); return 2
    small = [p for p in fs if frames(p, 1)[0].shape[0] < 900]      # softness can't be judged on small pictures
    if small: print('SETLOOK NOT RUN too small, 900 pixels high or more:', os.path.basename(small[0])); return 2
    lim = json.load(open(HERE + '/limits_setlook.json')); bad = 0; A = []; q = [lim[n] for n in NAMES]
    for p in fs:
        R = np.array([measure(f) for f in frames(p)]); v = np.median(R, 0); A.append(v); miss = [f'{n} {x:.1f} (his {lo}..{hi})' for n, x, (lo, _, hi) in zip(NAMES, v, q) if not lo <= x <= hi]; fail = len(miss) >= (2 if len(R) == 1 else 1); bad += fail; print('FAIL' if fail else 'ok  ', os.path.basename(p), '; '.join(miss))
    print('median', dict(zip(NAMES, np.round(np.median(A, 0), 1).tolist())), 'his', {n: lim[n][1] for n in NAMES}); print('SETLOOK OK' if not bad else f'SETLOOK FAIL {bad}'); return bool(bad)
sys.exit(main(sys.argv[1:]))

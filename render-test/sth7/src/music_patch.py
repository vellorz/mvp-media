# ===== sth7 (owner Dec 3: free Mixkit/CC0 assets allowed; licences in render-test/sth7/ASSETS_LICENSES.md): a real whoosh on every join device + ambience beds =====
import subprocess as _sp
def mk(i, lp=2600):
    raw = _sp.run(['ffmpeg', '-v', 'error', '-i', f'/root/cc/audio/mixkit/mk_{i}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return soft(np.frombuffer(raw, dtype=np.float32).astype(float), lp)
_OLDW = {26, 80, 162, 310, 452, 554, 646, 768, 898, 976, 1080, 1300, 1394, 1562, 1662, 1770}
EV = [e for e in EV if e[0] not in _OLDW]
JOINS = [(82, 1489, 0.5), (164, 2608, 0.55), (312, 1465, 0.5), (454, 1471, 0.5), (556, 166, 0.45), (640, 1469, 0.5), (770, 1490, 0.5),
         (900, 1492, 0.55), (978, 166, 0.4), (1082, 1530, 0.5), (1288, 2358, 0.6), (1394, 1489, 0.5), (1560, 2608, 0.55), (1662, 1492, 0.5), (1770, 1465, 0.5)]
EV += [(max(0, f - 2), mk(i), g) for f, i, g in JOINS] + [(622, mk(2996), 0.5)]   # whoosh leads each join by 2 f (rule 395); crumple as the will lands
def amb(i, f0, f1, db):
    x = mk(i, 3000); n0, n1 = int(f0 / 30 * SR), min(N, int(f1 / 30 * SR)); L_ = n1 - n0
    y = np.tile(x, L_ // len(x) + 1)[:L_]; fd = min(int(0.3 * SR), L_ // 3); e = np.ones(L_); e[:fd] = np.linspace(0, 1, fd); e[-fd:] = np.linspace(1, 0, fd)
    br = float(np.sqrt(np.mean(bed[n0:n1] ** 2)) + 1e-9); yr = float(np.sqrt(np.mean(y ** 2)) + 1e-9); bed[n0:n1] += y * e * br / yr * 10 ** (db / 20)
for i, f0, f1, db in ((531, 454, 560, -9), (531, 640, 776, -9), (424, 326, 420, -12), (364, 1082, 1294, -12), (476, 1460, 1560, -10), (364, 1394, 1566, -13),
                      (360, 1662, 1776, -11), (2658, 1770, 1941, -10), (617, 1786, 1941, -12)):
    amb(i, f0, f1, db)

# ===== sth8 sound (owner Dec 4 item 1: "realistic, engaging SFX everywhere"; the opening explosion sounded cheap) =====
# Real recorded foley (Mixkit free licence, render-test/sth8/ASSETS_LICENSES.md), layered; synth only where nothing recorded fits.
import subprocess as _sp
def mk(i, lp=6000, hp=0):
    af = f'lowpass=f={lp}' + (f',highpass=f={hp}' if hp else '')
    raw = _sp.run(['ffmpeg', '-v', 'error', '-i', f'/root/cc/audio/mixkit/mk_{i}.mp3', '-ac', '1', '-ar', str(SR), '-af', af, '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(float)
def cut(x, dur, fade=0.08):
    n = min(len(x), int(dur * SR)); y = x[:n].copy(); fd = min(n // 3, int(fade * SR)); y[-fd:] *= np.linspace(1, 0, fd); return y
def lay(*parts):   # (sound, gain, delay s) layered into one event
    n = max(len(x) + int(d * SR) for x, g, d in parts); y = np.zeros(n)
    for x, g, d in parts: i = int(d * SR); y[i:i + len(x)] += x * g
    return y
EV = [e for e in EV if e[0] < 0]   # drop every sth7 event: the shot table changed
BOOM = lay((mk(2590, 8000), 0.5, 0.0), (mk(1694, 9000), 1.0, 0.0), (mk(2801, 3000), 0.9, 0.0), (mk(1703, 7000), 0.55, 0.12))   # fuse catch, blast, sub thump, debris rain
EV += [(0, cut(mk(2590), 0.9), 0.45), (4, fizz(1.3), 0.35), (24, fizz(1.3), 0.4), (41, BOOM, 1.0)]                                   # S01 match, fuse fizz, BOOM on "died"
EV += [(66, pageflip(), 0.4), (126, cut(mk(166), 0.4), 0.3), (130, cut(mk(337), 0.6), 0.35)]                                       # S02 the will raised, double take, sofa creak
EV += [(134, flutter(1.0), 0.45), (143, cut(mk(1939), 1.2), 0.6), (150, cut(mk(1989), 0.8), 0.5)]                                   # S03 notes flutter down, coins, money hits the quay
EV += [(226, cut(mk(337), 0.6), 0.3), (286, cut(mk(2933), 0.5), 0.45)]                                                              # S04 floor creak to the empty frame, folder lands in his hands
EV += [(330, cut(mk(2936), 0.6), 0.4), (352, cut(mk(410), 2.0), 0.55)]                                                              # S05 cups clink, a laugh lands on "laughed"
EV += [(487, cut(mk(2150), 0.3), 0.3), (538, whoosh2(0.3), 0.3)]                                                                     # S06 "one" finger snap-in, victory swing
EV += [(574, pageflip(), 0.35), (590, cut(mk(2996), 0.6), 0.4), (606, pageflip(), 0.35), (622, cut(mk(2996), 0.8), 0.5), (624, cut(mk(1469), 0.6), 0.5)]   # S07 the paper strains, crumples, yank
EV += [(650, cut(mk(1274), 2.3), 0.55), (680, cut(mk(542), 1.6), 0.3), (720, cut(mk(1490), 0.5), 0.5)]                              # S08 running feet, the nephew's heels, "fast"
EV += [(716, cut(mk(195), 1.0), 0.45), (758, lay((mk(194, 5000), 1.0, 0.0), (mk(2801, 2500), 0.8, 0.0), (mk(2182, 6000), 0.6, 0.02)), 0.95),
       (762, sum([np.pad(click(), (int(k * 0.07 * SR), 0)) for k in range(1)]), 0.3)] + [(760 + 2 * k, click(), 0.35) for k in range(5)] + [(766, cut(mk(2150), 0.4), 0.5)]   # S09 door, vault slam on "lock", bolts on "up", bump
EV += [(778, click(), 0.5), (799, pageflip(), 0.45), (815, pageflip(), 0.45), (835, pageflip(), 0.45)]                               # S10 lamp switch, calendar pages
EV += [(894, rip(0.45), 0.6), (914, lay((mk(2182, 6000), 1.0, 0.0), (mk(2801, 2500), 0.5, 0.0)), 0.9), (918, cut(mk(1989), 0.7), 0.5), (954, cut(mk(1939), 0.8), 0.4)]   # S11 tear, slam, the bag jumps, coins
EV += [(974, cut(mk(1989), 0.7), 0.45), (1028, pageflip(), 0.35), (1058, pageflip(), 0.35), (1073, cut(mk(2996), 0.5), 0.3)]        # S12 bag, the scroll unrolls line by line
EV += [(1150, soft(ding(84, 0.6), 3000), 0.2), (1155, soft(ding(86, 0.6), 3000), 0.2), (1160, soft(ding(88, 0.6), 3000), 0.2), (1175, soft(ding(89, 0.6), 3000), 0.2), (1194, soft(ding(91, 0.6), 3000), 0.2)]   # S13 medals
EV += [(1244, fizz(1.0), 0.45), (1268, lay((mk(1694, 9000), 0.7, 0.0), (thump(140, 0.12), 0.6, 0.0)), 0.75), (1272, flutter(0.7), 0.5)]   # S14 fizz, POP on "dynamite", the dove
EV += [(1318, cut(mk(337), 0.9), 0.45), (1334, cut(mk(2150), 0.2), 0.2)]                                                             # S15 the aunt slumps into the sofa
EV += [(1342, whoosh2(0.5), 0.35), (1350, cut(mk(2376), 1.2), 0.4), (1381, lay((mk(2182, 6000), 0.9, 0.0), (thump(90, 0.2), 0.6, 0.0)), 0.85)]   # S16 curtains, quill scratch, stamp on "rules"
EV += [(f_, lay((cut(mk(1328), 0.6), 0.7, 0.0), (click(), 0.6, 0.0)), 0.45) for f_ in (1440, 1478, 1512, 1545)] + [(1480, clap(10, 1.8), 0.55)]   # S17 magnesium flashes, clapping
EV += [(1559, cut(mk(1328), 0.7), 0.5), (1646, whoosh2(0.3), 0.3), (1664, cut(mk(2608), 1.4), 0.55), (1709, thump(120, 0.12), 0.4)]   # S18 flash, the X, dive, pin on "Paris"
EV += [(1708, cut(mk(2376), 0.8), 0.35), (1729, cut(mk(2150), 0.3), 0.4), (1750, cut(mk(2936), 0.6), 0.35)]                          # S19 quill, grab, glasses
EV += [(1768, cut(mk(2658), 1.6), 0.5), (1800, flutter(0.8), 0.35), (1880, soft(ding(81, 1.4), 3000), 0.45), (1880, soft(ding(88, 1.4), 3000), 0.32)]   # S20 snow gust, dove, poster
JOINS = [(124, 1489, 0.4), (164, 2608, 0.45), (304, 1471, 0.45), (452, 1489, 0.6), (550, 166, 0.45), (634, 1469, 0.5), (894, 1492, 0.4),
         (974, 166, 0.4), (1078, 1530, 0.45), (1284, 1465, 0.45), (1392, 1489, 0.45), (1706, 1492, 0.45)]
EV += [(max(0, f - 2), cut(mk(i, 5000), 1.2), g) for f, i, g in JOINS]
BOOST8 = {41: 14.0, 758: 8.0, 1268: 3.0, 1381: 3.0}   # the BOOM and the vault slam sit above the common SFX line (still under the VO peak)
def amb(i, f0, f1, db, lp=5000):
    x = mk(i, lp); n0, n1 = int(f0 / 30 * SR), min(N, int(f1 / 30 * SR)); L_ = n1 - n0
    y = np.tile(x, L_ // len(x) + 1)[:L_]; fd = min(int(0.3 * SR), L_ // 3); e = np.ones(L_); e[:fd] = np.linspace(0, 1, fd); e[-fd:] = np.linspace(1, 0, fd)
    br = float(np.sqrt(np.mean(bed[n0:n1] ** 2)) + 1e-9); yr = float(np.sqrt(np.mean(y ** 2)) + 1e-9); bed[n0:n1] += y * e * br / yr * 10 ** (db / 20)
for i, f0, f1, db in ((1072, 0, 50, -14), (2658, 132, 178, -12), (531, 132, 178, -14), (1072, 172, 318, -16), (424, 340, 440, -12), (2658, 312, 462, -16),
                      (531, 456, 562, -10), (81, 456, 562, -16), (542, 470, 560, -18), (2658, 556, 650, -13), (531, 644, 728, -11), (1072, 774, 906, -16),
                      (1072, 980, 1090, -15), (364, 1084, 1296, -13), (1072, 1290, 1404, -16), (364, 1398, 1568, -14), (476, 1460, 1560, -10),
                      (360, 1708, 1780, -11), (2658, 1774, 1941, -10), (539, 1780, 1866, -16), (617, 1790, 1941, -12)):
    amb(i, f0, f1, db)
print('MUSIC8 events', len(EV))

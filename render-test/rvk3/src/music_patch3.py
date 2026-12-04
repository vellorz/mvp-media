# ===== rvk3 sound (rule 508 ~24 SFX/60 s, rule 526 SFX improve; real recorded foley, Mixkit Sound Effects Free License, no attribution) =====
# replaces the v2 shot-level EV list; events keyed to the 27-scene rvk3 table (scene_rvk3._ST) and the shot keys in rbr/shots3.py
import subprocess as _sp
def mk(i, lp=6000, hp=0):
    af = f'lowpass=f={lp}' + (f',highpass=f={hp}' if hp else '')
    raw = _sp.run(['ffmpeg', '-v', 'error', '-i', f'/root/cc/audio/mixkit/mk_{i}.mp3', '-ac', '1', '-ar', str(SR), '-af', af, '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(float)
def cut(x, dur, fade=0.08, start=0.0):
    x = x[int(start * SR):]; n = min(len(x), int(dur * SR)); y = x[:n].copy(); fd = min(n // 3, int(fade * SR)); y[-fd:] *= np.linspace(1, 0, fd); return y
def lay(*parts):
    n = max(len(x) + int(d * SR) for x, g, d in parts); y = np.zeros(n)
    for x, g, d in parts: i = int(d * SR); y[i:i + len(x)] += x * g
    return y
EV = []
EV += [(0, cut(mk(2658, 5000), 2.0), 0.35), (2, cut(mk(584, 9000), 1.6), 0.45)]                                        # S01 wind over the roofs, sleigh bells on word 1
EV += [(64, cut(mk(2263, 7000), 0.9), 0.3), (100, cut(mk(195, 6000), 1.0), 0.35)]                                       # S02 kids at the window, the bookseller's door
EV += [(136, cut(mk(337), 0.8), 0.4), (172, whoosh2(0.35), 0.35)]                                                        # S03 floor creak, dust blown
EV += [(184, horn(1.6, 98), 0.6), (196, cut(mk(1104), 0.5), 0.45), (205, thump(110, 0.12), 0.35)]                        # S04 ship horn, the 1943 board flips up
EV += [(f_, lay((mk(2182, 6000), 0.9, 0.0), (stamp(), 0.6, 0.0)), 0.8) for f_ in (244, 262, 279)] + [(296, cut(mk(169, 5000), 1.2), 0.4)]   # S05 three red X stamps, crane swing
EV += [(324, cut(mk(1099), 0.8), 0.4), (340, cut(mk(166), 0.4), 0.3)]                                                     # S06 books held up, double take
EV += [(374, cut(mk(424, 7000), 1.4), 0.4), (462, cut(mk(461, 7000), 2.2), 0.45), (466, cut(mk(476, 7000), 1.2), 0.3)]   # S07 fisherman laughs, quay laughs on "homework", clap
EV += [(500, cut(mk(2658, 4000), 1.4, start=1.0), 0.35)]                                                                  # S08 snow gust on "didn't budge"
EV += [(f_, lay((press(0.6), 1.0, 0.0), (thump(70, 0.18), 0.7, 0.0)), 0.6) for f_ in (556, 593, 620)] + [(566, cut(mk(2380), 0.5), 0.35), (632, cut(mk(476, 7000), 1.0), 0.3)]   # S09 press strokes, sheets fly, clap
EV += [(676, whoosh2(0.3), 0.45), (686, cut(mk(1530), 0.6), 0.4)]                                                        # S10 the Journal tossed at the lens
EV += [(f_, lay((thump(140, 0.1), 0.6, 0.0), (cut(mk(1104), 0.3), 0.5, 0.0)), 0.45) for f_ in (712, 730, 748, 766)] + [(744, soft(ding(88, 0.6), 3000), 0.3)]   # S11 Journals into each mailbox, "free"
EV += [(f_, cut(mk(1105), 0.6), 0.4) for f_ in (800, 812, 824)]                                                          # S12 page turns
EV += [(846, cut(mk(2369), 1.2), 0.35), (872, cut(mk(1104), 0.4), 0.3)]                                                   # S13 pencil circles titles
EV += [(898, cut(mk(584, 9000), 1.4), 0.3), (902, click(), 0.4), (904, soft(ding(91, 0.8), 3000), 0.25)]                  # S14 night bells, lamp click, tree lights
EV += [(952, rip(0.45), 0.6), (960, rip(0.35), 0.5), (968, rip(0.4), 0.5), (984, cut(mk(2263, 7000), 1.6), 0.45)]          # S15 wrapping torn, kids laugh
EV += [(1014, cut(mk(931, 8000), 1.0), 0.55), (1034, cut(mk(1104), 0.4), 0.35), (1042, cut(mk(1104), 0.4), 0.35), (1050, cut(mk(1104), 0.4), 0.35)]   # S16 register ding "It worked", calendar flips
EV += [(1074 + 3 * k_, thump(160 + 6 * k_, 0.08), 0.25) for k_ in range(0, 14, 2)] + [(1096, cut(mk(462, 7000), 1.6), 0.45)]   # S17 the tower stacks, cheer
EV += [(1136, cut(mk(337), 0.6), 0.35), (1146, cut(mk(431, 7000), 0.8), 0.35), (1160, cut(mk(1530), 0.5), 0.35)]          # S18 cabin creak, kid giggle, book hidden
EV += [(1206, cut(mk(619, 3000), 2.0), 0.35)]                                                                             # S19 the turn: low bell under the 437 dip
EV += [(1262, cut(mk(2658, 3000), 2.0), 0.3), (1318, lay((thump(60, 0.25), 1.0, 0.0), (mk(194, 5000), 0.7, 0.0)), 0.85)]   # S20 foggy wind, barrier SLAMS
EV += [(1360, cut(mk(1104), 0.5), 0.35), (1394, lay((mk(2182, 6000), 0.9, 0.0), (stamp(), 0.6, 0.0)), 0.8), (1396, soft(ding(86, 0.6), 3000), 0.3)]   # S21 rule book, stamp "OK"
EV += [(1416, rollsnd(1.2), 0.55), (1440, rollsnd(0.8), 0.45)]                                                            # S22 paper rolls down the ramp
EV += [(f_, lay((press(0.6), 1.0, 0.0), (thump(70, 0.18), 0.7, 0.0)), 0.6) for f_ in (1454, 1468, 1482)] + [(1460, cut(mk(2388, 6000), 2.0), 0.45)]   # S23 press, books pour
EV += [(1536, cut(mk(1530), 0.4), 0.4), (1544, cut(mk(386), 0.65), 0.6), (1540, cut(mk(1274), 0.8), 0.35)]                # S24 Journal through the slot, lands, kid runs
EV += [(1573, click(), 0.5), (1574, cut(mk(584, 9000), 2.0), 0.45), (1584, cut(mk(476, 7000), 1.0), 0.3)]                # S25 lights switch on, bells, crowd
EV += [(1614, rollsnd(2.0), 0.4), (1626, cut(mk(2653, 6000), 2.0), 0.45), (1640, cut(mk(462, 7000), 2.0), 0.5)]           # S26 the book wave rumbles in, papers, cheers
EV += [(1676, soft(ding(74, 1.4), 3000), 0.4), (1676, cut(mk(939, 9000), 1.6), 0.4), (1684, cut(mk(2263, 7000), 0.6), 0.2)]   # S27 payoff ding on the poster, fisherman chuckle
JOINS = [(118, 1489, 0.35), (174, 1471, 0.4), (303, 1465, 0.4), (532, 1492, 0.35), (680, 1489, 0.35), (763, 1530, 0.35), (890, 1471, 0.4),
         (940, 1489, 0.35), (1000, 1492, 0.35), (1113, 2608, 0.5), (1163, 1465, 0.4), (1253, 1471, 0.4), (1440, 1489, 0.35), (1499, 1492, 0.4), (1658, 1489, 0.35)]
EV += [(max(0, f - 2), cut(mk(i, 5000), 1.0), g) for f, i, g in JOINS]
WH = []
print('MUSIC3_EVENTS', len(EV))

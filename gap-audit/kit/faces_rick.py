"""Rick face timing kit (gap audit G24, proposed PF1-PF4; guidance until owner approval).
Engine-agnostic: returns per-frame plans that lib.finish / lib.lipsync can key.
  blink_plan(f0, f1, seed, close=False)  -> [(frame, state)] state in 'open','half','closed'
  talk_plan(ranges, seed, levels=6)      -> {frame: level} 0 = closed .. levels-1 = widest, keyed on ones
  swap_style(seed)                       -> 'blink' | 'inbetween' | 'pop'  (about 1/3 each)
Measured basis (research/rick-style-spec/new-analysis-14-gap-audit/faces/FACES_DYNAMICS.md):
  blinks 0.51/s clustered; 42 % of 1.5 s holds have none; doubles 3-8 f apart (about 1 in 4);
  closed 1 f 29 %, 2 f 48 %, 3 f 17 %, 4+ f 5 %; close-ups get a half-lid frame in and/or out.
  talk: syllable peaks every 6 f (IQR 3-8), open in 1 f 55 % / 2 f 25 % / 3-4 f 15 %, close through sizes."""
import random

def _closed_len(r):
    x = r.random()
    return 1 if x < 0.29 else 2 if x < 0.77 else 3 if x < 0.94 else 4

def blink_plan(f0, f1, seed=0, close=False, rate=0.51):
    """Blinks for one held face over [f0, f1]. Holds of 1.5 s+ get no blink 40 % of the time."""
    r = random.Random(seed); out = []; n = f1 - f0 + 1
    if n >= 45 and r.random() < 0.40:
        return out
    # Poisson-ish clusters: cluster starts at rate/1.3, each cluster 1-3 blinks
    t = f0 + r.randint(4, 30)
    while t < f1 - 4:
        k = 1 + (r.random() < 0.22) + (r.random() < 0.04)
        for _ in range(k):
            c = _closed_len(r); s = t
            if close and r.random() < 0.5:
                out.append((s, 'half')); s += 1
            for j in range(c):
                out.append((s + j, 'closed'))
            s += c
            if close and r.random() < 0.5:
                out.append((s, 'half')); s += 1
            out.append((s, 'open'))
            t = s + r.randint(3, 8)
            if t >= f1 - 4: break
        t += int(r.expovariate(rate / 1.3) * 30)
    return [(f, st) for f, st in out if f0 <= f <= f1]

NUDGE_SKIP = 0.5   # tuned Dec 6 so 4-drawing talk changes on ~70 % of frames, peaks every ~4 f (Rick hand-checked 62-81 %, 4 f)
def talk_plan(ranges, seed=0, levels=6):
    """ranges: [(f_start, f_end)] of speech. Returns {frame: level}, a new value on (almost) every frame."""
    r = random.Random(seed); plan = {}; holds = set()
    for a, b in ranges:
        f = a; cur = 0
        while f <= b:
            peak = r.choice(range(1, levels))
            rise = 1 if r.random() < 0.6 else 2 if r.random() < 0.75 else 3
            for i in range(1, rise + 1):              # open
                if f > b: break
                plan[f] = max(1, round(cur + (peak - cur) * i / rise)); f += 1
            cur = peak
            fall = r.choice((1, 2, 3, 3, 4))
            low = 0 if r.random() < 0.45 else 1
            for i in range(1, fall + 1):              # close through in-between sizes
                if f > b: break
                plan[f] = round(cur + (low - cur) * i / fall); f += 1
            cur = low
            if r.random() < 0.45 and f <= b:          # short hold at the trough (1-2 f)
                for _ in range(r.choice((1, 1, 2))):
                    if f <= b: plan[f] = cur; holds.add(f); f += 1
        plan[b + 1] = 0
    # Dec 6 rig test: with only 4 drawings, rounding repeats a level on ~half the frames (Rick changes on 62-81 %).
    # A repeat that is not a deliberate trough hold steps one level toward the next frame's value (or away from 0).
    fs = sorted(plan)
    for i in range(1, len(fs) - 1):
        f, pf, nf = fs[i], fs[i - 1], fs[i + 1]
        if f in holds or pf != f - 1 or plan[f] != plan[pf] or r.random() < NUDGE_SKIP: continue
        tgt = plan[nf]; v = plan[f]
        if tgt != v: plan[f] = v + (1 if tgt > v else -1) if 0 < v + (1 if tgt > v else -1) < levels else v
        else: plan[f] = v - 1 if v > 1 else min(levels - 1, v + 1)
    return plan

def swap_style(seed=0):
    x = random.Random(seed).random()
    return 'blink' if x < 0.33 else 'inbetween' if x < 0.67 else 'pop'

if __name__ == '__main__':
    import statistics as st
    bl = []; holds = 0; none = 0
    for s in range(400):
        p = blink_plan(0, 89, s, close=True); holds += 1; none += not p
        bl += [x for x in p if x[1] == 'closed']
    print('blink-free 3 s holds', round(none / holds, 2))
    tp = talk_plan([(0, 299)], 1)
    ch = sum(tp[i] != tp[i - 1] for i in range(1, 300)) / 299
    print('talk frames that change', round(ch, 2))

# ---- G48 (T016, Antigravity, 8 Rick videos, one measurer = guidance): expression choice + cadence ----
# Inside-shot gaps between main-character expression changes (89 gaps): p10 7, p25 9, p50 18, p75 33, p90 48, max 134 f.
RICK_GAPS = [3, 5, 6, 7, 7, 8, 9, 9, 10, 11, 13, 13, 15, 17, 18, 18, 20, 23, 26, 29, 33, 35, 40, 45, 48, 72, 90, 134]
# Share of readable main-character time by family (4,150 f): happy 38.9, neutral 19.0, sad-worried 17.7, angry 9.4, shock 8.9, other 6.0 %.
FAMILY_SHARE = {'happy': .389, 'neutral': .190, 'sad': .177, 'angry': .094, 'shock': .089, 'other': .060}
FAMILY_NAMES = {   # our library names per family (lib.face falls back through ALT when a character lacks one)
    'happy': ['smile', 'grin', 'happy', 'smug', 'open_smile', 'laugh', 'wink'],
    'neutral': ['neutral', 'deadpan'],
    'sad': ['worried', 'sad', 'sigh', 'sad_tears'],
    'angry': ['angry_squint', 'stern', 'frown', 'annoyed', 'shout'],
    'shock': ['surprise', 'shock', 'scared', 'sweat'],
    'other': ['skeptical', 'squint', 'sleepy', 'determined', 'look_up']}

def family_of(name):
    for k, v in FAMILY_NAMES.items():
        if name in v: return k
    return 'other'

def expr_plan(f0, f1, mood=None, seed=0, start=None, names=None):
    """Rick-cadence expression keys for one readable face over [f0, f1].
    mood: dict family->weight for this beat (default FAMILY_SHARE); names: limit to a character's 6-12 faces per video.
    Returns [(frame, name)]. Gaps drawn from RICK_GAPS (about 1 in 5 is a 3-8 f flash reaction)."""
    r = random.Random(seed); w = mood or FAMILY_SHARE; fams = list(w); out = []
    cur = start or r.choice(FAMILY_NAMES['neutral']); out.append((f0, cur)); f = f0
    while True:
        f += r.choice(RICK_GAPS)
        if f > f1 - 3: break
        fam = r.choices(fams, [w[k] for k in fams])[0]
        pool = [n for n in FAMILY_NAMES[fam] if (names is None or n in names) and n != cur] or [n for n in (names or []) if n != cur]
        if not pool: continue
        cur = r.choice(pool); out.append((f, cur))
    return out

def mix_report(seq_by_char, fps=30):
    """Family share by keys and the gap spread of a build's faces() calls, to print beside Rick's."""
    from collections import Counter
    c = Counter(family_of(e) for s in seq_by_char.values() for _, e in s); n = sum(c.values()) or 1
    g = sorted(b[0] - a[0] for s in seq_by_char.values() for a, b in zip(s, s[1:]) if b[0] - a[0] < 300)
    q = (lambda p: g[int(p * (len(g) - 1))]) if g else (lambda p: None)
    return {'family': {k: round(c[k] / n, 2) for k in FAMILY_SHARE}, 'gap_p10_50_90': (q(.1), q(.5), q(.9)),
            'flash_le8f': round(sum(x <= 8 for x in g) / max(1, len(g)), 2),
            'rick': {'family': FAMILY_SHARE, 'gap_p10_50_90': (7, 18, 48), 'flash_le8f': 0.22}}

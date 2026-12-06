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

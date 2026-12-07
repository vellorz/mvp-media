"""G94 listener face planner (Rick two-shots, n=5). Listener body stays frozen (rule 608); only faces/gaze move.
listen_plan(t0, t1, words, key_nouns=(), commands=(), speaker_moods=(), fps=30, seed=0)
  -> [(frame, kind, value)] kind in face|gaze|act ; value = face name / 'speaker' / 'turn_back_and_leave'
- idle swaps every 6-10 f from a small listener set, eyes on the speaker
- key noun: reaction face +4 f (G94 #21 +3..+5)
- speaker mood change at t: mirror it +8 f (G94 #19)
- command word: act on it at 0 f (G94 #25 turns to the back and leaves)"""
import random
IDLE = ['side_eye', 'raised_brow', 'blink', 'squint', 'neutral']
def listen_plan(t0, t1, words, key_nouns=(), commands=(), speaker_moods=(), fps=30, seed=0, react='shock'):
    r = random.Random(seed); f0, f1 = round(t0 * fps), round(t1 * fps); ev = [(f0, 'gaze', 'speaker')]
    fixed = {}
    norm = lambda w: w.lower().strip('.,?!"')
    for t, w in words:
        if norm(w) in key_nouns: fixed[round(t * fps) + 4] = ('face', react)
        if norm(w) in commands: fixed[round(t * fps)] = ('act', 'turn_back_and_leave')
    for t, mood in speaker_moods: fixed[round(t * fps) + 8] = ('face', mood)
    f, last = f0, None
    while f < f1:
        near = [k for k in fixed if f <= k < f + 6]
        if near:
            k = min(near); ev.append((k,) + fixed.pop(k)); f = k + r.randint(6, 10); last = None; continue
        c = r.choice([x for x in IDLE if x != last]); ev.append((f, 'face', c)); last = c; f += r.randint(6, 10)
    for k, v in sorted(fixed.items()):
        if f0 <= k < f1: ev.append((k,) + v)
    return sorted(ev)
if __name__ == '__main__':
    import sys, glob; sys.path.insert(0, '.'); import verbplan as V
    checks = [('21', 13.5, 15.5, dict(key_nouns=('check',)), 'react', 14.47, 'G94 #21 bed man reacts'),
              ('25', 13.5, 15.5, dict(commands=('get',)), 'act', 14.78, 'G94 #25 listener turns on Get'),
              ('19', 21.8, 23.8, dict(speaker_moods=((23.03, 'smug'),)), 'smug', 23.30, 'G94 #19 clerk mirrors smug')]
    for v, t0, t1, kw, what, traced, lab in checks:
        w = V.load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0], t0, t1); ev = listen_plan(t0, t1, w, **kw)
        hit = [e for e in ev if (what == 'act' and e[1] == 'act') or (what == 'react' and e[2] == 'shock') or e[2] == what][0]
        print(f"{lab:32s} planned f{hit[0]} traced f{round(traced*30)} diff {hit[0]-round(traced*30):+d}")
    iv = [b[0] - a[0] for a, b in zip(ev, ev[1:]) if a[1] == b[1] == 'face']; print('idle swap gaps', min(iv), max(iv))

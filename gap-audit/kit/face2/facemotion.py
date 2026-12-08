"""facemotion (Dec 8 2026): Rick-style face motion on top of face2 parts. Numbers: FM1_FACE_MOTION_REMEASURE.md (27 shots, 9 videos)
and G151_FACE_LIFE.md (13 shots, 6 videos). 30 fps. hw = head width.

plan(beats, f0, f1, words=(), seed=0, role='featured') -> list of frames [(f, key, P)], plus head channel [(f, dx, dy, rot)]
  beats : [(frame, face_key)] the builder's expression changes (story beats), e.g. [(0,'deadpan'), (40,'smug'), (95,'shock')]
  words : [(frame_on, frame_off, stressed, talking)] this character's words; talking=False for narration/asides/'and says,' (G171, rule 635 card)
What it adds (each MEASURED unless noted):
  R4 swaps: 70 % blink-swap (lead feature f0, half f1, closed f2-3 with the new mouth, new eyes half f4, new face f5),
            20 % morph swap over 5-10 f (mouth size ramp in 3-5 sizes, brows/lids in 2-3 steps), 10 % hard pop on a stressed word.
  R5 blinks: 0.9-1 lid closures/s in all; plain blinks fill gaps to ~0.3/s; shape half 1 / closed 1-2 / half 1; brow lead 1 f (some).
  G151 B3: brows dip on closed frames and ease back over 4 f.
  R2 talk: new mouth on 50-75 % of talk frames on ones/twos, 4-6 drawings, never A-B-A-B, small/closed mouth 4-8 f at phrase ends.
  R3 brows on stressed words: rise 0.03-0.06 hw over 1-2 f, hold the word, ease back 3-4 f.
  R6 squint progressions (narrow lids ~15 %/f over 4-7 f) for suspicious/annoyed swaps (INFERRED trigger).
  R8 head: talk bob 0.02-0.04 hw on stressed words; nod option; R1 idle sway 0.005-0.02 hw/f, direction change every 20-40 f (INFERRED).
  R9 holds: a drawing never holds > 2 s; G151: listeners hold 1-3 s with blinks + drift only."""
import random, math

HW_PX = 754.0          # face2 head width (card px)
TALK_MOUTHS = ('talk_D', 'talk_lens', 'talk_o', 'talk_teeth', 'talk_pursed', 'deadpan_tick')
SQUINT_TO = ('skeptical', 'annoyed', 'side_eye', 'squint', 'angry_squint', 'smug', 'stern', 'hmm_curly')
NO_BLINK = ('happy', 'laugh', 'beam_open', 'open_smile', 'cheesy_grin', 'smug_laugh', 'nervous', 'proud_blush', 'content', 'sigh',
            'asleep', 'blink', 'closed_O', 'closed_annoyed', 'grin_closed_teeth', 'squeeze', 'wince', 'wince_o', 'ouch', 'laugh_squeeze',
            'cry_laugh', 'back', 'cool_shades', 'hypnotized')


def _eyes_close(key):
    return key not in NO_BLINK


def plan(beats, f0, f1, words=(), seed=0, role='featured', talk_mouths=TALK_MOUTHS):
    R = random.Random(seed)
    beats = sorted(beats)
    base = {}                                  # frame -> expression key (held face)
    for i, (bf, k) in enumerate(beats):
        nx = beats[i + 1][0] if i + 1 < len(beats) else f1 + 1
        for f in range(max(f0, bf), min(f1 + 1, nx)): base[f] = k
    for f in range(f0, f1 + 1): base.setdefault(f, beats[0][1])
    F = {f: dict(key=base[f], P={}) for f in range(f0, f1 + 1)}
    stressed = {f for a, b, s, t in words if s for f in range(a, b + 1)}
    # G171 (gap thread, 13 videos): only SPOKEN lines move the mouth (narration, asides, the "...and says," tag: shut);
    # the speaker's mouth opens a median +2 f after the first word of a line (word ranges closer than 6 f = one line)
    sp = sorted((a, b) for a, b, s, t in words if t); lines = []
    for a, b in sp:
        if lines and a - lines[-1][1] <= 6: lines[-1][1] = max(lines[-1][1], b)
        else: lines.append([a, b])
    talking = {f for a, b in lines for f in range(a + 2, b + 1)}
    busy = set()

    def setp(f, **kw):
        if f in F: F[f]['P'].update(kw)

    # ---- swaps (R4)
    for i, (bf, k) in enumerate(beats[1:], 1):
        old = beats[i - 1][1]
        if bf <= f0 or bf > f1: continue
        r = R.random()
        if bf in stressed and r < 0.35: kind = 'pop'
        elif k in SQUINT_TO and r < 0.6: kind = 'squint'
        elif r < 0.78 and _eyes_close(old): kind = 'blink'
        else: kind = 'morph'
        if kind == 'blink':
            # f-1 lead: the new mouth (or brows) arrives 1 f early on the old face
            lead = R.choice(('mouth', 'brows'))
            F[bf - 1]['P'].update(mix={lead: k}) if bf - 1 in F else None
            setp(bf - 1, open_=0.5) if R.random() < 0.6 else None
            for j, st in enumerate(('closed', 'closed', 'half')):
                f = bf + j
                if f not in F: continue
                if st == 'closed': F[f]['key'] = k; F[f]['P'].update(open_=0.0, bdy=8.0)
                else: F[f]['key'] = k; F[f]['P'].update(open_=0.5, bdy=4.0)
                busy.add(f)
            if R.random() < 0.3 and bf + 1 in F: F[bf + 1]['P']['open_'] = 0.5   # 1 closed frame only (closed 1-2 f)
            setp(bf + 3, bdy=2.0)
        elif kind == 'morph':
            n = R.randint(5, 8)
            for j in range(n):
                f = bf + j; u = (j + 1) / (n + 1)
                if f not in F: continue
                # first half: old face, mouth shrinks toward the new; second half: new face with the mouth growing from ~70 %
                if u < 0.5: F[f]['P'].update(mix={'brows': k} if u > 0.3 else {}, msx=1 - 0.5 * u, msy=1 - 0.8 * u, open_=1 - 0.4 * u)
                else:
                    F[f]['key'] = k; F[f]['P'].update(msx=0.75 + 0.5 * (u - 0.5), msy=0.6 + 0.8 * (u - 0.5), open_=0.8 + 0.4 * (u - 0.5))
                busy.add(f)
        elif kind == 'squint':
            n = R.randint(4, 7)
            for j in range(n):
                f = bf + j
                if f not in F: continue
                F[f]['key'] = k; F[f]['P'].update(open_=1.0 + 0.12 * (n - 1 - j), brot=-1.5 * (n - 1 - j))
                busy.add(f)
        # pop: nothing to add

    # ---- talk mouths (R2) and stressed-word brows (R3)
    if talking:
        seq = []; last = None; prev = None; f = f0
        runs = []
        for a, b, s, t in sorted(words):
            if t: runs.append((a, b, s))
        for a, b, s in runs:
            f = a
            while f <= b:
                hold = R.choice((1, 1, 2, 2, 2, 3))
                choice = [m for m in talk_mouths if m != last and m != prev] or list(talk_mouths)
                m = R.choice(choice)
                for g in range(f, min(b + 1, f + hold)):
                    if g in F and g not in busy and g in talking: F[g]['P'].setdefault('mix', {})['mouth'] = m
                prev, last = last, m; f += hold
            # phrase end: small mouth 4-8 f (deadpan tick on the held face)
            for g in range(b + 1, b + 1 + R.randint(4, 8)):
                if g in F and g not in busy and g not in talking: F[g]['P'].setdefault('mix', {})['mouth'] = 'deadpan_tick'
            if s:   # stressed word: brows rise over 2 f, hold, ease back over 3-4 f
                up = R.uniform(0.03, 0.06) * HW_PX
                for j, v in enumerate((0.5, 1.0)): setp(a - 1 + j, bdy=-up * v)
                for g in range(a + 1, b + 1): setp(g, bdy=-up)
                for j, v in enumerate((0.7, 0.4, 0.15)): setp(b + 1 + j, bdy=-up * v)

    # ---- plain blinks (R5): fill to ~0.9-1 closures/s with swaps counted
    closures = [f for f in F if F[f]['P'].get('open_', 1) == 0.0]
    want = 0.95 * (f1 - f0 + 1) / 30.0 * (0.9 if role == 'listener' else 1.0)
    cs = sorted(closures); have = sum(1 for i, f in enumerate(cs) if i == 0 or cs[i - 1] != f - 1)   # closure RUNS, not frames
    t = f0 + R.randint(8, 30)
    while have < want and t < f1 - 4:
        ok = all(g not in busy for g in range(t - 2, t + 5)) and _eyes_close(F[t]['key'])
        if ok:
            shape = R.random()
            seq = ([0.5, 0.0, 0.0, 0.5] if shape < 0.6 else [0.5, 0.0, 0.5] if shape < 0.85 else [0.0, 0.0])
            if R.random() < 0.3: setp(t - 1, browL=-0.03 * HW_PX)          # brow lead 1 f before (R5 optional)
            for j, o in enumerate(seq):
                setp(t + j, open_=o, bdy=(8.0 if o == 0 else 3.0)); busy.add(t + j)
            for j, v in enumerate((4.0, 2.0)): setp(t + len(seq) + j, bdy=v)
            have += 1
            if R.random() < 0.25: t += R.randint(3, 11); continue          # doubles 3-11 f apart (G151)
        t += R.randint(15, 45)

    # ---- head channel: sway on holds, bob on stressed words (R1, R8)
    head = []; x = y = r = 0.0; vx = R.uniform(-1, 1); vy = R.uniform(-1, 1); vr = R.uniform(-1, 1); nxt = f0 + R.randint(20, 40)
    amp = 0.012 * HW_PX
    for f in range(f0, f1 + 1):
        if f >= nxt: vx, vy, vr = R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-1, 1); nxt = f + R.randint(20, 40)
        x += vx * amp * 0.5; y += vy * amp * 0.3; r += vr * 0.12
        x *= 0.97; y *= 0.95; r *= 0.97
        bob = 0.0
        for a, b, s, tk in words:
            if s and a <= f <= a + 12: bob = -0.03 * HW_PX * math.sin(math.pi * (f - a) / 12)
        head.append((f, x, y + bob, r))
    frames = [(f, F[f]['key'], F[f]['P']) for f in range(f0, f1 + 1)]
    return frames, head

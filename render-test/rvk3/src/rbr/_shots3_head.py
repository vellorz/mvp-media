# ===== rvk3 shots: 16 shots on the VO words (520/525), every join a different device (527/528), quoted line on screen whole (521) =====
WFR = {}
for i_, w_ in enumerate(WORDS): WFR.setdefault(w_[0].strip('.,?!"').lower(), []).append(int(round((w_[1] + 0.1) * 30)))
def wfe(i): return int(round((WORDS[i][2] + 0.1) * 30))
def _walkers(shot, base_x, specs, f0, f1, y0=0.0, seed=0, arms=('arm', 'arm')):
    out = []
    for i_, (k_, dx_, y_, side_, st_) in enumerate(specs):
        w_ = char_on(f'{shot}_w{i_}', k_, shot, (base_x + dx_, y_, y0), S(shot), 'neutral', arms=arms); drift_faces(w_, f0, f1, ['neutral', 'smile', 'happy', 'content', 'deadpan', 'side_eye', 'look_up'], 90 + i_ + seed, step=(10, 22))
        walk_far(w_, f0 + 3 * i_, f1, st_, side_, 'neutral'); out.append(w_)
    return out
def snowfall(tag, shot, c, f0, f1, n=40, spread=(4.0, 3.0), h=3.2, seed=1):
    """3D snowflakes falling through the shot (small spheres, keyed every 6 f, on ones between keys)"""
    rr = random.Random(seed); m = flat('flake', lin((250, 252, 255)), 0.6, emit=0.4)
    for k in range(n):
        o = sph(f'{tag}_fl{k}', (0, 0, 0), 0.018 + rr.random() * 0.012, m, coll=C(shot), seg=6); o.visible_shadow = False; o['noink'] = 1
        x0 = c[0] + rr.uniform(-spread[0], spread[0]); y0 = c[1] + rr.uniform(-spread[1], spread[1]); ph0 = rr.random(); sp = 0.012 + rr.random() * 0.01
        for f in range(f0, f1 + 1, 6):
            z = h - ((f - f0) * sp + ph0 * h) % h; o.location = (x0 + 0.15 * math.sin(f * 0.07 + k), y0, z); o.keyframe_insert('location', frame=f)
        vis(o, [(f0, f1)])
def stamp_fx(tag, shot, loc, f, img='fx_x', size=0.5):
    fxcard(tag, img, loc, f, 10, size, C(shot), grow=1.15)
SUN_OF = {'S01': 'sunL', 'S03': 'sunW', 'S04': 'sunW', 'S05': 'sunW', 'S07': 'sunD'}

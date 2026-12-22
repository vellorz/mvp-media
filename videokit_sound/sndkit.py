"""sndkit.py : sounds on frames for videokit videos. L = Lay(); L.H big hit, L.C bright crack after it, L.d small detail, L.steps, L.kept (never thinned). go(...) mixes, runs the premium pass and both gates."""
import os, sys, json, glob, subprocess, numpy as np, librosa, soundfile as sf
R = '/home/user/tools/mockrun-2026-12-19/audio/rickaudio'; sys.path.insert(0, R); C = '/mnt/project-files/sfx-catalog/'; W = '/home/user/snd/'; os.makedirs(W + 'sharp', exist_ok=True)
STEP = ['step_stone_1', 'step_stone_2', 'step_stone_3']; WOOD = ['step_wood_1', 'step_wood_2']; CL = ['drop_cloth_cloth_1', 'drop_cloth_cloth_0', 'drop_cloth_cloth_3', 'drop_cloth_cloth_2']; SW = ['whoosh_swing_1', 'whoosh_swing_2', 'whoosh_swing_3']


def F(n):
    if '/' in n: return W + n if not n.startswith('/') else n
    for p in (C + 'takes/', C + 'richfx_layers/'):
        g = sorted(glob.glob(p + n + '.mp3')) or sorted(glob.glob(p + n + '*.mp3'))
        if g: return g[0]
    raise SystemExit('no sound ' + n)


def sharp(f, rise=.022, floor=-16):
    o = W + 'sharp/' + os.path.basename(f)[:-4] + '_sh.wav'
    if not os.path.exists(o):
        y, _ = librosa.load(f, sr=48000, mono=False); y = np.atleast_2d(y); e = np.convolve((y ** 2).mean(0), np.ones(480) / 480, 'same'); t = (np.arange(y.shape[1]) - int(e.argmax())) / 48000; sf.write(o, (y * 10 ** (np.interp(t, [-rise - .012, -.012], [floor, 0]) / 20)).T, 48000)
    return o


class Lay:
    def __init__(s, hero=-5.6, det=-7.0, space=.5): s.L, s.c, s.hero, s.det, s.space = [], {}, hero, det, space

    def a(s, n, f, db, **k):
        if isinstance(n, list): s.c[id(n)] = s.c.get(id(n), -1) + 1; n = n[s.c[id(n)] % len(n)]
        k.setdefault('align', 'peak'); s.L.append(dict(file=F(n), t=f / 30, db=db, **k))

    def H(s, n, f, db, **k): s.a(n, f, db + s.hero, **{'big': 1, 'hp': 75, **k})
    def C(s, n, f, db, **k): s.a(n, f + 1.2, db + s.hero, **{'max_s': .45, 'hp': 900, **k})
    def d(s, n, f, db=-15, **k): s.a(n, f, db + s.det, **{'max_s': .35, 'det': 1, **k})
    def k(s, n, f, db=-13, **k): s.a(n, f, db + s.det, **{'max_s': .8, 'det': 1, 'keep': 1, **k})

    def steps(s, a, b, n, db=-17, bank=STEP):
        for i, f in enumerate(range(a + n, b + 1, n)): s.d(bank, f, db, pan=(-.25 if i % 2 else .25), max_s=.2)

    def done(s):
        K = []
        for l in sorted([l for l in s.L if l.get('det') and not l.get('keep')], key=lambda l: -l['db']):
            if all(abs(l['t'] - m['t']) >= s.space for m in K): K.append(l)
        O = []
        for l in s.L:
            if l.get('det') and not l.get('keep') and l not in K: continue
            l = dict(l)
            if l.pop('big', 0): l['file'] = sharp(l['file'])
            l.pop('keep', 0); O.append(l)
        return sorted(O, key=lambda l: l['t'])


BX = [[40, 5], [120, 2], [200, 2], [300, -5], [450, -3], [560, 4], [1000, 4], [1500, 0], [2500, 3], [4000, 11], [8000, 11], [12000, 10], [16000, 6]]


def go(out, vo, length, music, lay, **kw):
    import mixer; os.makedirs(out, exist_ok=True); json.dump(dict(fps=30, events=[]), open(out + '/edl.json', 'w'))
    p = dict(vo=vo, length_s=length, sfx_edl=out + '/edl.json', sfx_bank=C + 'takes', cues=[dict(file=music, t0=0, t1=length, src_in=kw.pop('src_in', 0))], bed_eq=BX, bed_range_max_db=10, vo_over_bed_db=15.2, sfx_peak_db=-14.5, hero_boost_db=8.5, presence_side_db=-31, bed_bright_db=13, duck_fast_db=9, layers=lay.done()); pm = kw.pop('pm', {}); p.update(kw); json.dump(p, open(out + '/plan.json', 'w'), indent=1); print(len(p['layers']), 'sounds', round(len(p['layers']) / length * 60, 1), 'a minute'); mixer.mix(p, out); e = dict(os.environ, RICKAUDIO=R); py = sys.executable
    subprocess.run([py, R + '/premium_master.py', out, out + '_p', json.dumps(pm)], env=e, check=True)

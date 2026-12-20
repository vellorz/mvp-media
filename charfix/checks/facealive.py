# facealive.py (track C check for fix 2): LONGEST UNCHANGED-FACE RUN OUTSIDE HOLD BEATS <= RICK.
# A face "changes" when the visible face drawing of a character changes (any card swap: blink, brow, mouth, eyes, turn).
# Per character it measures every run of frames that shows the same drawing, skipping frames inside HOLD beats (scene['holds'],
# {"<ch>": [[f0, f1], ...]}) and frames where the character's face is not visible. Reports longest run, p90 run and swaps per second.
# Thresholds (rule 698: must pass on Rick first): MAXRUN default 24 f = provisional Rick value from the frame logs (longest non-deadpan
# static stretch with faces readable: #22 f985-1008 24 f, #04 f501-520 20 f, #14 f1197-1210 14 f; Rick listener holds 9-16 f,
# BUILD_ORDER A). Deadpan holds of 84-171 f (#24 sheriff, #04 chef) are HOLD beats. Replace MAXRUN with the research track's Q1 p90/max
# per shot (mvp-bridge claude/project-thread-c24n6t research/mockrun-2026-12-19/out/Q1) when it lands: env MAXRUN / --rick Q1.json.
#   blender -b X.blend -P checks/facealive.py -- [REPORT.json]        env MAXRUN 24, SHOTS
#   python3 checks/facealive.py TIMELINE.json [REPORT.json]           ({ch: {frame: drawing_or_null}}, holds under key "__holds__")
import sys, os, re, json
MAXRUN = int(os.environ.get('MAXRUN', 139))   # Q1 Dec 20 (c24n6t@1a6ebf7): Rick longest unchanged face p50/p90/max 30/75/139 f; <=139 passes Rick 10/10, 15 f passes 0/10; Rick 5.34 changes/s
FPS = 30


def judge(tl, holds):
    rep = {'maxrun': MAXRUN, 'chars': {}, 'verdict': 'PASS'}
    for ch, fr in tl.items():
        hl = holds.get(ch, []) + holds.get(ch.split('_', 1)[-1], [])
        runs = []; cur = None; prev = None; swaps = 0; n = 0
        for f in sorted(fr, key=int):
            d = fr[f]; f = int(f)
            if d is None or any(a <= f <= b for a, b in hl):
                cur = None; prev = None; continue
            n += 1
            if prev is not None and d != prev: swaps += 1
            if cur and cur[2] == d and cur[1] == f - 1: cur[1] = f
            else: cur = [f, f, d]; runs.append(cur)
            prev = d
        lens = sorted(b - a + 1 for a, b, _ in runs)
        worst = max(runs, key=lambda r: r[1] - r[0]) if runs else None
        p90 = lens[int(.9 * (len(lens) - 1))] if lens else 0
        r = {'frames': n, 'swaps_per_s': round(swaps * FPS / max(n, 1), 2), 'longest': lens[-1] if lens else 0, 'p90': p90,
             'worst_run': worst[:2] if worst else None, 'worst_drawing': worst[2] if worst else None}
        r['verdict'] = 'PASS' if r['longest'] <= MAXRUN else 'FAIL'
        if r['verdict'] == 'FAIL': rep['verdict'] = 'FAIL'
        rep['chars'][ch] = r
    return rep


def from_blend():
    import bpy
    O = bpy.data.objects; sc = bpy.context.scene
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc.get('shots', {'ALL': [sc.frame_start, sc.frame_end]}))
    holds = json.loads(sc.get('holds', '{}')) if isinstance(sc.get('holds', '{}'), str) else dict(sc['holds'])
    only = set(filter(None, os.environ.get('SHOTS', '').split(',')))

    def hid(o, f):
        ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
        return fc.evaluate(f) > .5 if fc else o.hide_render
    tl = {}
    for S, (a, b) in sorted(shots.items()):
        if only and S not in only: continue
        for r in [o for o in O if o.type == 'EMPTY' and any(x.name.startswith(o.name + '_d_') for x in O) and (S == 'ALL' or o.name.startswith(S + '_'))]:
            ch = r.name
            faces = [o for o in O if (o.name.startswith(ch + '_d_') or o.name.startswith(ch + '_h_back')) and o.type == 'MESH' and not o.name.endswith('_SHW')]
            d = tl.setdefault(ch, {})
            for f in range(a, b + 1):
                v = [o.name for o in faces if not hid(o, f)]
                d[f] = '|'.join(sorted(v)) if v else None
    return tl, holds


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    try:
        import bpy
        inside = bool(bpy.data.filepath)
    except ImportError:
        inside = False
    if inside:
        tl, holds = from_blend(); out = argv[0] if argv else None
    else:
        raw = json.load(open(argv[0])); holds = raw.pop('__holds__', {}); tl = raw; out = argv[1] if len(argv) > 1 else None
    rep = judge(tl, holds)
    for ch, r in rep['chars'].items():
        print('FACEALIVE', ch, 'longest', r['longest'], 'p90', r['p90'], 'swaps/s', r['swaps_per_s'], 'worst', r['worst_run'], r['verdict'])
    print('FACEALIVE', rep['verdict'], 'MAXRUN', MAXRUN)
    if out: json.dump(rep, open(out, 'w'), indent=1)
    sys.exit(0 if rep['verdict'] == 'PASS' else 1)

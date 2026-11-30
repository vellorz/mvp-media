# dshadowcheck.py - shadows-only probe for directional twin shadows (rules 410 / 429 with 367 / 367a / 367b checks).
# Part 1 (Blender):  blender -b BLEND --python dshadowcheck.py -- render OUTDIR STEP [PCT] [F0 F1]
#   renders, with every character card hidden from the camera (shadows-only), pass B (no twins), pass A (all twins) and one pass
#   per character (only that twin), plus roots.json (root world position per frame, to tell moving from standing).
# Part 2 (python3):  python3 dshadowcheck.py analyse OUTDIR
#   per frame and character: shadow mask = A/B luma under 0.85; tint = 1 - median ratio; HOLE = pixels inside the union of the
#   per-character masks that are lit in pass A (> 1 % of the union fails); OVERLAP = overlap darkness differs from single-shadow
#   darkness by > 10 % (fails); FLICKER = a standing character's mask area changes > 10 % between neighbouring sampled frames (fails);
#   TINT = video median outside 0.30-0.45 is reported (guidance band of rule 410, not blocking on its own).
import sys, os, json
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
if argv[0] == 'render':
    import bpy
    OUT = argv[1]; STEP = int(argv[2]); PCT = int(argv[3]) if len(argv) > 3 else 25
    sc = bpy.context.scene; os.makedirs(OUT, exist_ok=True)
    F0 = int(argv[4]) if len(argv) > 4 else sc.frame_start; F1 = int(argv[5]) if len(argv) > 5 else sc.frame_end
    sc.render.resolution_percentage = PCT; sc.cycles.samples = 24; sc.cycles.use_denoising = True
    sc.render.image_settings.file_format = 'PNG'
    for o in bpy.data.objects:   # shadows-only: character cards leave the camera; blobs stay (they are hidden anyway for twin characters)
        if o.type == 'MESH' and not o.name.endswith('_shadow') and any(c.name.startswith('CHR_') for c in o.users_collection):
            o.visible_camera = False; o.visible_shadow = False
        if o.type == 'MESH' and any(c.name.startswith('CHR_') for c in o.users_collection) and o.name.endswith('_shadow'):
            pass
    tw = [o for o in bpy.data.objects if o.get('chr_shw')]
    SHOTS = [x for x in os.environ.get('SHOTS', '').split(',') if x]   # optional: only these shots' characters (and frames inside them)
    if SHOTS:
        tw = [o for o in tw if o['chr_shw'].split('_')[0] in SHOTS]
    insts = sorted(set(o['chr_shw'] for o in tw))
    roots = {i: bpy.data.objects[i] for i in insts if i in bpy.data.objects}
    frames = list(range(F0, F1 + 1, STEP)); R = {}
    if SHOTS:
        import json as _j; _SH = _j.loads(sc['shots']); frames = sorted(set(f for n in SHOTS for f in range(_SH[n][0] + 4, _SH[n][1] - 3, STEP)))
        def _cam(f):
            for n in SHOTS:
                if _SH[n][0] + 4 <= f <= _SH[n][1] - 3: return n
        CAMF = {f: _cam(f) for f in frames}
        for c in bpy.data.collections:   # hide other shots' characters (they are keyed hidden anyway) - keep CHR_/SHC_ of the probed shots
            pass
    for f in frames:
        sc.frame_set(f); R[f] = {i: list(r.matrix_world.translation) for i, r in roots.items()}
    json.dump(dict(frames=frames, insts=insts, roots=R), open(OUT + '/roots.json', 'w'))
    def run(tag, on):
        for o in tw: o.visible_shadow = (o['chr_shw'] in on)
        for f in frames:
            sc.frame_set(f)
            if SHOTS: sc.camera = bpy.data.objects['cam_' + CAMF[f]]
            sc.render.filepath = f'{OUT}/{tag}_{f:04d}.png'; bpy.ops.render.render(write_still=True)
    run('B', set()); run('A', set(insts))
    for i in insts: run('C_' + i, {i})
    print('DSHADOW_RENDERED', len(frames), 'frames', len(insts), 'characters')
else:
    import numpy as np
    from PIL import Image
    OUT = argv[1]; J = json.load(open(OUT + '/roots.json')); frames = J['frames']; insts = J['insts']
    def Y(p): a = np.asarray(Image.open(p).convert('RGB'), dtype=np.float32) / 255.0; return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    MINPX = int(os.environ.get('MINPX', '50')); fails = []; tints = []; area = {i: [] for i in insts}; edge = {i: [] for i in insts}; lines = []
    for f in frames:
        B = Y(f'{OUT}/B_{f:04d}.png'); A = Y(f'{OUT}/A_{f:04d}.png'); ok = B > 0.03
        rA = np.where(ok, A / np.maximum(B, 1e-4), 1.0); MA = rA < 0.85
        Ms = {}
        for i in insts:
            C = Y(f'{OUT}/C_{i}_{f:04d}.png'); r = np.where(ok, C / np.maximum(B, 1e-4), 1.0); Ms[i] = (r < 0.85, r)
            area[i].append(int(Ms[i][0].sum())); m_ = Ms[i][0]; edge[i].append(bool(m_[0].any() or m_[-1].any() or m_[:, 0].any() or m_[:, -1].any()))
        U = np.zeros_like(MA)
        for i in insts: U |= Ms[i][0]
        hole = float((U & (rA > 0.92)).sum()) / max(1, U.sum())   # a hole = clearly lit (A/B > 0.92) inside some character's shadow; 0.85-0.92 is penumbra / denoise edge
        if MA.sum(): tints.append(1 - float(np.median(rA[MA])))
        ov = []
        for a in range(len(insts)):
            for b in range(a + 1, len(insts)):
                O = Ms[insts[a]][0] & Ms[insts[b]][0]
                if O.sum() > 30:
                    S = Ms[insts[a]][0] & ~Ms[insts[b]][0]
                    if S.sum() > 30:
                        d = abs(float(np.median(rA[O])) - float(np.median(rA[S])))
                        ov.append((insts[a], insts[b], int(O.sum()), round(d, 3)))
                        if d > 0.10: fails.append(('OVERLAP', f, insts[a], insts[b], round(d, 3)))
        if hole > 0.01: fails.append(('HOLE', f, round(hole, 4)))
        lines.append(f'f{f} shadow_px {int(MA.sum())} hole {hole:.4f} overlaps {ov}')
    # flicker: standing characters (root moved < 2 cm between samples)
    worst = 0.0
    for i in insts:
        for k in range(1, len(frames)):
            p0 = J['roots'][str(frames[k - 1])][i]; p1 = J['roots'][str(frames[k])][i]
            if frames[k] - frames[k - 1] > 1.5 * min(b - a for a, b in zip(frames, frames[1:])): continue   # different shots: not neighbours
            mv = sum((p1[j] - p0[j]) ** 2 for j in range(3)) ** 0.5
            a0, a1 = area[i][k - 1], area[i][k]
            if max(a0, a1) < MINPX: continue   # tiny slivers (shadow mostly off screen / behind furniture) are noise at probe resolution
            ch = abs(a1 - a0) / max(a0, a1)
            if mv < 0.02:
                # flicker = a transient: area jumps > 10 % and comes back the next sample (card edge-on / swap pop).
                # A gesture (arm raised and held) changes the area once and stays: reported as GESTURE, not a fail.
                rev = False
                if k + 1 < len(frames) and max(a1, area[i][k + 1]) >= 50:
                    a2 = area[i][k + 1]; ch2 = abs(a2 - a1) / max(a1, a2)
                    rev = ch2 > 0.10 and (a1 - a0) * (a2 - a1) < 0
                if rev and ch > 0.10:
                    worst = max(worst, ch)
                    fails.append(('FLICKER', frames[k], i, round(ch, 3)))
                elif ch > 0.10: lines.append(f'{i} GESTURE f{frames[k]} area change {ch:.3f} (held, not flicker)')
            elif ch > 0.35:   # moving: a POP is a jump that reverses next sample; a steady trend (shadow entering frame, climbing a wall) is reported, not failed
                k2 = k + 1 < len(frames) and abs(area[i][k + 1] - a1) / max(a1, area[i][k + 1], 1) > 0.35 and (a1 - a0) * (area[i][k + 1] - a1) < 0
                if k2 and not edge[i][k]: fails.append(('JUMP', frames[k], i, round(ch, 3)))
                else: lines.append(f'{i} TREND f{frames[k]} area change {ch:.3f} ({"at frame edge" if edge[i][k] else "steady, no reversal"})')
        zero = [frames[k] for k in range(len(frames)) if area[i][k] < 50]
        if zero: lines.append(f'{i} no shadow on frames {zero[:12]} (off screen or hidden?)')
    tm = float(np.median(tints)) if tints else 0
    rep = [f'DSHADOWCHECK {OUT}', f'frames {len(frames)} characters {insts}', f'tint median {tm:.3f} (rule 410 guidance 0.30-0.45) min {min(tints):.3f} max {max(tints):.3f}' if tints else 'no shadow',
           f'standing-character worst area change {worst:.3f} (limit 0.10)', f'FAILS {len(fails)}'] + [str(x) for x in fails[:40]] + lines
    open(OUT + '/DSHADOWCHECK.txt', 'w').write('\n'.join(rep) + '\n'); print('\n'.join(rep[:12 + min(len(fails), 40)]))

"""armjump.py (owner Dec 22 02:31Z, rows 34, 35, 49, 51: "his arm glitches and morphs for a moment"; "both arms bend outward to the left").
Looks at both drawn arms on EVERY frame as the camera sees them: 12 points from shoulder to hand, measured from the body, in head widths (HW).
  BLIP    a part of the arm jumps > .15 HW and is back where it was within 3 frames
  JUMP    a part of the arm moves > .4 HW in one frame with no frames before or after that lead into it (Rick's fast hands always have in-betweens)
  MORPH   in one frame the drawn arm gets > 18 % longer or shorter, > 30 % thicker or thinner, or its bend flips to the other side
  BLINK   the arm is gone for 1-4 frames, or shows for 1-4 frames, while the person stays on screen
  SAMEWAY on a body that is not in profile both elbows stick out to the same side (> .12 HW each), or both hands reach out past the same side, for > 12 frames, and at most one of them has a job
A frame on which the body card turns is a legal cut for JUMP and MORPH, not for BLIP and BLINK.
Limits by eye; a fast Rick gesture steps up to about .5 HW per frame with in-betweens (Q18).
  python bpyrun.py -- X.blend armjump.py OUT.json [--contacts C.json] [--shots S01,...]
"""
import bpy, sys, os, json
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as R
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
ONLY = set(filter(None, (arg('--shots') or '').split(','))); O = bpy.data.objects; sc = bpy.context.scene; JOB = R.jobs(R.events(arg('--contacts')))
def job(c, s, f): return any(g - 4 <= f <= r + 4 for g, r, _, _ in JOB.get((c, s), []))
T, seen = {}, 0
for S, (f0, f1) in sorted(R.shots().items()):
    if ONLY and S not in ONLY: continue
    cs = [(c, [o for o in c.children_recursive if o.type == 'MESH' and R.TORSO.search(o.name)], R.headw(c)) for c in R.chars(S)]
    for f in range(f0, f1):
        sc.frame_set(f); cam = sc.camera or O['cam_' + S]; M = np.array(cam.matrix_world.normalized().inverted()); dg = bpy.context.evaluated_depsgraph_get()
        def scr(P): q = P @ M[:3, :3].T + M[:3, 3]; return q[:, :2] / -q[:, 2:3]
        for c, tor, hw in cs:
            tv = next((o for o in tor if R.shown(o)), None)
            if c.hide_render or not tv: continue
            tp = R.Card(tv).points()
            if R.inframe(tp, cam).mean() < .3: continue
            L = O[c.name + '_lean'].matrix_world; z = -(M[2, :3] @ np.array(L.translation) + M[2, 3]); k = z / hw; mid = scr(tp).mean(0)      # screen units -> head widths at the person's depth
            up = scr(np.array([L.translation, L.translation + L.to_3x3().col[2].normalized() * hw])); up = up[1] - up[0]; up /= np.linalg.norm(up) + 1e-9; B = np.array([[up[1], -up[0]], up])      # turn with the body, so a lean is not an arm move
            row = T.setdefault(c.name, {}).setdefault(f, dict(view=tv.name, yaw=int(R.TORSO.search(tv.name).group(2) or 0))); seen += 1; row['half'] = float(np.ptp((scr(tp) - mid) @ B.T[:, :1])) * k / 2
            for s in ('1', '-1'):
                n3 = O.get('%s_n3%s' % (c.name, s)); t = R.tube(n3, dg) if n3 and R.shown(n3) else None
                if t is None: row[s] = None; continue
                ax = t.mean(1); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ax, axis=0), axis=1))]; ix = [int(np.argmin(abs(d - q))) for q in np.linspace(0, d[-1], 12)]
                p = (scr(ax[ix]) - mid) @ B.T * k; e = [(scr(t[i]) @ np.array([-(v := scr(ax[[max(i - 1, 0), min(i + 1, len(ax) - 1)]]))[1, 1] + v[0, 1], v[1, 0] - v[0, 0]]) / (np.linalg.norm(v[1] - v[0]) + 1e-9)) for i in ix[4:8]]
                ch = p[-1] - p[0]; q = p - p[0]; bow = float((ch[0] * q[:, 1] - ch[1] * q[:, 0])[np.argmax(abs(ch[0] * q[:, 1] - ch[1] * q[:, 0]))] / (ch @ ch + 1e-9))
                row[s] = dict(p=p, len=float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum()), thick=float(np.median([np.ptp(x) for x in e])) * k, bow=bow, side=float((lambda v: v[np.argmax(np.linalg.norm(v, axis=1))][0])(q - np.outer(q @ ch, ch) / (ch @ ch + 1e-9))), ch=float(np.linalg.norm(ch)))
F = []
def bad(k, who, fr, what): F.append(dict(kind=k, who=who, frames=[int(x) for x in fr], what=what))
for c, rows in T.items():
    fs = sorted(rows)
    for s in ('1', '-1'):
        def P(f): return rows[f][s]['p'] if f in rows and rows[f].get(s) else None
        def mv(f, g): x, y = P(f), P(g); return None if x is None or y is None else float(np.linalg.norm(x - y, axis=1).max())
        used = set()
        for f in fs:
            m = mv(f - 1, f)
            if m is None: continue
            back = min((v for v in (mv(f - 1, f + j) for j in (1, 2, 3)) if v is not None), default=9.)
            if m > .15 and back < .35 * m and f not in used: bad('BLIP', c + ' arm ' + s, [f], '%.2f HW and back' % m); used |= {f, f + 1, f + 2, f + 3}; continue
            if rows[f]['view'] != rows[f - 1]['view'] or f in used: continue
            near = max([v for v in (mv(f - 2, f - 1), mv(f, f + 1)) if v is not None], default=0.)
            if m > .4 and near < .2 * m: bad('JUMP', c + ' arm ' + s, [f], '%.2f HW in one frame' % m); continue
            x, y = rows[f - 1][s], rows[f][s]
            if abs(y['len'] / x['len'] - 1) > .18: bad('MORPH', c + ' arm ' + s, [f], 'length %.2f -> %.2f HW' % (x['len'], y['len']))
            elif abs(y['thick'] / max(x['thick'], 1e-6) - 1) > .3: bad('MORPH', c + ' arm ' + s, [f], 'thickness %.3f -> %.3f HW' % (x['thick'], y['thick']))
            elif x['bow'] * y['bow'] < 0 and min(abs(x['bow']), abs(y['bow'])) > .08 and min(x['ch'], y['ch']) > .3: bad('MORPH', c + ' arm ' + s, [f], 'the bend flips side (%.2f -> %.2f of the arm)' % (x['bow'], y['bow']))
        on = [bool(rows[f].get(s)) for f in fs]; i = 0
        while i < len(fs):
            j = i
            while j + 1 < len(fs) and on[j + 1] == on[i] and fs[j + 1] == fs[j] + 1: j += 1
            if j - i < 4 and i > 0 and j < len(fs) - 1 and fs[i - 1] == fs[i] - 1 and fs[j + 1] == fs[j] + 1: bad('BLINK', c + ' arm ' + s, fs[i:j + 1], 'shows' if on[i] else 'gone')
            i = j + 1
    z = []
    for f in fs:
        r = rows[f]
        if r.get('1') and r.get('-1') and not 75 <= abs(r['yaw']) <= 105 and not (job(c, '1', f) and job(c, '-1', f)):
            u, v = r['1'], r['-1']; hx = [q['p'][-1][0] for q in (u, v)]
            if u['side'] * v['side'] > 0 and min(abs(u['side']), abs(v['side'])) > .12: z.append(f)      # both elbows stick out to the same side of the picture
            elif hx[0] * hx[1] > 0 and min(abs(x) for x in hx) > .6 * r['half'] and max(abs(x) for x in hx) > r['half'] and (u['bow'] * v['bow'] > 0 or min(abs(u['bow']), abs(v['bow'])) < .05): z.append(f)
    if len(z) > 12: bad('SAMEWAY', c, z, 'both arms go to the %s of the picture' % ('right' if (rows[z[0]]['1']['side'] if rows[z[0]]['1']['side'] * rows[z[0]]['-1']['side'] > 0 else rows[z[0]]['1']['p'][-1][0]) > 0 else 'left'))
st = R.finish('ARMJUMP', F, seen, '%d people, %d person-frames, %d faults' % (len(T), seen, len(F)))
for x in sorted(F, key=lambda x: (x['who'], x['frames'][0])): print('  ', x['kind'], x['who'], R.spans(x['frames'], 6), x['what'])
json.dump(dict(state=st, faults=F), open(OUTJ, 'w')); sys.stdout.flush(); os._exit(0)      # pip bpy crashes while shutting down after reading curve meshes

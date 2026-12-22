"""stiffhop.py: X.blend OUT.json : owner, Dec 22 21:31Z: "people on the line are jumping around awkwardly. No walking or bent legs in the jumping movement".
While a person is drawn on STANDING legs (one stiff picture) the body may not change place or leave the ground: fails when the feet slide > .025 m in one frame or > .06 m over one stay, or rise > .02 m."""
import bpy, sys, re, json
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; R = range(sc.frame_start, sc.frame_end + 1); bad = []
def vis(o):
    c = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'); return {f for f in R if not (c.evaluate(f) > .5 if c else o.hide_render)}
S = {}
for r in [o for o in O if o.get('chr') == o.name]:
    for o in O:
        if re.fullmatch(re.escape(r.name) + r'_body_blegs(_st\d+)?', o.name):
            for f in vis(o): S.setdefault(r.name, {})[f] = o.name
P = {}
for f in R:
    if any(f in v for v in S.values()):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for n, v in S.items():
            if f in v:
                o = O[v[f]].evaluated_get(dg); W = [o.matrix_world @ x.co for x in o.data.vertices]; lo = sorted(W, key=lambda p: p.z)[:2]; P[n, f] = (sum((p.x for p in lo)) / 2, sum((p.y for p in lo)) / 2, lo[0].z)
for n, v in S.items():
    runs = []; [runs[-1].append(f) if runs and f == runs[-1][-1] + 1 else runs.append([f]) for f in sorted(v)]
    for q in runs:
        p = [P[n, f] for f in q]; d = lambda a, b: ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5
        st = max([d(a, b) for a, b in zip(p, p[1:])] or [0]); tot = max(d(a, p[0]) for a in p); up = max(a[2] for a in p) - min(a[2] for a in p)
        k = max(range(len(p) - 1), key=lambda i: d(p[i], p[i + 1])) if len(p) > 1 else 0; F = st > .025 or tot > .06 or up > .02; print('%s %s f%d-%d step %.3f (f%d) total %.3f rise %.3f' % ('STIFFHOP' if F else 'still   ', n, q[0], q[-1], st, q[k], tot, up))
        if F: bad.append([n, q[0], q[-1], round(st, 3), round(tot, 3), round(up, 3)])
json.dump(bad, open(A[0], 'w')); print('STIFFHOP', 'FAIL' if bad else 'OK', len(bad), 'stays of', sum(1 for _ in S), 'people')

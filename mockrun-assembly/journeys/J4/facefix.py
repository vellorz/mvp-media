# facefix.py (J4): set which face card a character shows, on a finished blend (no rebuild).
# bpyrun.py -- X.blend facefix.py OUT.blend NAME:F0:F1 face@f,face@f,...   (other cards of that character are hidden inside F0..F1, F1 exclusive)
import bpy, sys, re
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
sc = bpy.context.scene; n, F0, F1 = a[1].split(':'); F0, F1 = int(F0), int(F1)
seq = sorted((int(x.split('@')[1]), x.split('@')[0]) for x in a[2].split(','))
cards = {}
for o in sc.objects:
    m = re.match(re.escape(n) + r'_d_([\w+~]+?)(\.\d+)?$', o.name)
    if m: cards.setdefault(m.group(1), []).append(o)
def curve(o):
    ad = o.animation_data
    return next((c for c in ad.action.fcurves if c.data_path == 'hide_render'), None) if ad and ad.action else None
use = {}
for k in {k for _, k in seq}:
    assert k in cards, ('no card', k, sorted(cards))
    use[k] = next((o for o in cards[k] if curve(o)), cards[k][0])   # the copy the builder animates
run = [(f, seq[i + 1][0] if i + 1 < len(seq) else F1, k) for i, (f, k) in enumerate(seq)]
for k, L in cards.items():
    for o in L:
        c = curve(o); before = bool(round(c.evaluate(F0 - 1))) if c else o.hide_render; after = bool(round(c.evaluate(F1))) if c else o.hide_render
        mine = [(x, y) for x, y, kk in run if use.get(kk) is o]
        if not c and not mine: continue
        if c:
            for p in sorted([p for p in c.keyframe_points if F0 - 1 <= p.co.x <= F1], key=lambda p: -p.co.x): c.keyframe_points.remove(p)
        ks = {F0 - 1: before, F0: True}
        for x, y in mine:
            ks[x] = False
            if y < F1: ks.setdefault(y, True)
        ks[F1] = after
        for f in sorted(ks): o.hide_render = ks[f]; o.keyframe_insert('hide_render', frame=f)
        for p in curve(o).keyframe_points: p.interpolation = 'CONSTANT'
bad = 0
for f in range(F0, F1):
    vis = [o.name for L in cards.values() for o in L if (not round(curve(o).evaluate(f)) if curve(o) else not o.hide_render)]
    if len(vis) != 1: bad += 1; print('FACEFIX_BAD', f, vis)
print('FACEFIX', n, seq, 'frames without exactly one face:', bad)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0])

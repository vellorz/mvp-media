"""contactprep.py (track M): first step of limbfix.sh. A "hold" on a prop that does NOT hang on the hand (a key that turns in its own lock, a tray with its own keys) gets
"world": true, so every later step keeps the hand on the prop instead of moving it as if the prop would follow (S23 key turn, Dec 22: the hand slid off the key).
  python bpyrun.py -- X.blend contactprep.py CONTACTS.json OUT_CONTACTS.json"""
import bpy, sys, json
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; ev = json.load(open(a[0])); L = ev.get('events', ev) if isinstance(ev, dict) else ev; n = []
def rides(p, h):
    k = 0
    while p and k < 6:
        if p == h or any(c.type in ('CHILD_OF', 'COPY_LOCATION', 'COPY_TRANSFORMS') and c.target and (c.target == h or h in c.target.children_recursive or c.target in h.children_recursive) for c in p.constraints): return True
        p = p.parent; k += 1
    return False
for e in L:
    p, h = O.get(e.get('prop') or ''), O.get('%s_%s' % (e.get('char'), e.get('hand')))
    if e.get('kind') == 'hold' and p and h and not e.get('into') and not e.get('world') and not rides(p, h): e['world'] = True; n.append(e['prop'])
json.dump(ev, open(a[1], 'w'), indent=1); print('CONTACTPREP OK', len(n), 'holds on props with their own motion', sorted(set(n)))

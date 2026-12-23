"""planneeds.py -- OUT.json TABLE.json : every action has the clothes, props and marks it needs, and they stay the same from shot to shot (issue rows 62 and 65; owner Dec 22 19:13Z:
"He mimes rolling up sleeves but has none", "When a character does something, the details should be there to support it").
TABLE.json = {"rows": [{"shot": "S10", "f0": 749, "f1": 767, "kind": "need" | "wear" | "detail", "what": "sleeves he rolls up", "has": "monk.*sleeve", "not": "regex", "who": "monk"}, ...]}
  has / not   a regular expression searched in the names of shown objects (under the person "who", when given), and in the names of the pictures painted on them
  MISSING  nothing that matches "has" is in the picture on at least half of the row's frames          LEFTOVER  something that matches "not" is still in the picture
            (a row with "who" counts only the frames on which that person's body is in the picture)
  NODETAIL a shot of this blend has no row of kind "detail" with a "has" (the one new supporting detail each shot must get)
A builder names his detail in the blend itself: scene property details = [{"shot", "what", "has", "f0", "f1"}]; that counts like a table row and replaces the table's own.
Each video has its own table: scene property gate_needs (the table as text) wins over the file named on the command line (needs_lisbon.json for the monk video).
It proves the thing is THERE; whether it is good or funny needs eyes. Result line: PLANNEEDS OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; J = [x for x in a if x.endswith('.json')]; out = J[0]; sc = bpy.context.scene; t = sc.get('gate_needs'); T = json.loads(t) if isinstance(t, str) else json.load(open(J[1])) if len(J) > 1 else {}
    f0, f1 = sc.frame_start, sc.frame_end; mine = [r for r in T.get('rows', []) if r['f0'] <= f1 and r['f1'] >= f0]; d = sc.get('details'); d = json.loads(d) if isinstance(d, str) else []; own = {x['shot'] for x in d if x.get('has')}
    rows = [r for r in mine if not (r['kind'] == 'detail' and r['shot'] in own)] + [dict(x, kind='detail') for x in d if x.get('has')]; OB = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and '_SHW' not in o.name]
    def names(o): return [o.name] + [n.image.name for s in o.material_slots if s.material and s.material.use_nodes for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]
    N = {o.name: names(o) for o in OB}; kinds = {o.name: str(o.get('kind', '')) for o in bpy.data.objects if o.type == 'EMPTY'}
    def of(o, who):
        if not who or re.search(who, o.name, re.I): return True
        p = o.parent
        while p:
            if re.search(who, p.name, re.I) or re.search(who, kinds.get(p.name, ''), re.I): return True
            p = p.parent
        return False
    C = [{k: [o for o in OB if of(o, r.get('who')) and any(re.search(r[k], x, re.I) for x in N[o.name])] for k in ('has', 'not') if r.get(k)} for r in rows]; see = [dict(has=0, n=0, left=[]) for _ in rows]; bad = []
    def inpic(o, cam): return rr.shown(o) and bool(rr.inframe(np.array([list(o.matrix_world @ Vector(c)) for c in o.bound_box] + [list(o.matrix_world @ (sum((Vector(c) for c in o.bound_box), Vector()) / 8))]), cam).any())
    heads = [o for o in OB if o.type == 'MESH' and rr.TORSO.search(o.name)]
    for f in range(f0, f1 + 1, 3):
        if not any(r['f0'] <= f <= r['f1'] for r in rows): continue
        sc.frame_set(f); cam = sc.camera; here = [o for o in heads if rr.shown(o) and rr.inframe(rr.Card(o).points(5), cam).any()]
        for r, c, s in zip(rows, C, see):
            if r['f0'] <= f <= r['f1'] and (not r.get('who') or any(of(o, r['who']) for o in here)):
                s['n'] += 1; s['has'] += any(inpic(o, cam) for o in c.get('has', []))
                if 'not' in c: s['left'] += [(f, o.name) for o in c['not'] if inpic(o, cam)][:1]
    for r, s in zip(rows, see):
        if not s['n']: continue
        if r.get('has') and s['has'] < s['n'] * float(r.get('share', .5)): bad.append(('MISSING', r['shot'], r['kind'], r['what'], 'seen on %d of %d frames, looked for /%s/' % (s['has'], s['n'], r['has'])))
        if len(s['left']) > 1: bad.append(('LEFTOVER', r['shot'], r['kind'], r['what'], '%s f%d-%d' % (s['left'][0][1], s['left'][0][0], s['left'][-1][0])))
    for sh in sorted({r['shot'] for r in mine if r['kind'] == 'detail' and not r.get('has')} - own): bad.append(('NODETAIL', sh, 'detail', next(r['what'] for r in mine if r['shot'] == sh and r['kind'] == 'detail'), 'not named: write it into scene property details'))
    for b in bad: print('  ', *b[:3], '|', b[3], '|', b[4])
    st = rr.finish('PLANNEEDS', bad, len(rows), '%d rows tested, %d faults' % (len(rows), len(bad))); json.dump(dict(state=st, faults=bad), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()

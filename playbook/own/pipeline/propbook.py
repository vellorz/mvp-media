"""propbook.py : the catalogue of our own props and set pieces, and the check that a new video doesn't look like an earlier one.
Owner, Dec 23: "Do never preserve the same props simply because it's easier and costs less tokens ... that makes our videos look redundant." Reuse needs a reason from the story.
  propbook.py list [WORD]                          what we have, and in which videos it was seen
  propbook.py check VIDEO PROPS.tsv BLEND...       before the sample: every prop or set piece already seen in an earlier video needs its line in PROPS.tsv
  propbook.py add VIDEO BLEND...                   when the owner has approved the film: puts its pieces in CATALOG.json
PROPS.tsv, tab separated, one line per prop or set piece:  name in the scene file <TAB> new|reuse <TAB> what makes it funny or right here <TAB> reuse only: why THIS STORY needs the same one
Shapes are compared, not names or colours: a repainted or resized copy still counts. People, ground, sky and light don't count; grass, trees and clouds are counted apart (NATURE).
FAIL: the same piece in three or more settings of this film without a reuse line; a seen shape without a reuse line; a reason about ease, time or cost; more than a third of the pieces reused (our limit, not measured on Rick); a new video with no line marked new."""
import collections, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(H, 'CATALOG.json')
CHEAP = re.compile(r'\b(easi\w*|easy|cheap\w*|fast\w*|quick\w*|sav(e|es|ing)|tokens?|time|already (have|built|there|made)|effort|cost\w*|convenien\w*|reusable)\b', re.I)
NATURE = re.compile(r'tree|trunk|clump|bush|grass|leaf|leaves|cloud|puff|moss|flower|foliage|hedge|rock|stone_|pebble', re.I)
SKIP = re.compile(r'^(gr|land|ground|sky|sun|hill|fx|cam|shadow|contact|SM_|SH)', re.I); base = lambda n: re.sub(r'(\.\d{3})+$', '', n)
def shape(me, dims):
    d = sorted(dims); m = d[2] or 1; return (len(me.vertices), len(me.polygons), round(d[0] / m * 12), round(d[1] / m * 12))
def scan(path):
    """{piece name: {shape: count}} of one scene file, a piece = everything under one top object"""
    import bpy
    bpy.ops.wm.open_mainfile(filepath=path); G = collections.defaultdict(collections.Counter)
    person = lambda o: re.search(r'_(lean|hp|hr[+-]1|SH[bh]|btop|hand|hat\d|leg|foot|arm)|~', o.name) or any(m and m.name.startswith('RKC') for m in (o.data.materials if o.type == 'MESH' else []))
    P = {o.name for o in bpy.data.objects if person(o)}
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.hide_render: continue
        c = [o]
        while c[-1].parent: c.append(c[-1].parent)
        if any(x.name in P for x in c) or SKIP.match(base(c[-1].name)): continue
        if max(o.dimensions) > 45: continue      # ground, sky and far walls
        G[c[-1].name][shape(o.data, o.dimensions)] += 1
    return {n: s for n, s in G.items() if sum(k[0] * v for k, v in s.items()) >= 30}
SEEN = {}      # shape -> scene files it stands in
def pieces(blends):
    """one entry per different piece in the whole video"""
    out = {}
    for b in blends:
        for n, s in scan(b).items():
            k = tuple(sorted(s.items())); SEEN.setdefault(k, set()).add(os.path.abspath(b)); out.setdefault(k, (base(n), os.path.basename(b)))
    return {k: v for k, v in out.items()}
def same(a, b):
    """share of parts two pieces have in common"""
    A, B = collections.Counter(dict(a)), collections.Counter(dict(b)); return sum((A & B).values()) / max(sum(A.values()), sum(B.values()))
def main():
    C = json.load(open(J)) if os.path.exists(J) else []; T = lambda e: tuple((tuple(k), v) for k, v in e['shape'])
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == 'list':
        for e in C:
            if not a or a[0].lower() in e['name'].lower(): print(e['name'], '|', ', '.join(e['videos']), '|', e.get('note', ''))
        return 0
    if cmd == 'add':
        n = 0
        for k, (name, bl) in pieces(a[1:]).items():
            e = next((e for e in C if same(k, T(e)) >= .8), None)
            if e: e['videos'] = sorted(set(e['videos']) | {a[0]})
            else: C.append(dict(name=name, videos=[a[0]], file=bl, shape=k)); n += 1
        json.dump(C, open(J, 'w')); print(f'{n} new pieces from {a[0]}, {len(C)} in the catalogue'); return 0
    video, tsv, blends = a[0], a[1], a[2:]; rows = {}; bad = []
    for l in open(tsv, encoding='utf-8'):
        c = [x.strip() for x in l.rstrip('\n').split('\t')]
        if len(c) >= 3 and c[1] in ('new', 'reuse'): rows[c[0]] = c + [''] * (4 - len(c))
    if not C: print('PROPBOOK NOT RUN no catalogue'); return 1
    P = pieces(blends); seen = nat = n = 0
    if not P: print('PROPBOOK NOT RUN no props found in', *blends); return 1
    done = set()
    for k, (name, bl) in sorted(P.items(), key=lambda q: q[1]):
        if NATURE.search(name): nat += 1; continue
        n += 1; e = max(C, key=lambda e: same(k, T(e)) if set(e['videos']) - {video} else 0); old = set(e['videos']) - {video}
        if not old or same(k, T(e)) < .8: continue
        seen += 1; r = rows.get(name)
        if name in done: continue
        done.add(name); w = f'{name} in {bl} = "{e["name"]}" from {", ".join(sorted(old))}'
        if not r or r[1] != 'reuse': bad.append(w + ': no reuse line in ' + os.path.basename(tsv))
        elif len(r[3].split()) < 6: bad.append(w + ': no reason from the story')
        elif CHEAP.search(r[3]): bad.append(w + f': "{r[3]}" is ease or cost, not the story')
    # the same thing standing in room after room of ONE film (Lisbon: the same jars and sugar cones in nearly every room, 1830s and today)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); import release; led = release.load() if os.path.exists('RELEASE.json') else {}; where = {}
    for n_, q in led.get('places', {}).items():
        for s in q['scenes']: where[led['scenes'].get(s, {}).get('blend')] = n_
    if not where: print('NOTE no settings in RELEASE.json here: the same prop in several rooms was not compared')
    twice = set()
    for k, (name, bl) in P.items():
        R = {where[f] for f in SEEN[k] if f in where}; r = rows.get(name)
        if len(R) < 3 or NATURE.search(name) or name in twice: continue
        twice.add(name)
        if not r or r[1] != 'reuse' or len(r[3].split()) < 6 or CHEAP.search(r[3]): bad.append(f'{name} stands in {len(R)} settings of this film ({", ".join(sorted(R))}): give each its own, or a reuse line with the reason from the story')
    for r in rows.values():
        if len(r[2].split()) < 3: bad.append(f'{r[0]}: what makes it funny or right here is missing')
    if not any(r[1] == 'new' for r in rows.values()): bad.append('nothing in this video is new')
    if n and seen / n > 1 / 3: bad.append(f'{seen} of {n} pieces come from earlier videos, at most a third')
    print(f'{n} pieces, {seen} seen in earlier videos, {nat} plants and clouds apart')
    for b in bad: print('PROPBOOK FAIL', b)
    print('PROPBOOK', f'FAIL {len(bad)}' if bad else 'OK'); return int(bool(bad))
if __name__ == '__main__': r = main(); sys.stdout.flush(); os._exit(r)

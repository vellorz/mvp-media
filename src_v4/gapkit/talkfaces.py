"""Rule 575 talk mouths that keep the expression (gap audit Dec 6, cloud rig test).
Our old talkA-D drawings are whole faces with their own eyes and flat brows, so every talk run swapped the speaker's eyes and
brows (Rick: eyes and brows stay still while the mouth talks). This makes, per expression E, five open-mouth sizes E_t1..E_t5
that reuse E's own traced eyes, brows, hair and facial hair and only replace the mouth. Level 0 is E itself.
Run on the build machine after cast.py (python3, PIL):
    python3 talkfaces.py <kind> <expr1,expr2,...>          (all angle variants of each expression)
Writes /root/cc/tex/<kind>_h_<E>_t<l>[@ang].png. lib_faces_patch.apply() finds them and lipsync uses them automatically."""
import sys, os, copy
SRC = os.environ.get('CCSRC', '/root/cc/src'); sys.path.insert(0, SRC)
LEVELS = (0.22, 0.40, 0.58, 0.78, 1.0)   # share of the widest opening per level (Rick 04 f390-421: height 7..17 px at one width)
OPEN_MAX = 104   # px on the 1024 head texture (~0.13 of the ~800 px head disc; Rick's widest talk opening ~14 % of head width)
INNER = (122, 34, 46)                      # mouth interior (dark red, like the existing open mouths)

def _cast():
    src = open(os.path.join(SRC, 'cast.py')).read()
    i = src.index("if __name__=='__main__':"); g = {'__name__': 'cast', '__file__': os.path.join(SRC, 'cast.py')}
    cwd = os.getcwd(); os.chdir(SRC)
    try: exec(src[:i], g)
    finally: os.chdir(cwd)
    return g

def _ellipse_pts(cx, top, w, h, n=28):
    import math
    pts = []
    for i in range(n + 1):   # flat-ish upper lip, round lower jaw (D shape)
        a = math.pi * i / n; pts.append([cx - w / 2 * math.cos(a), top + h * math.sin(a)])
    for i in range(1, n):
        a = math.pi * i / n; pts.append([cx + w / 2 * math.cos(a), top - 0.10 * h * math.sin(a)])
    return pts

def talk_trace(G, tr, level):
    mo = G['_classify'](tr)[2]
    if not mo: return None
    # Dec 6 (Reykjavik test): on smug, _classify finds one eye and counts the low right pupil (y 674) as mouth. The mouth is
    # the lowest cluster: keep only candidates whose centre is within 50 px of the lowest candidate's centre.
    cy = {id(p): sum(q[1] for q in p['pts']) / len(p['pts']) for p in mo}; low = max(cy.values())
    mo = [p for p in mo if cy[id(p)] > low - 50]
    xs = [q[0] for p in mo for q in p['pts']]; ys = [q[1] for p in mo for q in p['pts']]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w = max(92.0, min(160.0, (x1 - x0) * 0.85)); lo = [q[0] for p in mo for q in p['pts'] if q[1] >= (y0 + y1) / 2]; cx = sum(lo) / len(lo) if lo else (x0 + x1) / 2; top = (y0 + y1) / 2 - 4
    h = OPEN_MAX * LEVELS[level - 1]; ink = max(9.0, w * 0.10)
    mid = set(id(p) for p in mo)
    keep = [p for p in tr['polys'] if id(p) not in mid]
    outer = dict(fill='K', z=2, pts=_ellipse_pts(cx, top - ink * 0.5, w + ink, h + ink))
    inner = dict(fill=list(INNER), z=3, pts=_ellipse_pts(cx, top, w - ink, max(2.0, h - ink * 0.6)))
    t = dict(tr, polys=keep + [outer, inner]); t['src'] = str(tr.get('src', '')) + f' | talk level {level} (gap-audit talkfaces.py)'
    return t

def make(kind, exprs, levels=5, out=None):
    G = _cast(); T = G['TRACES']; C = G['C']; c = C[kind]; out = out or G['T']; made = []
    for E in exprs:
        for base in [E, E + '_3q']:
            if base not in T: continue
            for l in range(1, levels + 1):
                nt = talk_trace(G, T[base], l)
                if nt is None: continue
                T[(E + f'_t{l}') + ('_3q' if base.endswith('_3q') else '')] = nt
        for fk in [k for k in list(c['faces']) if k.split('@')[0] == E]:
            ang = fk[len(E):]
            for l in range(1, levels + 1):
                nk = f'{E}_t{l}{ang}'
                if E + f'_t{l}' not in T: continue
                c['faces'][nk] = c['faces'][fk]
                G['head'](kind, nk).save(f'{out}{kind}_h_{nk}.png'); made.append(nk)
    print('TALKFACES', kind, len(made)); return made

if __name__ == '__main__':
    make(sys.argv[1], sys.argv[2].split(','))

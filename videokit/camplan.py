"""camplan.py: turns a kit's cams.py (ORBIT, EXTRA, JOINS) into the settings the camera reads (rig.Cam.CFG).
A join is one row [part A, part B, kind A, kind B, frames, strength]. kind 'mid' on both sides = one flight in one set: both parts meet at the view half way, at full speed, so the cut is not seen.
The half-way view comes from camdump/ (first and last planned view of each part, written by every run); so run every part once before the flights are right.
kind 'in' / 'out' / 'up' / 'down' / 'left' / 'right' = the camera is already leaving towards the next place and arrives from the same direction."""
import json, os


def view(n, P, k):
    a, b = P[n]; p = 'camdump/%d_%d.json' % (a, b)
    return json.load(open(p))[k] if os.path.exists(p) else None


def table(ORBIT, EXTRA, JOINS):
    H = os.getcwd(); P = json.load(open('parts.json')); C = {n: dict(EXTRA.get(n, {})) for n in P}
    for n, o in ORBIT.items(): C[n]['orbit'] = o
    for A, B, ka, kb, n, k in JOINS:
        if ka == 'mid':
            u, v = view(A, P, 'last'), view(B, P, 'first')
            if not u or not v: continue
            off = k if isinstance(k, (list, tuple)) else (0, 0, 0)      # B's set stands at A's set + off
            m = lambda i: [(p + q + o) / 2 for p, q, o in zip(u[i], v[i], off)]; e, l, z = m(0), m(1), (u[2] + v[2]) / 2
            C[A]['leave'] = (n, (e, l, z), 2); C[B]['enter'] = (n, ([p - q for p, q in zip(e, off)], [p - q for p, q in zip(l, off)], z), 2)
        else:      # strength: one number for both sides, or (leaving, arriving)
            k0, k1 = k if isinstance(k, (list, tuple)) else (k, k)
            if ka: C[A]['leave'] = (n, ka, k0)
            if kb: C[B]['enter'] = (n, kb, k1)
    return C


def plan(JOINS, PLACE):
    """rows for linkcheck.py"""
    P = json.load(open('parts.json')); return [dict(f=P[r[1]][0], link='travel' if r[2] == 'mid' or PLACE.get(r[0]) == PLACE.get(r[1]) else 'through:' + r[2] if r[2] in ('in', 'out') else 'travel', frames=2 * r[4]) for r in JOINS]

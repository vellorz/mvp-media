"""flight.py - camera travel the way Rick flies it: from one view to the next through the real set, no cut (Q, Dec 23).

Measured on 83 travels in 7 Rick videos (rick_travel.json): 26 frames long (15 to 47), the picture moves about one picture width in all,
fastest near the middle (6 % of a width a frame, 14 % at most), and 9 of 10 go IN or OUT (subject x 2.8 bigger or x 0.32 smaller).
A sideways swing alone is rare (1 in 10). Before and after a travel the camera never stands dead still, it creeps on.

Works in every kit, needs only mathutils for the inputs. In videokit:

    from flight import fly
    cam = Cam()
    fly(cam, f0, f1, [
        View(0,   40, eye=(0,-6,1.4), look=(0,0,1.2), lens=28, creep=1.08),
        View(66, 120, eye=(3,5,1.5),  look=(3,9,1.1), lens=30, creep=1.05, via=[(1.2,-.4,2.3)]),     # over the railing, then down to the table
    ])

View(a, b): the view is held (creeping) on frames a..b; the frames between two views are the travel into the later one.
  via = points the lens passes on the way in (window middle, gap between two people, over a wall). Leave them out for a plain flight.
  creep = how much bigger the subject gets during the hold (1.08 = 8 % push in; below 1 = pull out).
Call fly() after the set is built and pass scene=bpy.context.scene: the speed is then measured on the real walls and props.
fly() raises if a travel is too short or too long for its size, too fast, or nearly only sideways; pass strict=False to get warnings.
hits(cam_path, scene) lists frames where the lens goes through a solid thing or something fills the lens (a window needs its glass hidden).
follow: `look` and `eye` may be functions f -> point, so the camera rides along with a thrown hook, a letter or a walking man."""
import math
from mathutils import Vector

SPEED_MAX, NMIN, NMAX, DRIFT = .145, 12, 60, .06


class View:
    def __init__(s, a, b, eye, look, lens=30, creep=1.06, via=(), roll=0):
        s.a, s.b, s.eye, s.look, s.lens, s.creep, s.via, s.roll = a, b, eye, look, lens, creep, [Vector(p) for p in via], roll
    def at(s, f):
        g = lambda p: Vector(p(f) if callable(p) else p); e, l = g(s.eye), g(s.look); u = (f - s.a) / max(1, s.b - s.a)
        return l + (e - l) * s.creep ** -u, l, s.lens


def _basis(e, l):
    fw = (l - e).normalized(); rt = fw.cross(Vector((0, 0, 1)))
    rt = rt.normalized() if rt.length > 1e-4 else Vector((1, 0, 0)); return fw, rt, rt.cross(fw)


GRID = [(x, y) for x in (-.8, 0, .8) for y in (-.4, .2, .7)]


def depths(p, scene, dg, asp=9 / 16):
    """how far away the set really is at 9 points of the picture (needs the built set); None where the ray meets only sky"""
    e, l, z = p; fw, rt, up = _basis(e, l); hh = 18 / z; out = []
    for x, y in GRID:
        v = fw + rt * x * hh * asp + up * y * hh; ok, q, _, _, o, _ = scene.ray_cast(dg, e, v.normalized(), distance=200); out.append((q - e).dot(fw) if ok else 200.)
    return out


def shift(p, q, dep=None, asp=9 / 16):
    """how far the picture moves between two camera poses (eye, look, lens), rms of 9 points, in picture widths"""
    e, l, z = p; d = (l - e).length; fw, rt, up = _basis(e, l); hh = 18 / z; hw = hh * asp; e2, l2, z2 = q; F, R, U = _basis(e2, l2); H = 18 / z2; s = 0
    for i, (x, y) in enumerate(GRID):
        v = e + (fw + rt * x * hw + up * y * hh) * (dep[i] if dep else d) - e2; k = max(v.dot(F), .02)
        s += min(.36, ((v.dot(R) / k / (H * asp) - x) / 2) ** 2 + ((v.dot(U) / k / H - y) / 2 / asp) ** 2)
    return math.sqrt(s / 9)


def _spline(P, u):
    if len(P) == 2: return P[0].lerp(P[1], u)
    t = [0.]
    for a, b in zip(P, P[1:]): t.append(t[-1] + max(1e-4, (b - a).length) ** .5)
    x = u * t[-1]; i = max(j for j in range(len(P) - 1) if t[j] <= x + 1e-9); h = t[i + 1] - t[i]; w = (x - t[i]) / h
    m = lambda j: (P[j + 1] - P[j - 1]) / (t[j + 1] - t[j - 1]) if 0 < j < len(P) - 1 else (P[1] - P[0]) / (t[1] - t[0]) if j == 0 else (P[-1] - P[-2]) / (t[-1] - t[-2])
    return P[i] * (2 * w ** 3 - 3 * w * w + 1) + m(i) * h * (w ** 3 - 2 * w * w + w) + P[i + 1] * (3 * w * w - 2 * w ** 3) + m(i + 1) * h * (w ** 3 - w * w)


def travel(A, B, via, n, scene=None, N=240):
    """n+1 poses from pose A to pose B. The lens turns to the new subject in the first 60 % of the way and then flies at it; the path is
    sampled finely and timed so that the PICTURE speeds up and slows down like Rick's. With the built set as `scene` the real distances count."""
    ea, la, za = A; eb, lb, zb = B; E = [ea] + list(via) + [eb]; pose = []; da, db = _basis(ea, la)[0], _basis(eb, lb)[0]; dg = None
    if scene is not None:
        import bpy
        dg = bpy.context.evaluated_depsgraph_get()
    for i in range(N + 1):
        u = i / N; e = _spline(E, u); w = min(1, u / .6); w = w * w * (3 - 2 * w); s = u * u * (3 - 2 * u)
        to = lb - e; to = to.normalized() if to.length > .3 and to.dot(db) > 0 or not via and to.length > .3 else db      # already past it: keep the last direction
        t = max(0, (u - .85) / .15); to = to.lerp(db, t).normalized(); d = da.lerp(to, w)
        if d.length < .2: d = d + Vector((-da.y, da.x, 0)) * .5                                                          # turning right round: go by the side
        r = math.exp(math.log((la - ea).length) * (1 - s) + math.log((lb - eb).length) * s); pose.append((e, e + d.normalized() * r, math.exp(math.log(za) * (1 - s) + math.log(zb) * s)))
    dep = [depths(p, scene, dg) if dg and i % 4 == 0 else None for i, p in enumerate(pose)]; c = [0.]
    for i, (a, b) in enumerate(zip(pose, pose[1:])): c.append(c[-1] + shift(a, b, dep[i // 4 * 4]))
    v = [DRIFT + math.sin(math.pi * (k + .5) / n) for k in range(n)]; t = [0.]
    for x in v: t.append(t[-1] + x)
    out = []; j = 0; step = []
    for k in range(n + 1):
        w = t[k] / t[-1] * c[-1]
        while j < N - 1 and c[j + 1] < w: j += 1
        r = (w - c[j]) / max(1e-9, c[j + 1] - c[j]); a, b = pose[j], pose[j + 1]; r = min(1, max(0, r)); out.append((a[0].lerp(b[0], r), a[1].lerp(b[1], r), a[2] + (b[2] - a[2]) * r))
    return out, c[-1], max(v) / t[-1] * c[-1]


def suggest(S): return max(NMIN, min(NMAX, round(25.6 * S ** .72)))


def path(views, strict=True, scene=None):
    """{frame: (eye, look, lens)} and a report per travel"""
    P, rep = {}, []
    for i, v in enumerate(views):
        for f in range(v.a, v.b + 1): P[f] = v.at(f)
        if i:
            u = views[i - 1]; n = v.a - u.b; A, B = u.at(u.b), v.at(v.a); T, S, peak = travel(A, B, v.via, max(1, n), scene)
            for k in range(1, n): P[u.b + k] = T[k]
            da, db = (A[1] - A[0]).length / A[2], (B[1] - B[0]).length / B[2]; bad = []
            # how deep is it: the way along the line of sight against the way across it
            m = B[0] - A[0]; along = abs(m.dot(_basis(A[0], A[1])[0])) + abs(m.dot(_basis(B[0], B[1])[0])); across = 2 * m.length - along
            if n < NMIN: bad.append('too short: %d frames, Rick 15 to 47' % n)
            if n > NMAX: bad.append('too long: %d frames, Rick 15 to 47' % n)
            if peak > SPEED_MAX: bad.append('too fast: %.0f %% of the picture a frame, Rick 14 at most; give it %d frames' % (peak * 100, max(n + 1, round(n * peak / .11))))
            if along < .8 * across and .75 < db / da < 1.35: bad.append('only sideways: bring the lens nearer or farther, or give it a via point')
            r = dict(f0=u.b, f1=v.a, n=n, shift=round(S, 2), peak=round(peak, 3), metres=round(m.length, 2), suggested=suggest(S), faults=bad); rep.append(r)
            print('TRAVEL', r, flush=True)
            if bad and strict: raise ValueError('flight %d-%d: %s' % (u.b, v.a, '; '.join(bad)))
    return P, rep


def fly(cam, f0, f1, views, strict=True, scene=None):
    """put the flight on a videokit Cam as one shot with a key on every frame, so pos(f), Actor.bake and all checks read the real path"""
    P, rep = path(views, strict, scene); lo, hi = min(P), max(P); K = [(f,) + P[min(hi, max(lo, f))] for f in range(f0, f1 + 1)]
    cam.shot(f0, f1, [(f, tuple(e), tuple(l), z) for f, e, l, z in K]); cam.flight = P; return rep


def hits(P, scene=None, near=.12):
    """[(frame, object, why)]: the lens passes through something, or something sits right in front of it"""
    import bpy
    sc = scene or bpy.context.scene; out = []; F = sorted(P)
    for f, g in zip(F, F[1:]):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); a, b = P[f][0], P[g][0]; d = b - a
        if d.length > 1e-4:
            ok, _, _, _, o, _ = sc.ray_cast(dg, a, d.normalized(), distance=d.length)
            if ok and not o.hide_render: out.append((f, o.name, 'lens goes through it'))
        fw, rt, up = _basis(P[f][0], P[f][1]); n = 0; who = None
        for x, y in ((0, 0), (-.12, -.2), (.12, -.2), (-.12, .2), (.12, .2)):
            ok, _, _, _, o, _ = sc.ray_cast(dg, a, (fw + rt * x + up * y).normalized(), distance=near)
            if ok and not o.hide_render: n += 1; who = o.name
        if n >= 3: out.append((f, who, 'fills the lens'))
    return out

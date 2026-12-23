"""cats and dogs as whole animals: trunk, neck and head are ONE skin (remeshed), four legs that step in walking order, a tail that swings.
walk speed and step length belong together, so the paws stand still on the ground while they carry weight"""
from rig import *
from sets import *
import rk, food


def rope(pts, r, mat, a, b, name): o = tube([(0, 0, 0)] * 5, r, mat, name=name); rope_anim(o, pts, a, b); return o


def skin(parts, mat, par, name, voxel=.007, smooth=8):
    """many overlapping balls -> one closed skin without seams"""
    bm = bmesh.new()
    for p, r, sc in parts: bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=14, radius=r, matrix=Matrix.Translation(p) @ Matrix.Diagonal((*sc, 1)))
    o = obj(name, bm, mat, par=par, smooth=180); m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; m.use_smooth_shade = True; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = smooth; s.factor = .6; return o


def between(p, q, r0, r1, n=6, sc=(1, 1, 1)): return [(Vector(p).lerp(Vector(q), i / (n - 1)), r0 + (r1 - r0) * i / (n - 1), sc) for i in range(n)]


def beast(a, b, place, kind='cat', fur=(.46, .20, .06), light=(.80, .52, .26), dark=(.16, .055, .02), white=(.86, .80, .70), s=1.0, sit=False, step=.20, dist=None, look=lambda f: 0.0, seed=1, blink=(), carry=None, wag=1.0):
    """place(f) = matrix on the ground, the animal faces +x. dist(f) = way walked so far (moves the legs). Returns the head empty (for a hat, a thing in the mouth)"""
    dog = kind == 'dog'; e = empty(kind.upper()); hold(e, a, b, lambda f: place(f) @ Matrix.Scale(s, 4)); H = .24 if not dog else .31; L = .155 if not dog else .19
    def stripes_(g, v, c): x, y, z = g.xyz(v); w = g.m('SINE', g.add(g.mul(x, 62), g.mul(g.noise(v, 9, 3, .5), 7))); return g.mix(g.mul(g.rng(w, .25, .75, 0, 1), .75 if not dog else .0), c, dark)
    m = rk.paint(kind + 'fur%d' % seed, fur, 'cloth', src='obj', light=light, dark=dark, rough=.8, grain=.6, pattern=stripes_, bump=.25); wm = rk.paint(kind + 'white', white, 'cloth', src='obj', rough=.8, bump=.2); ink = mats.flat('b_ink', (.012, .010, .014), .35); wh = mats.emit('b_eye', (.95, .94, .90), 1.0); pink = mats.flat('b_nose', (.55, .17, .15) if not dog else (.02, .016, .018), .35)
    BD = empty('trunk', (0, 0, 0), e); nk = Vector((L + .07, 0, H + .12)) if not sit else Vector((.075, 0, .33)); r = .070 if not dog else .082
    if sit: body = between((-.055, 0, .085), (.045, 0, .245), .088, .062, 8, (1, .92, 1)) + [((-.045, q * .055, .062), .062, (1.25, .7, .9)) for q in (-1, 1)] + between((.045, 0, .245), nk, .060, .050, 4)
    else: body = between((-L, 0, H), (L, 0, H + .012), r, r * .98, 9, (1, .86, 1)) + between((L * .95, 0, H + .02), nk, r * .84, .050, 6) + [((-L, q * .042, H - .04), .052, (1, .6, 1.3)) for q in (-1, 1)] + [((L * .9, q * .040, H - .04), .046, (1, .6, 1.3)) for q in (-1, 1)]
    skin(body, m, BD, 'body'); HD = empty('head', nk, BD); hr = .082 if not dog else .080
    hd = [((.030, 0, .045), hr, (1.0, 1.04, .92)), ((-.012, 0, .0), .056, (1, .95, 1)), ((.02, .045, .025), .046, (1, 1, .9)), ((.02, -.045, .025), .046, (1, 1, .9))] + (between((.07, 0, .025), (.150, 0, .015), .046, .036, 5, (1, .95, .82)) if dog else [])
    skin(hd, m, HD, 'skull', .005, 5); mz = (.098, 0, .022) if not dog else (.158, 0, .010); [food.blob(.030 if not dog else .026, wm, (mz[0], q * .018, mz[2] - .004), (.8, 1, .75), HD, bump=0) for q in (-1, 1)]; food.blob(.011 if not dog else .017, pink, (mz[0] + .024, 0, mz[2] + .016), (.8, 1.2, .8), HD, bump=0); tube([(mz[0] + .021, -.030, mz[2] - .022), (mz[0] + .026, -.012, mz[2] - .030), (mz[0] + .027, 0, mz[2] - .008), (mz[0] + .026, .012, mz[2] - .030), (mz[0] + .021, .030, mz[2] - .022)], .0026, ink, HD, 'mouth', order=2)
    for q in (-1, 1):
        x0 = .096 if not dog else .088; ey = food.blob(.026, wh, (x0 - .006, q * .037, .066), (.42, 1, 1.05), HD, bump=0); pu = food.blob(.011 if dog else .013, ink, (x0 + .0055, q * .034, .066), (.3, .8 if dog else .55, 1.15), HD, bump=0); tube([(x0 - .004, q * .037 + .0275 * math.cos(t * .5236), .066 + .0285 * math.sin(t * .5236)) for t in range(12)], .0030, ink, HD, 'rim', closed=True)
        if blink: show(ey, {f for f in range(a, b) if f not in blink}, a, b); show(pu, {f for f in range(a, b) if f not in blink}, a, b)
        if dog: er = food.blob(.040, rk.paint('dogear', dark, 'cloth', src='obj', rough=.8, bump=.2), (.018, q * .088, .050), (.8, .30, 1.45), HD, (q * -.28, .1, 0), bump=0)
        else:
            for c, k, dx in ((m, 1.0, 0), (pink, .62, .012)):
                bm = bmesh.new(); V = [bm.verts.new(p) for p in ((dx, -.030 * k, 0), (dx, .030 * k, 0), (dx - .024 * k, 0, 0), (dx * .6 - .006, 0, .068 * k))]; [bm.faces.new((V[i], V[j], V[3])) for i, j in ((0, 1), (1, 2), (2, 0))]; bm.faces.new((V[2], V[1], V[0])); o = obj('ear', bm, c, par=HD, bev=.004, smooth=60); o.location = (.028, q * .052, .102); o.rotation_euler = (q * -.36, 0, 0)
            [tube([(mz[0], q * .032, mz[2] - .004 + k * .008), (mz[0] + .004, q * .075, mz[2] + k * .016), (mz[0] - .004, q * .115, mz[2] - .010 + k * .024)], .0012, ink, HD, 'whisker', order=2) for k in (-1, 0, 1)]
    w = lambda f: (dist(f) if dist else 0.0) / (s * step * 2)      # one full stride = two step lengths
    for f in range(a, b): BD.location = (0, 0, .008 * math.sin(4 * math.pi * w(f)) if not sit else .003 * math.sin(f / 9.)); BD.keyframe_insert('location', frame=f); HD.rotation_euler = (0, .06 * math.sin(4 * math.pi * w(f) + 1), look(f)); HD.keyframe_insert('rotation_euler', frame=f)
    if sit:
        for q in (-1, 1): tube([(.062, q * .034, .22), (.074, q * .036, .12), (.076, q * .036, .018)], .021, m, e, 'foreleg'); food.blob(.026, wm, (.088, q * .036, .018), (1.3, .95, .7), e, bump=0); food.blob(.026, wm, (.040, q * .082, .018), (1.7, .85, .7), e, bump=0)
        wg = lambda f: [place(f) @ (Vector(p) * s) for p in ((-.11, 0, .045), (-.17, .03, .03), (-.18, .10, .026), (-.13, .16, .03 + .012 * math.sin(f / 5.)), (-.06 + .02 * math.sin(f / 5.), .18, .035 + .03 * max(0, math.sin(f / 5.))))]
    else:
        for (x, q, ph) in ((L * .92, 1, 0.0), (L * .92, -1, .5), (-L, 1, .75), (-L, -1, .25)):
            hip = Vector((x, q * .046, H - .035)); fore = x > 0
            def ft(f, x=x, q=q, ph=ph): u = (w(f) + ph) % 1.0; k = u / .62; g = (.5 - k) if k < 1 else (lambda v: -.5 + v * v * (3 - 2 * v))((u - .62) / .38); return Vector((x + (.012 if fore else -.012) + g * step * 1.24, q * .046, .018 + (.045 * math.sin(math.pi * (u - .62) / .38) if u > .62 else 0)))
            def lg(f, hip=hip, ft=ft, fore=fore): p = ft(f); h = hip + Vector((0, 0, .008 * math.sin(4 * math.pi * w(f)))); kn = h.lerp(p, .52) + Vector((-.022 if fore else .034, 0, 0)); an = h.lerp(p, .82) + Vector((.0 if fore else -.026, 0, .004)); return [place(f) @ (v * s) for v in (h, h.lerp(kn, .55), kn, an, p)]
            rope(lg, .0205 * s, m, a, b, 'leg'); pw = food.blob(.026, wm, (0, 0, 0), (1.35, .95, .72), None, bump=0); hold(pw, a, b, lambda f, ft=ft: place(f) @ Matrix.Scale(s, 4) @ Matrix.Translation(ft(f) + Vector((.012, 0, 0))))
        wg = lambda f: [place(f) @ (Vector(p) * s) for p in ((-L - .055, 0, H + .03), (-L - .12, .010 * wag * math.sin(f / 4.), H + .06), (-L - .15, .025 * wag * math.sin(f / 4. - .5), H + .14), (-L - .13, .04 * wag * math.sin(f / 4. - 1), H + .21), (-L - .09, .05 * wag * math.sin(f / 4. - 1.5), H + .25))]
    rope(wg, .0165 * s, m, a, b, 'tail'); return HD

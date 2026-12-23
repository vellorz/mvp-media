from scenes_common import *
S6, S7, S8, S9 = S[6] + 2, S[7] + 2, S[8] - 1, S[9]; MD = T.at(6, 'and') - 3
LIT = {0: {(0, 1), (1, 0)}, 1: {(1, 1), (2, 2), (0, 2)}, 2: {(0, 0), (1, 2)}, 3: {(0, 1), (2, 0), (1, 1)}, 4: {(1, 0)}}


def town(y=2.6, seed=2, lit=LIT, **k):
    night(); moonstars(); H = street(y, lit, seed=seed, **k); ground((40, 14), mats.setts('b_nsett', (.30, .30, .34), (.21, .21, .25), (.06, .06, .08)), (0, 0, 0)); return H


def signpost(loc):
    """three big boards on one post, the letters fill them: two arrows and a warning"""
    e = empty('POST', loc); P = Pieces(4); P.add((.12, .12, 2.55), (0, .05, 1.27), bev=.016, axis=2); P.add((.20, .20, .07), (0, .05, 2.57), bev=.02); P.make('post', rk.OAK(), e); wd = paint('signw', (.70, .50, .24), 'wood', src='obj', tone=.12); k = mats.flat('rp_blk', (.01, .01, .01))
    for z, L, q, r in ((2.20, ('WIENER', 'NEUSTADT'), 1, .03), (1.70, ('VIENNA', '50 KM'), -1, -.05), (1.26, ('NO TRAMPS',), 0, .02)):
        p = empty('PL', (0, -.045, z), e); p.rotation_euler = (0, r, 0); w, h = 1.10, .52 if len(L) == 2 else .30; O = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2 + .18, 0), (w / 2, h / 2), (-w / 2, h / 2)] if q > 0 else [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2), (-w / 2 - .18, 0)] if q < 0 else [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]; rd = mats.flat('signred', (.62, .05, .04)); m = k if q else rd
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, -.02, y)) for x, y in O]); x_ = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .045, 0), verts=[v for v in x_['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('board', bm, wd if q else paint('signr', (.78, .70, .54), 'wood', src='obj'), par=p, bev=.012, smooth=30); tube([(x * .955, -.024, y * .88) for x, y in O], .006, m, p, 'signline', True, 2)
        [text(t, z_, m, (.03 * q, -.026, y), par=p) for t, z_, y in (((L[0], .19, .055), (L[1], .165, -.125)) if len(L) == 2 else ((L[0], .175, -.058),))]; [food.blob(.014, rk.IRON(), (x, -.024, y), par=p, bump=0) for x in (-.03, .03) for y in (h * .42,)]
    return e


@seg('p05', S[5] + 2, S6)
def p05(a, b):
    """night, a strange town: his belly growls, he looks left and right, then he reads the sign; the ducks are already asleep"""
    town(3.4, seed=2); hu, lo, wr = T.at(5, 'hungry'), T.at(5, 'lost'), T.at(5, 'wrong'); signpost((.42, 1.85, 0)); lamp_post((-.98, 2.3, 0), 2.5, watt=85)
    cam = Cam().shot(a, b, [(a, (-.10, -1.5, 1.20), (-.08, 1.6, 1.05), 33), (lo + 8, (-.05, -1.3, 1.20), (-.04, 1.6, 1.08), 33), (wr, (.02, -1.25, 1.30), (.03, 1.7, 1.18), 33), (b, (.03, -1.12, 1.31), (.04, 1.7, 1.20), 33)]); s = beet(); s.set(x=[(a, -.66), (a + 12, -.40, 'lin')], y=[(a, 1.45)], yaw=[(a, 45), (hu - 2, 0), (lo, -45), (lo + 7, 45)], face=[(a, 'sleepy'), (hu, 'sad'), (lo, 'worried'), (lo + 8, 'skeptical'), (wr - 2, 'look_up'), (wr + 6, 'shock'), (T.at(5, 'town'), 'cry_laugh' if 0 else 'panic')], lean=[(a, 4), (hu, 4), (hu + 5, 10), (lo - 2, 6), (lo + 3, -4), (lo + 9, 5), (wr + 6, 2), (wr + 10, -7, 'out')], hip=[(a, 0), (hu + 5, -.05), (lo, 0), (wr + 6, 0), (wr + 10, .02)], head=[(a, (0, 0, 0)), (hu + 5, (0, -.02, 5)), (lo, (0, 0, 0)), (wr, (0, .01, 7)), (wr + 9, (-.01, .01, -6), 'out')]); s.walk(a, a + 12, 7, 1)
    s.arm = {1: [(a, ('hang',)), (hu + 3, ('at', .05, .02), 6), (lo - 1, ('at', .28, .16), 6), (lo + 9, ('hang',), 6), (wr + 8, ('at', .31, .20), 5)], -1: [(a, ('hang',)), (hu + 3, ('at', -.05, .0), 6), (lo - 1, ('hang',), 6), (wr + 8, ('at', -.31, .20), 5)]}; s.bake(a, b, cam.pos)
    for i in range(0):      # growl rings cut: beside his hip they read as something else; the sound, both hands on the belly and the bend tell it
        t = tube([(.10 * math.cos(q), 0, .10 * math.sin(q)) for q in (-.6 + 1.2 * k / 8 for k in range(9))], .009, mats.emit('b_growl', (.95, .90, .80), .9)); noshadow(t); f0 = hu + 3 + 5 * i; hold(t, a, b, lambda f, f0=f0, i=i: Matrix.Translation(s.M[f] @ Vector((.10 + .006 * (f - f0), -.09, .02))) @ Matrix.Scale(max(.01, .6 + .06 * (f - f0)), 4)); show(t, set(range(f0, f0 + 11)), a, b)
    for i in range(3): d = duck(None); m = .9 if i == 0 else .66; hold(d, a, b, lambda f, i=i, m=m: Matrix.Translation((.47 - .0 * i + (.0, .20, -.17)[i], 1.12 + (.0, .06, .10)[i], -.045 * m)) @ Matrix.Diagonal((m, m, m * (.90 + .025 * math.sin(f * .12 + i)), 1)))
    cam.bake()


def family(a, b, cam, see=None, faces=None):
    """grandmother, father, mother and child on their chairs behind the table; everybody eats in his own way until `see`, then they freeze one after another"""
    import dinner; T_ = dinner.room(a, b); dinner.settings(T_); [dinner.chair((x, y, 0), rz) for x, y, rz in ((-.62, 2.74, 0), (.02, 2.78, 0), (.66, 2.74, 0), (-1.28, 2.05, 1.5708))]; l = bpy.data.lights.new('key', 'AREA'); l.energy = 118; l.color = (1, .86, .66); l.size = 1.0; o = link(bpy.data.objects.new('key', l)); o.location = (-.9, .9, 2.45); o.rotation_euler = (Vector((-.9, .9, 2.45)) - Vector((.2, 2.4, .6))).to_track_quat('Z', 'Y').to_euler(); see = see or b + 50; tr = lambda x, y=2.46, z=.635: ('r', Vector((x, y, z)))
    def sitter(n, h, bd, x, y, yaw, sz, face, arms, per, ph, hat=None):
        s = Actor(n, h, bd, size=sz); t = see + ph; s.set(x=[(a, x)], y=[(a, y)], z=[(a, .36 - .571 * sz)], yaw=[(a, yaw), (t, 0)] if yaw else [(a, 0)], face=face(t), lean=[(f, 3 * math.sin((f + ph) * 6.283 / per)) for f in range(a, min(b, t))] + [(t + 5, -5, 'out'), (t + 14, -3)], head=[(f, (0, .006 * math.sin((f + ph) * 12.566 / per), 3 * math.sin((f + ph) * 6.283 / per))) for f in range(a, min(b, t), 2)] + [(t + 4, (0, .02, 0), 'out')]); s.nolegs = [(a, b)]; s.arm = arms(t); s.bake(a, b, cam.pos); return s
    chew = lambda k, x0, z0, x1, z1, t, per: [(a - 4 + i * per // 2, ('at', k * (x1 if i % 2 else x0), z1 if i % 2 else z0), 7) for i in range(int((min(b, t) - a) / (per // 2)) + 2) if a - 4 + i * per // 2 < t]
    d = sitter('dad', 'shopman', 'dadB', .02, 2.60, 0, 1.06, lambda t: [(a, 'content'), (a + 22, 'talk_o'), (a + 34, 'content'), (a + 58, 'talk_pursed'), (t, 'stunned'), (t + 10, 'shock')], lambda t: {1: [(a, tr(.36, 2.40))], -1: chew(-1, .27, .14, .15, .36, t, 34) + [(t + 4, ('at', -.27, .30), 5)]}, 40, 3)
    m = sitter('mum', 'mum', 'mumB', -.62, 2.58, 0, 1.0, lambda t: [(a, 'smile'), (a + 18, 'happy'), (a + 44, 'content'), (t, 'surprise'), (t + 12, 'shock')], lambda t: {1: [(a, ('at', .12, .14)), (t + 3, ('at', .13, .36), 5)], -1: [(a, tr(-.86))]}, 46, 7); gl = food.beer(None, (0, 0, 0), .62); hold(gl, a, b, lambda f: Matrix.Translation(m.HW[1][f] + Vector((.0, -.02, -.05))), fist=False); grip(m, 1, a, b, gl, .06)
    g = sitter('gran2', 'gran', 'grandB', .66, 2.58, 0, .98, lambda t: [(a, 'content'), (a + 30, 'smile'), (t, 'side_eye'), (t + 14, 'squint')], lambda t: {-1: [(a, tr(.42))], 1: chew(1, .24, .12, .13, .35, t, 30) + [(t + 3, ('at', .24, .22), 5)]}, 34, 0)
    k = sitter('kid2', 'kid1', 'kidB', -1.22, 2.06, 45, .84, lambda t: [(a, 'open_smile'), (a + 26, 'happy'), (t, 'oh'), (t + 9, 'laugh')], lambda t: {-1: [(a, ('at', .20, .14))], 1: [(a, ('at', .12, .12)), (t + 3, ('at', .26, .46), 5)]}, 22, -9)
    F = food.cutlery('fork', s=1.35); hold(F, a, b, lambda f: Matrix.Translation(d.HW[-1][f]) @ Matrix.Rotation(math.radians(-62), 4, 'Y') @ Matrix.Rotation(math.radians(90), 4, 'X')); du = food.blob(.030, food.P_('dumpling', (.86, .74, .50))); tip = lambda f: d.HW[-1][f] + Vector((.068, -.01, .130)); dr = see + 9; L = Vector((-.16, 2.30, .640)); g_ = .0050
    def DU(f):
        if f <= dr: return Matrix.Translation(tip(f))
        p = tip(dr); t = f - dr; t1 = math.sqrt(max(.01, p.z - L.z) / g_); u = min(1, t / t1); q = p.lerp(L, u); e = t - t1; n1 = 2 * math.sqrt(.05 / g_); q.z = p.z - g_ * min(t, t1) ** 2 if e < 0 else L.z + (.05 * 4 * (e / n1) * (1 - e / n1) if e < n1 else 0); q.x -= .16 * sm(e / 22.) if e > 0 else 0; return Matrix.Translation(q) @ Matrix.Rotation(-.25 * max(0, t), 4, 'Y')
    hold(du, a, b, DU, fist=False); grip(d, -1, a, b, F, .05); Q = food.cutlery('spoon', s=1.3); hold(Q, a, b, lambda f: Matrix.Translation(g.HW[1][f]) @ Matrix.Rotation(math.radians(-60), 4, 'Y')); grip(g, 1, a, b, Q, .05); import beast; beast.beast(a, b, lambda f: Matrix.Translation((.36, 1.16, .012)) @ Matrix.Rotation(math.radians(112 if f < see else 112 + 130 * sm((f - see) / 8.)), 4, 'Z'), sit=True, s=1.05); return d, m, g, k


@seg('p06a', S6, T.at(6, 'to') + 2)
def p06a(a, b):
    """from the street: a tall warm window with a whole family at dinner; he shuffles up, plants both hands and presses his face on the glass, slides along to see the roast better; the camera goes past him through the window"""
    nightsky(); dinnerwall(); rk.grade(.90, 1.05, .40); fa, ag = T.at(6, 'face'), T.at(6, 'against'); pr = fa - 1; mv = ag + 6; x1, x2, y0 = -.40, -.28, -.57; cam = Cam().shot(a, b, [(a, (.40, -2.95, 1.28), (-.30, 1.6, 1.08), 33), (mv, (.46, -2.45, 1.27), (-.86, 1.7, 1.10), 32), (b, (.52, -1.98, 1.25), (-1.12, 2.2, 1.04), 31)]); family(a, b, cam)
    s = beet(back=[(a, b)]); s.set(x=[(a, x1 - .75), (pr - 7, x1, 'lin'), (mv - 2, x1), (mv + 8, x2, 'lin')], y=[(a, y0 - .30), (pr - 7, y0 - .10), (pr + 3, y0, 'in'), (mv - 3, y0)], yaw=[(a, 180)], hip=[(a, 0), (pr, -.03), (pr + 4, .03, 'out')], lean=[(a, 5), (pr - 7, 3), (pr + 4, -4), (mv + 2, 6), (mv + 10, -3)], head=[(a, (0, 0, 0)), (pr, (0, -.01, -3)), (pr + 4, (0, .02, 4), 'out'), (mv + 10, (0, .02, -6))]); s.walk(a, pr - 7, 6, 1); s.walk(mv - 2, mv + 8, 5, 1)
    HG = lambda k: ('r', lambda f: Vector((track(s.T['x'], f) + k * .29, -.285, (1.10, 1.27)[k == 1]))); s.arm = {k: [(a, ('hang',)), (pr + 1, HG(k), 7), (b, HG(k))] for k in (1, -1)}; s.behind = [(a, b)]; s.bake(a, b, cam.pos)
    for i in range(3): d = duck(None); m = .9 if i == 0 else .66; waddle(d, a, b, lambda f, i=i: (x1 - 1.05 + .013 * (f - a) - .30 * i, -.95, 0), 6, 2 * i); [setattr(c, 'scale', [q * m for q in c.scale]) or setattr(c, 'location', c.location * m) for c in d.children]
    cam.bake()


@seg('p06b', T.at(6, 'to') + 2, S7)
def p06b(a, b):
    """inside: over the table with roast, dumplings, bread and real cutlery; one after another they look up and freeze, the dumpling drops from the fork; the camera whips round: his face is flat on the glass, breath fogging it; mother and father rip the curtain shut"""
    nightsky(); see = T.at(6, 'people') + 2; wp = T.at(6, 'did') - 10; cu = T.at(6, 'like') + 2; H = 22; rk.grade(.88, 1.05, .45); import settings; hs = settings.houses(True); [rk.place(hs[i], (x, -8.6, 0), math.pi, 1.3) for i, x in ((0, -3.4), (2, .2), (4, 3.6))]; flagsn(-.35, True); lamp_post((1.15, -4.2, 0), 2.5, watt=90); box((40, 14, .02), paint('farcobn', (.18, .18, .22), 'stone', src='obj', tone=.05), (0, -8, -.04), bev=0)
    e0, t0 = Vector((.80, .22, 1.16)), Vector((-.20, 2.5, .88)); d0 = t0 - e0; a0 = math.atan2(d0.y, d0.x); a1 = a0 + math.pi + .42; e1 = Vector((.16, 1.24, 1.25)); K = [(a, (.55, -.35, 1.22), (-.05, 2.4, .95), 26), (a + 16, tuple(e0), tuple(t0), 24, 'out'), (see, (.74, .30, 1.17), (-.18, 2.5, .90), 24), (wp - 1, (.62, .52, 1.17), (-.16, 2.6, .94), 24)]; ea = Vector((.62, .52, 1.17)); da = Vector((-.16, 2.6, .94)) - ea; aa = math.atan2(da.y, da.x); ab = math.atan2(-.30 - e1.y, 0 - e1.x); ab += 2 * math.pi * (ab < aa)
    for i in range(1, H + 1): u = i / H; u = 3.125 * u * u if u < .2 else 1 - 3.125 * (1 - u) ** 2 if u > .8 else 1.25 * (u - .1); an = aa + (ab - aa) * u; e = ea.lerp(e1, u); K.append((wp - 1 + i, tuple(e), tuple(e + Vector((math.cos(an), math.sin(an), -.02 * u + (1 - u) * -.10)) * 1.6), 24 + 2 * u - 4 * math.sin(math.pi * u), 'lin'))
    K.append((b, (.12, 1.02, 1.25), (.0, -.30, 1.22), 27)); cam = Cam().shot(a, b, K); family(a, b, cam, see); X = 0.0; s = beet(size=1.0); fx = lambda f: X + .03 * math.sin((f - wp) * .16)
    s.set(x=[(f, fx(f)) for f in range(a, b)], y=[(a, -.42)], yaw=[(a, 0)], face=[(a, 'starstruck'), (wp + 17, 'tongue'), (cu - 4, 'surprise')], lean=[(f, 4 * math.sin((f - wp) * .16)) for f in range(a, b)], head=[(a, (0, 0, 0)), (cu - 4, (0, 0, 0)), (cu + 2, (0, .02, 6))]); s.arm = {k: [(a, ('r', Vector((X - k * .36, -.285, 1.08 + .05 * k))))] for k in (1, -1)}; s.bake(a, b, cam.pos)      # seen from the room: his right hand is on the right
    for k in (1, -1):      # the palms lie flat on the glass, fingers spread
        h_ = empty('PALM'); ball3(.036, flatmat('RK_ink', INK), (0, 0, 0), h_, (1, .25, 1.05)); [tube([(.028 * math.sin(t), 0, .028 * math.cos(t)), (.068 * math.sin(t), 0, .068 * math.cos(t))], .0115, flatmat('RK_ink', INK), h_, order=2) for t in (-.9, -.3, .3, .9)]; hold(h_, a, b, lambda f, k=k: Matrix.Translation(s.HW[k][f] + Vector((0, .03, .01))) @ Matrix.Rotation(.25 * k, 4, 'Y'), fist=False)
    pk = mats.emit('cheekpress', (1.0, .86, .82), .82); ik = flatmat('RK_ink', INK)
    for q in (-1, 1): c = empty('CHEEK'); box((.001, .001, .001), pk, par=c); o = ball3(.034, pk, (0, 0, 0), c, (1.0, .05, .62)); hold(c, a, b, lambda f, q=q: Matrix.Translation(Vector((s.HM[f] @ Vector((q * .118, 0, .115)))) * 1.0) @ Matrix.Translation((0, .055, 0)) @ Matrix.Rotation(math.pi, 4, 'Z'), fist=False)
    def mist(nm, al):      # breath on the glass and the shine of the pane: thin see-through white
        mt = bpy.data.materials.new(nm); mt.use_nodes = True; mt['rick_matched'] = 1; N, L = mt.node_tree.nodes, mt.node_tree.links; o_ = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; e_, t_, x_ = N.new('ShaderNodeEmission'), N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeMixShader'); e_.inputs[0].default_value = (.86, .92, 1, 1); x_.inputs[0].default_value = al; L.new(t_.outputs[0], x_.inputs[1]); L.new(e_.outputs[0], x_.inputs[2]); L.new(x_.outputs[0], o_.inputs[0]); mt.blend_method = 'BLEND'; return mt
    def pane_(nm, P_, m_): bm = bmesh.new(); bm.faces.new([bm.verts.new((x, 0, z)) for x, z in P_]); o = obj(nm, bm, m_); o.visible_shadow = False; return o
    for i, (x_, w_) in enumerate(((-.62, .10), (-.44, .035))): pane_('shine', [(x_, .62), (x_ + w_, .62), (x_ + w_ + 1.0, 3.62), (x_ + 1.0, 3.62)], mist('shine%d' % i, .13)).location = (0, -.262, 0)
    cl = lambda f: .20 + .84 * SM(f, cu, 6) + ring(f, cu + 6, .02, 8, 6); n = 60; cm = paint('curtain', (.50, .045, .06), 'cloth', src='obj', light=(.78, .16, .14))
    for q in (-1, 1): bm = bmesh.new(); V = [[bm.verts.new((i / float(n), .030 * math.sin(i * .95), -1.90 * r)) for i in range(n + 1)] for r in (0, 1)]; [bm.faces.new([V[0][i], V[0][i + 1], V[1][i + 1], V[1][i]]) for i in range(n)]; c = obj('curt', bm, cm, smooth=80); hold(c, a, b, lambda f, q=q: Matrix.Translation((q * 1.06, .05, 2.42)) @ Matrix.Diagonal((-q * cl(f), 1, 1, 1)), fist=False)
    for q, nm, h, bd in ((1, 'dadc', 'shopman', 'dadB'), (-1, 'mumc', 'mum', 'mumB')):
        o = Actor(nm, h, bd, size=1.02); o.set(x=[(a, q * 1.15), (cu - 7, q * 1.15), (cu, q * .80, 'out'), (cu + 6, q * .60)], y=[(a, .30)], yaw=[(a, 45 * q)], face=[(a, 'angry_teeth')], lean=[(a, 6 * q), (cu + 6, 12 * q)]); o.span = [(cu - 8, b)]; ed = lambda f, q=q: Vector((q * (1.06 - cl(f) + .03), .10, 1.20)); kk = q; o.arm = {kk: [(a, ('at', kk * .2, .2)), (cu - 7, ('w', ed), 3), (b, ('w', ed))], -kk: [(a, ('hip',))]}; o.far = [(1, a, b), (-1, a, b)]; o.bake(a, b, cam.pos)
    cam.bake()

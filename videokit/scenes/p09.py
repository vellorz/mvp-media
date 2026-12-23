from places import *
from scenes.p08 import REST
A0, C1_, A1 = T.line(11)[0] - 4, T.at(11, 'took') - 4, T.line(12)[0] - 4


def napkin(s, a, b, on):
    """white napkin tucked under the chin"""
    m = mats.emit('vk_nap', (.93, .92, .90), 1.0); bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((-.125, 0, .015), (-.115, 0, -.09), (-.075, 0, -.175), (0, 0, -.205), (.075, 0, -.175), (.115, 0, -.09), (.125, 0, .015), (0, 0, .035))]); o = obj('napkin', bm, m); noshadow(o); e = tube([(-.125, -.004, .015), (-.115, -.004, -.09), (-.075, -.004, -.175), (0, -.004, -.205), (.075, -.004, -.175), (.115, -.004, -.09), (.125, -.004, .015), (0, -.004, .035)], .008, flatmat('RK_ink', INK), name='napline', closed=True, order=2); noshadow(e); kn = []
    for sx in (-1, 1):      # tied round the neck: two ears of the knot stand out at the side of the throat
        bm = bmesh.new(); P_ = [(sx * .085, .003, .02), (sx * .125, .003, .065), (sx * .165, .003, .040), (sx * .150, .003, -.005)]; bm.faces.new([bm.verts.new(p) for p in P_]); k_ = obj('napear', bm, m); noshadow(k_); l_ = tube([Vector(p) + Vector((0, -.004, 0)) for p in P_], .008, flatmat('RK_ink', INK), name='napearline', closed=True, order=2); noshadow(l_); kn += [k_, l_]
    u_ = lambda f: min(1, (f - min(on)) / 5. + .2)      # shaken open, not there at once
    for q in (o, e, *kn): hold(q, a, b, lambda f: s.M[f] @ Matrix.Translation((.02, -.035, .30)) @ Matrix.Diagonal((max(.12, u_(f)), 1, max(.12, u_(f)), 1))); show(q, on, a, b)


def site(a, b):
    hay = crashsite(); B = empty('BAL', (0, 0, 0)); basket(B); balloon(B, cols=(C1, C2)); sandbags(B); swing(B, a, b, lambda f: ((0, REST[0][1] + .8 * math.sin(f / 17.), 0), REST[1])); return hay, B


@seg('p09', A0, A1)
def p09(a, b):
    """farmers charge in with pitchforks, take one look, and it turns into dinner: chicken, napkin; the sailor's legs still kick"""
    hay, B = site(a, b); st, lk, gv, ch = C1_ - 2, C1_ + 12, T.at(11, 'gave') - 2, T.at(11, 'chicken'); hatlegs((1.0, 1.56, .99), a, b, a - 14); q = a + 7
    cam = Cam().shot(a, b, [(a, (-.10, -3.7, .85), (-.13, 1.4, .82), 32), (st, (-.18, -3.1, .92), (-.22, 1.4, .88), 32), (lk, (-.32, -2.3, 1.00), (-.32, 1.4, .90), 33), (gv, (-.30, -2.1, 1.00), (-.29, 1.4, .90), 33), (b, (-.24, -1.65, 1.02), (-.22, 1.4, .93), 33)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); s.rel = inbasket(B); s.set(x=[(a, -.06)], z=[(a, .05)], yaw=[(a, 45), (q, 0), (gv + 5, 45)], face=[(a, 'dazed'), (q, 'shock'), (q + 9, 'nervous'), (gv - 6, 'squeeze'), (gv + 6, 'stunned'), (ch, 'starstruck')], hip=[(a, -.05), (q, -.05), (q + 4, .04, 'over'), (q + 11, -.04), (gv - 6, -.12), (gv + 8, 0, 'over')], lean=[(a, -4), (q + 5, -9), (lk, -6), (gv - 6, -11), (gv + 9, 5)])
    s.arm = {k: [(a, ('at', k * .20, .05)), (q, ('at', k * .27, .62), 5), (gv + 8, ('at', .26 if k > 0 else .08, .12), 8)] for k in (1, -1)}; s.bake(a, b, cam.pos); napkin(s, a, b, set(range(gv + 8, b)))
    f1 = Actor('f1', 'hatman', 'farmer'); f1.set(x=[(a, -2.6), (st, -1.14, 'lin'), (gv - 2, -1.14), (gv + 12, -1.75, 'lin')], y=[(a, .90)], yaw=[(a, 45)], face=[(a, 'surprise'), (st + 4, 'skeptical'), (gv, 'happy')], lean=[(a, 14), (st - 4, 12), (st + 2, 0), (lk, 13), (gv, 9), (gv + 8, 0)], head=[(a, (0, 0, 0)), (st + 2, (0, 0, 0)), (lk, (.03, 0, 6)), (gv + 8, (0, 0, 0))]); f1.walk(a, st, 4, 1); f1.walk(gv - 2, gv + 12, 3); f1.arm = {1: [(a, ('at', .24, .21)), (lk + 2, ('at', .33, .24), 8)], -1: [(a, ('at', -.02, .12)), (st + 4, ('hang',), 8)]}; f1.far = [(1, a, b)]; f1.bake(a, b, cam.pos); fk = pitchfork()
    hold(fk, a, b, lambda f: (lambda v, w: (lambda p, d: aim(p - d * .55, p + d))(f1.HW[1][f] + Vector((0, -.035, 0)), Vector(((.36 + .08 * math.sin(f * .8) * w) * (1 - v) + .05 * v, 0, .85 + .15 * v)).normalized()))(sm((f - lk + 6) / 8.), 1 - sm((f - st) / 6.)))
    f2 = Actor('f2', 'mum', 'farmwife', size=.96); f2.set(x=[(a, 2.0), (st, .38, 'lin'), (gv - 17, .38), (gv - 9, 1.05, 'lin'), (gv - 8, 1.05), (gv + 2, .27, 'lin')], y=[(a, .55)], yaw=[(a, -45), (gv - 17, 45), (gv - 9, -45)], face=[(a, 'angry_teeth'), (st + 4, 'squint'), (gv - 9, 'beam_open'), (ch + 4, 'proud_blush')], lean=[(a, -14), (st - 4, -12), (st + 2, 1), (lk, -12), (gv - 3, 3), (gv + 6, -9, 'over'), (b, -5)], hip=[(gv - 4, 0), (gv + 4, .03), (gv + 10, 0)]); f2.walk(a, st, 4, -1); f2.walk(gv - 17, gv - 9, 4); f2.walk(gv - 8, gv + 2, 4)
    f2.arm = {-1: [(a, ('at', -.24, .21)), (gv - 8, ('at', -.24, .24), 1)], 1: [(a, ('at', .02, .12)), (st + 4, ('hip',), 7), (gv - 8, ('at', -.02, .20), 1)]}; f2.far = [(-1, a, b)]; f2.bake(a, b, cam.pos); f3 = pitchfork(); G = lambda f: (lambda p, d: aim(p - d * .55, p + d))(f2.HW[-1][f] + Vector((0, -.035, 0)), Vector((-(.36 + .08 * math.sin(f * .8) * (1 - sm((f - st) / 6.))), 0, .85)).normalized())
    hold(f3, a, b, G)      # she steps out with the fork and comes back with the platter
    c = chicken(); hold(c, a, b, lambda f: Matrix.Translation(f2.HW[-1][f].lerp(f2.HW[1][f], .25) + Vector((-.06, -.07, .0))) @ Matrix.Rotation(math.radians(200), 4, 'Z') @ Matrix.Rotation(math.radians(4 * math.sin(f / 3.) * math.exp(-max(0, f - gv - 6) / 9.)), 4, 'X') @ Matrix.Scale(1.0, 4)); show_all(c, set(range(gv - 8, b)), a, b); show_all(f3, set(range(a, gv - 8)), a, b)
    f4 = Actor('f4', 'dad', 'dad', size=1.02); f4.set(x=[(a, 2.3), (st + 5, .16, 'lin')], y=[(a, 2.35)], yaw=[(a, -45)], face=[(a, 'determined'), (st + 9, 'surprise'), (gv + 3, 'open_smile')], lean=[(a, -13), (st + 1, -11), (st + 8, 2, 'over'), (gv, 2), (gv + 9, -6)], hip=[(st + 5, 0), (st + 9, -.04), (st + 16, 0)]); f4.walk(a, st + 5, 4, 1); f4.arm = {-1: [(a, ('at', -.29, .28)), (gv, ('at', -.29, .28)), (gv + 8, ('at', -.28, .20), 8)], 1: [(a, ('at', .10, .16)), (st + 10, ('hang',), 8)]}; f4.far = [(-1, a, b)]; f4.bake(a, b, cam.pos); rk4 = pitchfork(); hold(rk4, a, b, lambda f: (lambda p, d: aim(p - d * .70, p + d))(f4.HW[-1][f] + Vector((0, -.035, 0)), Vector((-.30 * (1 - sm((f - st - 4) / 7.)) - .06, 0, 1)).normalized()))      # the third one comes late and looks over the basket
    H_ = os.path.join(KITS[0], 'hats', 'matelot.png'); im_ = bpy.data.images.load(H_, check_existing=True); hc = quad('CAP', .47, .47 * im_.size[1] / im_.size[0], cardmat(H_, 0.0, 1.0, (0, 0, .2, .2)), coll('CAST')); hc.location = (.62, 1.30, .80); hc.rotation_euler = (0, math.radians(-14), 0)
    for i in range(3):
        o = tube([(0, 0, 0)] * 7, .0055, mats.emit('vk_steam', (.95, .93, .90), .9), name='steam'); noshadow(o); rope_anim(o, lambda f, i=i: [f2.HW[-1][f] + Vector((-.16 + .07 * i + .016 * math.sin(k * 1.5 - f * .35 + i), -.06, .30 + .028 * k + .03 * (i == 1))) for k in range(7)], a, b); show(o, set(range(gv - 8, b)), a, b)
    cam.bake()

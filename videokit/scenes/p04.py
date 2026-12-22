from places import *
A0, CUT, C2, A1 = T.line(3)[0] - 4, T.at(3, 'moon') - 5, T.at(3, 'and') - 3, T.line(4)[0] - 4


def attic():
    """the scientist's room under the roof: calendar, round window on the roofs, star charts, books, a desk"""
    sky((.06, .10, .34), (1.0, .52, .30), 1.0, fill=(.66, .58, .60), fill_strength=1.0); w = mats.plaster('a_wall', (.34, .46, .47)); fl = mats.planks('a_floor', (.32, .17, .08), .20, 'Y'); wd = mats.planks('a_wood', (.30, .15, .065), .5, 'X'); box((7, 6, .1), fl, (0, 0, -.1)); d = Vector((-.62, -.55, .62)); sun(d, 2.3, (1, .82, .60), .04); light(0, d, (1.05, .98, .88), (.50, .47, .54), (.80, .77, .82))
    bm = bmesh.new(); n = 28; R = .40; c = Vector((.98, 2.4, 1.66)); X = [Vector((c.x + R * math.cos(6.28318 * i / n), 2.4, c.z + R * math.sin(6.28318 * i / n))) for i in range(n)]
    def sq(t): x, z = math.cos(t), math.sin(t); k = max(abs(x) / 3.4, 0) ; return Vector((max(-3.5, min(3.5, c.x + x * 9)), 2.4, max(0, min(3.4, c.z + z * 9))))
    for i in range(n): bm.faces.new([bm.verts.new(v) for v in (X[i], X[(i + 1) % n], sq(6.28318 * (i + 1) / n), sq(6.28318 * i / n))])
    obj('wallA', bm, w); lathe([(R - .01, 0), (R + .10, 0), (R + .10, .08), (R - .01, .08), (R - .01, 0)], wd, (c.x, 2.41, c.z), (math.pi / 2, 0, 0), seg=48, name='ringframe'); box((.05, .05, 2 * R), wd, (c.x, 2.40, c.z - R)); box((2 * R, .05, .05), wd, (c.x, 2.40, c.z - .025)); box((7, .06, .22), wd, (0, 2.37, 0))
    RF = mats.flat('c_slate', (.115, .135, .19), .55); H = [tinyhouse(1.4, 1.0, 1.5 + .3 * i, mats.plaster(f'c_h{i}', (.62, .50, .38)), RF, i) for i in range(3)]
    for i in range(9): o = bpy.data.objects.new('roof', H[i % 3]); link(o); o.location = (-1.5 + i * 1.45, 9 + (i % 3) * 1.8, -2.5); o.scale = (1.2,) * 3
    for i in range(5): box((.12, 6, .16), wd, (-2.8 + 1.4 * i, 0, 3.05), name='beam')
    box((7, 6, .08), mats.planks('a_ceil', (.22, .11, .05), .24, 'Y'), (0, 0, 3.22)); box((1.5, .30, .05), wd, (-1.55, 2.24, 1.92)); R2 = random.Random(3); x = -2.2
    for i in range(13): wB = R2.uniform(.05, .09); hB = R2.uniform(.20, .30); box((wB, .20, hB), mats.flat(f'a_bk{i % 5}', ((.42, .06, .05), (.08, .20, .32), (.45, .30, .08), (.10, .25, .14), (.30, .12, .28))[i % 5], .6), (x + wB / 2, 2.24, 1.97), (0, math.radians(9) if i == 9 else 0, 0), bev=.006, name='book'); x += wB + .004 + (.03 if i in (8, 9) else 0)
    gl = empty('GLOBE', (1.02, 2.0, .62)); lathe([(.12, 0), (.03, .04), (.02, .14)], wd, par=gl, seg=20); lathe([(0, .14)] + [(.17 * math.sin(3.1416 * k / 12), .31 - .17 * math.cos(3.1416 * k / 12)) for k in range(1, 12)] + [(0, .48)], stripes('a_globe', ((.08, .30, .42), (.10, .36, .48)), 12), par=gl, seg=36, name='globe', smooth=80); tube([(.19 * math.cos(t), 0, .31 + .19 * math.sin(t)) for t in (6.283 * k / 20 for k in range(20))], .010, mats.flat('vk_brass', (.72, .40, .08), .28, .5), gl, 'gring', True); box((.9, .55, .06), wd, (1.15, 2.05, .56)); [box((.07, .07, .56), wd, (x, y, 0)) for x in (.78, 1.5) for y in (1.85, 2.25)]
    for i, (bw, bh, rz) in enumerate(((.34, .07, .1), (.30, .06, -.15), (.32, .08, .25), (.26, .05, 0))): box((bw, .24, bh), mats.flat(f'a_bk{i}', ((.42, .06, .05), (.08, .20, .32), (.45, .30, .08), (.10, .25, .14))[i], .6), (-.98, 2.1, sum((.07, .06, .08, .05)[:i])), (0, 0, rz), bev=.008, name='pile')
    can = lathe([(.05, 0), (.055, .01), (.015, .02), (.015, .05), (.013, .13)], mats.flat('vk_cream', (.92, .88, .78), .5), (-.98, 2.1, .26), seg=16, name='candle'); fl2 = lathe([(0, 0), (.014, .02), (0, .055)], mats.emit('vk_fire2', (1, .72, .16), 6.0), (-.98, 2.1, .395), seg=10, name='cflame', smooth=80); fl2.visible_shadow = False
    l = bpy.data.lights.new('key', 'AREA'); l.energy = 60; l.size = 1.4; l.color = (1, .84, .62); o = link(bpy.data.objects.new('key', l)); o.location = (-2.6, -2.2, 2.9); o.rotation_euler = (Vector(o.location) - Vector((0, 1.4, .8))).to_track_quat('Z', 'Y').to_euler(); return w, wd


def puffs(cam, a, b):
    """the edge of a thought: soft puffs around the lens"""
    m = mats.emit('vk_thought', (.97, .97, 1.0), 1.0); C = []
    for i in range(26):
        t = 6.283 * i / 26; x, z = .118 * math.copysign(abs(math.cos(t)) ** .7, math.cos(t)), .212 * math.copysign(abs(math.sin(t)) ** .7, math.sin(t)); C.append((x, z, .036 + .010 * math.sin(i * 2.3), i))
    for x, z, r, i in C:
        o = lathe([(0, -r)] + [(r * math.cos(u), r * math.sin(u)) for u in (-1.5708 + 3.1416 * k / 9 for k in range(1, 9))] + [(0, r)], m, seg=22, name='puff', smooth=80); noshadow(o)
        def M(f, x=x, z=z, i=i):
            P, A, lens = cam.at(f); q = (A - P).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); g = 1 + .07 * math.sin(f / 7. + i) + .9 * math.exp(-(f - a) / 3.5); s = 36 / lens * .5 / .5; return Matrix.Translation(P) @ q @ Matrix.Translation((x * 36 / lens * 1.0 * g ** .0 * (1 + .5 * math.exp(-(f - a) / 3.0)) * .5 * 1.02 * 1.7, z * 36 / lens * .5 * 1.02 * 1.72 * (1 + .5 * math.exp(-(f - a) / 3.0)), -.36)) @ Matrix.Scale(g * 36 / lens * .85, 4) @ Matrix.Scale(.25, 4, (0, 0, 1))
        hold(o, a, b, M)


@seg('p04a', A0, CUT)
def p04a(a, b):
    """he counts the days on the calendar and hits the ringed one"""
    attic(); cal = pic('calendar', .62, .76, None, (-.52, 2.36, 1.42)); t2 = T.at(3, 'twenty'); td = T.at(3, 'days'); cam = Cam().shot(a, b, [(a, (.25, -1.05, 1.18), (-.12, 2.2, 1.18), 35), (t2, (.15, -.85, 1.18), (-.14, 2.2, 1.20), 35), (b, (.02, -.35, 1.22), (-.12, 2.2, 1.24), 36)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26); p2, p22 = Vector((-.665, 2.33, 1.575)), Vector((-.755, 2.33, 1.20))      # taps the days with his spyglass
    s.set(x=[(a, .36), (td, .30), (td + 14, .22)], y=[(a, 1.85)], yaw=[(a, -45), (td + 10, 0)], face=[(a, 'determined'), (t2 + 2, 'stunned'), (td + 9, 'panic')], lean=[(a, -4), (t2, -2), (td, -9, 'over'), (td + 12, 2)], hip=[(td - 5, 0), (td - 1, .03), (td + 4, -.05, 'out'), (td + 12, 0)], head=[(a, (0, 0, -3)), (td, (0, -.01, -6), 'over'), (td + 12, (0, .02, 3))])
    s.arm = {1: [(a, ('at', -.24, .30)), (t2, ('at', -.24, .28)), (td, ('at', -.27, .20), 7), (td + 14, ('at', .24, .34), 9)], -1: [(a, ('hip',)), (td + 14, ('at', -.24, .34), 9)]}; s.bake(a, b, cam.pos); sp = spyglass(); hit = lambda f: p2.lerp(p22, sm((f - t2 - 2) / (td - t2 - 2.))) + Vector((0, -.09 * abs(math.sin((f - a) * .45)) if f < t2 else 0, 0))
    hold(sp, a, b, lambda f: aim(s.HW[1][f] + (s.HW[1][f] - hit(f)).normalized() * .06 + Vector((0, -.03, 0)), hit(f) if f < td + 6 else hit(td).lerp(s.HW[1][f] + Vector((.2, -.1, .4)), sm((f - td - 6) / 8.)))); cam.bake()


@seg('p04b', CUT, C2)
def p04b(a, b):
    """the thought: the moon slides over the sun above Africa, and one chair is waiting with his name on it"""
    africa(a, b, moon=[(a, -1.0), (T.at(3, 'sun'), 0.0), (b, 0.0)]); dirchair((.62, 1.3, hillz(.62, 1.3)), 'ME', -.25); tele(None, (-.55, 1.55, hillz(-.55, 1.55)), Vector((.10, .9, .75)))
    cam = Cam().shot(a, b, [(a, (.0, -3.2, .85), (0, 3, 1.95), 30), (b, (.0, -2.6, .85), (0, 3, 2.0), 30)]); puffs(cam, a, b); cam.bake()


@seg('p04c', C2, A1)
def p04c(a, b):
    """back in the attic: hat pressed down with both hands, he storms off to pack"""
    attic(); pic('calendar', .62, .76, None, (-.52, 2.36, 1.42)); g = T.at(3, 'be') - 4; cam = Cam().shot(a, b, [(a, (.02, -.9, 1.16), (0, 2.0, 1.16), 38), (b, (.05, -.6, 1.16), (0.02, 2.0, 1.16), 38)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26); s.set(x=[(a, .10), (g, .10), (b + 6, 1.05, 'in')], y=[(a, 1.75)], yaw=[(a, 0), (g - 3, 45)], face=[(a, 'determined'), (g - 14, 'fired_up'), (g, 'angry_teeth')], hip=[(a, 0), (a + 8, -.07), (a + 15, .02, 'over'), (g - 5, -.06), (g + 3, 0)], lean=[(a, 0), (g - 5, -7), (g + 4, 13)], head=[(a, (0, 0, 0)), (a + 8, (0, -.03, 0)), (a + 15, (0, .01, 0), 'over')])
    s.arm = {1: [(a, ('at', .26, .60)), (a + 8, ('at', .25, .57)), (g + 2, ('hang',), 8)], -1: [(a, ('at', -.26, .60)), (a + 8, ('at', -.25, .57)), (g + 2, ('hang',), 8)]}; s.walk(g, b + 6, 5, 1); s.bake(a, b, cam.pos); cam.bake()

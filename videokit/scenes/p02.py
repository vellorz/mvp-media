from places import *
A0, A1 = T.at(1, 'army') - 4, T.line(2)[0] - 3


@seg('p02', A0, A1)
def p02(a, b):
    """the enemy camp at dawn: rifles snap up one after the other, the last man is late and knocks his neighbour's helmet"""
    dawnsky(); field(((.16, .22, .06), (.24, .27, .10)), loc=(0, 34, 0)); up = T.at(1, 'shoot') - 8
    tent((-2.9, 5.6, 0), 1.2, .5); tent((2.6, 7.4, 0), 1.2, -.4); tent((-.6, 10.5, 0), 1.2, .1); tent((5.6, 11, 0), 1.2, -.6); tent((-6.5, 12, 0), 1.2, .5); campfire((-1.75, 1.5, 0), .9); crate((.6, .4, .34), (2.15, 2.0, 0), .3); barrel((2.75, 2.3, 0))
    rick_tree.grass('gr', [(-4, -2.6, 4, 6)], 0.0, per_m2=60, height=(.05, .13), seed=3, avoid=[(-2.3, 1.0, -1.2, 2.0)])
    for x, y, h in ((-9, 26, 4.8), (7.5, 30, 5.4), (13, 27, 4.2), (-15, 32, 5)): rick_tree.street_tree('t%d' % x, (x, y, 0), h, 3.0, seed=int(x + 20), green=(.10, .19, .04))
    cam = Cam().shot(a, b, [(a, (-1.5, -2.9, .60), (-.75, .8, .98), 34), (up, (-.2, -2.75, .62), (.05, .8, 1.0), 34), (b, (.35, -2.45, .66), (.30, .8, 1.06), 34)]); aimd = Vector((.62, 0, 1)).normalized()
    for i, (n, h, bd, x, y, sz) in enumerate((('e1', 'crowd6', 'enemy', -.95, .95, 1.0), ('e2', 'shopman', 'enemy', -.35, .35, 1.06), ('e3', 'crowd4', 'enemy', .30, .95, .96), ('e4', 'boyL', 'enemy', .92, .40, .88))):
        t = up + i * 4 + (9 if i == 3 else 0); hit = up + 29; s = Actor(n, h, bd, size=sz); s.hat('spike', .50, .255)
        fc = [[(a, 'sleepy'), (t - 4, 'startle'), (t + 6, 'angry')], [(a, 'stern'), (t, 'angry_teeth')], [(a, 'look_up'), (t, 'determined'), (hit, 'squeeze'), (hit + 8, 'annoyed')], [(a, 'whistle'), (t - 9, 'panic'), (t + 2, 'effort' if False else 'determined'), (hit + 3, 'innocent')]][i]
        s.set(x=[(a, x)], y=[(a, y)], yaw=[(a, 45)], face=fc, hip=[(t - 6, 0), (t - 1, -.07), (t + 5, 0, 'over')], lean=[(a, [-7, 0, -3, 3][i]), (t - 4, 6), (t + 5, -13, 'over'), (b, -9)], head=[(a, (0, -.02 if i == 0 else 0, 8 if i == 0 else 0)), (t - 3, (0, 0, 0)), (t + 5, (-.015, .0, -10))] + ([(hit, (0, 0, -8)), (hit + 2, (.02, -.035, 12), 'out'), (hit + 9, (0, 0, -6))] if i == 2 else []))
        s.arm = {-1: [(a, ('at', .09, .15)), (t + 5, ('at', .10, .20), 9)], 1: [(a, ('at', .135, .34)), (t + 5, ('at', .245, .40), 9)]}; s.far = [(1, a, b)]; s.bake(a, b, cam.pos); r = rifle(); hold(r, a, b, between(s, -1, 1, .27))
    cam.bake()

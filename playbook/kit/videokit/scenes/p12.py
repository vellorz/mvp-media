import places
from places import *
A0, C1_, A1 = T.line(15)[0] - 4, T.at(15, 'comes') - 4, T.line(16)[0] - 4


def crowd(a, b, cam, up):
    """people of 2027 on the same hill, paper glasses on, everybody looks up in their own way"""
    P = [('w1', 'mum', 'rose', -.74, 1.2, 45, 'eclipse', 1.0), ('w2', 'dad', 'orange', -.30, 1.55, 0, 'eclipse3', 1.02), ('w3', 'boyL', 'boyL', .10, .85, 0, 'eclipse2', .74), ('w4', 'crowd4', 'navy', .44, 1.35, -45, 'eclipse2', 1.0), ('w5', 'crowd3', 'red', 1.05, 1.75, -45, 'eclipse', .97)]; A = []
    for i, (n, h, bd, x, y, yaw, gl, sz) in enumerate(P):
        s = Actor(n, h, bd, size=sz); u = up + 2 * i; w = .385; s.hat(gl, w, (.096, .138, .076, .108, .102)[i], dx=.02 * (1 if yaw > 0 else -1 if yaw < 0 else 0), stiff=.5, damp=.4, y=-.03); s.set(x=[(a, x)], y=[(a, y)], z=[(a, hillz(x, y))], yaw=[(a, yaw)], face=[(a, ('smile', 'grin', 'happy', 'open_smile', 'neutral')[i]), (u, ('surprise+blink', 'surprise+blink', 'surprise+blink', 'open_smile', 'surprise+blink')[i])], hip=[(a, 0), (u, 0), (u + 5, (.03, -.05, .06, .02, -.03)[i], 'over'), (u + 14, 0)], lean=[(f, (-3, 2, 0, 4, 2)[i] + 3.5 * math.sin((f - a) * .30 + 1.3 * i)) for f in range(a, u - 2, 2)] + [(u + 6, (-9, -5, -4, 8, 7)[i])], head=[(a, (0, .012, 0)), (u + 6, (0, .03, (-7, 4, -3, 6, 5)[i]))]); s.blinks = False; s.hops = [(a + 7, .07, 9), (a + 27, .07, 9)] if i == 2 else []
        s.arm = [{1: [(a, ('hang',)), (u + 4, ('at', .20, .62), 7)], -1: [(a, ('hip',))]}, {1: [(a, ('at', .17, .10)), (a + 14, ('at', .13, .42), 7), (a + 25, ('at', .17, .10), 8)], -1: [(a, ('at', -.24, .30)), (u + 2, ('at', -.30, .20), 7)]}, {1: [(a, ('at', .20, .10)), (u, ('at', .25, .70), 5)], -1: [(a, ('at', -.20, .10)), (u, ('at', -.25, .70), 5)]}, {1: [(a, ('hip',))], -1: [(a, ('hang',)), (u + 4, ('at', -.05, .20), 7)]}, {1: [(a, ('at', .14, .10))], -1: [(a, ('at', -.14, .12)), (u + 3, ('at', -.10, .36), 7)]}][i]; s.bake(a, b, cam.pos); A.append(s)
    return A
    ph = empty('PHONE'); box((.075, .012, .145), mats.flat('rp_blk', (.01, .01, .01), .3), (0, 0, 0), par=ph, bev=.012, base=False); box((.064, .004, .125), mats.emit('phs', (.35, .62, .95), .9), (0, .008, 0), par=ph, bev=0, base=False); lathe([(.012, 0), (0, .001)], mats.flat('vk_steel', (.30, .31, .34), .35, .6), (.018, -.007, .05), (math.pi / 2, 0, 0), ph, 16); s = A[3]; hold(ph, a, b, lambda f: Matrix.Translation(s.HW[1][f] + Vector((-.01, -.03, .06))) @ Matrix.Rotation(math.radians(-10), 4, 'Y')); return A


@seg('p12a', A0, C1_)
def p12a(a, b):
    """2027, same hill, same town: the crowd is ready and the light goes"""
    v = T.at(15, 'shadow') - 4; places.NPALM[0] = 1; africa(a, b, moon=[(a, -.75), (v, -.62), (b + 24, 0.0)]); places.NPALM[0] = 2; cam = Cam().shot(a, b, [(a, (.35, -2.7, 1.70), (.12, 1.4, 1.35), 32), (b, (.05, -2.2, 1.68), (.06, 1.4, 1.42), 32)]); crowd(a, b, cam, v)
    for o_ in [o_ for o_ in bpy.data.objects if o_.type == 'MESH' and o_.name.split('.')[0] in ('sun', 'moon', 'halo')]: bpy.data.objects.remove(o_)      # they look up past the lens: the sun is behind the camera, never behind their backs
    for o_ in bpy.data.objects:      # the far tower stands in the gap between two people, not on a head
        if o_.parent is None and abs(o_.location.x + 9) < .2 and abs(o_.location.y - 33) < .2: o_.location.x += 1.2
    p = empty('SIGN', (-1.35, 1.0, hillz(-1.35, 1.0))); box((.06, .05, 1.0), mats.flat('vk_pole', (.30, .16, .06), .7), par=p); cam.bake()
    bd = box((.86, .04, .34), mats.flat('vk_white', (.90, .88, .82)), (.52, .40, hillz(.52, .40) + .34), (0, .03, 0), name='board'); [box((.05, .04, .5), mats.flat('vk_pole', (.30, .16, .06), .7), (.52 + q, .43, hillz(.52, .40) - .05)) for q in (-.3, .3)]; text('2 AUG', .20, mats.flat('rp_blk', (.01, .01, .01)), (.52, .375, hillz(.52, .40) + .565), (math.pi / 2, .03, 0), depth=.002); text('2027', .17, mats.flat('signred', (.62, .05, .04)), (.52, .375, hillz(.52, .40) + .415), (math.pi / 2, .03, 0), depth=.002)


@seg('p12b', C1_, A1)
def p12b(a, b):
    """the ring of fire over the crowd, and at the edge of the sky one small cloud peeks in"""
    africa(a, b, moon=[(a, -.10), (a + 12, 0.0), (b, 0.0)]); pk = T.at(15, 'same', 1) - 2; cam = Cam().shot(a, b, [(a, (.0, -2.5, .95), (0, 3, 2.45), 27), (b, (.0, -2.1, .95), (0, 3, 2.55), 27)])
    for i, (n, h, bd, x, y, sz) in enumerate((('v1', 'mum', 'rose', -.80, .9, 1.0), ('v2', 'dad', 'orange', -.22, 1.25, 1.02), ('v3', 'boyL', 'boyL', .22, .75, .74), ('v4', 'crowd3', 'red', .80, 1.05, .97), ('v5', 'crowd4', 'navy', .44, 1.50, 1.0))):
        s = Actor(n, h, bd, size=sz); s.set(x=[(a, x)], y=[(a, y)], z=[(a, hillz(x, y))], yaw=[(a, 180)], lean=[(f, (3, -2, 0, -3, 2)[i] + 2.5 * math.sin(f * .22 + i * 2)) for f in range(a, b)], hip=[(f, .03 * abs(math.sin(f * .24 + i))) for f in range(a, b)]); s.arm = [{1: [(a, ('at', .22, .66))], -1: [(a, ('hang',))]}, {1: [(a, ('hip',))], -1: [(a, ('at', -.26, .62))]}, {1: [(a, ('at', .25, .72))], -1: [(a, ('at', -.25, .72))]}, {1: [(a, ('hang',))], -1: [(a, ('hip',))]}, {1: [(a, ('hang',))], -1: [(a, ('at', -.22, .64))]}][i]; s.bake(a, b, cam.pos)
    m = mats.flat('fat', (.86, .86, .92), 1.0); bs = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bs.inputs['Emission Color'].default_value = (.40, .44, .70, 1); bs.inputs['Emission Strength'].default_value = .45; e = empty('PEEK')
    for x, z, r in ((0, .1, 1.0), (-.95, -.05, .78), (.98, -.02, .80), (-.48, .62, .72), (.50, .66, .70), (1.66, -.26, .50), (-1.62, -.28, .48)): o = lathe([(0, -1)] + [(math.cos(u), math.sin(u)) for u in (-1.5708 + 3.1416 * k / 14 for k in range(1, 14))] + [(0, 1)], m, (x, 0, z), par=e, seg=32, name='fatp', smooth=80); o.scale = (r, r, r * .94); noshadow(o)
    hold(e, a, b, lambda f: Matrix.Translation((46 - 19 * sm((f - pk) / 9.) + .5 * math.sin(f / 5.), 120, 62)) @ Matrix.Scale(6.5, 4)); cam.bake()

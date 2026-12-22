from places import *
from scenes.p10 import drum
A0, A1 = T.line(16)[0] - 4, T.line(17)[0] - 4
MID = T.at(16, 'because') - 4


def station(a, b, go=None):
    """Nantes platform: a dark green carriage, iron columns, glass roof, clock, trunks; the name sign hangs in front"""
    sky((.05, .14, .40), (.80, .76, .72), 1.0, fill=(.66, .66, .78), fill_strength=.75); d = Vector((-.55, -.62, .56)); sun(d, 3.2, (1, .86, .64), .03); light(0, d, (1.05, .99, .91), (.55, .53, .60), (.83, .81, .87)); fl = mats.setts('st_fl', (.40, .34, .30)) if hasattr(mats, 'setts') else mats.plaster('st_fl', (.46, .40, .36)); box((14, 5, .3), fl, (0, -.4, 0), base=False).location.z = -.15; box((14, .16, .05), mats.flat('st_edge', (.80, .72, .50), .7), (0, 2.02, -.005)); gn = mats.flat('st_gn', (.035, .15, .095), .35); cr = mats.flat('st_cr', (.80, .68, .42), .5); ir = mats.flat('st_ir', (.05, .17, .20), .4); gl = mats.flat('st_gl', (.10, .15, .20), .12); W = empty('TRAIN')
    box((13, .9, .95), gn, (0, 2.75, .12), par=W, bev=.02, name='car'); box((13, .9, .42), gn, (0, 2.75, 1.86), par=W, bev=.02, name='car2'); box((13, .05, .05), cr, (0, 2.29, .98), par=W); box((13, .05, .05), cr, (0, 2.29, 1.92), par=W); box((13, 1.1, .12), mats.flat('st_rf', (.16, .15, .17), .7), (0, 2.75, 2.28), par=W, bev=.05); box((13, .7, .8), gl, (0, 2.85, 1.07), par=W, bev=0)
    for i in range(14): box((.20, .8, .80), gn, (-6.2 + i * .95, 2.70, 1.07), par=W, bev=.01, name='mull')
    for x in (-1.1, 1.75): box((.62, .06, 1.9), mats.flat('st_dr', (.30, .06, .045), .4), (x, 2.28, .16), par=W, bev=.02, name='tdoor'); box((.40, .07, .62), gl, (x, 2.27, 1.22), par=W, bev=.01); box((.09, .05, .03), mats.flat('vk_brass', (.72, .40, .08), .28, .5), (x + .20, 2.23, 1.0), par=W); box((.66, .30, .05), mats.planks('vk_crate', (.44, .25, .10), .11, 'Z'), (x, 2.16, .05), par=W)
    for x in (-1.75, 1.42): lathe([(.13, 0), (.13, .12), (.07, .18), (.055, .5), (.05, 2.5), (.09, 2.6), (.11, 2.7)], ir, (x, .95, 0), seg=20, name='col', smooth=50); [tube([(x, .95, 2.45), (x + s * .28, .95, 2.75), (x + s * .62, .95, 2.86)], .022, ir, None, 'brace') for s in (-1, 1)]
    box((9, .12, .16), ir, (0, .95, 2.84)); [box((.05, 4, .07), ir, (-3.2 + .8 * i, .2, 3.0), (.10, 0, 0)) for i in range(9)]; pic('nantes_sign', 1.30, .483, None, (-.05, .86, 2.30)); [tube([(x, .87, 2.84), (x, .87, 2.52)], .008, ir, None, 'chain', order=2) for x in (-.55, .45)]
    c = empty('CLOCK', (1.42, .78, 2.0)); lathe([(0, 0), (.19, 0), (.20, .03), (.17, .05), (.17, .035), (0, .035)], ir, (0, 0, 0), (math.pi / 2, 0, 0), c, 36, 'clock'); lathe([(.17, .037), (0, .038)], mats.flat('vk_white', (.90, .88, .82)), (0, 0, 0), (math.pi / 2, 0, 0), c, 36, 'cdial'); k = mats.flat('rp_blk', (.01, .01, .01)); box((.014, .006, .13), k, (0, -.045, 0), par=c, bev=0); box((.016, .006, .09), k, (0, -.047, 0), (0, 1.9, 0), par=c, bev=0)
    crate((.62, .42, .44), (-.98, 1.45, 0), .25, label='OPTIQUE'); crate((.42, .32, .28), (-1.0, 1.47, .44), -.15, label='FRAGILE'); return W


def hay3(s, a, b):
    m = mats.flat('vk_straw', (.80, .58, .18), .8)
    for i, (x, z, r) in enumerate(((-.20, .30, -.9), (.16, .33, .7), (-.05, .31, .15))): o = box((.012, .005, .15), m, bev=0, name='strawh'); noshadow(o); hold(o, a, b, lambda f, x=x, z=z, r=r: s.HM[f] @ Matrix.Translation((x, -.045, z)) @ Matrix.Rotation(r + .06 * math.sin(f * .3 + x * 9), 4, 'Y'))


@seg('p13', A0, A1)
def p13(a, b):
    """something strange: he sniffs at us from the platform, straw in his hat; looks up, and the camera follows to the name of the town where the pigeon lands"""
    station(a, b); g, n = T.at(16, 'strange') - 3, T.at(16, 'nantes'); w = n - 16
    cam = Cam().shot(a, b, [(a, (.10, -1.3, 1.00), (.03, 1.2, .90), 36), (MID, (.05, -1.0, 1.02), (.03, 1.2, .96), 36), (w, (.04, -1.05, 1.04), (.02, 1.2, 1.02), 36), (n + 3, (-.02, -1.20, 1.45), (-.04, .9, 1.83), 32), (b, (-.02, -1.05, 1.47), (-.04, .9, 1.86), 32)]); s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26)
    s.set(x=[(a, -.08)], y=[(a, 1.15)], yaw=[(a, -45), (g, 0)], face=[(a, 'content'), (g, 'skeptical'), (g + 14, 'side_eye'), (MID + 8, 'hmm_curly'), (w, 'look_up'), (n + 5, 'surprise')], lean=[(a, 0), (g, 0), (g + 7, 9, 'over'), (MID + 4, 7), (MID + 14, -3), (w, 1), (w + 7, -5, 'over')], head=[(a, (0, 0, 0)), (g + 7, (.01, -.01, 6)), (MID + 14, (0, 0, -5)), (w + 7, (0, .01, -6))], hip=[(a, 0), (g + 7, -.03), (w, 0), (w + 5, .02, 'over')])
    s.arm = {1: [(a, ('at', .17, .16)), (g + 1, ('at', .16, .32), 6), (MID + 6, ('at', .10, .36), 7), (n - 6, ('at', .24, .50), 6)], -1: [(a, ('at', -.24, .22)), (g + 1, ('at', -.25, .15), 7)]}; s.far = [(-1, a, g + 2)]; s.bake(a, b, cam.pos); hay3(s, a, b); dr = drum(None); hold(dr, a, b, lambda f: aim(s.HW[-1][f] + Vector((-.012, -.05, -.03)), s.HW[-1][f] + Vector((.10, -.05, .30)))); show_all(dr, set(range(a, b)), a, b)
    sg = bpy.data.objects.get('pic_nantes_sign'); sw = lambda f: 5 * ring(f, n - 1, 1.0, 17, 14); hold(sg, a, b, lambda f: Matrix.Translation((-.05, .86, 2.84)) @ Matrix.Rotation(math.radians(sw(f)), 4, 'Y') @ Matrix.Translation((0, 0, -.54))); [hold(o, a, b, lambda f, L=o.matrix_world.copy(): Matrix.Translation((-.05, .87, 2.84)) @ Matrix.Rotation(math.radians(sw(f)), 4, 'Y') @ Matrix.Translation((.05, -.87, -2.84)) @ L) for o in bpy.data.objects if o.name.startswith('chain')]; pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((-.05, .86, 2.84)) @ Matrix.Rotation(math.radians(sw(f)), 4, 'Y') @ Matrix.Translation((.35 + 1.2 * (1 - sm((f - n + 10) / 9.)), 0, -.30 + .9 * (1 - sm((f - n + 10) / 9.)))) @ Matrix.Rotation(math.pi, 4, 'Z')); cam.bake()

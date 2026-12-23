import rig, use
from places import *
from scenes.p10 import drum
A0, A1 = T.line(16)[0] - 4, T.line(17)[0] - 4
MID = T.at(16, 'because') - 4


def hay3(s, a, b):
    m = mats.flat('vk_straw', (.80, .58, .18), .8)
    for i, (x, z, r) in enumerate(((-.20, .30, -.9), (.16, .33, .7), (-.05, .31, .15))): o = box((.012, .005, .15), m, bev=0, name='strawh'); noshadow(o); hold(o, a, b, lambda f, x=x, z=z, r=r: s.HM[f] @ Matrix.Translation((x, -.045, z)) @ Matrix.Rotation(r + .06 * math.sin(f * .3 + x * 9), 4, 'Y'))


@seg('p13', A0, A1)
def p13(a, b):
    """something strange: he sniffs at us from the platform, straw in his hat; looks up, and the camera follows to the name of the town where the pigeon lands"""
    station(a, b); g, n = T.at(16, 'strange') - 3, T.at(16, 'nantes'); w = n - 13
    cam = Cam().shot(a, b, [(a, (.10, -1.3, 1.00), (.03, 1.2, .90), 36), (MID, (.05, -1.0, 1.02), (.03, 1.2, .96), 36), (w, (.04, -1.05, 1.04), (.02, 1.2, 1.02), 36), (n - 3, (-.02, -1.20, 1.45), (-.04, .9, 1.83), 32), (b, (-.02, -1.05, 1.47), (-.04, .9, 1.86), 32)]); s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26)
    s.set(x=[(a, -.08)], y=[(a, 1.15)], yaw=[(a, -45), (g, 0)], face=[(a, 'content'), (g, 'skeptical'), (g + 14, 'side_eye'), (MID + 8, 'side_eye'), (w, 'look_up'), (n + 5, 'surprise')], lean=[(a, 0), (g, 0), (g + 7, 9, 'over'), (MID + 4, 7), (MID + 14, -3), (w, 1), (w + 7, -5, 'over')], head=[(a, (0, 0, 0)), (g + 7, (.01, -.01, 6)), (MID + 14, (0, 0, -5)), (w + 7, (0, .01, -6))], hip=[(a, 0), (g + 7, -.03), (w, 0), (w + 5, .02, 'over')])
    s.arm = {1: [(a, ('at', .17, .16)), (g + 1, ('at', .16, .32), 6), (MID + 6, ('at', .10, .36), 7), (n - 6, ('at', .24, .50), 6)], -1: [(a, ('at', -.27, .20)), (g + 1, ('at', -.29, .14), 7)]}; s.far = [(-1, a, g + 2)]; s.bake(a, b, cam.pos); hay3(s, a, b); dr = drum(None); dr2 = empty('DRUMSTICK'); dr.parent = dr2; dr.rotation_euler = (0, math.pi / 2, 0); use.in_hand(dr2, s, -1, a, b, 12, at=(.03, 0, 0)); show_all(dr, set(range(a, b)), a, b)
    sg = bpy.data.objects.get('pic_nantes_sign'); sw = lambda f: 5 * ring(f, n - 1, 1.0, 17, 14); hold(sg, a, b, lambda f: Matrix.Translation((-.05, .86, 2.84)) @ Matrix.Rotation(math.radians(sw(f)), 4, 'Y') @ Matrix.Translation((0, 0, -.54))); [hold(o, a, b, lambda f, L=o.matrix_world.copy(): Matrix.Translation((-.05, .87, 2.84)) @ Matrix.Rotation(math.radians(sw(f)), 4, 'Y') @ Matrix.Translation((.05, -.87, -2.84)) @ L) for o in bpy.data.objects if o.name.startswith('chain')]; pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((-.05, .86, 2.84)) @ Matrix.Rotation(math.radians(sw(f)), 4, 'Y') @ Matrix.Translation((.35 + 1.2 * (1 - sm((f - n + 10) / 9.)), 0, -.30 + .9 * (1 - sm((f - n + 10) / 9.)))) @ Matrix.Rotation(math.pi, 4, 'Z')); cam.bake()

# act_s19.py: "He built big hot ovens" f1357-1399. The shop man steps up to oven 2, takes the handle, braces and pulls the door down; heat hits
# him; he fans himself and grins. Helper 1 brings an armful of logs, helper 2 waits with the baker's peel and hops back from the heat.
import bpy, math, soot
from mathutils import Vector, Matrix
from perf import *
from props2 import *
A, B = 1357, 1399; P0, P1 = 1370, 1382
def door_u(f):          # sticks, gives, drops the last bit and bounces once
    u = (f - P0) / float(P1 - P0)
    if u <= 0: return 0.0
    if f <= P1: return .06 * sm(u / .25) + .94 * sm((u - .2) / .8) ** 1.15
    return 1.0       # his hand is still on it: it stops with him
def run(door):
    """door = dict(handle=fn(f) -> world point the hand holds)"""
    O = bpy.data.objects; cam = O['cam_S19']
    camkeys(cam, [(A, (1.80, -.35, 1.04), (1.95, 2.2, .95), 20.5), (1364, (1.81, -.34, 1.04), (2.02, 2.2, .95), 21.0), (1376, (1.86, -.31, 1.03), (2.08, 2.2, .97), 23.0), (1386, (1.86, -.31, 1.03), (2.06, 2.2, .98), 22.6), (B, (1.88, -.29, 1.03), (2.06, 2.2, .98), 23.4)], A, B, put, curves)
    H = door['handle']
    for n in ('', '_flour', '_neck'):      # baker 2 stood in this sack
        k = O['S2_sack%s.003' % n]; k.location.x = 3.19; k.location.y = 1.83
    s = Perf('S19_shopman', 'shopman', A, B, cam)
    s.set(x=[(A, 1.58), (1364, 1.86), (1369, 1.88), (1373, 1.87), (1381, 1.88), (1384, 1.80), (1389, 1.79), (1398, 1.83)], y=[(A, 1.90), (1364, 1.94), (B, 1.94)],
          yaw=[(A, 45), (1390, 45)], lean=[(A, 7), (1363, 0), (1369, 3), (1373, -9), (1381, -13), (1383, -10), (1386, -20), (1391, -6), (1398, -1)],
          hip=[(A, 0), (1364, 0), (1369, -.045), (1374, -.05), (1381, -.13), (1385, -.03), (1390, .004), (1398, 0)], hx=[(A, 0), (1372, 0), (1380, -.05), (1388, -.01)],
          head=[(A, (0, 0, 0)), (1368, (.02, -.012, 5)), (1376, (-.01, -.01, -5)), (1383, (-.01, 0, 2)), (1386, (-.04, .012, -10)), (1391, (0, 0, 3)), (1395, (.01, 0, -3)), (1398, (0, 0, 2))],
          face=[(A, 'eager'), (1366, 'determined'), (1371, 'angry_teeth'), (1382, 'surprise'), (1384, 'startle'), (1387, 'wince_o'), (1390, 'open_smile'), (1395, 'proud')])
    s.walks = [(A - 6, 1364, 7, 1, {1: .10, -1: -.09})]
    s.feet = {-1: [(1369, 1374, 1.68, 1.94), (1384, 1388, 1.70, 1.94)], 1: [(1383, 1387, 1.87, 1.94)]}
    grab = ('w', H); fan = lambda f, i: ('at', .17 + (.05 if i % 2 else -.02), .37 + (.02 if i % 2 else -.02))
    s.arm[-1] = [(A, ('hang',)), (1366, grab, 6), (1383, grab), (1387, ('at', .13, .40), 4)] + [(1390 + 2 * i, fan(0, i), 2) for i in range(5)]
    s.skin = lambda p, key: soot.skin(p, 'full') if key in ('wince_o', 'open_smile', 'proud') else p      # the heat leaves him sooty, with two clean rings round the eyes
    s.bake()
    # helper 1: logs in both arms, walks up behind them, stretches to see
    b = Perf('S19_baker1', 'baker1', A, B, cam, 1.0, 1.18)
    b.set(x=[(A, .76), (1376, 1.23), (B, 1.23)], y=[(A, 2.03), (B, 2.03)], yaw=[(A, 45)], lean=[(A, -6), (1376, -8), (1382, -4), (1385, -15), (1391, -5), (1398, 1)], hip=[(A, -.02), (1381, -.02), (1384, -.10), (1387, .01), (1391, -.02), (1398, .0)],
          head=[(A, (0, 0, 2)), (1383, (0, 0, 2)), (1386, (-.02, .01, -8)), (1398, (.02, .01, 4))], face=[(A, 'squint'), (1372, 'neutral'), (1383, 'surprise'), (1391, 'eager')])
    b.walks = [(A - 4, 1376, 9, -1, {1: .05, -1: -.06})]
    b.arm[-1] = [(A, ('at', .06, .10))]; b.arm[1] = [(A, ('at', .30, .13))]; b.bake()
    wood, end = flat('v2_bark', (.23, .115, .05)), flat('v2_logend', (.72, .50, .27))
    def logs(bm):
        for x, z, t in ((0, 0, 3), (.02, .072, -4), (-.02, .142, 5), (.0, .05, 0)): cyl(bm, .036, .36, Matrix.Translation((x, .03 if t == 0 else 0, z)) @ Matrix.Rotation(math.radians(t), 4, 'Y') @ Matrix.Rotation(math.radians(14), 4, 'Z'), cap=1)
    lg = mesh('S19_logs', [wood, end], logs); vis(lg, (A, B)); follow(lg, A, B, lambda f: O['S19_baker1_lean'].matrix_world @ Matrix.Translation((.17, -.062, .135)))
    # helper 2: leans on the peel, hops back from the heat, then swings it down towards the oven
    c = Perf('S19_baker2', 'baker2', A, B, cam, 1.05, .95)
    c.set(x=[(A, 2.88), (1383, 2.88), (1387, 2.97), (B, 2.94)], y=[(A, 2.10), (B, 2.10)], yaw=[(A, -45)], lean=[(A, 3), (1368, 6), (1380, 4), (1386, 14), (1392, 3), (1398, -7)], hx=[(A, .03), (1368, -.02), (1381, .03), (1390, 0)],
          hip=[(A, -.01), (1370, -.03), (1382, -.045), (1385, .06), (1388, -.05), (1392, 0)], head=[(A, (0, 0, -3)), (1370, (0, 0, 5)), (1383, (0, 0, 0)), (1386, (.02, .01, 9)), (1396, (-.02, 0, -5))],
          face=[(A, 'neutral'), (1366, 'hmm_curly'), (1383, 'shock'), (1391, 'happy')])
    c.feet = {1: [(1300, 1301, 2.97, 2.10), (1383, 1387, 3.06, 2.10)], -1: [(1300, 1301, 2.83, 2.10), (1383, 1387, 2.91, 2.10)]}
    c.arm[1] = [(A, ('at', -.15, .16)), (1386, ('at', -.10, .24), 3), (1396, ('at', -.20, .17), 7)]; c.bake()
    def peel(bm):
        cyl(bm, .013, 1.15, Matrix.Translation((0, 0, .0)) @ Matrix.Rotation(math.pi / 2, 4, 'Y')); box(bm, .21, .016, .30, Matrix.Translation((0, 0, .70)), 0, .006)
    pl = mesh('S19_peel', [flat('v2_peelwood', (.60, .37, .17))], peel); vis(pl, (A, B)); tilt = [(A, 4), (1383, 4), (1386, 14), (1391, 4), (1398, -12)]
    def pm(f):
        h = O['S19_baker2_h31'].matrix_world.translation; R = O['S19_baker2'].matrix_world.to_3x3().to_4x4(); return Matrix.Translation(h) @ R @ Matrix.Translation((0, -.02, 0)) @ Matrix.Rotation(math.radians(track(tilt, f)), 4, 'Y') @ Matrix.Translation((0, 0, .10))
    follow(pl, A, B, pm)
    # sign on the oven
    ov = O['S2_bigoven2'].matrix_world.translation
    bd = mesh('S19_sign_board', [flat('v2_signwood', (.42, .22, .09)), flat('v2_signface', (.93, .84, .62))], lambda bm: (box(bm, .56, .022, .235, bev=.006), box(bm, .52, .008, .195, Matrix.Translation((0, -.013, 0)), 1))); bd.location = (2.40, 2.325, 1.36); vis(bd, (A, B))
    tx = text('S19_sign_text', 'BURNT\nON PURPOSE', .084, flat('v2_signink', (.10, .035, .02)), Matrix.Translation((2.40, 2.305, 1.352)) @ Matrix.Rotation(math.pi / 2, 4, 'X')); vis(tx, (A, B))
    # heat: soft puffs roll out of the opening past his face and thin out
    puff(A, B, [(1381 + i * 1.6, Vector((2.34 + .17 * math.sin(i * 2.3), 1.95, .90)), Vector((-.20 - .07 * math.sin(i * 1.7), .02, .42 + .12 * math.cos(i * 2.9))), .060 + .022 * math.sin(i * 1.3), 12) for i in range(8)], cam)
    # one black burst jumps out at him: it covers his face on f1386-1388, and behind it he has turned sooty (f1387)
    puff(A, B, [(1382.8 + .4 * i, Vector((2.26, 1.90 - .004 * i, .96 + .03 * math.sin(i * 2.1))), Vector((-.80 + .07 * math.sin(i * 1.9), 0, .20 + .09 * math.cos(i * 2.3))), .080 + .012 * math.sin(i * 1.3), 7) for i in range(5)], cam, 'sootpuff', (.055, .045, .048), .42, .55)
def puff(a, b, jobs, cam, name='steam', col=(1, .90, .78), core=1.0, thin=1.2):
    O = bpy.data.objects; m = bpy.data.materials.get('v2_' + name)
    if not m:
        m = bpy.data.materials.new('v2_' + name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]
        tc, gr, ma, oi, mu, em, tr, mx, out = [N.new('ShaderNode' + t) for t in ('TexCoord', 'TexGradient', 'MapRange', 'ObjectInfo', 'Math', 'Emission', 'BsdfTransparent', 'MixShader', 'OutputMaterial')]
        gr.gradient_type = 'SPHERICAL'; L.new(tc.outputs['Object'], gr.inputs[0]); L.new(gr.outputs['Fac'], ma.inputs[0]); ma.inputs['From Min'].default_value = 0; ma.inputs['From Max'].default_value = core; mu.operation = 'MULTIPLY'
        L.new(ma.outputs[0], mu.inputs[0]); L.new(oi.outputs['Alpha'], mu.inputs[1]); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = .95
        L.new(mu.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    for i, (t0, p, v, r, life) in enumerate(jobs):
        me = bpy.data.meshes.new(name); me.from_pydata([(math.cos(q * math.tau / 24), math.sin(q * math.tau / 24), 0) for q in range(24)], [], [tuple(range(24))]); me.materials.append(m)
        o = bpy.data.objects.new('S19_%s%d' % (name, i), me); coll().objects.link(o); o.visible_shadow = False; o.visible_diffuse = False; f0 = int(t0); vis(o, (f0, min(b, f0 + life)))
        q = o.constraints.new('COPY_ROTATION'); q.target = cam
        for f in range(f0, min(b, f0 + life) + 1):
            u = (f - t0) / life; e = 1 - (1 - u) ** 2; o.location = p + v * e; o.scale = (r * (1 + 1.9 * e),) * 3; o.color = (1, 1, 1, .75 * min(1, u * 5) * (1 - u) ** thin)
            o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f); o.keyframe_insert('color', frame=f)

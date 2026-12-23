"""demo_use.py KITDIR SCENE OUTDIR f,f,... | a-b [percent]: the plain test scenes of use.py (rifle, drumstick, letter, spyglass, eyepiece, lock, watch, pillow). Python with bpy; CHARFIX = folder with the character cards"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [sys.argv[1], HERE]
import bpy, rig, use; from rig import *; from use import *
FONT = os.environ.get('HANDFONT', HERE + '/dancing-script.woff'); W, OUT = sys.argv[2], sys.argv[3]
def stage(n, col=(.36, .46, .30), wall=(.55, .42, .30), y=2.6, sky=(.35, .58, .95)):
    sc = scene(0, n, (1080, 1920), 6); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*sky, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
    l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'SUN')); l.data.energy = 3.2; l.data.angle = .05; l.rotation_euler = (.75, .45, 0); sc.collection.objects.link(l)
    bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(tint('g', col, 0, .9))
    if wall: block('wall', (9, .1, 5), tint('wall', wall, 0, .9), (0, y, 1.5), None, .01, False)
    return sc
E3 = Vector((0, -2.0, 1.0)); fr = lambda f: bpy.context.scene.frame_set(f)

def rifle_():
    n = 60; stage(n, wall=None); cam = Cam().shot(0, n, [(0, (.10, -1.9, .95), (.18, 1.0, .80), 32), (n, (.10, -1.6, .95), (.18, 1.0, .82), 32)]); s = Actor('sol', 'soldier', 'soldier'); s.set(x=[(0, 0)], y=[(0, 1.0)], yaw=[(0, 75)], face=[(0, 'determined')]); M = rifle(s, cam.pos, 0, n, shots=(20, 42), up=2)
    s.bake(0, n, cam.pos); g = grp('rifle'); wd, st = tint('wood', (.30, .12, .045)), tint('steel', (.10, .11, .13), .6, .35)
    block('butt', (.13, .034, .062), wd, (.065, 0, -.020), g, .010); block('stock', (.36, .032, .034), wd, (.30, 0, -.004), g, .008); t = turned('barrel', [(0, .001), (0, .011), (.52, .011), (.52, .001)], st, g); t.location = (.15, 0, .024); block('rear', (.012, .012, .040), st, (.20, 0, .052), g, .001); block('front', (.010, .010, .040), st, (.655, 0, .052), g, .001); block('guard', (.05, .012, .008), st, (.165, 0, -.040), g, .002)
    place(g, s, (1, -1), M, 0, n); return cam, n

def drumstick_():
    n = 50; stage(n); cam = Cam().shot(0, n, [(0, (.05, -1.5, .95), (.05, 1.0, .86), 34)]); s = Actor('eat', 'extra2', 'extra2'); s.set(x=[(0, 0)], y=[(0, 1.0)], yaw=[(0, 45)], face=[(0, 'open_smile')]); s.arm[-1] = [(0, ('at', .22, .34)), (24, ('at', .16, .02), 14)]; s.bake(0, n, cam.pos)
    g = grp('drumstick'); turned('bone', [(-.09, .001), (-.09, .012), (-.07, .017), (-.06, .009), (.04, .009)], tint('bone', (.92, .88, .75)), g); turned('meat', [(.02, .010), (.05, .030), (.09, .045), (.13, .040), (.155, .018), (.16, .001)], tint('meat', (.48, .17, .04)), g); in_hand(g, s, -1, 0, n, 12, at=(-.03, 0, 0)); return cam, n

def letter_():
    """first person: his own hand writes, the sheet lies on the desk in front of him"""
    n = 100; stage(n); cam = Cam().shot(0, n, [(0, (0, .30, 1.10), (0, .92, .50), 34), (n, (0, .33, 1.06), (0, .92, .50), 34)]); block('desk', (3, 1.6, .05), tint('desk', (.33, .15, .06)), (0, 1.2, .475)); Pg = Matrix.Translation((0, .74, .504)) @ R_(math.radians(-90), 4, 'X') @ R_(math.radians(-3), 4, 'Y')
    p = block('sheet', (.42, .004, .50), tint('paper', (.62, .52, .36), 0, .9), (0, .003, .22), None, .001, False); p.matrix_world = Pg; w = Ink(['Dear Marie,', 'it flies.', 'It also falls.'], lambda f: Pg, (-.17, 0, .42), .062, 8, .5, font=FONT); w.len, w.an = .13, math.radians(-50); q = grp('quill'); turned('nibs', [(0, .001), (.03, .005), (.10, .006)], tint('steel', (.10, .11, .13)), q)
    me = bpy.data.meshes.new('feather'); me.from_pydata([(.05, 0, 0), (.13, 0, .035), (.26, 0, .045), (.36, 0, .01), (.27, 0, -.03), (.12, 0, -.022)], [], [(0, 1, 2, 3, 4, 5)]); me.materials.append(tint('feather', (.90, .90, .95), 0, .8)); o = bpy.data.objects.new('feather', me); bpy.context.scene.collection.objects.link(o); o.parent = q
    pv = Pov(cam, 0, n); H = pv.hand(1, lambda f: w.nib(f) + w.off(f), .17, cuff=(.85, .85, .9), root=(1.02, 1.12, .30)); w.pen(q, None, 1, n, hand=H); return cam, n

def spyglass_():
    n = 80; stage(n, wall=None); cam = Cam().shot(0, n, [(0, (.10, -1.6, 1.0), (.12, 1.0, .86), 34)]); s = Actor('sai', 'extra2', 'extra2'); s.set(x=[(0, 0)], y=[(0, 1.0)], yaw=[(0, 45)], face=[(0, 'neutral'), (40, 'determined')], head=[(0, (0, 0, 0)), (34, (0, 0, 0)), (44, (.01, 0, 4))]); T = Telescope(L=.10); T.opened(0, n, [(0, 0), (12, 0), (26, 1, 'over'), (62, 1), (72, 0)]); B = body(s, cam.pos, -12, n + 12)
    def M(f):
        f = max(-12, min(n + 11, f)); W_, H, E, fw = B[f]; U = upright(W_); u = sm((f - 28) / 10.) - sm((f - 54) / 7.); low = W_ @ Vector((.075, -.12, .13)); return Matrix.Translation(low.lerp(E + U.to_3x3() @ Vector((.0, -.05, 0)), u)) @ U @ R_(math.radians(-14 * u - 4), 4, 'Y')
    two_hands(s, {-1: T.near, 1: T.far}, named('telescope', M), 0, n); s.bake(0, n, cam.pos); place(T.o, s, (1, -1), M, 0, n); return cam, n

def eyepiece_():
    n = 100; stage(n, wall=None); cam = Cam().shot(0, n, [(0, (0, -6, 1.5), (0, 30, 2.4), 30), (n, (0, -6, 1.5), (0, 30, 2.6), 30)])
    for i in range(9): block('tent%d' % i, (2.2, 2, 2 + i % 3), tint('t%d' % (i % 3), [(.8, .2, .1), (.9, .75, .5), (.15, .3, .6)][i % 3]), (-12 + i * 3.1, 34 + i % 2 * 5, 1), None, .05)
    b = turned('ball', [(3 - 3 * math.cos(math.pi * i / 16), 3 * math.sin(math.pi * i / 16) + .001) for i in range(17)], tint('balloon', (.95, .55, .08))); b.matrix_world = Matrix.Translation((1, 40, 9)) @ R_(math.pi / 2, 4, 'Y'); zoom(cam, 45, 50, 2.6)
    p = Pov(cam, 0, n); T = Telescope(L=.13); T.opened(0, n, [(0, 0), (12, 0), (24, 1, 'over'), (29, 1), (33, .88), (38, 1)]); P = [(0, (.45, 1.25, .62)), (10, (.47, .72, .60)), (28, (.47, .72, .60)), (42, (.50, .52, .20)), (49, (.50, .50, .058))]; tl = lambda f: sm((f - 26) / 14.); M = p.M(P, lambda f: R_(math.radians(90 - 62 * (1 - tl(f))), 4, 'Z') @ R_(math.radians(-18 * (1 - tl(f))), 4, 'Y'), .82); H = lambda q: (lambda f: M(f) @ Vector(q(f)))
    hold(T.o, 0, 50, M); show_ = set(range(0, 48)); [show(o, show_, 0, n) for o in T.T + [c for t in T.T for c in t.children]]; p.hand(-1, H(T.near), .17, 0, 48, cuff=(.80, .50, .08)); p.hand(1, H(T.far), .15, 0, 48, cuff=(.80, .50, .08)); p.mask(46, n, lambda f: .02 + .44 * sm((f - 48) / 9.) + 1.1 * sm((f - 80) / 14.) ** 1.5); cam.blur = [(0, 0), (46, 0), (48, 1), (60, 1), (66, .35), (72, .6), (80, 0), (n, 0)]; return cam, n

def lock_():
    n = 90; stage(n, wall=(.24, .13, .07), y=.55); cam = Cam().shot(0, n, [(0, (-.40, -.16, 1.10), (0, .45, .95), 34), (n, (-.36, -.10, 1.08), (0, .45, .95), 34)]); st = tint('steel', (.20, .21, .24), .6, .4); block('hasp', (.30, .012, .07), st, (-.08, .488, 1.02)); 
    for z in (1.036, 1.004): block('stap', (.012, .07, .008), st, (0, .452, z))
    ring = lambda f: Matrix.Translation((0, .455, 1.02)); block('stapv', (.012, .008, .040), st, (0, .420, 1.02)); K = Padlock(.13); F = K.steps(10); L, Q = K.key_parts(ring, 0, n); p = Pov(cam, 0, n); w = K.w
    p.hand(-1, lambda f: L(f) @ (K.b.matrix_basis.to_3x3() @ Vector((-.50 * w, -.10 * w, K.z - .1 * w - .34 * w * (1 - sm((f - F['click'] + 4) / 4.))))), .17, 0, F['out'] + 30 if F['out'] + 30 < n else n, cuff=(.45, .30, .16)); a = F['keyin'] - K.keyin - 6
    p.hand(1, lambda f: Q(f) @ Vector((1.32 * w, 0, 0)), .14, a, F['out'] + 6, cuff=(.45, .30, .16)); print(F); return cam, n

def watch_():
    n = 50; stage(n); cam = Cam().shot(0, n, [(0, (.05, -1.2, .95), (.05, 1.0, .90), 34)]); s = Actor('tim', 'baker3', 'extra3'); s.set(x=[(0, 0)], y=[(0, 1.0)], yaw=[(0, 45)], face=[(0, 'neutral+lookR')]); s.arm[-1] = [(0, ('at', .21, .27))]; s.side = {-1: [(0, 99, -1)]}; s.bake(0, n, cam.pos); o, h, c = watch(.068); hangs(o, s, -1, 0, n, level=True, at=(0, 0, -.012), fist=False); keyxyz(h, 'rotation_euler', {f: (0, math.radians(6 * (f // 6)), 0) for f in range(n)}); return cam, n

def pillow_():
    n = 40; stage(n); cam = Cam().shot(0, n, [(0, (0, -1.4, .95), (0, 1.0, .86), 34)]); s = Actor('sle', 'extra2', 'extra2'); s.set(x=[(0, 0)], y=[(0, 1.0)], yaw=[(0, 0)], face=[(0, 'content')]); s.arm = {1: [(0, ('at', -.02, .10))], -1: [(0, ('at', .03, .16))]}; s.bake(0, n, cam.pos)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=8, use_grid_fill=True)
    for v in bm.verts: k = (1 - (2 * v.co.x) ** 4) * (1 - (2 * v.co.z) ** 4); v.co = Vector((v.co.x * .36, v.co.y * (.02 + .13 * k ** .5), v.co.z * .30))
    me = bpy.data.meshes.new('pillow'); bm.to_mesh(me); me.materials.append(tint('pil', (.86, .88, .95), 0, .9)); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('pillow', me); bpy.context.scene.collection.objects.link(o); outline(o)
    M = lambda f: s.M[f] @ Matrix.Translation((0, -.10, .15)); hold(o, 0, n, M, False); hug(s, 1, 0, n, lambda f: M(f) @ Vector((.185, 0, -.04)), .19); hug(s, -1, 0, n, lambda f: M(f) @ Vector((-.185, 0, .0)), .175); return cam, n

cam, n = globals()[W + '_'](); light(0, (-.5, -.6, .7)); c = cam.bake(); sc = bpy.context.scene
if hasattr(cam, 'blur'): blur(c, cam.blur)
audit(0, n); sc.render.resolution_percentage = int(sys.argv[5]) if len(sys.argv) > 5 else 25; sc.render.image_settings.file_format = 'JPEG'; os.makedirs(OUT, exist_ok=True)
F = [int(x) for x in sys.argv[4].split(',')] if '-' not in sys.argv[4] else list(range(*map(int, sys.argv[4].split('-'))))
if os.environ.get('SAVE'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['SAVE'])
for f in F: sc.frame_set(f); sc.render.filepath = f'{OUT}/{W}_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
sys.stdout.flush(); os._exit(0)

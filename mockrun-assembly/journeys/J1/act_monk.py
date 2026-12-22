"""act_monk.py (J1, owner notes of Dec 22): the monk's whole acting for S02-S05, posed by hand as one performance instead of separate small moves.
Runs on a FINISHED blend after the shared leg/arm steps and before bubbles.py; it replaces every monk key from frame A0 on.
Everything is posed in the picture plane (his root faces the camera): x right, z up, metres. Body space = his torso empty (_lean).
  bpyrun.py -- IN.blend act_monk.py KIT FACES_DIR OUT.blend      (KIT = merged kit, FACES_DIR = monkfaces.py output)
Rules built in: near arm in front, far arm hidden while the body is angled; the mitten closes over the handle, in front of it; his feet stay
close and the legs are 3D tubes, so the floor shadow has the same feet and gap as he has; the face is keyed on the words."""
import bpy, sys, os, re, math, json
from mathutils import Vector, Matrix
a = [x for x in sys.argv[1:] if x != '--']; KIT, FD, OUT = a[:3]
O = bpy.data.objects; sc = bpy.context.scene; C = 'S01_monk'; A0, A1 = 97, 467
root, lean, hp = O[C], O[C + '_lean'], O[C + '_hp']; LZ = O[C + '_lean_SHW'].location.z; HZ = .352

# ---------------------------------------------------------------- the performance: (frame, value) keys, eased; 'S' = snap (fast out)
def track(keys):
    ks = [(k[0], k[1] if isinstance(k[1], tuple) else (k[1],), k[2] if len(k) > 2 else 'E') for k in keys]
    def at(f):
        if f <= ks[0][0]: return ks[0][1]
        for (f0, v0, _), (f1, v1, m) in zip(ks, ks[1:]):
            if f <= f1:
                u = (f - f0) / (f1 - f0)
                u = {'E': u * u * (3 - 2 * u), 'S': 1 - (1 - u) ** 3, 'L': u, 'H': 0 if u < 1 else 1, 'I': u ** 3, 'B': 1 + 2.3 * (u - 1) ** 3 + 1.3 * (u - 1) ** 2}[m]
                return tuple(p + (q - p) * u for p, q in zip(v0, v1))
        return ks[-1][1]
    return at
# body: dx (whole man), torso x, z, tilt deg (+ = to the right)
BODY = track([(97, (0, 0, -.02, 0)), (113, (0, 0, -.02, -3)), (122, (0, -.004, .0, -5)), (127, (0, .012, -.045, 4)), (133, (.02, -.004, .012, -3), 'S'), (137, (.02, -.03, -.02, -8)), (141, (.02, -.03, -.018, -8)), (146, (.02, .03, -.02, 8)), (152, (.02, .028, -.018, 7)),   # facing the shut gate, sighs, turns round to us; looks left, looks right
    (156, (0, -.02, -.035, -5), 'S'), (160, (0, .02, -.03, 5)), (164, (0, -.012, -.045, -4)), (169, (0, -.03, -.05, -8)), (173, (0, -.03, -.055, -8)), (179, (0, .01, .026, 3), 'S'), (186, (0, .004, .018, 2)), (191, (0, 0, .012, 0)), (195, (0, -.006, -.045, -3)), (200, (0, -.006, -.048, -3)),   # pats himself down, finds the spoon, up with it, then the air goes out
    (208, (0, .02, .0, 5)), (222, (0, .012, -.012, 3)), (234, (0, .024, -.03, 7)), (246, (0, .02, -.045, 6)), (260, (0, 0, -.03, 2)),   # watches them march out
    (261, (0, 0, -.015, 0), 'H'), (266, (0, -.006, .004, -3)),
    (272, (0, 0, -.02, 1)), (277, (0, -.008, -.045, 3)), (284, (0, .012, .022, -4), 'S'), (290, (0, .02, .016, -1)), (296, (0, .008, .024, -5)),   # home: up on his toes, rocks
    (298, (0, -.03, .0, -8), 'S'), (303, (0, .012, -.05, 6)), (306, (0, .01, -.045, 5)),                                                        # burst: flinch, then everything sinks
    (311, (0, -.02, -.0, -7)), (315, (0, -.012, .006, -8)), (320, (.03, -.03, -.05, -10)), (322, (.03, -.036, -.058, -12)),                           # bed: big yawn stretch, tips onto the fist
    (324, (0, .03, .0, 7), 'S'), (328, (0, .0, -.075, -2)),                                                             # burst: slips off, catches himself
    (331, (0, .02, -.01, 6)), (334, (.035, -.025, -.065, -7)), (337, (.03, .075, .02, 14), 'S'), (340, (.03, .07, .005, 13)), (344, (.02, .02, -.06, 6)), (357, (.02, .015, -.075, 7)),   # soup: wind-up, lunge with the spoon, nothing
    (360, (.01, -.015, -.02, -6), 'S'), (366, (.01, -.01, -.03, -3)), (370, (0, 0, -.004, -1), 'S'), (378, (0, .0, -.012, -2)), (382, (0, 0, .02, 1), 'S'), (388, (0, -.01, .012, -2)),
    (392, (0, -.018, -.012, -5), 'S'), (395, (0, -.01, .012, -2)), (398, (0, -.018, -.01, -5), 'S'), (400, (0, -.01, .01, -2)),
    (404, (-.05, -.035, -.03, -11)), (407, (-.05, -.03, -.05, -9)), (411, (0, .015, -.03, 4)), (413, (0, .015, -.05, 5)),   # looks left, looks right, a tiptoe step each
    (417, (.0, .0, -.035, 2)), (420, (0, .012, -.045, 6)), (424, (0, .02, -.055, 9)), (427, (0, -.02, .025, -6), 'S'), (431, (0, -.01, .012, -3)), (440, (0, .006, .006, 1)), (446, (0, -.004, .01, -1)),   # collar, stuck, tug, out
    (451, (0, 0, -.035, -4), 'S'), (456, (0, .004, -.03, -3)), (460, (.0, .008, -.045, 4)), (463, (.03, .02, -.01, 7)), (467, (.16, .03, .005, 9), 'L')])
# head: x, z on the neck, tilt
HEAD = track([(97, (0, -.01, 0)), (113, (.0, .004, -5)), (122, (-.004, .012, -9)), (127, (.02, -.026, 9)), (133, (0, .008, -4), 'S'), (137, (-.035, 0, -9)), (141, (-.034, .004, -8)), (146, (.035, 0, 9)), (152, (.034, .004, 8)),
    (156, (.006, -.024, 8), 'S'), (160, (-.006, -.022, -8)), (164, (-.01, -.026, -7)), (169, (-.02, -.034, -12)), (173, (-.02, -.034, -12)), (179, (.0, .016, 5), 'S'), (186, (-.012, .006, -7)), (191, (-.012, .006, -7)), (195, (.0, -.028, 3)), (200, (.0, -.03, 5)),
    (208, (.02, .01, 5)), (222, (.02, .004, 2)), (234, (.03, -.014, 9)), (246, (.034, -.024, 12)), (260, (.01, -.02, 8)), (261, (0, -.01, 2), 'H'), (266, (-.006, .008, -5)),
    (272, (.012, -.02, 7)), (278, (.0, -.024, 6)), (285, (-.012, .012, -13), 'S'), (296, (-.014, .014, -16)), (298, (-.02, 0, -6), 'S'), (304, (.032, -.04, 16)), (306, (.032, -.04, 15)),
    (311, (-.02, .02, -16)), (315, (-.026, .02, -19)), (320, (-.055, -.02, -21)), (322, (-.06, -.026, -24)), (324, (.03, .02, 12), 'S'), (328, (.0, -.03, -6)), 
    (331, (.02, .012, 6)), (334, (.0, 0, 6)), (337, (.03, .01, 3), 'S'), (340, (.03, .0, 2)), (344, (.036, -.03, 12)), (357, (.038, -.036, 14)),
    (359, (-.01, .016, -9), 'S'), (366, (-.006, .008, -4)), (378, (0, 0, -2)), (384, (0, .006, 3)), (391, (-.006, .0, 4)), (392, (.016, -.006, 11), 'S'), (395, (.0, 0, 5)), (398, (.016, -.006, 11), 'S'), (400, (0, 0, 5)),
    (404, (-.045, -.01, -12)), (407, (-.04, -.02, -9)), (411, (.025, -.01, 9)), (413, (.025, -.02, 11)),
    (417, (.0, .016, -7)), (420, (-.01, .018, -9)), (424, (-.02, .012, -13)), (427, (.0, .02, 6), 'S'), (431, (.0, .004, 3)), (446, (0, .004, -3)), (451, (.0, -.018, 6), 'S'), (456, (0, -.016, 6)), (460, (.0, .01, 8)), (464, (.03, 0, 3))])
YAW = track([(97, -120), (125, -120), (133, -30), (141, -30), (145, 30), (152, 30), (155, 0), (200, 0), (206, 60), (246, 60), (252, 30), (261, 30, 'H'),
    (272, 30), (320, 30), (376, 30), (381, 0), (403, 0), (406, -15), (408, -15), (411, 30), (414, 30), (417, 15), (429, 15), (431, 0), (459, 0), (463, 60, 'L'), (467, 60)])
# hands. W -1 = his right (viewer's left; near side when he faces right), W 1 = the other. (x, z) in body space, elbow side sign
HN = track([(97, (-.13, -.03)), (122, (-.13, -.02)), (131, (-.17, .06)), (137, (-.12, .02)), (152, (-.12, .0)),
    (156, (-.03, .15), 'S'), (158, (-.055, .165)), (160, (-.03, .15)), (164, (-.075, .0)), (166, (-.10, .01)), (169, (-.0707, .055)), (172, (-.0707, .055)), (179, (-.30, .33), 'S'), (182, (-.305, .325)), (187, (-.297, .335)), (191, (-.305, .325)), (195, (-.20, .02)), (200, (-.19, -.0)),
    (210, (-.12, .08)), (222, (-.10, .11)), (240, (-.125, -.03)), (260, (-.12, -.05)), (261, (-.115, -.04), 'H'),
    (272, (-.10, -.05)), (278, (-.13, -.03)), (285, (-.005, .13), 'S'), (290, (.005, .14)), (296, (-.005, .13)), (298, (-.13, .11), 'S'), (304, (-.115, -.05)), (306, (-.118, -.045)),
    (311, (-.24, .40)), (315, (-.25, .43)), (320, (-.175, .335)), (322, (-.175, .33)), (324, (-.29, .20), 'S'), (328, (-.125, -.05)), 
    (331, (-.02, .16)), (333, (-.23, .06)), (334, (-.205, .08), 'L'), (335, (-.125, .14), 'L'), (336, (.01, .24), 'L'), (337, (.14, .35), 'L'), (338, (.215, .40), 'L'), (340, (.19, .47)), (344, (.02, .16)), (357, (.02, .155)),
    (360, (-.15, .05), 'S'), (370, (-.17, .08)), (382, (-.28, .20)), (389, (-.283, .395)), (392, (-.238, .42), 'S'), (395, (-.283, .395)), (398, (-.238, .42), 'S'), (400, (-.283, .395)),
    (402, (-.22, .24)), (404, (-.0707, .055)), (405, (-.0707, .055)), (408, (-.05, .10)), (411, (-.07, .12)), (413, (-.07, .12)), (417, (.0, .262)), (420, (.012, .272)), (424, (.03, .285)), (427, (-.185, .33), 'S'), (431, (-.085, .07)), (446, (-.085, .075)),
    (451, (-.045, .10), 'S'), (456, (-.045, .10)), (459, (.0, .27)), (461, (.0, .262)), (464, (-.12, .02)), (467, (-.19, -.02))])
EB_N = track([(272, -1)])
HF = track([(97, (.12, -.02)), (122, (.12, .0)), (131, (.17, .06)), (137, (.05, .11)), (152, (.05, .11)), (156, (.12, -.02), 'S'), (160, (.045, .04)), (163, (.075, .03)), (166, (.05, .03)), (172, (.13, .02)), (179, (.18, .07), 'S'), (191, (.16, .05)), (195, (.125, -.03)), (200, (.122, -.035)),
    (376, (.05, .02)), (380, (.115, .01)), (384, (.155, .015)), (400, (.155, .02)), (407, (.05, .12)), (431, (.135, .0)), (446, (.14, .01)), (451, (.075, .115), 'S'), (456, (.075, .11)), (462, (.12, .0))])
# spoon: tilt in the hand (+ = bowl to the right), 0 = bowl straight up
SP = track([(97, 0), (169, -14), (172, -14), (179, -5, 'S'), (186, 5), (191, 2), (195, 70), (200, 78), (209, 18), (222, 14), (240, 140), (260, 150), (261, 150, 'H'),
    (272, 150), (278, 120), (285, 6, 'S'), (296, 2), (298, -20, 'S'), (304, 196), (306, 190), (311, -26), (315, -34), (320, -30), (324, -60, 'S'), (328, -168), (331, -330), (333, -400), (338, -308), (340, -335), (344, -318), (357, -316),
    (360, -345), (370, -352), (382, -350), (389, -356), (392, -332, 'S'), (395, -356), (398, -332, 'S'), (400, -356), (404, -374)])
FACE = [(97, 'sad'), (130, 'worried'), (135, 'peekL'), (143, 'peekR'), (153, 'startle'), (157, 'dazed'), (165, 'look_down'), (174, 'tada'), (184, 'wistful'), (192, 'flat'), (197, 'exhausted'), (203, 'worried'), (218, 'longing'), (240, 'sad'), (252, 'sigh'), (261, 'sigh'), (268, 'sad'), (272, 'sad'), (276, 'wistful'), (290, 'wistful'), (297, 'jolt'), (300, 'longing'), (307, 'yawn'), (317, 'doze'), (322, 'jolt'), (326, 'exhausted'), (329, 'lick'), (340, 'jolt'), (343, 'hungry1')] + \
       [(f, 'hungry2' if (f - 346) // 2 % 2 == 0 else 'hungry1') for f in range(346, 358, 2)] + [(358, 'idea'), (370, 'sly'), (386, 'slygrin'), (403, 'peekL'), (409, 'peekR'), (414, 'sly'), (418, 'tug'), (425, 'tada'), (444, 'slygrin'), (449, 'peekL'), (454, 'peekR'), (459, 'sly')]
FACE = sorted(dict(FACE).items())
# feet: x of each foot, lift; [W -1, W 1]. Resting gap .30 head widths
G = .062
FL = track([(97, (-G, 0)), (127, (-G, 0)), (130, (-G + .04, .06)), (133, (-G + .02, 0)), (152, (-G + .02, 0)), (154, (-G + .01, .05)), (156, (-G, 0)), (272, (-G, 0)), (401, (-G, 0)), (402, (-G, 0)), (404, (-G - .05, .05)), (406, (-G - .05, 0)), (409, (-G - .05, 0)), (411, (-G + .0, .045)), (413, (-G + .03, 0)), (416, (-G, .03)), (418, (-G, 0)), (461, (-G, 0)), (464, (.05, .07)), (466, (.20, .0)), (467, (.20, 0))])
FR = track([(97, (G, 0)), (124, (G, 0)), (127, (G + .02, .06)), (130, (G + .04, 0)), (143, (G + .04, 0)), (145, (G + .06, .03)), (147, (G + .05, 0)), (152, (G + .05, 0)), (154, (G + .025, .055)), (156, (G, 0)), (272, (G, 0)), (334, (G, 0)), (336, (G + .04, .05)), (338, (G + .075, 0)), (356, (G + .075, 0)), (358, (G + .03, .04)), (360, (G, 0)), (402, (G - .02, .04)), (404, (G - .045, 0)), (407, (G - .05, 0)), (408, (G - .02, .05)), (411, (G + .045, 0)), (414, (G + .045, 0)), (416, (G, .03)), (418, (G, 0)), (459, (G, 0)), (462, (G + .08, .06)), (464, (G + .11, 0)), (467, (G + .11, .02))])
TOE = track([(97, 0), (174, 0), (179, 1, 'S'), (188, .8), (194, 0), (272, 0), (284, 1), (296, 1), (300, 0), (335, 0), (337, 1), (341, 0), (381, 0), (404, .8), (413, .8), (418, 0), (467, .3)])   # heel lift share

# ---------------------------------------------------------------- helpers
def new_keys(o, path, frames, vals):
    """replace o's keys of `path` from A0 on with per-frame linear keys"""
    ad = o.animation_data or o.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(o.name + '_act')
    n = len(vals[0]); cur = getattr(o, path) if '.' not in path and '[' not in path else None
    for i in range(n):
        fc = ad.action.fcurves.find(path, index=i); before = fc.evaluate(A0 - 1) if fc and len(fc.keyframe_points) else (cur[i] if cur is not None else vals[0][i])
        if fc:
            for k in [k for k in reversed(fc.keyframe_points) if k.co[0] >= A0 - 1]: fc.keyframe_points.remove(k, fast=True)
        else: fc = ad.action.fcurves.new(path, index=i)
        k = fc.keyframe_points.insert(A0 - 1, before); k.interpolation = 'CONSTANT'
        for f, v in zip(frames, vals): k = fc.keyframe_points.insert(f, v[i], options={'FAST'}); k.interpolation = 'LINEAR'
        fc.update()
def vis(o, on):
    """visible exactly on the frames of the set `on` from A0 on; before A0 untouched"""
    ad = o.animation_data or o.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(o.name + '_vis')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    fc = ad.action.fcurves.find('hide_render')
    if fc is None: fc = ad.action.fcurves.new('hide_render'); fc.keyframe_points.insert(sc.frame_start - 1, float(o.hide_render))
    for k in [k for k in reversed(fc.keyframe_points) if k.co[0] >= A0]: fc.keyframe_points.remove(k, fast=True)
    last = None
    for f in range(A0, A1 + 1):
        v = 0. if f in on else 1.
        if v != last: k = fc.keyframe_points.insert(f, v); last = v
    for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
    fc.update()
FR_ = list(range(A0, A1 + 1)); rad = math.radians
COLS = [c for c in O[C + '_btop'].users_collection]
def join(c, o, like=None):
    """o into c with the light-link state of a card that is already there: a plain 'include' member in an exclude list turns that light off for the whole set"""
    c.objects.link(o); L = c.collection_objects; nm = [x.name for x in c.objects]; k = nm.index((like or O[C + '_btop']).name)
    L[nm.index(o.name)].light_linking.link_state = L[k].light_linking.link_state
def link(o):
    for c in list(o.users_collection): c.objects.unlink(o)
    for c in COLS: join(c, o)
def breathe(f): return .0045 * math.sin(f / 30 * 2 * math.pi * .55)
P = {f: dict(b=BODY(f), h=HEAD(f), y=YAW(f)[0], n=HN(f), r=HF(f), s=SP(f)[0], fl=FL(f), fr=FR(f), t=TOE(f)[0]) for f in FR_}

# two side steps to his right, out of the marching soldier's way (K: his head hid the walk-off), back in place under the cutaway
SD, SL, SR = -.34, track([(187, (0, 0)), (190, (-.17, .06)), (193, (-.34, 0)), (261, (0, 0), 'H')]), track([(192, (0, 0)), (195, (-.17, .06)), (198, (-.34, 0)), (261, (0, 0), 'H')]); SB = track([(187, 0), (198, SD), (261, 0, 'H')])
for f in FR_:
    if 187 <= f < 261:
        b_ = SB(f)[0]; P[f]['b'] = (P[f]['b'][0] + b_,) + tuple(P[f]['b'][1:])
        for t_, k_ in (('fl', SL(f)), ('fr', SR(f))): P[f][t_] = (P[f][t_][0] + k_[0] - b_, P[f][t_][1] + k_[1])

# body, head, whole man
R = root.matrix_world.to_3x3(); base = root.location.copy()
def right(f): sc.frame_set(f); m = root.matrix_world.to_3x3(); return m @ Vector((1, 0, 0))
rt = {f: right(f) for f in FR_}
new_keys(root, 'location', FR_, [tuple(base + rt[f] * P[f]['b'][0]) for f in FR_])
for sfx in ('', '_SHW'):
    if C + '_lean' + sfx in O:
        o = O[C + '_lean' + sfx]; o.rotation_mode = 'XYZ'; new_keys(o, 'location', FR_, [(P[f]['b'][1], 0, LZ + P[f]['b'][2] + breathe(f)) for f in FR_]); new_keys(o, 'rotation_euler', FR_, [(0, rad(P[f]['b'][3]), 0) for f in FR_])
        o = O[C + '_hp' + sfx]; o.rotation_mode = 'XYZ'; new_keys(o, 'location', FR_, [(P[f]['h'][0], 0, HZ + P[f]['h'][1] + .6 * breathe(f - 5)) for f in FR_]); new_keys(o, 'rotation_euler', FR_, [(0, rad(P[f]['h'][2]), 0) for f in FR_])
    for n in ('_whole',):
        if C + n + sfx in O: o = O[C + n + sfx]; o.rotation_mode = 'XYZ'; new_keys(o, 'location', FR_, [(0, 0, 0)] * len(FR_)); new_keys(o, 'rotation_euler', FR_, [(0, 0, 0)] * len(FR_)); new_keys(o, 'scale', FR_, [(1, 1, 1)] * len(FR_))

# torso cards by body angle
def card15(y): return int(round(y / 15.) * 15)
CARD = {f: card15(P[f]['y']) for f in FR_}
def torso(y, sfx=''):
    nm = C + '_btop' + ('' if y == 0 else '_y%+04d' % y) + sfx
    if nm in O: return O[nm]
    src = O[C + '_btop_y+030' + sfx]; o = src.copy(); o.data = src.data.copy(); o.name = nm; o.animation_data_clear()
    for c in src.users_collection: join(c, o, src)
    for s in o.material_slots:
        s.material = s.material.copy()
        for n in s.material.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and 'btop' in (n.image.filepath + n.image.name): n.image = bpy.data.images.load(f'{KIT}/bodycards/monk_btop_y{y:+04d}.png', check_existing=True)
    return o
for sfx in ('', '_SHW'):
    for y in set(CARD.values()): torso(y, sfx)
    for o in [o for o in O if re.fullmatch(re.escape(C) + r'_btop(_y[+-]\d+)?' + sfx, o.name)]:
        m = re.search(r'_y([+-]\d+)', o.name); y = int(m.group(1)) if m else 0; vis(o, {f for f in FR_ if CARD[f] == y})

# coats: no mirror. The base blend has the coat cards at scale x -1, which puts the knot on the wrong side (Q row 53); the lamp points move with it
for o in [o for o in O if o.name.startswith(C + '_btop')]:
    if o.scale.x < 0:
        o.scale.x = -o.scale.x
        for p_ in ('lc_lp', 'lc_lp_real'):
            if p_ in o: v_ = list(o[p_]); v_[0] = -v_[0]; o[p_] = v_
        if o.animation_data and o.animation_data.action:
            o.animation_data.action = o.animation_data.action.copy()
            for c in o.animation_data.action.fcurves:
                if 'lc_lp' in c.data_path and c.array_index == 0:
                    for k in c.keyframe_points: k.co[1] = -k.co[1]
                    c.update()

# faces
def view(f): y = P[f]['y']; return 'F' if abs(y) < 22 else ('QR' if y > 0 else 'QL') if abs(y) < 75 else ('PR' if y > 0 else 'PL')
def face(f): return [k for g, k in FACE if g <= f][-1]
FV = {f: (face(f), view(f)) for f in FR_}
tm = next(o for o in O if o.name.startswith(C + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW'))
for o in [o for o in O if o.name.startswith(C + '_d_') and o.type in ('MESH', 'EMPTY')]: vis(o, set())
for k, v in sorted(set(FV.values())):
    o = tm.copy(); o.data = tm.data.copy(); o.name = f'{C}_d_act_{k}~{v}'; o.animation_data_clear(); o.hide_render = True; link(o)
    p = next(p for p in (f'{FD}/monk_h_{k}@{v}.png', f'{KIT}/face2cards/monk_h_{k}@{v}.png') if os.path.exists(p))
    m = tm.material_slots[0].material.copy(); o.material_slots[0].material = m
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = bpy.data.images.load(p, check_existing=True)
    vis(o, {f for f in FR_ if FV[f] == (k, v)})

# arms: two bones, drawn as the kit's 4-point tube
def solve(S, H, side, L=.18):
    d = H - S; D = min(max(d.length, 1e-4), 2 * L * .995); h = math.sqrt(max(0, L * L - D * D / 4)); n = Vector((-d.z, 0, d.x)).normalized(); up = d.x * side < -.12   # reaching across the body: elbow hangs down, never over the face
    return S + d * .5 + n * h * ((-1 if n.z > 0 else 1) if up else (1 if n.x * side >= 0 else -1))
def near(f): return -1 if CARD[f] > 16 else 1 if CARD[f] < -16 else 0      # by the coat that is drawn, so no arm is missing for one frame in a turn
CUTS = [215, 261]
def perp(d): return Vector((-d.z, 0, d.x)).normalized()
def calm(d, r=3):
    """how far the elbow stands off the shoulder-hand line, without snaps: running average inside one view (never across a cut)"""
    out = {}
    for f in d:
        a_ = max([c for c in CUTS if c <= f] or [A0]); b_ = min([c for c in CUTS if c > f] or [A1 + 1]) - 1; W_ = [(g, r + 1 - abs(g - f)) for g in range(max(a_, f - r), min(b_, f + r) + 1)]; out[f] = sum(d[g] * w_ for g, w_ in W_) / sum(w_ for _, w_ in W_)
    return out
AR = {-1: O[C + '_n3-1'].data.bevel_depth, 1: O[C + '_n31'].data.bevel_depth}
LOG = []
for w in (-1, 1):
    ap, b1, b2, h3 = (O[C + n % w] for n in ('_ap%d', '_b3%d', '_b3b%d', '_h3%d')); K = {o: [] for o in (ap, b1, b2, h3)}; EL = {}; DY = []; HZ_ = O[C + '_h3%d_hand' % w].location.z
    for f in FR_:
        q = P[f]['n'] if w == -1 else P[f]['r']; s_ = Vector((w * .062 * math.cos(rad(P[f]['y'])), 0, .285)); h_ = Vector((q[0], 0, q[1])); EL[f] = (solve(s_, h_, w) - (s_ + h_) / 2).dot(perp(h_ - s_))
    EL = calm(EL)
    for f in FR_:
        nr = near(f); y = -.052 if (nr == w or nr == 0) and not (f >= 376 and CARD[f] * w > 0) else .03;      # half turned: the far arm comes out from behind him, it doesn't pop up on his front
        q = P[f]['n'] if w == -1 else P[f]['r']
        S = Vector((w * .062 * math.cos(rad(P[f]['y'])), 0, .285)); H = Vector((q[0], 0, q[1])); E = (S + H) / 2 + perp(H - S) * EL[f]
        if w == -1:                                                                                     # hand in the collar: elbow out to the side and low, clear of chest and chin
            k_ = max(0., min(1., (f - 412) / 3., (427 - f) / 2.), min(1., (f - 456) / 2., (464 - f) / 2.)); E = E.lerp(S + Vector((-.125, 0, -.085)), k_)
        if (H - S).length > .343: LOG.append((f, w, round((H - S).length, 3)))
        yh = y - .034 if (q[1] > .2 or nr == w or nr == 0) and y < 0 else y
        yh += .003 * w                                                                                    # the two hand cards never at one depth: where they overlap, one would cut the other out
        front = (w == -1 and (166 <= f <= 404 or 420 <= f <= 460)) or (w == 1 and 447 <= f <= 457)                                            # the mitten round the spoon's handle or over the paper's edge: only the hand card comes forward, the cuff stays behind the prop
        DY.append((0., .0005 + ((-.170 + .003 * w) - yh if front else 0.), HZ_))
        for o, v, yy in ((ap, S, -.022 if y < 0 else .02), (b1, E + (S - E) * .22, y), (b2, E + (H - E) * .22, y), (h3, H, yh)): K[o].append((v.x, yy, v.z))
    for o, v in K.items(): new_keys(o, 'location', FR_, v)
    new_keys(O[C + '_h3%d_hand' % w], 'location', FR_, DY)
    show = {f for f in FR_ if near(f) in (0, w)}
    for n in ('_n3%d', '_h3%d_hand', '_n3cap%d', '_h3%d_hand_SHW'):
        if C + n % w in O: vis(O[C + n % w], show)
    for n in ('_h3%d_hand_open', '_noodle%d', '_h3%d_hand_open_SHW'):
        if C + n % w in O: vis(O[C + n % w], set())
print('ARM_REACH over', LOG[:20])

# legs: tubes, hips under the hem, knees bend forward as he sinks
for n in ('_body_blegs', '_body_blegs_SHW', '_body', '_body_SHW'):
    if C + n in O: vis(O[C + n], set())
for o in O:
    if re.match(re.escape(C) + r'_(wleg|body_blegsS|body_blegsw)', o.name): vis(o, set())
ink = O[C + '_n31'].data.materials[0]; HB = .0158; GZ = 0.
def tube(name, bevel, n, order):
    d = bpy.data.curves.new(name, 'CURVE'); d.dimensions = '3D'; d.bevel_depth = bevel; d.bevel_resolution = 4; d.use_fill_caps = True; s = d.splines.new('NURBS'); s.points.add(n - 1); s.order_u = order; s.use_endpoint_u = True; s.resolution_u = 10
    o = bpy.data.objects.new(name, d); d.materials.append(ink); link(o); o.parent = root; o.hide_render = True; return o
def key_points(o, frames, pts):
    d = o.data; d.animation_data_create(); d.animation_data.action = bpy.data.actions.new(o.name + '_pts')
    for i in range(len(pts[0])):
        for ax in range(4):
            fc = d.animation_data.action.fcurves.new(f'splines[0].points[{i}].co', index=ax); fc.keyframe_points.add(len(frames)); fc.keyframe_points.foreach_set('co', [z for f, p in zip(frames, pts) for z in (f, (tuple(p[i]) + (1.,))[ax])])
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
            fc.update()
for w, tr in ((-1, 'fl'), (1, 'fr')):
    leg, foot = tube(f'{C}_actleg{w:+d}', .0137, 3, 3), tube(f'{C}_actfoot{w:+d}', HB, 3, 3); A, B = [], []
    for f in FR_:
        p = P[f]; b = p['b']; y = p['y']; dep = -(.065 + .07 * max(0., min(1., (f - 333) / 3., (360 - f) / 3.))) * w * (1 if y < -7 else -1 if y > 7 else 0) ; fx, lift = p[tr]; turn = 1 if y > 7 else -1 if y < -7 else w; heel = .03 * p['t']
        a_ = b[3]; hip = Vector((b[1] + w * .042 * (1 if abs(y) < 45 else .5) - math.sin(rad(a_)) * .07, .006, LZ + b[2] + breathe(f) - .07)); ank = Vector((fx, dep, HB + .012 + lift + heel)); toe = Vector((fx + turn * .098, dep - .012, HB + .7 * lift))
        Lg = .282; d = ank - hip; D = min(d.length, 2 * Lg * .9995); h = math.sqrt(max(0, Lg * Lg - D * D / 4)); wide = 1.15 if w * turn < 0 else .45; mid = (hip + ank) / 2 + Vector((turn * h * (wide if abs(y) > 7 else .5 if w * b[1] <= 0 else .2), 0, 0)); A.append((hip, mid, ank)); B.append((ank, ank.lerp(toe, .35), toe))   # one knee gives, the other leg carries
    key_points(leg, FR_, A); key_points(foot, FR_, B); vis(leg, set(FR_)); vis(foot, set(FR_))
# hem covers the hips: the torso card is in front of them (hips .006 behind)

# props ride on the torso empty, so they stay with the hand through every lean. spoon_S01 / recipe_S05 are swapped for act copies from A0 on
def body_child(name, src=None):
    o = src.copy(); o.data = src.data.copy(); o.name = name; o.animation_data_clear(); o.parent = lean; o.matrix_parent_inverse = Matrix.Identity(4); o.rotation_mode = 'XYZ'
    for c in list(o.constraints): o.constraints.remove(c)
    link(o); return o
Y_HAND, Y_PROP, Y_FRONT = -.086, -.068, -.148; SPS = 1.2; BELT = 404; GRAB = 174   # Y_FRONT: in front of both sleeves (their cloth reaches -.134)
vis(O['spoon_S01'], set()); sp = body_child('spoon_act', O['spoon_S01']); sp.scale = (SPS,) * 3; L_, R_ = [], []
for f in FR_:
    p = P[f]
    if 172 <= f < BELT: y = Y_FRONT if GRAB <= f < 402 else Y_PROP; L_.append((p['n'][0], y, p['n'][1])); R_.append((0, rad(p['s']), 0))
    else: L_.append((max(-.0707, .1 * math.sin(rad(p['y'] - 45))), -.03, .055)); R_.append((0, rad(-14 + 8 * math.sin(f * .8) * (f > 459)), 0))   # tucked under the rope belt
new_keys(sp, 'location', FR_, L_); new_keys(sp, 'rotation_euler', FR_, R_); vis(sp, set(FR_))

def flat(name, col, polys):
    """flat ink-style card: [(points, colour index)] in x, z, drawn front to back by a hair"""
    me = bpy.data.meshes.new(name); V, Fc, mi = [], [], []
    for k, (pts, c) in enumerate(polys): Fc.append(list(range(len(V), len(V) + len(pts)))); V += [(x, -.0012 * k, z) for x, z in pts]; mi.append(c)
    me.from_pydata(V, [], Fc)
    for c in col:
        m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); u = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], u.inputs[0]); me.materials.append(m)
    for pl, c in zip(me.polygons, mi): pl.material_index = c
    o = bpy.data.objects.new(name, me); link(o); o.parent = lean; o.rotation_mode = 'XYZ'; o.visible_shadow = False; o.hide_render = True; return o
INKC, DARK, PAPER, PAPER2 = (.028, .017, .022), (.085, .032, .014), (.75, .58, .30), (.60, .43, .20)
# belt loop: a band of the same rope over the handle, so the tucked spoon is held by something
loop = flat('spoon_loop_act', (INKC, (.56, .36, .13)), [([(-.036, -.024), (.036, -.024), (.036, .024), (-.036, .024)], 0), ([(-.029, -.016), (.029, -.016), (.029, .016), (-.029, .016)], 1)])
new_keys(loop, 'location', FR_, [(max(-.0707, .1 * math.sin(rad(P[f]['y'] - 45))) - .007, -.052, .081) for f in FR_]); vis(loop, set(FR_))
# the open collar: a dark slit under the chin that his hand goes into
Q = Vector((.0, 0, .262)); neck = flat('collar_act', (INKC, DARK), [([(-.062, .035), (.062, .035), (.0, -.075)], 0), ([(-.047, .03), (.047, .03), (.0, -.056)], 1)])
op = track([(413, .05), (417, 1), (424, 1.25), (426, 1.0, 'S'), (429, .05), (456, .05), (459, .62), (461, .62), (464, .05)])
new_keys(neck, 'location', FR_, [(Q.x, -.03, Q.z)] * len(FR_)); new_keys(neck, 'scale', FR_, [(op(f)[0], 1, op(f)[0]) for f in FR_]); vis(neck, set(range(414, 429)) | set(range(457, 464)))
# folded recipe: hangs from the mitten back to the slit, only the part that is out shows
FL_, FW = .135, .052; fold = flat('recipe_fold_act', (INKC, PAPER, PAPER2), [([(-FW, 0), (FW, 0), (FW, -1), (-FW, -1)], 0), ([(-FW + .009, -.05), (FW - .009, -.05), (FW - .009, -.95), (-FW + .009, -.95)], 1), ([(-.006, -.05), (.0, -.05), (.0, -.95), (-.006, -.95)], 2)])
L_, R_, S_ = [], [], []
for f in FR_:
    h = Vector((P[f]['n'][0], 0, P[f]['n'][1])); d = h - Q; free = 425 <= f <= 457; ln = FL_ if free else min(FL_, max(.012, d.length + (.018 if f < 425 else 0)))
    an = math.atan2(d.x, d.z) if d.length > .02 and not free else {425: .5, 426: .75, 427: .9, 428: .5}.get(f, .15); top = h + Vector((math.sin(an), 0, math.cos(an))) * .02
    L_.append((top.x, Y_FRONT, top.z)); R_.append((0, an, 0)); S_.append((1, 1, ln))
new_keys(fold, 'location', FR_, L_); new_keys(fold, 'rotation_euler', FR_, R_); new_keys(fold, 'scale', FR_, S_); vis(fold, set(range(420, 429)) | set(range(457, 461)))
# the open sheet: flicks open upward from the mitten, is hugged to the chest, folds shut again
vis(O['recipe_S05'], set()); pg = body_child('recipe_act', O['recipe_S05']); L_, R_, S_ = [], [], []
m = pg.material_slots[0].material.copy(); pg.material_slots[0].material = m
for n in m.node_tree.nodes:
    if n.type == 'MAPPING':
        n.inputs['Scale'].default_value = (1, 1, 1); n.inputs['Location'].default_value = (0, 0, 0)
if m.node_tree.animation_data: m.node_tree.animation_data_clear()
STN = []
def blot(name, cx_, cy_, r, wob, cols):
    me = bpy.data.meshes.new(name); V, Fc, mi = [], [], []
    for k_, (rr, c_) in enumerate(cols):
        i0 = len(V); V += [(cx_ + r[0] * rr * (1 + wob * math.sin(3 * t_ + 1) + .6 * wob * math.sin(5 * t_)) * math.cos(t_), cy_ + r[1] * rr * (1 + wob * math.sin(3 * t_ + 1)) * math.sin(t_), .0015 + .0005 * k_) for t_ in [i * math.pi / 14 for i in range(28)]]; Fc.append(tuple(range(i0, i0 + 28))); mi.append(k_)
    me.from_pydata(V, [], Fc)
    for _, c_ in cols:
        m_ = bpy.data.materials.new(name); m_.use_nodes = True; nt = m_.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c_, 1); u_ = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], u_.inputs[0]); me.materials.append(m_)
    for pl, k_ in zip(me.polygons, mi): pl.material_index = k_
    o = bpy.data.objects.new(name, me); link(o); o.parent = pg; o.visible_shadow = False; o.hide_render = True; STN.append(o)
# used paper: a custard stain in the upper right corner (the thumbprint was cut Dec 22: nobody could tell what it was)
blot('stain_custard', .058, -.062, (.024, .020), .13, [(1., (.62, .33, .06)), (.80, (.80, .50, .10))]); blot('stain_drop', .028, -.082, (.006, .006), .1, [(1., (.62, .33, .06))])
us = track([(428, .60), (430, .64), (434, 1.10, 'S'), (436, .96), (438, 1.0), (451, 1.0), (454, .62), (457, .60)]); uw = track([(428, .60), (431, 1.0), (453, 1.0), (457, .62)]); cx = track([(427, (-.03, -.05)), (434, (.085, .095), 'S'), (446, (.085, .095)), (451, (.045, .065)), (454, (.045, .045)), (457, (.01, -.045))]); tw = track([(428, 22), (431, -5, 'S'), (434, 5), (440, 3), (446, 6), (451, -9), (456, -7)])
for f in FR_:
    u = us(f)[0]; c = cx(f); L_.append((P[f]['n'][0] + c[0], Y_FRONT, P[f]['n'][1] + c[1] * (.4 + .6 * u))); R_.append((rad(90), rad(tw(f)[0]), 0)); S_.append((.78 * uw(f)[0], 1.1 * u, 1))
new_keys(pg, 'location', FR_, L_); new_keys(pg, 'rotation_euler', FR_, R_); new_keys(pg, 'scale', FR_, S_); vis(pg, set(range(429, 457))); [vis(o_, set(range(429, 457))) for o_ in STN]
# flour jumps out of his hair where the spoon taps it
import random
rf = random.Random(3)
def disc(name, r, cols):
    V, Fc, mi = [], [], []
    for k_, (gr, _) in enumerate(cols):
        for cx_, cz_, cr in ((0, 0, 1), (-.8, -.15, .7), (.85, -.1, .75), (-.35, .5, .65), (.4, .45, .7)) if r > .02 else ((0, 0, 1),): i0 = len(V); V += [(cx_ * r + (cr * r + gr) * math.cos(t_), -.0004 * len(Fc), cz_ * r + (cr * r + gr) * math.sin(t_)) for t_ in [i * math.pi / 9 for i in range(18)]]; Fc.append(tuple(range(i0, i0 + 18))); mi.append(k_)
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], Fc)
    for _, c_ in cols: me.materials.append(MAT_[c_])
    for pl, k_ in zip(me.polygons, mi): pl.material_index = k_
    o = bpy.data.objects.new(name, me); link(o); o.parent = lean; o.visible_shadow = False; o.hide_render = True; return o
MAT_ = {}
for c_ in ((.88, .86, .80), (.45, .41, .36)):
    m_ = bpy.data.materials.new('flour'); m_.use_nodes = True; nt = m_.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c_, 1); u_ = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], u_.inputs[0]); MAT_[c_] = m_
for hit, amt in ():        # flour puffs cut Dec 22 21:48Z: read as a small cloud with dots across his face
    p = P[hit]; a_ = rad(p['s']); src = Vector((p['n'][0] + .17 * 1.2 * math.sin(a_), 0, p['n'][1] + .17 * 1.2 * math.cos(a_)))
    for k in range(8):
        big = k < 2; r = (rf.uniform(.034, .042) * (1 if k == 0 else .6) if big else rf.uniform(.006, .011)) * amt; o = disc(f'flour{hit}_{k}', r, [(.007 if big else .003, (.45, .41, .36)), (0., (.88, .86, .80))]); sx = 0 if big else (k - 4.5) * .035; Lk = 10 if big else 9; vx, vz = ((-.03, -.13)[k] if big else rf.uniform(-.14, .05)), rf.uniform(.05, .11) if big else rf.uniform(.10, .20); Fk = [f for f in range(hit, hit + Lk) if f < 409]
        # keyed on every frame of the act so the card never shows anywhere else
        ul = lambda f: max(0., min(1., (f - hit) / Lk)); new_keys(o, 'location', FR_, [(src.x + sx + vx * (1 - (1 - ul(f)) ** 2), -.075 - .004 * (2 - k if big else 0) + (0 if big else .004), src.z + vz * (1 - (1 - ul(f)) ** 2) - (0 if big else .30 * ul(f) ** 2)) for f in FR_]); new_keys(o, 'scale', FR_, [((.45 + .8 * min(1, 2 * ul(f))) * (1 - max(0, (ul(f) - .45) / .55) ** 1.5) + .001,) * 3 for f in FR_]); vis(o, set(Fk))
# the finger on his lips
fi = tube('finger_act', .0085, 2, 2); fi.parent = lean; fi.data.splines[0].points[0].co = (0, 0, 0, 1); fi.data.splines[0].points[1].co = (-.004, 0, .058, 1); fi.rotation_mode = 'XYZ'
new_keys(fi, 'location', FR_, [(P[f]['r'][0], Y_HAND - .012, P[f]['r'][1]) for f in FR_]); vis(fi, set())

for w in (-1, 1):   # arms as thick as the legs (owner), if limbfix.sh has not done it already
    c = O[C + '_n3%d' % w].data
    if c.bevel_depth < .011: c.bevel_depth = .0128
bpy.context.view_layer.update(); sc['act_monk'] = json.dumps([A0, A1]); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ACT_MONK_OK', OUT)

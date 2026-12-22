"""j4c_act.py (S17-S18, version 2, Dec 22): the acting of the queue, the shop man, the monk and the boy, one table per person.
  bpyrun.py -- X.blend j4c_act.py OUT.blend CONTACTS.json     after turnsync, outfits, stances and the camera pass; before limbfix.sh
HANDS  (frame, x, z): hand place in the body's own frame (metres; x right on screen, z up from the hips; shoulders about x +-.08, z .29;
       chin z .38, brow z .60). Eased between keys. The elbow is solved from the real shoulder, so the arm keeps its length.
BODY   (frame, lean degrees (+ = to screen right), side step of the hips x, dip or stretch z). The body moves first, the hand follows.
Every hand listed here is a planned move (scene['move_hold']), so the arm passes only sort its layers. A far hand that is not listed is
switched off by farhide."""
import bpy, sys, json, math
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; OUT, CJ = a[:2]
O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = sc.frame_start, sc.frame_end
ARM = 0.40                                    # shoulder -> hand along the arm, metres at scale 1 (Rick 1.0-1.25 head widths with the mitten)

def beats(f0, f1, step, A, B):                # a hand that goes back and forth: A, B, A, B ... every step frames
    return [(f, *(A if k % 2 == 0 else B)) for k, f in enumerate(range(f0, f1, step))]
def bob(f0, f1, step, deg, z, base=0.):       # laugh / chew / hop
    return [(f, base + (deg if k % 2 else -deg), 0, z if k % 2 else 0) for k, f in enumerate(range(f0, f1, step))]

HANDS = {
 # 1 leans in, hand under the chin, then waves at the monk to be next
 ('S12_crowd1', '1'): [(1211, -.045, .335), (1246, -.045, .335), (1254, -.20, .47), (1259, -.25, .45), (1264, -.19, .48), (1269, -.25, .45), (1274, -.20, .47), (1284, -.045, .335)],
 # 2 bored: fist on the hip, the other hand taps her cheek, then opens to the side ("how long?")
 ('S12_crowd2', '-1'): [(1211, -.115, .045)],
 ('S12_crowd2', '1'): [(1211, .135, .40), (1222, .135, .40), (1225, .155, .39), (1228, .135, .40), (1231, .155, .39), (1234, .135, .40), (1258, .135, .40), (1264, .155, .39), (1270, .135, .40), (1279, .135, .40), (1282, .155, .39), (1285, .135, .40), (1288, .155, .39), (1291, .135, .40), (1302, .155, .39)],
 # 3 looks up at the sky going dark; the lanterns pop on, he starts and his hat jumps; one hand stays on the hip, the other hangs (an arm up at the brim came down over his neighbour's face)
 ('S12_crowd3', '1'): [(1211, .12, .05), (1222, .12, .05), (1229, .13, .08), (1238, .12, .05)],
 ('S12_crowd3', '-1'): [(1211, -.10, -.07), (1222, -.10, -.07), (1229, -.17, -.01), (1239, -.10, -.07), (1262, -.10, -.07), (1272, -.125, -.05), (1286, -.10, -.07)],
 # 4 tells a story with the near hand
 ('S12_crowd4', '-1'): [(1211, .10, .20), (1217, .19, .33), (1223, .11, .22), (1230, .20, .36), (1236, .15, .24), (1242, .10, .20), (1250, .10, .20), (1257, .17, .50), (1266, .17, .50), (1274, .10, .22), (1281, .19, .32), (1290, .09, .16)],
 # 5 listens, hand on the mouth, then walks up, arm swinging
 ('S12_crowd5', '1'): [(1211, .11, .05), (1220, .11, .05), (1229, -.13, .39), (1254, -.13, .39), (1262, .09, -.02), (1271, .02, -.07)] + beats(1281, 1304, 9, (.16, -.05), (.01, -.07)),
 # 6 palm with coins, the other hand counts them
 ('S12_crowd6', '-1'): [(1211, -.10, .18)],
 ('S12_crowd6', '1'): [(1211, .03, .30)] + [q for k in range(6) for q in ((1216 + 9 * k, -.10 + .03 * (k % 3), .25), (1221 + 9 * k, .04, .31))] + [(1272, .13, .52), (1284, .13, .52), (1292, .03, .30)],
 # 7 seen from behind, hands on the hips; 8 far away, hand behind the head
 ('S12_crowd7', '-1'): [(1211, -.12, .05)], ('S12_crowd7', '1'): [(1211, .12, .05)],
 ('S12_crowd8', '-1'): [(1211, -.10, .50)],
 # shop man: counts heads with the near hand, jab by jab; turns to us, pulls the cloth out, wipes his brow; it slips; the hand opens and sinks
 ('S12_shopman', '-1'): [(1211, .06, .14), (1216, .03, .17), (1222, .22, .30), (1229, .13, .29), (1236, .25, .33), (1243, .16, .32), (1250, .27, .35), (1257, .17, .34), (1264, .28, .37), (1276, .28, .37), (1287, -.02, .16), (1297, -.13, .045)],
 ('S12_shopman', '1'): [(1295, .10, .02), (1300, .115, .03), (1306, .20, .20), (1313, .17, .56), (1317, .10, .625), (1321, .17, .57), (1325, .10, .625), (1329, .16, .58), (1335, .20, .47), (1341, .21, .43), (1347, .26, .24), (1353, .18, .05), (1356, .18, .04)],
 # boy: tart to the mouth, chews, looks at it, bites again
 ('S12_boy', '-1'): [(1211, .13, .39), (1231, .13, .39), (1240, .19, .24), (1252, .19, .24), (1259, .13, .39), (1272, .13, .39), (1282, .20, .30)],
}
BODY = {
 'S12_crowd1': [(1211, -7, 0, 0), (1226, -9, 0, .004), (1246, -7, 0, 0), (1250, -3, 0, -.008), (1256, -9, 0, .012)] + [(1256 + 5 * k, -9 + 2 * (k % 2), 0, .012 * (k % 2)) for k in range(1, 5)] + [(1284, -6, 0, 0), (1306, -8, 0, 0)],
 'S12_crowd2': [(1211, 4, .02, 0), (1230, 3, .025, .003), (1244, -4, -.02, 0), (1258, -4, -.02, -.004), (1268, 3, .01, .006), (1284, 1.5, 0, 0), (1296, -3, -.01, 0)],
 'S12_crowd3': [(1211, 4, 0, 0), (1224, 6, 0, .006), (1229, 2, 0, .02), (1240, 7, 0, .008), (1254, 5, 0, .004), (1262, 0, 0, -.014), (1270, 0, 0, 0), (1284, 4, 0, 0), (1300, 3, 0, 0)],
 'S12_crowd4': [(1211, 3, 0, 0), (1217, 7, 0, .004), (1223, 3, 0, 0), (1230, 8, 0, .006), (1242, 2, 0, 0), (1252, 0, 0, -.006), (1258, 9, 0, .008), (1268, 4, 0, 0), (1281, 7, 0, .004), (1294, 3, 0, 0)],
 'S12_crowd5': [(1211, -4, 0, 0), (1224, -8, -.015, 0), (1240, -5, 0, 0), (1254, 2, .01, .006)] + bob(1258, 1270, 4, 3, .012, 5) + [(1276, 0, 0, 0), (1300, -2, 0, 0)],
 'S12_crowd6': [(1211, -3, 0, 0), (1230, -5, -.01, -.004), (1250, -3, 0, 0), (1268, -4, 0, 0), (1276, 5, .015, .004), (1288, 3, .01, 0), (1298, -3, 0, 0)],
 'S12_crowd7': [(1211, 6, .02, 0), (1228, 7, .025, 0), (1246, -5, -.02, 0), (1270, -6, -.02, 0), (1290, 5, .02, 0)],
 'S12_crowd8': [(1211, 0, 0, 0), (1230, 6, .02, .004), (1252, 5, .015, 0), (1276, -4, -.01, 0), (1300, 2, 0, 0)],
 'S12_shopman': bob(1211, 1219, 3, 3, .010, -3) + [(1222, 8, .02, .004), (1229, 2, 0, 0), (1236, 9, .025, .006), (1243, 3, 0, 0), (1250, 10, .025, .008), (1257, 4, 0, 0), (1264, 11, .03, .012), (1276, 9, .025, .008), (1287, -2, -.01, -.008), (1297, 0, 0, 0)]
              + bob(1300, 1312, 3, 1.5, .006) + [(1318, -4, -.015, 0), (1326, -2, -.01, 0), (1330, 1, 0, .022), (1335, -7, -.02, .004), (1343, -5, -.015, -.004), (1351, -8, -.02, 0), (1357, -8, -.02, 0)],
 'S12_monk': [(1211, 2, 0, 0), (1217, 3, .01, .014), (1223, 0, 0, 0), (1229, -3, -.01, .014), (1235, 0, 0, 0), (1250, 4, .015, .004), (1266, 5, .02, .004), (1280, -3, -.01, 0), (1300, 3, .01, .008), (1320, 0, 0, 0)],
 'S12_boy': bob(1211, 1231, 4, 2, .008, 4) + [(1240, 7, .01, 0), (1252, 5, .01, 0)] + bob(1259, 1276, 4, 2, .008, 4) + [(1284, 0, 0, .016), (1294, 4, .01, 0), (1310, 3, 0, 0)],
}

UNTIL = {('S12_shopman', '-1'): 1324}      # after that he is turned to the board and the far arm goes behind him

# a hand that goes from the hip to the head swings out wide: on the way the elbow changes sides, and that only stays unseen on a straight arm
def ev(keys, f):
    if f <= keys[0][0]: return Vector(keys[0][1:])
    for p, q in zip(keys, keys[1:]):
        if f <= q[0]:
            t = (f - p[0]) / (q[0] - p[0]); t = t * t * (3 - 2 * t); return Vector(p[1:]).lerp(Vector(q[1:]), t)
    return Vector(keys[-1][1:])
def put(o, path, vals, fr):
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
    for i in range(len(vals[0])):
        fc = ad.action.fcurves.find(path, index=i)
        if fc: ad.action.fcurves.remove(fc)
        fc = ad.action.fcurves.new(path, index=i); fc.keyframe_points.add(len(fr))
        for k, f, v in zip(fc.keyframe_points, fr, vals): k.co = (f, v[i]); k.interpolation = 'LINEAR'
        fc.update()
fr = list(range(F0, F1 + 1)); hold_ = json.loads(sc.get('move_hold', '[]'))
for ch, K in BODY.items():
    L = O[ch + '_lean']; r = L.location.copy(); seed = sum(map(ord, ch))
    pos, rot = [], []
    for f in fr:
        d, x, z = ev(K, f); br = .0025 * math.sin(2 * math.pi * f / (52 + seed % 17) + seed)      # breath, own rhythm
        pos.append((r.x + x, r.y, r.z + z + br)); rot.append((L.rotation_euler.x, math.radians(d), L.rotation_euler.z))
    put(L, 'location', pos, fr); put(L, 'rotation_euler', rot, fr)
SH = {}                      # shoulders per frame, read in one pass (a frame change on a full street is slow)
for f in fr:
    sc.frame_set(f)
    for ch, sd in HANDS: SH[ch, sd, f] = O[f'{ch}_ap{sd}'].location.copy()
for (ch, sd), K in HANDS.items():
    H, B, C = (O[f'{ch}_{p}{sd}'] for p in ('h3', 'b3', 'b3b')); ks, bs, cs = [], [], []
    for f in fr:
        S = SH[ch, sd, f]; q = ev(K, f); h = Vector((q.x, S.y - .03, q.y)); u = Vector((h.x - S.x, h.z - S.z)); d = max(u.length, 1e-4)
        if d > ARM * .97: u *= ARM * .97 / d; d = ARM * .97; h = Vector((S.x + u.x, h.y, S.z + u.y))
        b = math.sqrt(max(0., ((ARM - .4 * d) / 2) ** 2 - (.3 * d) ** 2)); n = Vector((-u.y, u.x)) / d
        if n.dot(Vector((.8 * int(sd), -.6))) < 0: n = -n
        P = [Vector((S.x + u.x * t + n.x * b, S.y - .015, S.z + u.y * t + n.y * b)) for t in (.3, .7)]
        ks.append(tuple(h)); bs.append(tuple(P[0])); cs.append(tuple(P[1]))
    put(H, 'location', ks, fr); put(B, 'location', bs, fr); put(C, 'location', cs, fr)
    hold_.append([ch, sd, max(F0, K[0][0]), UNTIL.get((ch, sd), F1)])
sc['move_hold'] = json.dumps(hold_)

# legs hang 2 cm behind the torso card: at 2 mm the thigh showed in front of the coat as soon as the body leaned
for o in O:
    if '_body_blegs' in o.name and not o.name.endswith('_SHW') and o.location.y < .02: o.location.y = .02

# the cloth slips out of his hand and falls, turning, to the step
f_drop = 1338; c = O['J4_cloth_S18']; k = c.constraints[0]; sc.frame_set(f_drop - 1); bpy.context.view_layer.update(); m = c.matrix_world.copy(); base = m.translation.copy()
gz = O['S12_shopman'].matrix_world.translation.z + .012; ct = json.load(open(CJ)); q0 = m.to_euler('XYZ'); land = None
c.animation_data_create()
if not c.animation_data.action: c.animation_data.action = bpy.data.actions.new('ClothAction')
loc0, rot0 = c.location.copy(), c.rotation_euler.copy()
k.influence = 1; k.keyframe_insert('influence', frame=f_drop - 1); k.influence = 0; k.keyframe_insert('influence', frame=f_drop)
c.location, c.rotation_euler = loc0, rot0; c.keyframe_insert('location', frame=f_drop - 1); c.keyframe_insert('rotation_euler', frame=f_drop - 1)
cam = sc.camera.matrix_world.translation; fw = (cam - base); fw.z = 0; fw.normalize()
for f in range(f_drop, F1 + 1):
    t = (f - f_drop + 1) / 30; z = base.z - 4.2 * t * t - .15 * t; u = min(1, (base.z - max(z, gz)) / (base.z - gz)); z = max(z, gz)
    if z == gz and land is None: land = f
    c.location = (base.x + fw.x * .10 * u + .03 * math.sin(9 * u) * (1 - u), base.y + fw.y * .10 * u, z); c.rotation_euler = (q0.x + (math.radians(0) - q0.x) * u ** 2, .5 * math.sin(7 * u) * (1 - u), q0.z + .8 * u)
    c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
for fc in c.animation_data.action.fcurves:
    for p in fc.keyframe_points: p.interpolation = 'CONSTANT' if 'influence' in fc.data_path or p.co.x < f_drop else 'LINEAR'
ct = [e for e in ct if e.get('kind') != 'drop'] + [dict(shot='S18', char='S12_shopman', prop=c.name, kind='drop', f0=f_drop, land=land or F1, surface='stone')]
json.dump(ct, open(CJ, 'w'), indent=1); sc['mt_contacts'] = json.dumps(ct)
sc.frame_set(F0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('J4C_ACT_OK', len(HANDS), 'hands', len(BODY), 'bodies, cloth lands', land)

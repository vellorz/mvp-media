# G70 hat v2 (post-pass on a built rvk blend): hat card follow-through + walk tilt (Rick #07, kit walk66 seq_walk.py/secondary.py)
#  - the hat chases the head pivot: position drag (omega 1.2, zeta 0.8) on the head's world height and on the head's own nod,
#    so on a head snap it arrives ~2 f late with a small overshoot (Rick #04 toque: peak 1-2 f after, settles ~6 f);
#  - the hat stays seated: it follows the head's whole tilt (rvk heads take the full lean, unlike kit walk66 HEADUP) with drag;
#  - vertical slip clamped to +-0.05 HW (Rick #07), so a fast crouch never leaves the hat floating;
#  - walking (root speed along the card x axis) dips the brim ~8 deg toward the walk, ramped and dragged.
# usage: blender -b in.blend --python hatdrag71.py -- out.blend
import bpy, sys, math, mathutils
sys.path.insert(0, '/root/cc/src/rbr'); import secondary71 as SEC
OUT = sys.argv[sys.argv.index('--') + 1]
sc = bpy.context.scene
TILT = 8.0; V0 = 0.012   # deg; m/frame for full walk tilt
hats = [o for o in bpy.data.objects if o.name.endswith('_hat70')]
def rng(o):
    fc = [c for c in (o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []) if c.data_path == 'hide_render']
    if not fc: return (sc.frame_start, sc.frame_end)
    on = [int(k.co[0]) for k in fc[0].keyframe_points if k.co[1] < 0.5]; off = [int(k.co[0]) for k in fc[0].keyframe_points if k.co[1] >= 0.5]
    a = min(on); b = min([f for f in off if f > a] or [sc.frame_end + 1]) - 1
    return (a, b)
def xtilt(M):   # deg, + = card x axis dips (Blender +rot y on an unrotated child)
    x = (M.to_3x3() @ mathutils.Vector((1, 0, 0))).normalized(); return math.degrees(math.asin(max(-1, min(1, -x.z))))
info = {}
for h in hats:
    hp = h.parent; ln = hp.parent; r = hp
    while r.parent: r = r.parent
    a, b = rng(h); info[h.name] = dict(h=h, hp=hp, ln=ln, r=r, a=a, b=b, z=[], th=[], tl=[], xw=[], p=[], base=tuple(h.location))
frames = sorted({f for d in info.values() for f in range(d['a'] - 2, d['b'] + 1)})
for f in frames:
    sc.frame_set(f)
    for d in info.values():
        if d['a'] - 2 <= f <= d['b']:
            Mh = d['hp'].matrix_world; d['z'].append(Mh.translation.z); d['th'].append(xtilt(Mh)); d['tl'].append(xtilt(d['ln'].matrix_world))
            d['xw'].append((Mh.to_3x3() @ mathutils.Vector((1, 0, 0))).normalized()); d['p'].append(d['r'].matrix_world.translation.copy())
for n, d in info.items():
    N = len(d['z']); hs = d['hp'].matrix_world.to_scale().z or 1.0
    nod = list(d['th']); HW = (d['h'].dimensions.x / 1.2) or 0.82 * 0.43; CL = 0.05 * HW
    v = [0.0] + [(d['p'][i] - d['p'][i - 1]).dot(d['xw'][i]) for i in range(1, N)]
    v = [sum(v[max(0, i - 3):i + 4]) / len(v[max(0, i - 3):i + 4]) for i in range(N)]   # 7 f mean (a step is ~10 f)
    wt = [TILT * max(-1, min(1, x / V0)) for x in v]
    DZ, _ = SEC.follow_drag(d['z'], None, omega=1.2, zeta=0.8); DZ = [max(-CL, min(CL, x)) for x in DZ]
    DN = SEC.drag(nod, 1.2, 0.8); DW = SEC.drag(wt, 1.2, 0.8)
    h = d['h']; bx, by, bz = d['base']; mx = 0.0
    for i in range(2, N):
        f = d['a'] - 2 + i
        world = (nod[i] + DN[i]) + (wt[i] + DW[i])     # hat world tilt: head tilt arriving late + walk dip (late)
        h.location = (bx, by, bz + DZ[i] / hs); h.keyframe_insert('location', index=2, frame=f)
        h.rotation_euler = (h.rotation_euler.x, math.radians(world - d['th'][i]), h.rotation_euler.z); h.keyframe_insert('rotation_euler', index=1, frame=f)
        mx = max(mx, abs(DZ[i]), 0)
    print('HATDRAG', n, d['a'], d['b'], 'lean_max %.1f' % max(abs(x) for x in d['tl']), 'nod_max %.1f' % max(abs(x) for x in nod), 'walk_max %.1f' % max(abs(x) for x in wt), 'dz_max %.3f' % mx)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('HATDRAG_OK', len(info))

# pairturn (motion thread, Dec 11): Rick's LISTENERS turn their heads 3/4 toward whoever the shot is about (Rick #22 t10-12 "the
# strings", t48-50 commander/Ding, #22 t40 group: listener faces drawn at a 3/4 angle toward the speaker, the speaker stays front/1).
# Pilot: every pair/group listener held FRONT faces the whole shot (only pupils moved via eyeline), so pairs read as two people
# posing for the lens. This pass swaps each listener's face drawings to the APPROVED face2 angle card of the same key (<kind>_h_<key>@L2
# or @R2, toward the lead on screen) for the shot, and yaws its 3D hat to hat3d_rick's YAW for that angle. No new drawings.
# Lead per shot = LEADS (narration-named, same as gesthold). Skipped: the lead, walkers (walk cards visible > 40 % of the shot),
# characters whose drawings already carry an angle (planned turns), and anyone whose angle card file is missing.
# Run AFTER listenpass, BEFORE eyeline (eyeline skips look variants it has no card for; 3/4 cards already look sideways).
#   blender -b X.blend -P pairturn.py -- OUT.blend    env PAIRTURN=0 off, ANG (2), LEADS, FACEDIR (default: the card's own folder if it exists, else the ygfz4h face2cards checkout)
import bpy, sys, os, re, json
from bpy_extras.object_utils import world_to_camera_view as w2c
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
ANG = os.environ.get('ANG', '2')
LEADS = dict(x.split(':') for x in os.environ.get('LEADS', 'S04:customs,S06:bookseller,S07:fisherman,S08:bookseller,S09:printer,S11:postman,S12:dad').split(','))
YAW = {'F': 0, 'L1': -20, 'L2': -35, 'L3': -55, 'R1': 20, 'R2': 35, 'R3': 55}

def vis_share(o_list, f1, f2):
    fr = set()
    for o in o_list:
        ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
        if fc: fr |= {f for f in range(f1, f2 + 1) if fc.evaluate(f) < .5}
    return len(fr) / max(1, f2 - f1 + 1)

def tex(o):
    for s in o.material_slots:
        m = s.material
        for n in (m.node_tree.nodes if m and m.use_nodes else []):
            if n.type == 'TEX_IMAGE' and n.image: return m, n
    return None, None

if os.environ.get('PAIRTURN', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    imgcache = {}
    for S, lead in LEADS.items():
        if S not in SH: continue
        f1, f2 = SH[S]; L = O.get(S + '_' + lead)
        if not L: continue
        cam = O['cam_' + S]; sc.frame_set((f1 + f2) // 2)
        lx = w2c(sc, cam, O[L.name + '_hp'].matrix_world.translation).x
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp') and o != L]:
            ch = r.name
            if vis_share([o for o in O if o.name.startswith(ch + '_') and 'blegswk' in o.name and not o.name.endswith('_SHW')], f1, f2) > .4:
                print('PAIRTURN skip walker', ch); continue
            dr = [o for o in O if re.match(re.escape(ch) + r'_d_[^~]+$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW')]
            if not dr or any('@' in o.name and not o.name.endswith('@F') for o in dr): print('PAIRTURN skip (planned angles)', ch); continue
            x = w2c(sc, cam, O[ch + '_hp'].matrix_world.translation).x
            ang = ('L' if lx < x else 'R') + ANG
            n = 0; miss = 0
            for o in dr:
                m, nd = tex(o)
                if not nd: continue
                p = bpy.path.abspath(nd.image.filepath) if nd.image.filepath else ''
                stem = os.path.splitext(os.path.basename(p or nd.image.name))[0].split('@')[0]
                D = next((d for d in (os.environ.get('FACEDIR'), os.path.dirname(p), '/home/user/r31/render-test/rvk3/face2cards') if d and os.path.isdir(d)), '')
                f = os.path.join(D, stem + '@' + ang + '.png')
                if not os.path.exists(f): miss += 1; continue
                if f not in imgcache: imgcache[f] = bpy.data.images.load(f, check_existing=True); imgcache[f].pack()   # self-contained blend for the PC chain
                for oo in [o] + [x_ for x_ in (O.get(o.name + '_SHW'),) if x_]:
                    mm, nn = tex(oo)
                    if not nn: continue
                    mc = mm.copy(); mc.name = mm.name + '@' + ang
                    oo.material_slots[0].material = mc; tex(oo)[1].image = imgcache[f]
                n += 1
            for hn in [o for o in O if o.name.startswith(ch + '_hat') and o.type in ('MESH', 'EMPTY') and o.parent and o.parent.name.startswith(ch + '_hp')]:
                act = hn.animation_data.action if hn.animation_data else None
                fz = act.fcurves.find('rotation_euler', index=2) if act else None
                if fz:
                    for k in [k for k in fz.keyframe_points if f1 - .5 <= k.co[0] <= f2 + .5][::-1]: fz.keyframe_points.remove(k)
                    for fr_ in (f1, f2):
                        kp = _kins(fz, fr_, __import__('math').radians(YAW[ang])); kp.interpolation = 'CONSTANT'
                    fz.update()
                else:
                    hn.rotation_euler.z = __import__('math').radians(YAW[ang])
            print('PAIRTURN', S, ch, '->', ang, 'toward', lead, '(%d drawings, %d missing cards)' % (n, miss))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PAIRTURN_OK', OUT)

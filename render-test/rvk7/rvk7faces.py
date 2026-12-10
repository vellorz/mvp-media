# rvk7 face/costume round (owner YES on all pilot faces+costumes, faces thread ygfz4h 0a59887). Post-pass on a finished rvk7_<mode>.blend.
# 1) head cards swapped by file name from FACEDIR (render-test/rvk3/face2cards), 2) BODYDIR same for body cards (optional),
# 3) old hat3d_rvk '<inst>_hat70' trees removed where hat3d_rick builds the Rick 3D hat, 4) hat3d_rick.post with HATFS=0
#    (Freestyle hat ink = 4.5 min/frame on CPU) -> hats keep their own 'ink' solidify hull instead.
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]
C16 = os.environ['C16HATS']; sys.path.insert(0, C16)
os.environ['HATFS'] = '0'
import hat3d_rick as H
for env in ('FACEDIR', 'BODYDIR'):
    D = os.environ.get(env, ''); have = set(os.listdir(D)) if D and os.path.isdir(D) else set(); n = 0
    for im in bpy.data.images:
        b = os.path.basename(bpy.path.abspath(im.filepath)) or im.name
        if b in have:
            if im.packed_file: im.unpack(method='REMOVE')
            im.filepath = os.path.join(D, b); im.reload(); im.pack(); n += 1
    print('RVK7FACES', env, 'swapped', n)
import json
CJ = json.load(open(os.environ.get('CASTJSON', '/root/cc/src/cast.json'))); CJ = CJ.get('chars', CJ)
gone = 0
for o in [o for o in bpy.data.objects if o.name.endswith('_hat70') and o.parent and o.parent.name.endswith('_hp')]:
    hp = o.parent; inst = hp.name[:-3]
    kind = next((m.name.split('_h_')[0] for c in hp.children if c.name.startswith(inst + '_d_') and c.type == 'MESH'
                 for m in c.data.materials if m and '_h_' in m.name), None)
    rk = (CJ.get(kind) or {}).get('rick')
    if kind in H.HAT3D_KIND or rk in H.HAT3D:
        for c in list(o.children_recursive) + [o]: bpy.data.objects.remove(c, do_unlink=True)
        gone += 1; print('RVK7FACES drop old hat', inst, kind)
# body16 (faces thread ac5add2): card sizes unchanged, only shoulder pivot x moves (lib.GEO[body][1]): scale ap x by new/old
SH = {'fishwife': 0.112 / 0.179, 'organbuilder': 0.125 / 0.179, 'grandma': 0.125 / 0.179, 'postman': 0.179 / 0.112}
for hp in [o for o in bpy.data.objects if o.name.endswith('_hp')]:
    inst = hp.name[:-3]
    kind = next((m.name.split('_h_')[0] for c in hp.children if c.name.startswith(inst + '_d_') and c.type == 'MESH'
                 for m in c.data.materials if m and '_h_' in m.name), None)
    f = SH.get(kind)
    if not f or os.environ.get('BEAN16') == '1': continue   # rule 691 bean cards carry the widths; beanpass.py sets the pivots
    for o in [o for o in bpy.data.objects if o.name.startswith(inst + '_ap') and '_ap' in o.name[len(inst):len(inst) + 3]]:
        o.location.x *= f
        ad = o.animation_data
        if ad and ad.action:
            for fc in ad.action.fcurves:
                if fc.data_path == 'location' and fc.array_index == 0:
                    for k in fc.keyframe_points:
                        k.co.y *= f; k.handle_left.y *= f; k.handle_right.y *= f
    print('RVK7FACES body16 shoulders', inst, kind, round(f, 3))
n = H.post(None)
for o in bpy.data.objects:
    if '_hat3r' in o.name:
        for md in o.modifiers:
            if md.type == 'SOLIDIFY' and md.name == 'ink': md.show_render = md.show_viewport = True
print('RVK7FACES_OK old hats dropped', gone, 'new', n)
bpy.ops.wm.save_as_mainfile(filepath=OUT)

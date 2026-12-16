# Freestyle off (hatink line art took ~4.5 min/frame on one CPU core; the Dec 8 pilot rendered without it). Saves in place.
# FIX Dec 9: a disabled hatink layer feeds WHITE into C16_hatink_over (alpha = character mask) -> blank white characters.
# So the overlay node is bypassed too (passes the main image through).
import bpy
# FACERELINK (v9, Dec 14): if <blend dir>/facerelink.txt lists card dirs (one per line), every image whose file name exists in one of
# them is relinked there and repacked (faces thread ygfz4h d44c9533: owner-approved black eye centres + guestM moustache-safe mouths).
# Node-based passes (skinpass, bodypass) are untouched; only the pixels change. Idempotent.
import os as _o0
_rl = _o0.path.join(_o0.path.dirname(bpy.data.filepath), 'facerelink.txt')
if _o0.path.exists(_rl):
    _dirs = [l.strip() for l in open(_rl) if l.strip() and _o0.path.isdir(l.strip())]
    _have = {}
    for _d in _dirs:
        for _f in _o0.listdir(_d): _have.setdefault(_f, _o0.path.join(_d, _f))
    _n = 0
    for _im in bpy.data.images:
        _b = _o0.path.basename(bpy.path.abspath(_im.filepath)) if _im.filepath else _im.name
        if _b in _have and (_im.packed_file or _o0.path.normcase(bpy.path.abspath(_im.filepath)) != _o0.path.normcase(_have[_b])):   # packed = repack from disk (cards updated in place)
            if _im.packed_file: _im.unpack(method='REMOVE')
            _im.filepath = _have[_b]; _im.reload(); _im.pack(); _n += 1
    print('FACERELINK', _dirs, 'relinked', _n, flush=True)
# EXPOADD (v9 sidecar, sets thread yzrarr df5eef21: Rick interiors mean luma 78-137, #34/#35 115-124; our print shop 83-85):
# <blend dir>/expoadd.txt lines '<substring of blend name> <stops>' add stops to every scene's view exposure once (idempotent via sc['expoadd']).
_ea = _o0.path.join(_o0.path.dirname(bpy.data.filepath), 'expoadd.txt')
if _o0.path.exists(_ea):
    _bn = _o0.path.basename(bpy.data.filepath)
    for _l in open(_ea):
        _p = _l.split()
        if len(_p) == 2 and _p[0] in _bn:
            for _sc in bpy.data.scenes:
                _v = float(_p[1]); _old = float(_sc.get('expoadd', 0.0))
                _sc.view_settings.exposure += _v - _old; _sc['expoadd'] = _v
                print('EXPOADD', _bn, _sc.name, _v, 'exposure now', round(_sc.view_settings.exposure, 3), flush=True)
for sc in bpy.data.scenes:
    sc.render.use_freestyle = False
    for v in sc.view_layers:
        if v.name == 'hatink': v.use = False
    if sc.use_nodes:
        nt=sc.node_tree; ov=nt.nodes.get('C16_hatink_over')
        if ov and ov.outputs[0].links:
            src=[l.from_socket for l in ov.inputs[1].links]   # main image (ink_col.001)
            dst=[l.to_socket for l in ov.outputs[0].links]
            if src:
                for d in dst: nt.links.new(src[0], d)
                print('NOFS bypass C16_hatink_over ->', [d.node.name for d in dst])
# INKRING (Dec 11, faces thread v7 QA: double outline = compositor ring dilated 5 px + shifted, outside the bean cards' own drawn
# outline, with a 1 px light seam between). Rick = ONE clean line. Ring dilate 0 + shift 0 -> the card outline alone (cloud A/B S12 f840).
import os as _os
if _os.environ.get('INKRING', '1') != '0':
    for sc in bpy.data.scenes:
        if not sc.use_nodes: continue
        for nd in sc.node_tree.nodes:
            if nd.name.startswith('ink_dil') and hasattr(nd, 'distance'): nd.distance = 0
            if nd.name.startswith('ink_tr'):
                for i in nd.inputs:
                    if i.name in ('X', 'Y'): i.default_value = 0
    print('INKRING single line (ink_dil 0, ink_tr 0)')
# HEADDISK (Dec 11, faces thread: grandma head edge still double after INKRING): the legacy <inst>_head skin disk sits ~10 px off the
# face2 card, whose drawing already carries the full head + its 22 px ring -> a second outline. face2 cards are whole heads: hide the disk.
import re as _re, json as _json
if _os.environ.get('HEADDISK', '0') == '0':
    # probe (faces thread): keep the disk ONLY on frames where no face card (<inst>_d_*, incl. look twins) renders
    sc0 = bpy.context.scene
    try: SH = {k: (int(v[0]), int(v[1])) for k, v in _json.loads(sc0['shots']).items()} if isinstance(_json.loads(sc0['shots']), dict) else {}
    except Exception: SH = {}
    if not SH:
        try: SH = {x['name']: (int(x['f0']), int(x['f1'])) for x in _json.loads(sc0['shots'])}
        except Exception: SH = {}
    disks = [o for o in bpy.data.objects if o.type == 'MESH' and _re.match(r'S\d\d_[A-Za-z0-9]+_head$', o.name)
             and o.active_material and o.active_material.name.startswith('skin_')]
    faces = {d.name: [o for o in bpy.data.objects if o.name.startswith(d.name[:-5] + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW')] for d in disks}
    gaps = {d.name: [] for d in disks}
    for shot, (f0, f1) in sorted(SH.items()):
        ds = [d for d in disks if d.name.startswith(shot + '_')]
        if not ds: continue
        for f in range(f0, f1 + 1):
            sc0.frame_set(f)
            for d in ds:
                if not any(not o.hide_render for o in faces[d.name]): gaps[d.name].append(f)
    _hd = 0; _gf = 0
    for d in disks:
        ad = d.animation_data
        if ad and ad.action:
            for fc in [x for x in ad.action.fcurves if x.data_path == 'hide_render']: ad.action.fcurves.remove(fc)
        g = set(gaps[d.name]); d.hide_render = True
        if g:
            for f in sorted(g | {x + 1 for x in g}):
                d.hide_render = f not in g; d.keyframe_insert('hide_render', frame=f)
            for fc in d.animation_data.action.fcurves:
                if fc.data_path == 'hide_render':
                    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
        _hd += 1; _gf += len(g)
    print('HEADDISK hidden', _hd, 'shots', len(SH), 'no-face frames kept', _gf, {k: len(v) for k, v in gaps.items() if v})
# TUBENOMB (Dec 11, bead A/B on S12 f840): rule 574 turned motion blur off on character CARDS only; the emission-ink arm/leg
# TUBES (curves) kept object motion blur, so a moving 12 mm tube smeared into a pale see-through streak and its IndexOB went
# stippled -> the comp ring inked every speck ("beads"). Blur off on character curves = solid clean ink tube (cloud A/B panel H).
if _os.environ.get('TUBENOMB', '1') != '0':
    _tn = 0
    for _o in bpy.data.objects:
        if _o.type == 'CURVE' and (_re.match(r'S\d\d_', _o.name) or any(_m and _m.name.startswith('arm2ink') for _m in getattr(_o.data, 'materials', []))):
            _o.cycles.use_motion_blur = False; _o.cycles.use_deform_motion = False; _tn += 1
            if _os.environ.get('INKSHDIR') and not _os.path.exists(_os.path.join(_os.path.dirname(bpy.data.filepath), 'inkshadow_off.txt')): _o.pass_index = 9      # v9: tubes are protected from the inkshadow ring (index 9)
    print('TUBENOMB', _tn)
# INKSHADOW (v9, faces thread ygfz4h inkshadow v4 + protect 3): Rick's one line = thin lit side + heavy shadow side. Needs env
# INKSHDIR (dir holding inkshadow.py). Sign per shot = -inkside (Dec 11/14 S12 A/B: -inkside puts the band on the screen side away
# from the key). Idempotent (skips if inksh_mix exists). INKSH_PX overrides px (default 10 at 1440 w).
# sidecar inkshadow_off.txt next to the blend = INKSHADOW=0 (Antigravity T096: Rick's outline is uniform lit vs shadow, median ratio 1.00 in 6/9 frames)
_ishoff = _os.path.exists(_os.path.join(_os.path.dirname(bpy.data.filepath), 'inkshadow_off.txt'))
if _ishoff: print('INKSHADOW_OFF sidecar', flush=True)
if _os.environ.get('INKSHDIR') and _os.environ.get('INKSHADOW', '1') != '0' and not _ishoff:
    import sys as _sys; _sys.path.insert(0, _os.environ['INKSHDIR']); import inkshadow as _ish
    for _sc in bpy.data.scenes:
        if not _sc.node_tree or _sc.node_tree.nodes.get('inksh_mix'): continue
        _INK = _json.loads(_sc.get('inkside', '{}')); _SH = _json.loads(_sc['shots']) if isinstance(_sc.get('shots'), str) else {}
        _keys = {int(v[0]): -int(_INK.get(k, 1)) for k, v in _SH.items()}
        _ish.apply(_sc, px=float(_os.environ.get('INKSH_PX', 10)), keys=_keys or None); print('INKSHADOW_ON', _sc.name, len(_keys))
# RESTCARDS sidecar (Dec 16, owner-approved flat hair ygfz4h bbd03a69 after v10 started on bbe12c42): restcards.txt next to the blend,
# KEY=VALUE lines (RCPY=...restcards.py, FACEDIR=..., LOOKDIR=..., RC_KIDS=0 ...) -> relink packed face/look cards before the save.
_rcf = _os.path.join(_os.path.dirname(bpy.data.filepath), 'restcards.txt')
if _os.path.exists(_rcf):
    _rc = dict(l.strip().split('=', 1) for l in open(_rcf) if '=' in l)
    for _k, _v in _rc.items():
        if _k != 'RCPY': _os.environ[_k] = _v
    print('RESTCARDS_SIDECAR', _rc, flush=True)
    try:
        exec(compile(open(_rc['RCPY']).read(), _rc['RCPY'], 'exec'), {'__name__': '__main__', '__file__': _rc['RCPY']})
    except BaseException as _e: print('RESTCARDS_SIDECAR_END', repr(_e), flush=True)   # restcards sys.exit(0)s when already applied
    for _s in bpy.data.scenes:
        if 'restcards' in _s: del _s['restcards']   # cards-only here; chain_rvk7r's full restcards (kids) must still run
print('NOFS_OK', [(s.name, s.render.use_freestyle) for s in bpy.data.scenes]); bpy.ops.wm.save_mainfile()

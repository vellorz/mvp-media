# ===== rvk3 relights (rule 400, owner item 8: returning rooms never look the same) =====
def _ke(o, seq, col=None):
    e0 = o.data.energy if o.data.energy > 0 else 1.0; c0 = tuple(o.data.color)
    for f_, k_ in seq:
        o.data.energy = e0 * k_; o.data.keyframe_insert('energy', frame=f_)
    if col:
        for f_, c_ in col: o.data.color = c_ or c0; o.data.keyframe_insert('color', frame=f_)
    for fc in o.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
def _lt(n): return bpy.data.objects.get(n)
def _emit(mname, seq):
    m = bpy.data.materials.get(mname)
    if not m: return
    p = m.node_tree.nodes.get('Principled BSDF')
    if not p: return
    sk = p.inputs['Emission Strength']
    for f_, v_ in seq: sk.default_value = v_; sk.keyframe_insert('default_value', frame=f_)
    for fc in m.node_tree.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
# book shop A: S10 bright day; S12 dim (window key low and cold, the oil lamp warm and close: the turn's 437 dip lives here)
_ke(_lt('A_key'), [(0, 1.0), (1171, 0.22)], col=[(0, None), (1171, (0.6, 0.7, 1.0))])
for n_ in ('A_fill', 'A_bounce'): _ke(_lt(n_), [(0, 1.0), (1171, 0.2)])
_al = plight('A_lamp', (AX - 1.6, -0.2, 1.9), 0.0, (1.0, 0.7, 0.42), 0.05, 'POINT', shadow=True); _ke(_al, [(0, 0.0), (1171, 1.0)]); _al.data.energy = 0
_al.data.animation_data_clear()
for f_, e_ in ((0, 0.0), (1171, 160.0)): _al.data.energy = e_; _al.data.keyframe_insert('energy', frame=f_)
# living room N: S08 evening (floor lamp key), S09 night: on "That night" (902) the lamp clicks off and the tree lights come on, in one take
_ke(_lt('N_key'), [(0, 1.0), (902, 0.0)]); _emit('lampshadeN', [(0, 3.0), (902, 0.15)])
_tl = _lt('N_treekey'); _tl.data.energy = 0.0
for f_, e_ in ((0, 0.0), (902, 0.0), (904, 260.0)): _tl.data.energy = e_; _tl.data.keyframe_insert('energy', frame=f_)
for fc in _tl.data.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
for nm_ in [m.name for m in bpy.data.materials if m.name.startswith('bulb') or m.name == 'star']: _emit(nm_, [(0, 0.0), (903, 8.0)])
for n_ in ('N_fill', 'N_bounce'): _ke(_lt(n_), [(0, 1.0), (902, 0.25)], col=[(0, None), (902, (0.55, 0.65, 1.0))])
# print shop G: S06 by day (window key), S14 at night (window cold and low, the hanging lamp is the key)
_ke(_lt('G_key'), [(0, 1.0), (1448, 0.15)], col=[(0, None), (1448, (0.55, 0.65, 1.0))])
for n_ in ('G_fill', 'G_bounce'): _ke(_lt(n_), [(0, 1.0), (1448, 0.3)])
_gl = _lt('G_lampkey')
for f_, e_ in ((0, 0.0), (1448, 520.0)): _gl.data.energy = e_; _gl.data.keyframe_insert('energy', frame=f_)
# harbour W at night (S13): lamps on, fog in
for o_ in LAMPW:
    for f_, e_ in ((0, 0.0), (1261, 420.0), (1449, 0.0)): o_.data.energy = e_; o_.data.keyframe_insert('energy', frame=f_)
for fg_ in FOG: vis(fg_, [(1261, 1448)])
# modern street M: "the holidays start" (1573): the string lights switch on along the street
for nm_ in ('sbulb0', 'sbulb1', 'sbulb2'): _emit(nm_, [(0, 0.6), (1572, 0.6), (1574, 9.0)])
# night skies (rvk3 stills r0: S14 read as day): night gradient cards in front of the day skies, shown only on the night shots
_dn = gradsky('D_skyN', (DX, 69.5, 22), 220, 50, [(0.5, (70, 60, 120)), (0.75, (24, 34, 90)), (1.0, (6, 10, 40))]); vis(_dn, [(898, 948)])
_wn = gradsky('W_skyN', (WX, 79.5, 18), 240, 50, [(0.55, (80, 70, 120)), (0.8, (30, 40, 96)), (1.0, (8, 12, 44))]); vis(_wn, [(1261, 1448)])
# village at night (S14): moon key + warm window glows on, only on S14
for o_, e_ in [(DMOON, 1800.0)] + [(w_, 90.0) for w_ in WINGLOW]:
    for f_, v_ in ((0, 0.0), (898, e_), (949, 0.0)): o_.data.energy = v_; o_.data.keyframe_insert('energy', frame=f_)
    for fc in o_.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
print('RELIGHT3_OK')

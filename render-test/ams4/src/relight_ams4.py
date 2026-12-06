# ===== ams4 lighting per shot (rule 400 / owner item 8: a returning room never looks the same; 478 high-quality light) =====
def _const(idb):
    if idb.animation_data and idb.animation_data.action:
        for fc in idb.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
def _keyed(o, plan, attr='energy'):
    """plan: {shot: value}; value held over the shot's range, 0 (or the default) elsewhere"""
    d = o.data; d.energy = 0.0; d.keyframe_insert('energy', frame=-1)
    for n_, v_ in plan.items():
        a_, b_ = SH[n_]
        if isinstance(v_, tuple): e_, c_ = v_; d.color = c_; d.keyframe_insert('color', frame=a_)
        else: e_ = v_
        d.energy = e_; d.keyframe_insert('energy', frame=a_)
        d.energy = 0.0; d.keyframe_insert('energy', frame=b_ + 1)
    _const(d)
def _emit_plan(mname, plan, base=0.0):
    m = bpy.data.materials.get(mname)
    if not m or not m.node_tree.nodes.get('Principled BSDF'): return
    sk = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; sk.default_value = base; sk.keyframe_insert('default_value', frame=-1)
    for f_, v_ in plan: sk.default_value = v_; sk.keyframe_insert('default_value', frame=f_)
    _const(m.node_tree)
# ---- world fill (lighting only; the camera sees each set's painted dome) ----
DAY = ('S01', 'S03', 'S04', 'S05', 'S06', 'S07', 'S08', 'S09', 'S10', 'S14', 'S15', 'S19', 'S20', 'S21', 'S22')
DUSK = ('S02', 'S17', 'S18', 'S23')
for n_, (a_, b_) in SH.items():
    if n_ in DAY: col_, st_ = (170, 196, 222), 0.55
    elif n_ in DUSK: col_, st_ = (120, 110, 160), 0.22
    else: col_, st_ = (22, 30, 70), 0.10
    BG.inputs['Color'].default_value = (*lin(col_), 1); BG.inputs['Strength'].default_value = st_
    BG.inputs['Color'].keyframe_insert('default_value', frame=a_); BG.inputs['Strength'].keyframe_insert('default_value', frame=a_)
_const(w.node_tree)
# ---- suns: each lights only while its set is on screen; S14 is a low cold winter sun ----
sunplan({'sunA': [SH['S01'], SH['S06']], 'sunC': [(SH['S03'][0], SH['S05'][1])], 'sunE': [(SH['S08'][0], SH['S10'][1])], 'sunC2': [(SH['S20'][0], SH['S22'][1])]},
        {'sunA': 4.4, 'sunC': 5.0, 'sunE': 4.6, 'sunC2': 5.2})
_sa = bpy.data.objects['sunA'].data; _sa.energy = 2.6; _sa.keyframe_insert('energy', frame=SH['S14'][0]); _sa.energy = 0.0; _sa.keyframe_insert('energy', frame=SH['S14'][1] + 1)
_sa.color = (0.86, 0.92, 1.0); _sa.keyframe_insert('color', frame=SH['S14'][0]); _sa.color = (1.0, 0.9, 0.76); _sa.keyframe_insert('color', frame=0); _const(_sa)
# ---- schoolroom B: S02 dusk (low orange sun through the window), S07 cold winter day, S11 night (only the oil lamp), S15 bright warm morning ----
_keyed(bpy.data.objects['B_key'], {'S02': (2400, (1.0, 0.58, 0.32)), 'S07': (2800, (0.84, 0.9, 1.0)), 'S15': (3400, (1.0, 0.92, 0.78))})
_keyed(bpy.data.objects['B_fill'], {'S02': (90, (0.7, 0.66, 0.95)), 'S07': (170, (0.9, 0.95, 1.0)), 'S11': (22, (0.45, 0.55, 1.0)), 'S15': (200, (1.0, 0.95, 0.88))})
_keyed(bpy.data.objects['BN_key'], {'S11': 160})
vis(OUTB, [(0, SH['S11'][0] - 1), (SH['S11'][1] + 1, END)]); vis(OUTBN, [SH['S11']])
_om = [o_ for o_ in bpy.data.objects if o_.name.startswith('B_oillamp_') and o_.type == 'MESH']
for o_ in _om:   # the oil-lamp glass glows only at night (S11)
    for sl_ in o_.material_slots:
        if sl_.material and 'glass' in sl_.material.name.lower(): _emit_plan(sl_.material.name, [(0, 0.0), (SH['S11'][0], 4.0), (SH['S11'][1] + 1, 0.0)])
# ---- canal A: snow only in S14; A lamps off by day ----
for o_ in SNOWA: vis(o_, [SH['S14']])
# ---- harbour C: dusk lamps + snow only in S17/S18 ----
for lo_ in C_LAMPS: _keyed(lo_, {'S17': 240, 'S18': 240})
for o_ in SNOWC: vis(o_, [(SH['S17'][0], SH['S18'][1])])
# ---- rooftops F: moon key on only for S12 ----
_keyed(F_KEY, {'S12': 26000})
# ---- hearth H: the fire flickers and flares as the third parcel lands (rule 400 relight in shot) ----
_hk = H_KEY.data; _rr = random.Random(13)
for f_ in range(SH['S13'][0], SH['S13'][1] + 1, 3):
    v_ = 260 * (0.85 + 0.3 * _rr.random()) * (2.2 if 1018 <= f_ <= 1030 else 1.0); _hk.energy = v_; _hk.keyframe_insert('energy', frame=f_)
_hk.energy = 0; _hk.keyframe_insert('energy', frame=SH['S13'][1] + 1); _hk.keyframe_insert('energy', frame=SH['S13'][0] - 1)
# ---- gadget shed G ----
_keyed(G_KEY, {'S19': 2200})
# ---- living room J (evening, S23/S24) ----
_keyed(J_KEY, {'S23': 420, 'S24': 420})
# ---- modern canal A2: S16 square lamps; S25 the bookshop window comes up on "steamboat" (rule 546 payoff relight) ----
_fsb = WFR['steamboat'][-1]
_sl = SHOPL.data; _sl.energy = 90; _sl.keyframe_insert('energy', frame=-1)
for f_, v_ in ((SH['S25'][0], 10), (_fsb - 8, 10), (_fsb + 8, 110)): _sl.energy = v_; _sl.keyframe_insert('energy', frame=f_)
_sw = bpy.data.objects['A2_shopwin'].active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
for f_, v_ in ((0, 1.2), (SH['S25'][0], 0.18), (_fsb - 8, 0.18), (_fsb + 8, 1.7)): _sw.default_value = v_; _sw.keyframe_insert('default_value', frame=f_)
for idb_ in (_sl, bpy.data.objects['A2_shopwin'].active_material.node_tree):
    for fc in idb_.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
_pp = POSTER.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
for f_, v_ in ((0, 0.25), (_fsb - 8, 0.12), (_fsb + 8, 0.32)): _pp.default_value = v_; _pp.keyframe_insert('default_value', frame=f_)
print('RELIGHT_AMS4_OK')

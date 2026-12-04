# ===== sth8 relights: the rooms that come back get a new time of day (owner Dec 4 item 8: repeated places must not look the same) =====
def _ke(o, seq, col=None):
    e0 = o.data.energy; c0 = tuple(o.data.color)
    for f_, k_ in seq:
        o.data.energy = e0 * k_; o.data.keyframe_insert('energy', frame=f_)
    if col:
        for f_, c_ in col: o.data.color = c_ or c0; o.data.keyframe_insert('color', frame=f_)
    for fc in o.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
def _lt(n): return bpy.data.objects.get(n)
# lab: S01 at night (cold moonlit window, a candle by the empty armchair), S04 by day
_ke(_lt('O_key'), [(0, 0.12), (52, 1.0)], col=[(0, (0.62, 0.72, 1.0)), (52, None)])
for n_ in ('O_fill', 'O_bounce'): _ke(_lt(n_), [(0, 0.3), (52, 1.0)])
_cd = plight('O_candle', (OX - 2.6, 1.95, 1.05), 45, (1.0, 0.7, 0.4), 0.03, 'POINT', shadow=False); _ke(_cd, [(0, 1.0), (52, 0.0)])
sph('O_flame', (OX - 2.6, 1.95, 0.98), 0.018, flat('flame', lin((255, 200, 120)), 0.3, emit=14.0), sc_=(1, 1, 1.8)).visible_shadow = False
cyl('O_candlewax', (OX - 2.6, 1.95, 0.9), 0.02, 0.12, flat('wax', lin((240, 232, 214)), 0.5), v=12); cyl('O_candletable', (OX - 2.6, 1.95, 0.42), 0.25, 0.84, DWOOD, v=24)
# talks room: S10 the lamp switches on out of the dark (f779), S12 at night (moonlight + two candles, the lamp low)
_ke(_lt('T_key'), [(0, 1.0), (774, 0.0), (779, 1.0), (980, 0.55)])
for n_ in ('T_fill', 'T_bounce'): _ke(_lt(n_), [(0, 1.0), (774, 0.05), (781, 1.0), (980, 0.18)])
_mn = plight('T_moon', (TX - 3.2, -1.0, 3.0), 260, (0.55, 0.68, 1.0), 3.0, 'AREA', shadow=False); _mn.rotation_euler = (math.radians(60), 0, math.radians(-60)); _ke(_mn, [(0, 0.0), (980, 1.0)])
for i_, x_ in enumerate((-1.0, 1.2)):
    _c = plight(f'T_candle{i_}', (TX + x_, 0.9, 1.0), 30, (1.0, 0.7, 0.4), 0.03, 'POINT', shadow=False); _ke(_c, [(0, 0.0), (980, 1.0)])
    cyl(f'T_wax{i_}', (TX + x_, 0.9, 0.86), 0.02, 0.12, flat('wax', lin((240, 232, 214)), 0.5), v=12); sph(f'T_flame{i_}', (TX + x_, 0.9, 0.94), 0.016, flat('flame', lin((255, 200, 120)), 0.3, emit=14.0), sc_=(1, 1, 1.8)).visible_shadow = False
# parlour: S02 by day, S15 at evening (low orange sun through the blinds, cool fill)
_ke(_lt('P_key'), [(0, 1.0), (1290, 0.8)], col=[(0, None), (1290, (1.0, 0.55, 0.3))])
_ke(_lt('P_fill'), [(0, 1.0), (1290, 0.5)], col=[(0, None), (1290, (0.75, 0.8, 1.0))]); _ke(_lt('P_bounce'), [(0, 1.0), (1290, 0.6)])
# hall: POP flash on "dynamite" (S14); S17 at night: house lights down, chandeliers on, magnesium flashes from the press
HAMB = [o_ for o_ in bpy.data.objects if o_.type == 'LIGHT' and o_.name.startswith('H_') and not o_.name.endswith('_key')]
for o_ in HAMB: _ke(o_, [(0, 1.0), (1266, 1.6), (1278, 1.0), (1398, 0.32)])
_ke(_lt('H_key'), [(0, 1.0), (1398, 0.8)], col=[(0, None), (1398, (1.0, 0.78, 0.5))])
FL = plight('S14_flash', (PED[4] - 0.2, 1.0, 1.6), 0.0, (1.0, 0.95, 0.85), 0.4); FL.visible_camera = False
_ke(FL, [(0, 1.0)]); FL.data.animation_data_clear()
for f_, e_ in ((1267, 0.0), (1269, 400.0), (1278, 60.0), (1284, 0.0)): FL.data.energy = e_; FL.data.keyframe_insert('energy', frame=f_)
MAG = plight('H_mag', (HX - 2.2, -2.4, 3.0), 0.0, (0.92, 0.95, 1.0), 0.5, 'POINT', shadow=True); MAG.visible_camera = False
for f0_ in (1440, 1478, 1512, 1545):
    for f_, e_ in ((f0_ - 1, 0.0), (f0_, 2600.0), (f0_ + 2, 900.0), (f0_ + 5, 0.0)): MAG.data.energy = e_; MAG.data.keyframe_insert('energy', frame=f_)
for fc in MAG.data.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
print('RELIGHT8_OK', len(HAMB))

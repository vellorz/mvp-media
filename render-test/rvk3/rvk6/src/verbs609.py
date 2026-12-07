# ===== rules 608-610 (owner approved Dec 7 05:48Z): act every narrated physical verb with a whole-body pose on the word =====
# Verb table: wed-reykjavik/VERB_TABLE_RVK.md (gap thread G61). Pose legs from gap-audit/kit/poses_g61.py (tkrtgf 3a87c3b):
# <kind>_blegsP<pose><R|L>.png, feet row 1056-D, the whole body drops by D. Keys land on the word (-0.3..+0.7 s), 4-6 f
# transitions on ones, then CONSTANT holds (rule 608: hold still between actions). Arms: hanging arms stay plumb under a lean
# (deg - lean*sx, kit/poseclip.py); raised arms follow the body. Seated characters (S12) keep scene_rvk4.seat().
# v2 (G64 action grammar, rules 612-615 proposed): M2 hits land contact 0..+0.4 s after the word, wind-up ~0.3 s; lowering = knees + lean <= 26 deg.
# Two passes, exec'd from scene_rvk4: VPHASE='drop' before the COMBOS loop (removes the combos these poses replace),
# VPHASE='apply' after it (keys lean/whole/legs/arms over the combos' channels inside each pose window).
import math as _m
VP_POSE_D = {'crouch': 170, 'lunge': 110, 'sneak': 120, 'wide': 20, 'kneel': 230, 'squat': 260, 'sit': 300, 'sitside': 300}
VP_RAISED_CAP = 10   # deg: lean cap while an arm is raised (shoulder stays >= ~0.1 HW below the head pivot); depth comes from the crouch
VP_LS = (1056 - 50 - 425) / (1056 - 425)
for _p in VP_POSE_D:
    for _t in 'RL': L.LEGTEX['P' + _p + _t] = 'blegsP' + _p + _t
# replaced combos: (inst, frame)
VP_DROP = {('S04_customs', 238), ('S04_customs', 256), ('S04_customs', 273), ('S07_fisherman', 372), ('S15_girl', 950), ('S15_kid', 954),
           ('S15_girl', 984), ('S15_kid', 990), ('S20_customs', 1310), ('S26_grandma', 1640), ('S26_fishwife', 1634), ('S26_girl', 1640)}
# per character: list of keys (frame, lean deg (+ = toward the target, or screen right when no target), legs, (dgL, dgR), n transition frames)
# legs: 'body' standing, or a pose 'crouch'/'lunge'/... (side R/L picked toward the target). dg: arm angle, + inward, - outward/up; None = leave the arm alone
VP = {
    # 1.04 "wanted" (f34): the bookseller leans in 20 deg toward the toy window, both hands toward the glass; back to rest before his 64 combo
    'S02_bookseller': dict(tgt=('ch', 'S02_girl'), keys=[(29, 0, 'body', (-8, -8), 5), (34, 20, 'body', (-55, 35), 5), (58, 0, 'body', (-8, -8), 5)]),
    # 8.55 "kept" (f260): customs officer, wide stance over the crates, stamps: arm up, then DOWN on each red X (244, 262, 279)
    'S04_customs': dict(tgt=('obj', 'S04_x1'), keys=[(232, 0, 'body', (-8, -8), 5), (238, 12, 'wide', (-10, -140), 5), (244, 22, 'wide', (-10, 25), 3),
                                                       (256, 14, 'wide', (-10, -140), 4), (262, 24, 'wide', (-10, 25), 3), (273, 14, 'wide', (-10, -140), 4),
                                                       (279, 24, 'wide', (-10, 25), 3), (292, 0, 'body', (-8, -8), 6)]),
    # 10.69 "held up" (f324): wide stance, BOTH arms overhead (the books arm keeps its own shots3 keys)
    'S06_bookseller': dict(tgt=None, keys=[(316, 0, 'body', (-8, None), 5), (331, -4, 'wide', (-160, None), 8), (360, 0, 'body', (-8, None), 6)]),
    # 12.40 "laughed" (f375): the fisherman throws himself back 30 deg, one hand on the belly, the other flung out
    'S07_fisherman': dict(tgt=None, keys=[(370, 0, 'body', (-8, -8), 4), (381, -30, 'wide', (-70, 40), 8), (396, -8, 'body', (-8, -8), 6)]),
    # 17.09 "didn't budge" (f516): planted wide while the arms cross (combo 503 keeps the arms), still
    'S08_bookseller': dict(tgt=None, legsonly=True, keys=[(503, 0, 'wide', (None, None), 4), (546, 0, 'wide', (None, None), 4)]),
    # 20.96 "came out" (f632): the printer bends 45 deg over the press, then rises with both arms out ("ta-da") on "out"
    'S10_printer': dict(tgt=('x', -1), keys=[(612, 0, 'body', (-8, -8), 5), (622, 24, 'crouch', (-8, -8), 6), (632, 0, 'body', (-75, -75), 4), (660, 0, 'body', (-10, -10), 6)]),
    # 31.50 "tore off" (f948) and 32.49 "found" (f978): the kids drop into a crouch over the gifts, fling both arms up with the paper,
    # dig, then rise with arms overhead on "found"
    'S15_girl': dict(tgt=('x', 1), keys=[(940, 0, 'body', (-8, -8), 4), (946, 25, 'crouch', (-8, -8), 5), (955, 10, 'crouch', (-150, -150), 3),
                                          (960, 22, 'crouch', (-8, 10), 4), (978, 0, 'body', (-160, -160), 5), (1000, 0, 'body', (-10, -10), 6)]),
    'S15_kid': dict(tgt=('x', -1), keys=[(943, 0, 'body', (-8, -8), 4), (949, 22, 'lunge', (-8, -8), 5), (958, 8, 'lunge', (-150, -150), 3),
                                          (963, 20, 'lunge', (10, -8), 4), (981, -6, 'body', (-160, -160), 5), (1003, 0, 'body', (-10, -10), 6)]),
    # 33.65 "worked" (f1012): fist pump (combo 1014) plus the body thrown back 15 deg
    'S16_bookseller': dict(tgt=None, keys=[(1008, 0, 'body', (None, None), 4), (1019, -15, 'body', (None, None), 6), (1036, 0, 'body', (None, None), 6)]),
    # 37.97 "got one" (f1142): the kids dip into a squat, then pop up on "got" with the books (their arm keys stay)
    'S17_boy': dict(tgt=None, keys=[(1130, 0, 'body', (None, None), 4), (1137, 0, 'squat', (None, None), 4), (1143, 0, 'body', (None, None), 3)]),
    'S17_girl': dict(tgt=None, keys=[(1131, 0, 'body', (None, None), 4), (1138, 0, 'squat', (None, None), 4), (1144, 0, 'body', (None, None), 3)]),
    # 44.02 "held back" (f1324): the officer winds up, then throws his weight 30 deg toward the barrier with the arm DOWN as it slams (1318)
    'S20_customs': dict(tgt=('obj', 'BARP'), keys=[(1302, 0, 'body', (-8, -8), 5), (1310, -10, 'body', (-8, -140), 5), (1318, 24, 'wide', (-8, 30), 3),
                                                   (1338, 6, 'wide', (-8, -8), 6)]),
    # 48.64 "took over" (f1462): the apprentice stands wide to stack, leans back to balance the towers, then throws up in delight (1500)
    'S23_apprentice': dict(tgt=None, keys=[(1452, 0, 'wide', (None, None), 4), (1462, -12, 'wide', (None, None), 5), (1496, -20, 'wide', (None, None), 5)]),
    # 54.44 "book flood" (f1636): knocked back by the flood (it comes from screen right): lean back 30-40 deg away from it, arms up
    # 55.58 "not bad for homework": the fisherman SITS on a bench reading in the shop window (pose card 'sit'), whole shot
    'S27_fisherman': dict(tgt=None, bench=(0.7, 0.4), keys=[(1666, 0, 'sit', (None, None), 1)]),
    'S26_grandma': dict(tgt=('x', 1), keys=[(1630, 0, 'body', (-8, -8), 4), (1641, -30, 'wide', (-150, -140), 4), (1666, -30, 'wide', (-150, -140), 6)]),
    'S26_fishwife': dict(tgt=('x', 1), keys=[(1627, 0, 'body', (-8, -8), 4), (1640, -34, 'lunge', (-150, -150), 4), (1666, -34, 'lunge', (-150, -150), 6)]),
    'S26_girl': dict(tgt=('x', 1), keys=[(1633, 0, 'body', (None, -8), 4), (1643, -28, 'wide', (None, -150), 4), (1666, -26, 'wide', (None, -150), 6)]),
}
if os.environ.get('RULE629', '1') == '1':   # rule 629 (owner approved Dec 7 17:26Z): no hand-contact stamping in the main shot (our air stamps
    # missed the crates by 1.5 m); the officer is pre-posed (akimbo at the cut), the X stamps pop on the stressed words as FX accents,
    # the camera pushes in on 'gifts' (v4_frame RULE629 keys) and his face swaps +5 f (280 smug)
    VP['S04_customs'] = dict(tgt=('obj', 'S04_x1'), keys=[(232, 0, 'body', (-8, -8), 5)])
VPHASE = globals().get('VPHASE', 'drop')
HOLD623 = globals().get('HOLD623') or set()   # (inst, combo frame): pre-posed combos whose return is dropped (held until the next combo)
if VPHASE == 'drop':
    if os.environ.get('RULE623', '1') == '1' and not globals().get('_HANG623'):   # rule 623: log every arm-return key (deg <= -5) made from here on
        _HANG623 = []; _arm623_orig = arm
        def arm(ch, sx, f, deg, _o=_arm623_orig):
            if deg <= -5: _HANG623.append((ch['inst'], sx, f))
            return _o(ch, sx, f, deg)
    if os.environ.get('RULE631', '1') == '1':   # rule 631 (owner approved Dec 7 17:26Z): Rick head FX cards (kit fx116: rooted spikes, pale-blue sweat drop)
        # kit cards are 800 px with the head disc centred at (400,440), R 200 px; ours R = 0.82*HEADW/2 -> card 0.704 m, centre 0.035 m above the disc centre
        import copy as _cp1
        _R631 = 0.82 * L.HEADW / 2; _S631 = 800 * _R631 / 200; _Z631 = 0.2535 * L.HS + 40 * _R631 / 200
        for _k, _c in list(L.MO.COMBOS.items()):
            if not any(e['ch'] == 'fx' and e['v'][0] in ('startle', 'sweat') for e in _c['events']): continue
            _c = _cp1.deepcopy(_c)
            for e in _c['events']:
                if e['ch'] == 'fx' and e['v'][0] in ('startle', 'sweat'): e['v'] = [e['v'][0], 'head', 0.0, round(_Z631, 4), round(_S631, 4)] + list(e['v'][5:])
            L.MO.COMBOS[_k] = _c; print('RULE631', _k, round(_S631, 3), round(_Z631, 3))
    if os.environ.get('RULE629', '1') == '1' and 'of3' in globals():
        COMBOS.append((of3, 171, 'akimbo_scold', 1, 'stern')); HOLD623.add(('S04_customs', 171)); print('RULE629 S04 akimbo pre-pose')   # completes before the 177 cut, held to 292
    if os.environ.get('RULE632', '1') == '1':   # rule 632 (owner approved Dec 7 17:2xZ, G132): Rick keys no talk lean; reactions/laughs get a quick accent only
        import copy as _cp
        _TALK632 = ('tilt_talk', 'dip_talk', 'akimbo_scold', 'turn_and_point', 'think_chin', 'cross_arms_huff', 'look_back_shrug', 'turn_away_back')
        _ACC632 = ('laugh_lean_back', 'startle_recoil', 'double_take', 'eureka_point_up')   # 4 f in, peak, 3 f hold, 5 f out
        for _k in _TALK632 + _ACC632:
            if _k not in L.MO.COMBOS: continue
            _c = _cp.deepcopy(L.MO.COMBOS[_k]); _ln = [e for e in _c['events'] if e['ch'] == 'lean']
            if not _ln: continue
            _ev = [e for e in _c['events'] if e['ch'] != 'lean']
            if _k in _ACC632:
                _a0 = min(e['at'] for e in _ln); _pk = max((e['v'][0] if isinstance(e['v'], list) else e['v'] for e in _ln), key=abs)
                _pk = (1 if _pk >= 0 else -1) * max(20, min(25, abs(_pk))); _ev += [dict(at=_a0, ch='lean', v=[_pk, 4]), dict(at=_a0 + 7, ch='lean', v=[0, 5])]   # 632: 20-25 deg accent
            _c['events'] = _ev; L.MO.COMBOS[_k] = _c; print('RULE632', _k, 'accent' if _k in _ACC632 else 'no lean')
    _n0 = len(COMBOS); COMBOS[:] = [c for c in COMBOS if (c[0]['inst'], c[1]) not in VP_DROP]; print('VERB609_DROP', _n0 - len(COMBOS))
else:
    _BY = {c['inst']: c for c in ALL}
    def _ease(t): return t * t * (3 - 2 * t)
    def _fcs(o, path):
        if not (o.animation_data and o.animation_data.action): return []
        return [fc for fc in o.animation_data.action.fcurves if fc.data_path == path]
    def _clear(o, path, a, b):
        for fc in _fcs(o, path):
            for kp in [k for k in fc.keyframe_points if a <= k.co[0] <= b][::-1]: fc.keyframe_points.remove(kp)
    def _eval(o, path, f, n=3):
        v = list(getattr(o, path))
        for fc in _fcs(o, path): v[fc.array_index] = fc.evaluate(f)
        return v
    def _const_keys(o, path, frames):
        for fc in _fcs(o, path):
            for kp in fc.keyframe_points:
                if int(round(kp.co[0])) in frames: kp.interpolation = 'CONSTANT'
    def _side(ch, tgt, f):
        if tgt is None: return 1
        if tgt[0] == 'x': return tgt[1]
        sc.frame_set(f); r_ = ch['root']
        o_ = _BY[tgt[1]]['root'] if tgt[0] == 'ch' else (globals()[tgt[1]] if tgt[1] in globals() else bpy.data.objects.get(tgt[1]))
        if o_ is None: print('VERB609_NOTGT', ch['inst'], tgt); return 1
        p_ = r_.matrix_world.inverted() @ o_.matrix_world.translation
        return 1 if p_.x >= 0 else -1
    _nk = 0
    for inst, spec in VP.items():
        ch = _BY.get(inst)
        if ch is None or ch.get('seated'): print('VERB609_SKIP', inst); continue
        _new = 'split' not in ch
        ln = L._lean_rig(ch); wh = ch['split']['whole']; sy = L.BSY[L.CI[ch['kind']]['body']]
        if _new:   # rvk6 bug (S06 bookseller, S23 apprentice: arm roots 0.45 m above the head): _lean_rig moves the arm/head pivots under the
            # hip pivot by shifting only their current location; keys already on them (aroot, root space) and A['z0'] must drop by the hip height too
            _zh = ln.location.z
            for o_ in [ch['hp']] + [ch['A'][sx_]['piv'] for sx_ in (-1, 1)]:
                for fc_ in _fcs(o_, 'location'):
                    if fc_.array_index != 2: continue
                    for kp_ in fc_.keyframe_points: kp_.co.y -= _zh; kp_.handle_left.y -= _zh; kp_.handle_right.y -= _zh
            for sx_ in (-1, 1):
                if 'z0' in ch['A'][sx_]: ch['A'][sx_]['z0'] -= _zh
            print('VERB609_NEWRIG', inst, round(_zh, 3))
        keys = spec['keys']; a = keys[0][0] - keys[0][4]; b = keys[-1][0]
        sd = _side(ch, spec['tgt'], keys[0][0])
        lean0 = _eval(ln, 'rotation_euler', a)[1]; loc0 = _eval(wh, 'location', a)
        ch['legsched'] = [(g, k) for g, k in ch.get('legsched', []) if not (a <= g <= b)]
        if not spec.get('legsonly'):
            _clear(ln, 'rotation_euler', a, b + 1); _clear(wh, 'location', a, b + 1)
            for sx in (-1, 1):
                if 'keys3' in ch['A'][sx] and any(k[3][(0 if sx < 0 else 1)] is not None for k in keys):
                    ch['A'][sx]['keys3'][:] = [k for k in ch['A'][sx]['keys3'] if not (a <= k['f'] <= b)]
        prev_lean, prev_z = lean0, loc0[2]; kf = set(); prev_arm = {-1: None, 1: None}
        for f, lean, legs, arms, n in keys:
            leg_key = 'body' if legs == 'body' else 'P' + legs + ('R' if sd > 0 else 'L')
            drop = 0.0 if legs == 'body' else VP_POSE_D[legs] * VP_LS * 1.1 * sy * L.HR / L.H1
            ch.setdefault('legsched', []).append((f - n // 2, leg_key))
            if spec.get('legsonly'): continue
            if any(d_ is not None and abs(d_) >= 90 for d_ in arms) and abs(lean) > VP_RAISED_CAP:   # gap thread 07:46Z: a raised arm's root never above the head
                print('VERB609_CAP', inst, f, lean); lean = VP_RAISED_CAP * (1 if lean > 0 else -1)
            tl = _m.radians(lean * sd)
            for i in range(1, n + 1):
                g = f - n + i; u = _ease(i / n)
                L.krot(ln, g, (0, prev_lean + (tl - prev_lean) * u, 0)); L.kloc(wh, g, (loc0[0], loc0[1], prev_z + (-drop - prev_z) * u)); kf.add(g)
            prev_lean, prev_z = tl, -drop
            for sx, dg in ((-1, arms[0]), (1, arms[1])):
                if dg is None: continue
                comp = (lean * sd) * sx if abs(dg) < 45 else 0.0   # a hanging arm stays plumb under the lean
                deg = max(-170, min(170, dg - comp))
                if prev_arm[sx] is not None: arm(ch, sx, f - n, prev_arm[sx])   # hold the previous arm pose until the transition starts
                arm(ch, sx, f, deg); prev_arm[sx] = deg
            _nk += 1
        _const_keys(ln, 'rotation_euler', kf); _const_keys(wh, 'location', kf)
        if spec.get('bench'):   # seat under a 'sit' pose: top at the hem row after the drop (kit/posetest2.py), in root space
            Hc = 1.1 * sy * L.HR; zc = ch['split']['zc']; dr = VP_POSE_D['sit'] * VP_LS * 1.1 * sy * L.HR / L.H1; top = (zc + Hc / 2 - 520 / L.H1 * Hc - dr) * ch['root'].scale[2]
            sc.frame_set(keys[0][0]); p_ = ch['root'].matrix_world.translation; bw_, bd_ = spec['bench']
            bn_ = box(inst + '_bench', (p_.x, p_.y + 0.22, top / 2), (bw_, bd_, top), flat('benchwood', lin((110, 76, 48)), 0.8), bv=0.02, coll=C(ch['shot']))
            print('VERB609_BENCH', inst, round(top, 3))
        print('VERB609', inst, 'side', sd, 'keys', len(keys), 'window', a, b)
    print('VERB609_APPLIED', _nk)
    # G70 (gap thread 09:27Z, owner 08:49Z): on a 3/4 or side walker the FAR arm lives behind the torso card (+0.06 m local y), so only
    # the forearm and hand show when it swings past the body (kit walk66/seq_walk.py FAR)
    VP_FAR = 0.10   # rvk6h probe: +0.06 left the far hand 1 cm in front of the torso card (our hands sit 5 cm in front by default)
    _nf = 0
    for ch in ALL:
        if not ch.get('walk3q'): continue
        sx_ = -ch.get('near', 1); A_ = ch['A'][sx_]
        for pv_ in [A_['piv']] + [A_[k_] for k_ in ('h3', 'b3', 'b3b') if A_.get(k_) is not None]:   # root AND hand/bend empties (bake keys he.location.y as is)
            fcy_ = [fc for fc in _fcs(pv_, 'location') if fc.array_index == 1]
            if fcy_:
                for kp_ in fcy_[0].keyframe_points: kp_.co.y += VP_FAR; kp_.handle_left.y += VP_FAR; kp_.handle_right.y += VP_FAR
            pv_.location.y += VP_FAR
        _nf += 1
    print('G70_FARARM', _nf)
    # rule 623 (owner approved Dec 7, G75/G119): a gesture HOLDS to the next phrase; the arm's return key moves to the next phrase
    # start (or is dropped when the shot cuts first: the cut takes the pose); never past the arm's next key - 4 f; hold cap 75 f
    if globals().get('_HANG623') is not None:
        import json as _j623
        _W = _j623.load(open('/root/cc/vo/vo_final.words.json')); _PH = []
        for i_, w_ in enumerate(_W):
            if i_ == 0 or _W[i_ - 1][0][-1:] in '.,!?;:' or w_[1] - _W[i_ - 1][2] >= 0.20: _PH.append(int(round((w_[1] + 0.1) * 30)))
        _BY = {c_['inst']: c_ for c_ in ALL}; _nh = _nd = 0
        for c_, f_, k_, sd_, fc_ in COMBOS:
            if not c_.get('arm3') or k_.startswith('walk') or k_ in ('jog', 'sprint'): continue
            for sx_ in (-1, 1):
                gs_ = [g for (n, s_, g) in _HANG623 if n == c_['inst'] and s_ == sx_ and f_ <= g <= f_ + 70]
                if not gs_: continue
                g_ = max(gs_); ks_ = c_['A'][sx_]['keys3']; kk_ = [k for k in ks_ if k['f'] == g_]
                if not kk_: continue
                _pr = (globals().get('_prop_of') or (lambda *a: None))(c_, sx_)
                for k in ks_:   # 623: the gesture rises on ones in 3 f (5 f calm, an arm showing a prop), not the 6-14 f ARM3 ease
                    if f_ <= k['f'] < g_ and (k.get('dur') is None or k['dur'] > 5): k['dur'] = 5 if _pr else 3
                if (c_['inst'], f_) in HOLD623:
                    ks_.remove(kk_[0]); _nd += 1; print('RULE623_PREPOSE_HOLD', c_['inst'], sx_, g_); continue
                _ae = [e['at'] for e in L.MO.COMBOS[k_]['events'] if e['ch'] == 'arm' and e['v'][1] != 'hang'] if k_ in L.MO.COMBOS else []
                r0_ = f_ + (min(_ae) if _ae else 0)   # the gesture's own rise (double_take rises at +30)
                N_ = next((p for p in _PH if p > r0_ + 12), None)   # the phrase after the gesture's own word (>= ~8 f hold after a 3 f rise; Rick holds ~0.6 s)
                if N_ is None: continue
                nxt_ = min([k['f'] for k in ks_ if k['f'] > g_] or [10 ** 6])
                if N_ >= c_['rng'][1] - 2 and nxt_ > c_['rng'][1]:
                    ks_.remove(kk_[0]); _nd += 1; print('RULE623_DROP', c_['inst'], sx_, g_); continue
                nf_ = min(N_, nxt_ - 4, g_ + 75)
                if nf_ != g_ and nf_ > r0_ + 8: kk_[0]['f'] = nf_; kk_[0]['dur'] = 3; _nh += 1; print('RULE623_MOVE', c_['inst'], k_, sx_, g_, '->', nf_)
        print('RULE623', _nh, 'held', _nd, 'dropped', 'logged', len(_HANG623))
    # G147/G150 whole-body reaction (owner 17:23-17:26Z: "Rick has his whole body react", head bobs with the arms): every combo arm rise
    # gets a head/torso/shoulder reaction on the same frames, held to the arm's return. ADDITIVE on the evaluated fcurves (kit react147
    # PROFILE, tkrtgf 53d8578), torso lean 0 for talk gestures (rule 632).
    if os.environ.get('REACT147', '1') == '1':
        _RP = {'shrug': dict(dz=-0.22, roll=6, sx=1.04, sz=0.97, sh=0.05, lean=0, dip=0.0), 'lift': dict(dz=0.12, roll=-4, sx=0.98, sz=1.04, sh=0.03, lean=-4, dip=0.0),
               'cheer': dict(dz=0.15, roll=0, sx=0.98, sz=1.05, sh=0.03, lean=-3, dip=0.04), 'point': dict(dz=0.03, roll=-3, sx=1.0, sz=1.01, sh=0.02, lean=0, dip=0.0),
               'touch_head': dict(dz=-0.03, roll=10, sx=1.0, sz=1.0, sh=0.02, lean=0, dip=0.0)}
        _RMAP = {'look_back_shrug': 'shrug', 'turn_and_point': 'point', 'point_out_tilt': 'point', 'think_chin': 'touch_head', 'victory_up': 'cheer', 'eureka_point_up': 'lift'}
        _EZ = [0.0, 0.35, 0.7, 0.9, 1.0]
        def _evf(o, path, idx, f):
            for fc in _fcs(o, path):
                if fc.array_index == idx: return fc.evaluate(f)
            return getattr(o, path)[idx]
        _nr = 0
        for c_, f_, k_, sd_, fc_ in COMBOS:
            kind_ = _RMAP.get(k_)
            if not kind_ or 'split' not in c_: continue
            P_ = _RP[kind_]; ev_ = [e for e in L.MO.COMBOS[k_]['events'] if e['ch'] == 'arm']
            if not ev_: continue
            r0 = f_ + min(e['at'] for e in ev_); D_ = 0.82 * L.HEADW
            rets = [k['f'] for sx in (-1, 1) for k in c_['A'][sx]['keys3'] if r0 + 4 < k['f'] <= r0 + 120]
            nxc = min([g for c2, g, *_ in COMBOS if c2 is c_ and g > r0 + 2] or [10 ** 6])
            rets = [x for x in rets if x < nxc]
            hold = min(max(rets) if rets else r0 + 18, c_['rng'][1], nxc - 1); back = 3
            if hold <= r0 + 4: continue
            hp_, tp_, ln_ = c_['hp'], c_['split']['top'], c_['lean']; pv_ = [c_['A'][sx]['piv'] for sx in (-1, 1)]
            def W(f):
                if f < r0 - (3 if P_['dip'] else 1): return None
                if f < r0: return -1.0 if (P_['dip'] and f >= r0 - 2) else 0.0
                if f <= r0 + 4: return _EZ[f - r0]
                if f <= hold: return 1.0
                if f <= hold + back: return 1.0 - (f - hold) / back
                return None
            fr = [f for f in range(r0 - 3, hold + back + 1) if W(f) is not None]
            ch_ = [(hp_, 'location', 2, lambda u: (P_['dip'] if u < 0 else P_['dz']) * abs(u) * D_ * (-1 if u < 0 else 1)),
                   (hp_, 'rotation_euler', 1, lambda u: _m.radians(max(u, 0) * P_['roll'] * sd_)),
                   (tp_, 'scale', 0, lambda u: None), (tp_, 'scale', 2, lambda u: None),
                   (ln_, 'rotation_euler', 1, lambda u: _m.radians(max(u, 0) * P_['lean'] * sd_))] + [(p, 'location', 2, lambda u: max(u, 0) * P_['sh'] * D_) for p in pv_]
            base = {(id(o), pa, ix): [_evf(o, pa, ix, f) for f in fr] for o, pa, ix, _ in ch_}
            for o, pa, ix, fn in ch_:
                bl = base[(id(o), pa, ix)]
                for f, b in zip(fr, bl):
                    u = W(f)
                    if pa == 'scale': v = b * (1 + max(u, 0) * ((P_['sx'] if ix == 0 else P_['sz']) - 1))
                    else: v = b + fn(u)
                    vec = list(getattr(o, pa)); vec[ix] = v; setattr(o, pa, vec); o.keyframe_insert(pa, index=ix, frame=f)
                if o in pv_: continue   # arm roots keep their eased aroot slides (CONSTANT here made a 0.15 m ROOTJUMP, S21 1408)
                for fc in _fcs(o, pa):
                    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
            _nr += 1; print('REACT147', c_['inst'], k_, kind_, r0, hold)
        print('REACT147_N', _nr)

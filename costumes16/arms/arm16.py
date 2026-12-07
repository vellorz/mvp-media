"""C16 arm16 (costume thread, Dec 7 2026): Rick's 3/4 arm-root grammar on view16 3/4 torso cards. Opt-in kit for the rig (lib.py lives in
the Reykjavik code, tegld4 render-test/rvk3/src): this file does NOT edit it.

    import lib as L, arm16; arm16.apply(L)        # env ARM16=1 (or force=True); call before building characters
    ... ch['view']='3q'; ch['facing']=-1 (qL card, faces viewer-left) / +1 (qR); ch['near'] as before ...
    L.finish(ch)                                   # patched: also hides the far arm where arm16 marked it

MEASURED (Rick 3/4 frames, C16 fork, Dec 7; HW = head width, u from the FACING edge of the torso, v below the visible torso top =
the head's lower edge). Crops /home/user/c16/arm/c_*.png, sheet views/c16_arm_root_v1.jpg, notes views/C16_VIEWS.md:
  #02 0.5  police 3/4-L raise pole   : active root on the facing outline, u .02, v .03; other arm hidden
  #03 20.0 railman 3/4-R handshake   : root on the placket under the bandana, u .19, v .20; other arm hidden
  #23 42.0 miner 3/4-L hand to belly : root on the facing outline, u .13, v .17; other arm = straight hang line inside the back edge
  #25 14.0 kid 3/4-R carry low       : root at the neck base, u .56, v .04 (line runs over the torso); other arm hidden
  #25 16.0 / #25 40.0 / #05 24.5     : 3/4 idle, BOTH arms hidden (purple samurai, orange samurai, fedora)
  T010 (n=12 active 3/4): near root on the torso 11/12, far arm hidden 7/12 (visible ones at the shoulder edge).
  => ONE active arm, rooted on the FACING side (u .02-.19, median .13; placket = .28 by view16) at v .03-.20 (median .17), drawn over
     the torso toward the facing direction; the other arm hidden (6/9 here, 7/12 T010) unless it is raised.
OURS before (lib T010 port): the active near arm roots at rig u .08 = card centre (u .46-.54 from the facing edge) and 0.05 m below
the shoulder pivot = v .28 HW: ~0.35 torso widths (~0.20 HW) toward the BACK side and ~0.11 HW too low; the far arm always hangs
visible off the far shoulder edge.
AFTER (this kit): active near root x = facing * 0.64 * shx (u .18 from the facing edge), dz 0 (v .16 HW); a high raise (hz > .15)
roots on the facing outline top: x = facing * 0.90 * shx (u .05), dz +0.05 (v .04); walks keep T010 (u .4, chest). The far arm is
hidden while the near arm is active and the far hand is not raised; idle 3/4 is unchanged (T010 5/5 visible at the edges vs 3/3
hidden in these crops: left as is, see notes)."""
import os, math

U_ACTIVE, DZ_ACTIVE = 0.64, 0.0      # |x| / shx of the active root, measured from the centre toward the FACING side
U_HIGH, DZ_HIGH = 0.90, 0.05
# IDLE 3/4 (C16 fork, Dec 7 ~22:00Z; views/C16_VIEWS.md 'Idle 3/4 arms', sheet views/c16_idle_arms_v1.jpg). Rick, 15 idle/talking 3/4
# figures with no gesture, 9 videos (by eye): both arms visible 5/15 (thin lines ON the torso outline, hanging straight, hands at the
# hem), one arm only 3/15, none 6/15, back arm akimbo 1/15 -> the FAR arm is hidden in 9/15 (60 %); a visible arm hugs the outline
# (root on the edge ~.10-.20 HW under the chin, hang 0-5 deg, hand at the hem / hip). Ours (lib T010): both arms at the shoulder
# edges, always visible. arm16 idle mode: far arm hidden on idle 3/4 (unless its hand is raised); near arm unchanged (edge, hanging).
IDLE_HIDE_FAR = True
# 'round' bodies: lib GEO round shoulder x .179 put the pivot ~0.05 HW (20 px of 800) outside the torso outline (organbuilder outline
# 241..558 at the pivot row vs pivots 221/579); .158 puts the arm stroke centre on the outline like tall/short/kid (within 8 px).
ROUND_SHX = 0.158


def root3q(L, ch, sx, hx, hz):
    """(u, dz) for arm sx of a 3/4/side character in the rig's own u (x = sx * shx * u), or None to defer to the old rule"""
    near = ch.get('near', 1); facing = ch.get('facing', -near)
    if sx != near or ch.get('idle'): return None
    if ch.get('walk3q') or ch.get('walk'): return None
    k, dz = (U_HIGH, DZ_HIGH) if hz > 0.15 else (U_ACTIVE, DZ_ACTIVE)
    return facing * k / sx, dz


def apply(L, force=False):
    if not (force or os.environ.get('ARM16') == '1'): return False
    if getattr(L, '_arm16', False): return True
    L._arm16 = True
    if 'round' in getattr(L, 'GEO', {}):
        t, _, z = L.GEO['round']; L.GEO['round'] = (t, ROUND_SHX, z)
    old_u = L._u_for_hand
    def _u_for_hand(ch, hx, hz, sx=1):
        if ch.get('view') in ('3q', 'side'):
            r = root3q(L, ch, sx, hx, hz)
            if r is not None: return r
        return old_u(ch, hx, hz, sx)
    L._u_for_hand = _u_for_hand
    old_rhand = L.rhand
    def rhand(ch, sx, f, hx, hz, root=None, fold=None):
        old_rhand(ch, sx, f, hx, hz, root, fold)
        if ch.get('view') in ('3q', 'side'):
            near = ch.get('near', 1); ev = ch.setdefault('arm16', {})
            if sx == near: ev.setdefault('near', []).append((f, not ch.get('idle') and not ch.get('walk') and not ch.get('walk3q')))
            else: ev.setdefault('far', []).append((f, hz > 0.15))
    L.rhand = rhand
    old_finish = L.finish
    def finish(ch, blink_every=34):
        ch = old_finish(ch, blink_every)
        for a, b in far_hidden_ranges(ch): hide_arm(L, ch, -ch.get('near', 1), a, b)
        return ch
    L.finish = finish
    return True


def far_hidden_ranges(ch):
    """frames where the near arm is active (or the character stands idle on a 3/4 card) and the far hand is not raised -> far arm
    hidden"""
    ev = ch.get('arm16') or {}; a_, b_ = ch['rng']
    idle3q = IDLE_HIDE_FAR and ch.get('view') == '3q' and ch.get('idle')
    if idle3q:
        ev = dict(ev); ev['near'] = [(a_, True)]          # idle 3/4: treat as 'near active' for the whole range (far raised still shows)
    if not ev.get('near'): return []
    def state(lst, g, default):
        s = default
        for f, v in sorted(lst):
            if f <= g: s = v
        return s
    out = []
    for g in range(a_, b_ + 1):
        hide = state(ev.get('near', []), g, False) and not state(ev.get('far', []), g, False)
        if hide and out and out[-1][1] == g - 1: out[-1][1] = g
        elif hide: out.append([g, g])
    return [tuple(r) for r in out]


def _arm_objs(L, ch, sx):
    import bpy
    A = ch['A'][sx]; obs = set(A['piv'].children_recursive)
    for k in ('noodle', 'el'): 
        if k in A: obs.add(A[k])
    for h in A.get('hands', {}).values(): obs.add(h)
    pre = ch['inst'] + '_'
    for o in bpy.data.objects:   # ARM3 parts hang on the root, not on the pivot
        if o.name.startswith(pre) and any(t in o.name for t in (f'_n3{sx}', f'_h3{sx}', f'_hr3{sx}', f'_b3{sx}')):
            obs.add(o); obs.update(o.children_recursive)
    return [o for o in obs if o.type in ('MESH', 'CURVE')]


def hide_arm(L, ch, sx, a, b):
    """key hide_render on every drawn part of arm sx for frames a..b, restoring each object's own state after b"""
    for o in _arm_objs(L, ch, sx):
        fc = None
        if o.animation_data and o.animation_data.action:
            fc = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None)
        after = bool(fc.evaluate(b + 1) > 0.5) if fc else bool(o.hide_render)
        if fc:
            for kp in [kp for kp in fc.keyframe_points if a <= kp.co[0] <= b + 1][::-1]: fc.keyframe_points.remove(kp)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=a)
        o.hide_render = after; o.keyframe_insert('hide_render', frame=b + 1)
        fc = next(c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render')
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

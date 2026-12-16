# leanguard.py (motion, Dec 16): DEFAULT guard so no character bends into a "floating head" pose again.
# Every standing, non-walking, non-seated character: soft-cap the torso lean (_lean rotation_euler x/y) to LMAX deg,
# and soft-cap _whole z drops to DZMAX head-widths. Works on keyframe values (no frame_set: fast), keeps timing,
# snaps and holds (values are only squeezed toward the cap: v' = cap * tanh(v/cap) above KNEE*cap).
# Why: base posepass combos (plunge/crouch/squat) reach 25-31 deg lean with a drop; on small kid bodies the torso
# card swings off the leg card and the head reads as floating (S15 f945-975 v10). Rick bends 10-20, rarely more
# (rule 356-364 10-30, AG T174 keyframe judge 4; INFERRED middle = 15).
# Run: last motion pass, after snaphold (and after beatpose CALM if used). Env: LMAX 15, DZMAX .10, KNEE .7, SHOTS, LEANGUARD=0 off.
import bpy, os, re, json, math, sys
E = os.environ.get; sc = bpy.context.scene; O = bpy.data.objects
LMAX = math.radians(float(E('LMAX', '15'))); DZMAX = float(E('DZMAX', '.10')); KNEE = float(E('KNEE', '.7'))
SHOTS = [s for s in E('SHOTS', '').split(',') if s]
out = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv and len(sys.argv) > sys.argv.index('--') + 1 else bpy.data.filepath
def fc(o, p, i):
    ad = o.animation_data
    return ad.action.fcurves.find(p, index=i) if ad and ad.action else None
def soft(v, cap):
    a = abs(v); k = KNEE * cap
    if a <= k: return v
    return math.copysign(k + (cap - k) * math.tanh((a - k) / (cap - k)), v)
def squeeze(c, cap, frames=None):
    n = 0
    for kp in c.keyframe_points:
        if frames is not None and int(round(kp.co.x)) not in frames: continue
        v = kp.co.y; w = soft(v, cap)
        if abs(w - v) > 1e-6:
            d = w - v; kp.co.y = w; kp.handle_left.y += d; kp.handle_right.y += d; n += 1
    c.update(); return n
def shown(o, a, b):
    c = fc(o, 'hide_render', 0)
    return {f for f in range(a, b + 1) if (c.evaluate(f) if c else o.hide_render) < .5}
def run():
    if E('LEANGUARD', '1') == '0': print('LEANGUARD off'); return
    if sc.get('leanguard') and E('FORCE', '0') != '1': print('LEANGUARD already applied (FORCE=1 to redo)'); bpy.ops.wm.save_as_mainfile(filepath=out); return
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    log = {}; tot = 0
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp') and O.get(o.name + '_lean')]:
            ch = r.name; objs = [o for o in O if o.name.startswith(ch + '_') and not o.name.endswith('_SHW')]
            if any(re.search(r'(sit|blegsS)', o.name) and shown(o, a, b) for o in objs): continue   # seated: seatbeat owns the lean
            walk = set()
            for o in objs:
                if 'blegswk' in o.name or '_wleg' in o.name: walk |= shown(o, a, b)
            still = set(range(a - 10, b + 11)) - walk
            d = next((c for c in objs if '_d_' in c.name and c.type == 'MESH'), None)
            HW = (d.dimensions.x * 810 / 1024) if d else .3
            n = 0; before = 0.0
            for i in (0, 1):
                c = fc(O[ch + '_lean'], 'rotation_euler', i)
                if c:
                    before = max([before] + [abs(k.co.y) for k in c.keyframe_points if int(round(k.co.x)) in still])
                    n += squeeze(c, LMAX, still)
            wh = O.get(ch + '_whole'); cz = fc(wh, 'location', 2) if wh else None
            if cz:
                # drops only (negative z); rises are jumps/hops, leave them
                for kp in cz.keyframe_points:
                    if int(round(kp.co.x)) in still and kp.co.y < 0:
                        w = -soft(-kp.co.y, DZMAX * HW)
                        if abs(w - kp.co.y) > 1e-6:
                            dd = w - kp.co.y; kp.co.y = w; kp.handle_left.y += dd; kp.handle_right.y += dd; n += 1
                cz.update()
            if n: log[ch] = dict(keys=n, maxlean_before=round(math.degrees(before), 1)); tot += n
    for k, v in sorted(log.items()): print('LEANGUARD', k, v)
    sc['leanguard'] = json.dumps(dict(LMAX=math.degrees(LMAX), DZMAX=DZMAX, chars=log))
    bpy.ops.wm.save_as_mainfile(filepath=out); print('LEANGUARD_OK', tot, 'keys', out)
run()

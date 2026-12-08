"""G166 action camera for the word-timed verb planner (rule 634 + G162 per-class verdicts + G148 easing).

cam_event(cls, style, fa, key, a, words, fps) -> dict   (called by verbplan.plan(); one event per action)
    moving event : {type, start_f, land_f, shape, peak, magnitude, frame_target, src, default}
                   type in push | pull | truck | pan | follow | track ; shape in snap_start | ease_in_out | slow_build (G148)
    no move      : {type: 'drift' | 'hold', src, note}
                   drift = Rick has NO move keyed to this action: the shot keeps its generic slow push / drift (G74 holds 9/12
                           slow push-in, G148 ease-in-out). Not-measured classes also get drift (634: no invented move).
                   hold  = Rick's frames hold the camera still on this action (measured), so we hold too.
cam_key(cam, tg, event, L=None, cam_end=None, tg_end=None, zoom=None, pan=None)
    keys a Blender camera + its TRACK_TO target on ones (every frame start_f..land_f), CONSTANT interpolation, G148 easing.
    Start framing = the objects' current locations. No bpy import anywhere: works on any object with .location and
    .keyframe_insert (and .data.angle_x / angle_y for pans).
Only moves that rule 634 or a G162 DEFAULT (>= 75 % of Rick's examples in one family) name are emitted. Every number below is
from a named G doc; where a doc gives the move but not its length or size, the field is None (or flagged in 'src') and the
builder solves it (end framing) instead of the planner inventing it.
"""
import math

# ---------------------------------------------------------------- G148 easing: peak-speed position of the move (0..1)
# snap_start: peak in the first 30 % (ease-in ~1-2 f, long glide out ~36 f) -> 0.04
# ease_in_out: symmetric (drifts, pans, tracks)                               -> 0.50
# slow_build: long build, hard stop on the noun (ease-in ~54 f, out ~6 f)      -> 0.90
SHAPES = {'snap_start': 0.04, 'ease_in_out': 0.50, 'slow_build': 0.90}


def ease(u, shape='ease_in_out', peak=None):
    """Progress 0..1 at time fraction u for a move whose speed rises as sin^2 to its peak at `peak` and falls as cos^2 after it.
    The peak position is what G148/G162 classify (< 0.3 snap-start, 0.3-0.7 ease-in-out, > 0.7 slow-build)."""
    u = min(1.0, max(0.0, u)); a = SHAPES[shape] if peak is None else peak
    a = min(0.98, max(0.02, a))
    # closed-form integral of v(x)=sin^2(pi/2 x/a) on [0,a] and cos^2(pi/2 (x-a)/(1-a)) on [a,1]; total area = 1/2
    def I(x):
        if x <= a: return x / 2 - a / (2 * math.pi) * math.sin(math.pi * x / a)
        y = x - a; b = 1 - a
        return a / 2 + y / 2 + b / (2 * math.pi) * math.sin(math.pi * y / b)
    return I(u) / 0.5


def curve(shape, n, peak=None):
    """Progress per frame for an n-frame move (frame 0 = 0.0, frame n = 1.0), on ones."""
    return [ease(i / n, shape, peak) for i in range(n + 1)]


# ---------------------------------------------------------------- per-class camera table
# s, l = start / land frame offsets vs the ANCHOR word onset (rel='key': vs the body key). zoom = image scale change
# (+0.28 = 1.28x), pan = fraction of the frame width (sign = travel direction, a['travel'] = +1 right / -1 left).
DRIFT = 'no action-keyed move: the shot keeps its generic slow push/drift (G74 holds = slow push-in 9/12; G148 ease-in-out)'
CAM = {
 'prop_show': dict(type='push', s=-22, l=0, shape='slow_build', peak=0.67, zoom=None, pan=0,
                   frame_target='ECU of the prop: prop centre-right, ~0.5 of the frame width, face cut at the left edge (G163 #11)',
                   src='634 prop show + G153 R5/G156 (~22 f eased push landing ON the prop noun); G163 Rick #02 push f140-164, peak at 0.67'),
 ('prop_show', 'thrust'): dict(type='push', s=-24, l=0, shape='ease_in_out', zoom=None, pan=0,
                   frame_target='prop fills the frame ON its noun', src='G153 #12 emails: push-in runs with the 24 f thrust (n=1)'),
 ('prop_show', 'arc'): dict(type='hold', src='G153 #05 mirror: camera static during the 8 f raise; a pan to the next character starts +10 f (shot level, n=1)'),
 ('prop_show', 'flick'): dict(type='drift', src='G153 #25 sword: punch-in at 0 f, cut vs fast push unclear (INFERRED cut); no keyed move emitted'),
 'tool_rotary': dict(type='push', s=-6, l=0, shape='slow_build', zoom=None, pan=0,
                   frame_target='ECU of the work point (bit, ladle, needles), landing ON the result noun',
                   src='634 rotary tool + G159 T-B #22 (static medium, eased push f30-f36 into the ECU on holes = 0 f); alt: reveal pull-back (#04)'),
 'sit': dict(type='push', s=-8, l=15, shape='snap_start', zoom=0.17, pan=0,
             frame_target='medium on the seated body', src='634 sit/stand (G155: an eased push runs during the move); window/size = G162 sit medians n=4 (starts -17/-11/-5/+3, lands 0/+20/+23/+11, 3/4 snap-start, zoom +57/+30/+4/+2 %). G162 family split truck 2 / push 1 / tilt 1'),
 'stand': dict(type='push', s=2, l=36, shape='slow_build', zoom=0.10, pan=0,
               frame_target='medium', src='634 sit/stand (G155 slow push during the rise); window = G162 stand-up medians n=3 (starts +4/+2/-12, lands +36/+19/+36, slow-build 2/3); zoom: Rick range +3..+70 %, 0.10 = G155 slow push, NOT pinned'),
 'airborne': dict(type='follow', s=-18, l=22, shape='snap_start', zoom=0.58, pan=0.37,
                  frame_target='medium on the body, travel direction ahead', src='G162 DEFAULT 5/5 follow: medians of n=5 (starts -13/-29/+2/-18/-28, lands +32/+2/+22/+35/+4; zoom median +58 %; |pan| median 0.37 W). Recipe range: start -15..-30, zoom +15..+100 %, pan 0.2-0.4 W'),
 ('airborne', 'burst'): dict(type='hold', src='G153 R8 #10 dig him up: static camera, debris on ones (n=1)'),
 'phone': dict(type='push', s=-6, l=5, shape='ease_in_out', peak=0.6, zoom=3.5, pan=0,
               frame_target='ECU of the phone (keypad/screen) or the face', src='G162 DEFAULT 4/5 push, crash variant: keys -6 f / +5 f, x4-5 scale, peak speed on the phone noun -1..+2 f, eases out over the last 3 f (#244, #179)'),
 ('phone', 'slow'): dict(type='push', s=-17, l=12, shape='snap_start', zoom=0.12, pan=0,
               frame_target='close on the phone or the face', src='G162 phone slow variant: snap-start push +6..+18 % across the shot (#347 -17..+12 f; #319)'),
 'reach': dict(type='push', s=-9, l=29, shape='slow_build', zoom=0.28, pan=0,
               frame_target='medium-close on the hand + object', src='G162 DEFAULT 3/4 push: +25..+34 % (median +28), start -9 f (range -3..-20), land +29 f (range -1..+43); slow-build or ease-in-out'),
 'sneak': dict(type='push', s=-10, l=25, shape='ease_in_out', zoom=0.17, pan=0,
               frame_target='wide or medium on the sneaker', src='G162 weak DEFAULT 3/4 (INFERRED; 2 of 4 from one scene): slow push +13..+21 %, start ~-10, land ~+25; G159 S1 adds a pan after him'),
 ('sneak', 'wide'): dict(type='drift', src='G159 S2 wide sneak: static wide (#01) or slow push (#06), n=2, no keyed move'),
 'effort': dict(type='push', rel='key', s=0, l=30, shape='ease_in_out', zoom=0.25, pan=0,
                frame_target='onto the held strained end pose', src='634 effort/strain (G85 #02 steady push ~25 % over 1 s from the end pose; #06 cranes up instead: set a["cam_type"]="crane" and pass cam_end/tg_end, size not measured)'),
 'reveal': dict(type='truck', rel='key', s=-6, l=0, shape='slow_build', zoom=0, pan=0.12,
                frame_target='the named object enters ~1 f before its noun', src='634 off-screen object (G100 O11: truck/pan so it enters ~1 f before the noun); 6 f = the planner reveal move; 0.12 W = G162 #615 (n=1); builder sets pan so the object enters'),
 'reveal_pronoun': dict(type='pan', rel='key', s=-8, l=-2, shape='slow_build', zoom=0, pan=None,
                frame_target='the person named by the pronoun', src='G135 #13: camera pans to the person, then the swap +2 f; pan length not measured (6 f as reveal), size = builder'),
 'erupt': dict(type='pull', rel='key', s=0, l=23, shape='ease_in_out', zoom=None, pan=0,
               frame_target='wide: reveal the bystanders reacting', src='634 prop eruption (G88: pull back over 26.70-27.47 = 23 f); size not measured: solve the end framing'),
 'jolt': dict(type='track', s=None, l=None, shape='ease_in_out', zoom=None, pan=None,
              frame_target='the vehicle', src='634 vehicles (G86): camera tracks the glide (+ slow push) for the whole shot; parent/track the camera to the glide path'),
 # ---- no Rick default: drift or hold
 'tool_stroke': dict(type='hold', src='G159 T-C: static camera in 4/4 single-stroke bursts (roller, shovel x2, hammer)'),
 ('catch', 'passive'): dict(type='hold', src='G159 K2 #23: static'),
 ('catch', 'net'): dict(type='hold', src='G159 K3 #08: static'),
 'catch': dict(type='drift', src='G159 K1 #07: the shot\'s slow continuous arc, not keyed to the catch (n=1; catch not in G162)'),
 'startle': dict(type='drift', src='G162 guidance: Rick always moves on a startle (push 60 %, pull 20 %, truck 20 %), but NOT a default'),
 'take': dict(type='drift', src='G162 take/grab varies (truck 2, push 1, pull 1, hold 1); one push -6 f on hand+gun #165'),
 'throw': dict(type='drift', src='G162 throw varies 50/50 push/pull'),
 'point': dict(type='drift', src='G162 point varies (truck 60 %); off-screen target -> use reveal'),
 'reaim': dict(type='drift', src='G162 point varies'),
 'gesture': dict(type='drift', src='G162 talk gesture: mostly a slow drift, no move keyed to the gesture'),
 'calm': dict(type='drift', src='G162: unnarrated calm action, no class move'),
 'cheer': dict(type='drift', src='G162 celebrate varies'),
 'hit': dict(type='drift', src='G162 hit/strike varies (push 50 %)'),
 'strike': dict(type='drift', src='G162 hit/strike varies (push 50 %)'),
 'tool': dict(type='drift', src='G159 T-A reciprocating: one hard push-in (#03 saw, n=1), not a default'),
 'turn': dict(type='drift', src='G162 body-turn NOT MEASURED (no turn visible in 4 bursts): no move per 634'),
 'glint': dict(type='drift', src='G93 O6: held prop named, FX only'),
 'shed': dict(type='drift', src='G100 O9: stream from the cut, no keyed move'),
 'offer': dict(type='drift', src='G162 put-down/offer varies'),
 'list_sign': dict(type='drift', src='G141/G145: the board pops, no keyed move measured'),
}
CAM['standup'] = CAM['stand']


def cam_event(cls, style, fa, key, a=None, words=None, fps=30):
    a = a or {}
    c = CAM.get((cls, style)) or CAM.get(cls)
    if cls == 'count_gesture':
        if a.get('counted') and words is not None:   # G145 default: camera to the counted things ON their noun (0 f)
            tok = a['counted'].lower().strip('.,?!"')
            lf = round(next(t for t, w in words if t > a.get('after', -1) and w.lower().strip('.,?!"') == tok) * fps)
            return dict(type='push', start_f=lf - 36, land_f=lf, shape='slow_build', peak=None, magnitude=dict(zoom=None, pan=0),
                        frame_target='the counted things', default=True,
                        src='634 spoken counts (G145: crane/push/dolly onto the counted things ON their noun); length not measured: 36 f = G148 median in-shot move; crane/dolly allowed')
        c = dict(type='drift', src='G145: Rick gestures counts ~1/6; camera move only when the counted noun is given (a["counted"])')
    if c is None:
        return dict(type='drift', default=False, src='class not measured for camera (634: no invented move)', note=DRIFT)
    if c['type'] in ('drift', 'hold'):
        return dict(type=c['type'], default=False, src=c['src'], note=DRIFT if c['type'] == 'drift' else 'Rick holds the camera on this action: hold')
    if c.get('s') is None:
        return dict(type=c['type'], start_f=None, land_f=None, shape=c['shape'], peak=None, magnitude=dict(zoom=None, pan=None),
                    frame_target=c['frame_target'], default=True, src=c['src'])
    base = key if c.get('rel') == 'key' else fa
    pan = c.get('pan')
    if pan and a.get('travel') is not None: pan = abs(pan) * (1 if a['travel'] >= 0 else -1)
    return dict(type=a.get('cam_type', c['type']), start_f=base + c['s'], land_f=base + c['l'], shape=c['shape'], peak=c.get('peak'),
                magnitude=dict(zoom=c.get('zoom'), pan=pan), frame_target=c['frame_target'], default=True, src=c['src'])


# ---------------------------------------------------------------- Blender keying (no bpy import)
def _sub(p, q): return tuple(p[i] - q[i] for i in range(3))
def _add(p, q): return tuple(p[i] + q[i] for i in range(3))
def _mul(p, k): return tuple(x * k for x in p)
def _norm(p):
    n = math.sqrt(sum(x * x for x in p)); return _mul(p, 1 / n) if n else p
def _cross(p, q): return (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])


def end_pose(c0, t0, ev, angle_x=None, angle_y=None, zoom=None, pan=None):
    """End locations for a camera at c0 aimed at t0 (TRACK_TO), from the event's magnitude.
    push/pull/follow: dolly along the view line so the target plane scales by (1+zoom); truck/pan/follow: shift camera and target
    sideways by pan * frame width at the target distance; crane/tilt: vertical shift by magnitude['tilt'] * frame height."""
    m = ev.get('magnitude') or {}
    z = m.get('zoom') if zoom is None else zoom
    p = m.get('pan') if pan is None else pan
    if ev['type'] in ('push', 'pull', 'follow') and z is None:
        raise ValueError(f"{ev['type']} event has no measured size ({ev.get('frame_target')}): pass cam_end/tg_end (solved framing) or zoom=")
    if ev['type'] in ('truck', 'pan') and p is None:
        raise ValueError('pan size not measured for this class: pass pan= (fraction of frame width) or cam_end/tg_end')
    if ev['type'] == 'track':
        raise ValueError('track = follow the vehicle path for the whole shot: pass cam_end/tg_end or parent the camera')
    d = _sub(t0, c0); dist = math.sqrt(sum(x * x for x in d)); f = _norm(d)
    c1, t1 = c0, t0
    if p:
        right = _norm(_cross(f, (0.0, 0.0, 1.0)))
        w = 2 * dist * math.tan((angle_x or math.radians(39.6)) / 2)
        sh = _mul(right, p * w); c1, t1 = _add(c1, sh), _add(t1, sh)
    tl = m.get('tilt')
    if tl:
        h = 2 * dist * math.tan((angle_y or math.radians(65)) / 2)
        sh = (0.0, 0.0, tl * h); c1, t1 = _add(c1, sh), _add(t1, sh)
    if z:
        s = 1 + z
        if s <= 0: raise ValueError('zoom must be > -1')
        c1 = _sub(t1, _mul(f, dist / s))
    return c1, t1


def cam_key(cam, tg, event, L=None, cam_end=None, tg_end=None, zoom=None, pan=None, const=True):
    """Key a G166 cam event onto a camera / TRACK_TO target pair, on ones, CONSTANT interpolation, G148 easing.
    Start framing = cam.location / tg.location now. End = cam_end/tg_end if given (builder-solved framing, e.g. G163 prop ECU),
    else from the event magnitude (zoom/pan overrides allowed). drift/hold events key nothing and return [].
    L = the lib module (uses L.kloc / L._const when present). Returns [(frame, cam_loc, tg_loc)]."""
    if event.get('type') in (None, 'drift', 'hold'):
        return []
    s, l = event.get('start_f'), event.get('land_f')
    if s is None or l is None:
        raise ValueError(f"{event['type']} event has no start/land frames ({event.get('src', '')})")
    c0 = tuple(cam.location); t0 = tuple(tg.location)
    if cam_end is None and tg_end is None:
        ax = getattr(getattr(cam, 'data', None), 'angle_x', None); ay = getattr(getattr(cam, 'data', None), 'angle_y', None)
        cam_end, tg_end = end_pose(c0, t0, event, ax, ay, zoom, pan)
    cam_end = tuple(cam_end) if cam_end is not None else c0
    tg_end = tuple(tg_end) if tg_end is not None else t0
    n = max(1, l - s); out = []
    for i in range(n + 1):
        u = ease(i / n, event.get('shape', 'ease_in_out'), event.get('peak'))
        cl = tuple(c0[k] + (cam_end[k] - c0[k]) * u for k in range(3)); tl = tuple(t0[k] + (tg_end[k] - t0[k]) * u for k in range(3))
        for o, loc in ((cam, cl), (tg, tl)):
            if L is not None and hasattr(L, 'kloc'): L.kloc(o, s + i, loc)
            else: o.location = loc; o.keyframe_insert('location', frame=s + i)
        out.append((s + i, cl, tl))
    if const:
        for o in (cam, tg):
            if L is not None and hasattr(L, '_const'): L._const(o)
            else:
                ad = getattr(o, 'animation_data', None)
                if ad and ad.action:
                    for fc in ad.action.fcurves:
                        if fc.data_path == 'location':
                            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    return out


if __name__ == '__main__':
    for sh in SHAPES:   # check the shapes land in G148's own peak-position classes
        c = curve(sh, 30); v = [b - a for a, b in zip(c, c[1:])]; pk = v.index(max(v)) / (len(v) - 1)
        cls = 'snap-start' if pk < 0.3 else ('slow-build' if pk > 0.7 else 'ease-in-out')
        print(f'{sh:12s} peak pos {pk:.2f} -> G148 class {cls}; progress at 25/50/75 %: {c[7]:.2f} {c[15]:.2f} {c[22]:.2f}')

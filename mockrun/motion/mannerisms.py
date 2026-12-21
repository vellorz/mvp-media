"""mannerisms.py (track M; owner Dec 20 22:23Z "mannerisms and bodily movements", Dec 21 19:41Z resume): plans Rick's BACKGROUND
mannerisms, the small head tilts, leans and hand moves he puts between the scripted beats, so no on-screen character stands frozen.

MEASURED (Q15, 18 Rick videos, 263 beats, mvp-bridge c24n6t research/mockrun-2026-12-19/out/Q15/summary.json):
  all mannerisms 14.3/video-min (p10 12.3, p90 17.6), 10.65 per visible actor-minute; body kinds are ~49 % of them -> ~5.2 body
  mannerisms per visible actor-minute, cued acts included. Most common: head_tilt 1.46/min, lean_in 1.46, hand_lift .84,
  hand_on_hip .39, palm_up .34, shrug .28, nod .17. Timing medians (attack/hold/release f): head_tilt 12/7/6, lean_in 12/7/12,
  hand_lift 12/13/6, hand_on_hip 12/7/8, palm_up 12/7/6, shrug 12/7/6, nod 10/7/15.
  Face-only kinds (grin, blink, eyes_widen, brow_pop ...) are track C's facealive; reaction kinds (recoil, slump, arms_up,
  laugh_bob, startle) only come from the script cues, never at random.
Q16 (talking): the speaker makes ONE gesture per quote at most; the listener stays deadpan (no mannerisms during another's quote).

The plan is written as a narract cue file (frames, no words), so the same act code keys it:
  python bpyrun.py -- X.blend mannerisms.py OUT_CUES.json [--acts NARRACT_LOG.json] [--quotes QUOTES.json] [--rate 5.2] [--seed S]
  python bpyrun.py -- X.blend narract.py OUT_CUES.json EMPTY_WORDS.json X.blend
OUT_CUES.json.spans gets "f0-f1,..." for handjitter --cues (these are intended hand moves, not drift).
Skips: frames where the character is off camera, hidden, walking (walk legs shown), within 10 f of a cued act, or in a 4 f margin
before a cut. Every character gets its own seeded rate (4.3-6.1/min) and kind order; no kind twice in a row (REPEATCHECK).
"""
import bpy, sys, os, re, json, random, zlib
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:]
OUT = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
ACTS = json.load(open(arg('--acts'))).get('acts', []) if arg('--acts') and os.path.exists(arg('--acts')) else []
QJ = arg('--quotes'); QUOTES = (json.load(open(QJ)).get('lines', []) if QJ and os.path.exists(QJ) else [])
RATE = float(arg('--rate', 5.2)); SEED = arg('--seed', '')
O = bpy.data.objects; sc = bpy.context.scene; FPS = sc.render.fps
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
if not shots: shots = {'S00': [sc.frame_start, sc.frame_end]}
roots = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
# kind: (Q15 per_min weight, attack, hold, release, gain)
K = dict(head_tilt=(1.46, 12, 7, 6, 1.0), lean_in=(1.46, 12, 7, 12, .7), hand_lift=(.84, 12, 13, 6, 1.0),
         hand_on_hip=(.39, 12, 7, 8, 1.0), palm_up=(.34, 12, 7, 6, 1.0), shrug=(.28, 12, 7, 6, .6), nod=(.17, 10, 7, 15, 1.0))
QUOTE_OK = ('head_tilt', 'hand_lift', 'palm_up')
GAP = 10

def cam_for(f):
    return sc.camera
def visible_frames(r, f0, f1):
    lean = O[r.name + '_lean']
    tops = [o for o in O if o.name.startswith(r.name + '_btop') and o.type == 'MESH']
    wl = [o for o in O if o.name.startswith(r.name + '_wleg') and o.type in ('MESH', 'CURVE')]
    vis, walk = set(), set()
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        if r.hide_render or not any(not t.hide_render for t in tops): continue
        cam = sc.camera
        if cam:
            p = world_to_camera_view(sc, cam, lean.matrix_world.translation)
            if not (-.05 <= p.x <= 1.05 and -.05 <= p.y <= 1.1 and p.z > 0): continue
        vis.add(f)
        if any(not w.hide_render for w in wl): walk.add(f)
    return vis, walk

cues = []; spans = []; report = []; CARRY = {}
for S, (s0, s1) in sorted(shots.items(), key=lambda kv: kv[1][0]):
    for r in [o for o in roots if o.name.split('_')[0] == S]:
        role = re.sub(r'^S\d+_', '', r.name)
        rr = random.Random(zlib.crc32(('mann|%s|%s|%s' % (r.name, s0, SEED)).encode()))
        rate = RATE * random.Random(zlib.crc32(('mannrate' + role).encode())).uniform(.83, 1.17)
        vis, walk = visible_frames(r, s0, s1 - 1)
        if not vis: continue
        busy = set(walk) | set(range(s1 - 4, s1 + 1)) | set(range(s0, s0 + 3))
        n_cued = 0
        for x in ACTS:
            if x.get('ch') == r.name and x['f1'] >= s0 and x['f0'] <= s1:
                n_cued += 1; busy |= set(range(x['f0'] - GAP - 12, x['f1'] + GAP + 6))
        speak = []
        for q in QUOTES:
            if q['f1'] < s0 or q['f0'] > s1: continue
            if r.name.endswith('_' + q['ch']): speak.append((q['f0'], q['f1']))
            else: busy |= set(range(q['f0'] - 4, q['f1'] + 15))           # listener stays deadpan
        free = sorted(f for f in vis if f not in busy)
        # carry the fraction per character across shots, so the whole video meets the rate even when every shot is short
        x_ = CARRY.get(role, rr.random() * .5) + rate * len(vis) / (60 * FPS) - n_cued
        n_want = max(0, int(x_)); CARRY[role] = x_ - n_want if x_ > 0 else 0
        placed = []; last = None; tries = 0
        while len(placed) < n_want and tries < 200 and free:
            tries += 1
            kinds = [k for k in K if k != last]
            kind = rr.choices(kinds, weights=[K[k][0] for k in kinds])[0]
            _, att, hold, rel, gain = K[kind]
            att = max(4, int(round(att * rr.uniform(.75, 1.25)))); hold = max(3, int(round(hold * rr.uniform(.7, 1.4))))
            rel = max(3, int(round(rel * rr.uniform(.75, 1.25))))
            f0 = rr.choice(free)
            need = range(f0 - att, f0 + hold + rel + 1)
            if any(f not in vis or f in busy for f in need): continue
            in_q = [q for q in speak if q[0] - 2 <= f0 <= q[1] + 15]
            if in_q and (kind not in QUOTE_OK or any(p_[3] == in_q[0] for p_ in placed)): continue
            placed.append((f0, kind, (att, hold, rel, gain), in_q[0] if in_q else None)); last = kind
            busy |= set(range(f0 - att - GAP, f0 + hold + rel + GAP))
            free = [f for f in free if f not in busy]
        placed.sort()
        for k_ in range(1, len(placed)):          # time order: no same kind back to back
            if placed[k_][1] == placed[k_ - 1][1]:
                alt = [k for k in ('head_tilt', 'nod', 'lean_in') if k != placed[k_][1] and (k_ + 1 >= len(placed) or k != placed[k_ + 1][1])]
                placed[k_] = (placed[k_][0], alt[0]) + placed[k_][2:]
        for f0, kind, (att, hold, rel, gain), q in placed:
            cues.append(dict(at='mannerism', f0=f0, f1=f0 + hold, act=kind, who=role, att=att, rel=rel,
                             gain=round(gain * rr.uniform(.8, 1.15), 2), dir=rr.choice([-1, 1]), src='Q15'))
            spans.append('%d-%d' % (f0 - att, f0 + hold + rel))
        report.append(dict(ch=r.name, shot=S, visible_f=len(vis), walking_f=len(walk), cued=n_cued, planned=len(placed),
                           per_min=round((len(placed) + n_cued) * 60 * FPS / max(1, len(vis)), 1)))
        print('MANNERISMS %s %s: %d visible f, %d cued, %d planned -> %.1f/min (target %.1f)' % (
            S, r.name, len(vis), n_cued, len(placed), (len(placed) + n_cued) * 60 * FPS / max(1, len(vis)), rate))
cues.sort(key=lambda c: c['f0'])
json.dump(dict(fps=FPS, cues=cues, report=report), open(OUT, 'w'), indent=1)
open(OUT + '.spans', 'w').write(','.join(spans))
print('MANNERISMS_OK %d cues -> %s' % (len(cues), OUT))

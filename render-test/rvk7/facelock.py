# facelock (motion thread, Dec 15 2026, AI-clip pivot): the video generator must NEVER interpolate an expression (Wan morphs
# closed -> round -> "ah" -> half-lid between keys = flicker; Rick swaps a face on ONE frame). So each clip holds ONE face card per
# character (one EXPRESSION; its angle card still follows head turns) from its start key to its end key, and faces change only at the cut: clip i ends on face A at frame k(i+1)-1, clip i+1
# starts on face B at k(i+1). Pose at k-1 = pose at k (posekey holds +-2 f), so the two boundary stills differ only by the face.
#   blender -b X.blend -P facelock.py -- KF_FRAMES.json KF_POSE.json OUTDIR OUT.blend      env SHOTS, AVOID "blink" (never a key face)
# Writes OUTDIR/kf_frames.json (every start + end frame to render) and OUTDIR/kf_clips.json
#   {S: [{clip, start, end, faces: {char: card}, motion}]}: feed start/end stills of each clip to FLF/LTX with that motion line.
# Face card = <S>_<ch>_d_<expression>[~variant][@angle] meshes (+ _SHW twins), switched by hide_render keys (constant).
import bpy, sys, os, re, json
args = sys.argv[sys.argv.index('--') + 1:]; KFJ, KPJ, OUTD, OUT = args
E = os.environ.get; sc = bpy.context.scene; O = bpy.data.objects
SHOTS = [s for s in E('SHOTS', '').split(',') if s]; AVOID = [a for a in E('AVOID', 'blink').split(',') if a]
kf = json.load(open(KFJ)); kp = json.load(open(KPJ)) if os.path.exists(KPJ) else {}

def act(o):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    return o.animation_data.action
def hfc(o):
    a = act(o); return a.fcurves.find('hide_render') or a.fcurves.new('hide_render')
def kins(fc, f, v):
    kp_ = fc.keyframe_points.insert(f, v, options={'REPLACE'})
    if kp_ is None:
        kp_ = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp_ is None: fc.keyframe_points.add(1); kp_ = fc.keyframe_points[-1]
        kp_.co = (f, v)
    kp_.interpolation = 'CONSTANT'

def shown(cards, f):
    sc.frame_set(f); return next((o for o in cards if not o.hide_render), None)
def ok(o): return o is not None and not any(('_d_' + a) in o.name for a in AVOID)

frames_out, clips_out = {}, {}
for S, ks in sorted(kf.items()):
    if SHOTS and S not in SHOTS: continue
    ks = sorted(ks); n = len(ks) - 1
    if n < 1: continue
    spans = [(ks[i], ks[i + 1] - 1 if i < n - 1 else ks[i + 1]) for i in range(n)]
    roots = [o for o in O if re.match(S + r'_[^_]+$', o.name) and o.type == 'EMPTY' and O.get(o.name + '_hp')]
    faces = {r.name: [o for o in O if o.name.startswith(r.name + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW')] for r in roots}
    pick = {}
    for ch, cards in faces.items():
        if not cards: continue
        for i, (a, b) in enumerate(spans):   # the face at the clip's start key; a blink -> nearest open face inside the clip
            c = shown(cards, a)
            if not ok(c):
                c = next((x for d in range(1, b - a + 1) for x in (shown(cards, a + d),) if ok(x)), None) or c
            pick[(ch, i)] = c
    def split(o):
        t = o.name.split('_d_', 1)[1]; m = re.match(r'([^~@]+)(.*)', t); return m.group(1), m.group(2)
    for ch, cards in faces.items():   # re-key: lock the EXPRESSION per clip; the angle (@F/@R2, ~wk) still follows the head turn frame by frame
        if not cards: continue
        byname = {c.name: c for c in cards}
        orig = {f: shown(cards, f) for f in range(ks[0], ks[-1] + 1)}
        twins = [O.get(c.name + '_SHW') for c in cards]
        allc = cards + [t for t in twins if t]
        for o in allc:
            fc = hfc(o)
            for k in [k for k in fc.keyframe_points if ks[0] <= k.co[0] <= ks[-1] + 1][::-1]: fc.keyframe_points.remove(k)
        last = None
        for i, (a, b) in enumerate(spans):
            c = pick.get((ch, i))
            if c is None: continue
            ex = split(c)[0]
            for f in range(a, b + 1):
                o0 = orig.get(f); suf = split(o0)[1] if o0 else split(c)[1]
                tgt = byname.get('%s_d_%s%s' % (ch, ex, suf)) or byname.get('%s_d_%s%s' % (ch, ex, re.sub(r'~[^@]*', '', suf))) or c
                if tgt is not last:
                    for o in allc: kins(hfc(o), f, 0.0 if o.name in (tgt.name, tgt.name + '_SHW') else 1.0)
                    last = tgt
    rows = kp.get(S, []); C = []
    for i, (a, b) in enumerate(spans):
        mot = rows[i].get('motion', '') if i < len(rows) else ''
        mot = mot.replace('only faces change', 'faces hold') + ' Each face keeps one expression for the whole clip (no morphing).'
        C.append(dict(clip=i, start=a, end=b, faces={ch.split('_', 1)[1]: (re.match(r'[^~@]+', pick[(ch, i)].name.split('_d_', 1)[1]).group(0) if pick.get((ch, i)) else None) for ch in faces},
                      motion=mot))
    clips_out[S] = C; frames_out[S] = sorted({x for sp in spans for x in sp})
    for c in C: print('FACELOCK %s clip %d %d-%d %s' % (S, c['clip'], c['start'], c['end'], ' '.join('%s:%s' % kv for kv in c['faces'].items())))
os.makedirs(OUTD, exist_ok=True)
json.dump(frames_out, open(os.path.join(OUTD, 'kf_frames.json'), 'w'))
json.dump(clips_out, open(os.path.join(OUTD, 'kf_clips.json'), 'w'), indent=1)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FACELOCK_OK', OUT)

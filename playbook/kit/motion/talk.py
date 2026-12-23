"""talk.py (track M; owner Dec 21 07:10Z: a character the narration quotes must visibly SAY it - mouth flapping, face acting).
Rick numbers (track Q16, research/Q16/RESULT.md, 4 quotes on 3 videos, INFERRED until the PC pass): the speaker's mouth flaps ONLY
on the quoted words (closed during the narrator's attribution), 5-7 shape changes/s, each shape held 2-10 f (median ~4), shapes
picked by vowel (O on o/u, teeth on ee/i, wide open on a), ~76 % of changes within +-3 f of a syllable; the last stressed word is
held as ONE shape 0.4-0.7 s; brows set once for the whole quote (talk cards share one brow); the listener never flaps.
Cues: the lead's cue json entries with act 'talk' ({at, to, who, clip_f}); the words come from the VO words json (word, start, end).
Mouth cards: <char>_d_talkA (wide open), talkB (half/teeth), talkC (O), talkD (small closed), and their view twins (~QR, ~PL ...)
when the visible face card is a turned view. Missing twin -> MISSING (talkcheck fails; C draws it), never a wrong-view card.
Keys hide_render (CONSTANT) on the character's face cards over the span; the frame after the span gets each card's old state back.
  python bpyrun.py -- X.blend talk.py CUES.json WORDS.json OUT.blend [--report R.json]   env FPS 30, SEED, TALKFRONT=1 (TEST ONLY: front talk card when the view twin is missing)
"""
import bpy, sys, os, re, json, random, zlib
a = sys.argv[sys.argv.index('--') + 1:]; CJ, WJ, OUT = a[0], a[1], a[2]
REP = a[a.index('--report') + 1] if '--report' in a else None
O = bpy.data.objects; sc = bpy.context.scene; FPS = int(os.environ.get('FPS', 30))
cues = json.load(open(CJ)); cues = cues if isinstance(cues, list) else cues.get('cues', [])
cues = [c for c in cues if c.get('act') == 'talk']
W = json.load(open(WJ)); W = W if isinstance(W, list) else W.get('words', [])
def norm(w): return re.sub(r'[^a-z\']', '', w.lower())
def find_span(c):
    at, to = norm(c['at']), norm(c.get('to', c['at']))
    for i, w in enumerate(W):
        if norm(w['word']) != at: continue
        for j in range(i, min(len(W), i + 12)):
            if norm(W[j]['word']) == to: return i, j
    return None
def syllables(word):
    w = norm(word) or 'a'
    groups = re.findall(r'[aeiouy]+', w) or ['a']
    if len(groups) > 1 and w.endswith('e') and not w.endswith(('le', 'ee')): groups = groups[:-1]
    return groups
def shape_for(v):
    if re.search(r'o|u', v) and not re.search(r'ou?i', v): return 'C'          # O
    if re.search(r'ee|i|y', v): return 'B'                                      # teeth / half
    return 'A'                                                                   # wide open (a, e)
roots = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
hide_fc = lambda o: (o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None)
def hidden(o, f):
    c = hide_fc(o); return (c.evaluate(f) > .5) if c else o.hide_render
def keyhide(o, f, v):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    c = o.animation_data.action.fcurves.find('hide_render') or o.animation_data.action.fcurves.new('hide_render')
    k = c.keyframe_points.insert(f, 1.0 if v else 0.0, options={'FAST'}); k.interpolation = 'CONSTANT'
rep = {'talks': [], 'missing': []}
for c in cues:
    sp = find_span(c)
    if not sp: print('TALK skip: words not found', c.get('at'), c.get('to')); continue
    i, j = sp; f0 = int(round(W[i]['start'] * FPS)); f1 = int(round(W[j]['end'] * FPS))
    if c.get('clip_f'): f1 = min(f1, int(c['clip_f']))
    sc.frame_set(f0)
    shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
    inshot = [S for S, (a_, b_) in shots.items() if a_ <= f0 <= b_]
    who = [r for r in roots if r.name.endswith('_' + c['who']) and r.name.split('_')[0] in inshot and not r.hide_render]
    if not who: print('TALK skip: no visible', c['who'], 'at f%d' % f0); continue
    r = who[0]; rr = random.Random(zlib.crc32(('%s%d%s' % (r.name, f0, os.environ.get('SEED', ''))).encode()))
    faces = [o for o in O if o.name.startswith(r.name + '_d_') and o.type == 'MESH']
    # C's per-expression lip-flap (charfix bl_lipflap.py, Rick rule 575: the speaker keeps his expression, only the mouth moves)
    # owns the mouth when its <key>+t<M> twins are in the blend; never key both
    if any('+t' in o.name for o in faces) and os.environ.get('TALKFORCE') != '1':
        print('TALK skip %s f%d: lipflap +t cards present (bl_lipflap owns the mouth)' % (r.name, f0))
        rep['talks'].append(dict(char=r.name, f0=f0, f1=f1, owner='lipflap')); continue
    # 1) syllable timeline -> shapes
    plan = []
    for k in range(i, j + 1):
        w = W[k]; sy = syllables(w['word']); ws, we = w['start'] * FPS, w['end'] * FPS; n = len(sy)
        nw = norm(w['word'])
        for m, v in enumerate(sy):
            t = int(round(ws + (we - ws) * m / n))
            # Rick changes shape more often than once per syllable (#35 'Are you insane?': 7 changes on 4 syllables):
            # a visible lip consonant (b m p closed, f v teeth, w O) gets its own 2-f shape before the vowel
            on = re.match(r'[^aeiouy]*', nw if m == 0 else '').group(0)
            lip = 'D' if re.search(r'[bmp]', on) else 'B' if re.search(r'[fv]', on) else 'C' if re.search(r'w', on) else None
            if lip and (we - ws) / n >= 4: plan.append([t, lip, False]); t += 2
            plan.append([t, shape_for(v), k == j])
    # last stressed word: one held shape 0.4-0.7 s (Q16 rule 3)
    last = [p for p in plan if p[2]]
    fl = last[0][0] if last else f1
    hold_end = min(max(f1, fl + int(rr.uniform(.4, .7) * FPS)), c.get('clip_f') or 10 ** 6)
    plan = [p for p in plan if not p[2]] + ([[last[0][0], 'A' if last[0][1] == 'D' else last[0][1], True]] if last else [])
    # holds 2-10 f; no two equal shapes in a row; a gap > 3 f between words closes the mouth (D)
    frames = {}
    for n_, (fs, shp, is_last) in enumerate(plan):
        fe = (plan[n_ + 1][0] if n_ + 1 < len(plan) else hold_end) - 1
        if n_ and frames.get(fs - 1) == shp: shp = {'A': 'B', 'B': 'A', 'C': 'A'}.get(shp, 'B')
        fe = max(fe, fs + 1)
        if not is_last: fe = min(fe, fs + 9)
        for f in range(fs, fe + 1): frames[f] = shp
    for f in range(f0, hold_end + 1): frames.setdefault(f, 'D')
    # 2) key the cards: per frame show the talk twin for the visible view, hide the other face cards
    miss = set(); n_sw = 0; prev = None
    old = {(o.name, f): hidden(o, f) for o in faces for f in range(f0, hold_end + 2)}
    for f in sorted(frames):
        vis = [o for o in faces if not old[(o.name, f)]]
        view = ''
        if vis:
            m = re.search(r'(~[A-Z]{2})$', vis[0].name); view = m.group(1) if m else ''
        tgt = O.get('%s_d_talk%s%s' % (r.name, frames[f], view)) or (O.get('%s_d_talk%s' % (r.name, frames[f])) if os.environ.get('TALKFRONT') == '1' else None)
        if not tgt: miss.add('talk%s%s' % (frames[f], view)); continue
        for o in faces: keyhide(o, f, o is not tgt)
        if frames[f] != prev: n_sw += 1
        prev = frames[f]
    for o in faces: keyhide(o, hold_end + 1, old[(o.name, hold_end + 1)])
    dur = (hold_end - f0 + 1) / FPS
    rep['talks'].append(dict(char=r.name, f0=f0, f1=f1, hold_end=hold_end, changes=n_sw, rate=round(n_sw / max(dur, 1e-6), 1), missing=sorted(miss)))
    if miss: rep['missing'] += ['%s %s' % (r.name, m_) for m_ in sorted(miss)]
    print('TALK %s f%d-f%d (held to f%d) %d mouth changes = %.1f/s%s' % (r.name, f0, f1, hold_end, n_sw, n_sw / max(dur, 1e-6), ('  MISSING ' + ','.join(sorted(miss))) if miss else ''))
if REP: json.dump(rep, open(REP, 'w'), indent=1)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('TALK_OK', OUT)

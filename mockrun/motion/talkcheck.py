"""talkcheck.py (track M; owner Dec 21 07:10Z; Rick Q16): during each quoted-line cue the speaker's talk mouth cards must change at
LO-HI changes/s (Rick 5-7, INFERRED from 4 quotes) and no talk card may show outside the cue spans (mouth closed on the narrator's
attribution, listener never flaps). Spans come from the same cue/words json as talk.py.
  python bpyrun.py -- X.blend talkcheck.py CUES.json WORDS.json OUT.json   env FPS 30, LO 4.5, HI 7.5, TAIL 25 (f after the quote)
"""
import bpy, sys, os, re, json
a = sys.argv[sys.argv.index('--') + 1:]; CJ, WJ, OUTJ = a[0], a[1], a[2]
O = bpy.data.objects; sc = bpy.context.scene; E = os.environ.get
FPS, LO, HI, TAIL = int(E('FPS', 30)), float(E('LO', 4.5)), float(E('HI', 7.5)), int(E('TAIL', 25))
cues = json.load(open(CJ)); cues = [c for c in (cues if isinstance(cues, list) else cues.get('cues', [])) if c.get('act') == 'talk']
W = json.load(open(WJ)); W = W if isinstance(W, list) else W.get('words', [])
def norm(w): return re.sub(r'[^a-z\']', '', w.lower())
spans = []
for c in cues:
    at, to = norm(c['at']), norm(c.get('to', c['at']))
    for i, w in enumerate(W):
        if norm(w['word']) != at: continue
        j = next((j for j in range(i, min(len(W), i + 12)) if norm(W[j]['word']) == to), None)
        if j is None: continue
        f0 = int(round(W[i]['start'] * FPS)); f1 = int(round(W[j]['end'] * FPS))
        if c.get('clip_f'): f1 = min(f1, int(c['clip_f']))
        spans.append((c['who'], f0, f1)); break
talk = [o for o in O if re.search(r'_d_talk[A-Z]|_d_[^~]*\+t', o.name) and o.type == 'MESH' and '_SHW' not in o.name]
lo_f, hi_f = sc.frame_start, sc.frame_end
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
if shots: lo_f, hi_f = min(v[0] for v in shots.values()), max(v[1] for v in shots.values())
res = {'faults': [], 'spans': []}; shown = {}
for f in range(lo_f, hi_f + 1):
    sc.frame_set(f)
    v = [o.name for o in talk if not o.hide_render and not any(p.hide_render for p in [o.parent] if p)]
    if v: shown[f] = v
for who, f0, f1 in spans:
    if f0 > hi_f or f1 < lo_f: continue
    # Rick's rate counts the whole quote incl. the held last word and the first shape (#22: 12 changes in 1.9 s)
    fe = max([f for f in range(f0, f1 + TAIL + 1) if f in shown] or [f1])
    seq = [()] + [tuple(shown.get(f, [])) for f in range(f0, fe + 1)]
    ch = sum(1 for k in range(1, len(seq)) if seq[k] != seq[k - 1] and seq[k])
    rate = ch / max((fe - f0 + 1) / FPS, 1e-6); talked = sum(1 for s in seq if s)
    res['spans'].append(dict(who=who, f0=f0, f1=f1, talk_frames=talked, changes=ch, rate=round(rate, 1)))
    if not talked: res['faults'].append(dict(kind='SILENT', what='%s says nothing on f%d-f%d (no talk card shown)' % (who, f0, f1)))
    elif not LO <= rate <= HI: res['faults'].append(dict(kind='RATE', what='%s f%d-f%d %.1f mouth changes/s (Rick 5-7)' % (who, f0, f1, rate)))
inside = set(f for _, f0, f1 in spans for f in range(f0, f1 + TAIL + 1))
out = sorted(f for f in shown if f not in inside)
if out: res['faults'].append(dict(kind='FLAPOUT', what='talk cards shown outside any quote on %d frames (first f%d)' % (len(out), out[0])))
print('TALKCHECK %s %d quotes in range | faults %d' % ('OK' if not res['faults'] else 'FAIL', len(res['spans']), len(res['faults'])))
for x in res['faults']: print('  ', x['kind'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1)

"""G92 word-timed verb planner (Rick timing table G90 + G91 correction).
plan(words, actions, fps=30) -> list  (v2 G93: classes glint/offer, optional a['cut']=shot start s -> pre-pose) of key events in frames.
words  : [(t_sec, 'word'), ...]  (json3 onsets; load_json3() reads Rick/ours caption files)
actions: [dict(cls='take', anchor='gun', verb='grab', flight=0), ...]  anchor = the word the class keys on
         (object noun for take, FIRST word of the referring phrase for point (G100 O8: 'finger-wide' not 'gap'), stressed word for throw/startle/hit, verb for effort)
Each event: dict(cls, key=frame of the key pose, start=first moving frame, face=frame of the face swap, hold_to, notes)
"""
import json, glob, sys
# class: (offset of key pose vs anchor onset [f], move length [f], face lead [f], hold rule, notes)
T = {
 'point':   (-3, 2, 1, 'phrase_end', 'arm 1 in-between, held straight to the phrase end (G87)'),
 'reaim':   (-3, 4, 0, 'phrase_end', 'long prop swings on ones over 4 f (G87 #16)'),
 'throw':   (0, 2, 0, 'follow_or_snap', 'key = prop EXITS or LANDS on the anchor; release = key - flight (G89)'),
 'gesture': (0, 3, 1, 'next_phrase', 'rise 3 f energetic / 5-6 calm, return 2-3 f on the next phrase (G75)'),
 'calm':    (-2, 8, 0, 'phrase_end', 'unnarrated calm action rides the phrase, lands just before a stressed word (G91 #13)'),
 'startle': (0, 2, 2, 'freeze', 'face 1-2 f ahead, 1 in-between, freeze; hat flies 10-17 f (G78)'),
 'cheer':   (0, 2, 1, 'bounce', 'held with a bounce, no auto return (G78)'),
 'hit':     (0, 1, 0, 'overshoot5', 'single swing frame, contact ON the anchor, FX same frame (G71 s8)'),
 'take':    (4, 5, 0, 'phrase_end', 'contact on the OBJECT noun +0..+9 f; verb word gets the face/FX power-up (G91)'),
 'effort':  (5, 6, 0, 'shot', 'dissolve/cut ~6 f lands on the strained END pose; body holds (G85)'),
 'tool':    (0, 28, 0, 'hold', '2 strokes, period 14 f, rock 0.15 HW, FX on the stressed noun = key (G88)'),
 'turn':    (0, 3, 0, 'hold', '3/4<->front 2-3 f, group stagger 2-5 f (G80)'),
 'standup': (0, 4, 0, 'hold', '3-4 f energetic / 6 f calm (G71)'),
 'jolt':    (0, 3, 0, 'none', '3-5 deg tilt over 2-3 f and back, riders rigid (G86)'),
 'erupt':   (0, 1, 1, 'hold', 'face wide 1 f before, joy +5 f, camera pulls back (G88)'),
 'glint':   (0, 0, 0, 'fx8', 'naming a held prop: FX glint on the prop ON the noun, ~8 f, no body move (G93 O6)'),
 'shed':    (0, 0, 0, 'phrase_end', 'continuous prop/FX stream (bills, sparks) running from the cut through the phrase; no throw key (G100 O9/O11)'),
 'reveal':  (-1, 6, 0, 'hold', 'camera trucks/pans so the named object enters frame ~1 f before its noun; bodies still (G100 O11)'),
 'strike':  (6, 2, 0, 'overshoot5', 'G144 OOS (n=5): contact = VERB onset +0..+9 f (median +7, = G64 ~0.25 s); the object noun only carries the RESULT event (tree flies, sparks) 0 f. Anchor = the VERB. The G141 object-noun rule FAILED (0/5)'),
 'list_sign': (1, 0, 0, 'hold', 'spoken list over a sign/board: the board pops each item 0..+2 f, actor still, no point (G141 #16). G145: a quantity phrase over a board can instead light items CONTINUOUSLY through the phrase (#09 36.0), not per word; n=2, INFERRED'),
 'count_gesture': (-2, 3, 1, 'phrase_end', 'G145 OOS: Rick gestures a spoken number only ~1 in 6 (default = NO body move: camera push/dolly to the counted things or a sign reveal ON the noun 0 f). When he does (#06 two fingers) it lands -1..-2 f before the NUMBER word and holds through the phrase; G141 head-noun anchor NOT VALIDATED (1 for, 1 against)'),
 'reveal_pronoun': (2, 0, 0, 'hold', 'camera pans to the person, then a costume/face swap +2 f after the pronoun (G135 #13)'),
 'offer':   (1, 3, 0, 'phrase_end', 'present/open-to-show on the stressed adjective of the object phrase; receiver face +3..+5 f after the noun (G93 O4, G91 #19)'),
}
STOP = set('a an the he she it they them his her its their we you i to of in on at for and but so then now under with into onto from by as is was are were be been has had have just even also there here that this one'.split())
def join_after_turn(words, turn_t):
    """G141: after a sentence-initial So/Then/But the join is fully in on the first CONTENT word of the clause (not the turn word).
    G143 OOS: 1/16 within +-3 f -> NOT VALIDATED; use turn_join() instead.
    Returns (t, word). NOTE G141: #02 'Then, he gives them one' landed on 'one', not the verb 'gives' -> treat as guidance."""
    for t, w in words:
        if t > turn_t + 0.01 and w.lower().strip('.,?!"') not in STOP: return t, w
    return None
def turn_join(turn_t, kind='dissolve', fps=30):
    """G143 (16 OOS joins): hard cut 0..-3 f BEFORE the turn word; dissolve starts ~+3 f, fully in ~+13 f (IQR +10..+14)."""
    f = round(turn_t * fps)
    return dict(cut=f - 2) if kind == 'cut' else dict(start=f + 3, full=f + 13)
PREPOSE = 30   # G100 O7: pre-pose seen 27 f ahead (dissolve). G93: shot starts <= 20 f before the anchor -> pose is in place on the cut, the anchor gets a face/FX accent
def load_json3(path, t0=0, t1=1e9):
    J = json.load(open(path)); w = []
    for e in J['events']:
        for s in e.get('segs', []):
            t = (e['tStartMs'] + s.get('tOffsetMs', 0)) / 1000; tx = s['utf8'].strip()
            if tx and t0 <= t <= t1: w.append((t, tx))
    return w
def _find(words, token, after=-1):
    token = token.lower().strip('.,?!"')
    for t, w in words:
        if t > after and w.lower().strip('.,?!"') == token: return t
    raise KeyError(token)
def plan(words, actions, fps=30, phrase_end=None):
    out = []
    for a in actions:
        off, n, lead, hold, note = T[a['cls']]
        ta = _find(words, a['anchor'], a.get('after', -1)); fa = round(ta * fps)
        key = fa + off
        start = key - n if a['cls'] != 'throw' else key - a.get('flight', 2) - 1
        ev = dict(cls=a['cls'], anchor=a['anchor'], anchor_f=fa, key=key, start=start, face=key - lead - (0 if a['cls'] != 'take' else off),
                  release=(key - a.get('flight', 2)) if a['cls'] == 'throw' else None, hold=hold, notes=note)
        if a.get('cut') is not None and fa - round(a['cut'] * fps) <= PREPOSE and a['cls'] in ('point', 'gesture', 'effort', 'offer', 'take'):
            ev.update(key=round(a['cut'] * fps), start=round(a['cut'] * fps), accent=fa, notes='PRE-POSED at the cut (G93); anchor gets a face/FX accent. ' + note)
        if a.get('verb'):
            ev['powerup'] = round(_find(words, a['verb'], a.get('after', -1)) * fps)   # face/FX on the verb word (G91 #07)
        out.append(ev)
    return out
# ---- validation against traced Rick samples (traced key time in s) ----
CASES = [
 ('25', 13.5, 15.5, dict(cls='point', anchor='Get'), 14.70, 'G87 point out of the tent'),
 ('16', 7.5, 9.5, dict(cls='reaim', anchor='stealing'), 8.73, 'G87 pointer re-aim'),
 ('11', 4.5, 5.6, dict(cls='throw', anchor='winner.', flight=2), 5.23, 'G89 flick exits'),
 ('15', 2.5, 3.7, dict(cls='throw', anchor='lucky', flight=10), 3.17, 'G89 mug contents land (release traced 2.83)'),
 ('07', 13.6, 15.0, dict(cls='take', anchor='gun', verb='grab'), 14.43, 'G91 gun contact'),
 ('19', 21.8, 23.8, dict(cls='take', anchor='tiny'), 22.70, 'G91 token taken'),
 ('13', 11.6, 13.0, dict(cls='calm', anchor='sure'), 12.40, 'G91 phone to ear'),
 ('13', 2.3, 4.0, dict(cls='effort', anchor='moved'), 2.83, 'G85 couch push end pose'),
]
OOS = [  # G100 out-of-sample, traced AFTER prediction (v3 inputs)
 ('03', 13.5, 15.5, dict(cls='point', anchor='finger-wide'), 14.40, 'G100 O8 boss points (v3 anchor rule)'),
 ('12', 14.5, 15.8, dict(cls='offer', anchor='nothing.'), 15.47, 'G100 O10 gift box lid opens'),
 ('04', 6.0, 7.5, dict(cls='take', anchor='collar'), 6.72, 'G100 O12 collar grab'),
]
G142 = [  # G135/G141 rows, IN-SAMPLE (lessons were drawn from them): (vid, t0, t1, new action, old action, traced)
 ('01', 0.0, 2.0, dict(cls='strike', anchor='bent'), dict(cls='hit', anchor='bent'), 0.60, 'G141 hammer'),
 ('16', 8.0, 10.0, dict(cls='list_sign', anchor='stealing'), dict(cls='reaim', anchor='stealing'), 8.90, 'G141 sign pops'),
 ('02', 14.0, 16.5, dict(cls='count_gesture', anchor='rule.'), dict(cls='gesture', anchor='one'), 16.00, 'G141 finger up'),
 ('13', 49.0, 51.0, dict(cls='reveal_pronoun', anchor='him.'), dict(cls='reveal', anchor='him.'), 50.50, 'G135 disguise swap'),
]
JOINS = [('25', 8.0, 11.0, 'So,', 9.20, 'G141 bomb'), ('23', 30.0, 32.0, 'But', 31.00, 'G141 glass'), ('02', 14.0, 16.5, 'Then,', 15.20, 'G141 scientist')]
G144 = [('01',16.0,17.5,'beats',16.40),('22',25.3,26.5,'slaps',25.93),('23',25.8,27.3,'smashes',26.40),('24',31.5,32.5,'chops',31.75),('25',32.3,33.5,'whacks',32.83)]
if __name__ == '__main__' and 'g144' in sys.argv:
    ok = 0
    for v, t0, t1, verb, traced in G144:
        w = load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0], t0, t1); e = plan(w, [dict(cls='strike', anchor=verb)])[0]
        d = e['key'] - round(traced * 30); ok += abs(d) <= 3; print(f'#{v} {verb:8s} key f{e["key"]} traced f{round(traced*30)} diff {d:+d}')
    print(f'G144 strike (verb +6): {ok}/{len(G144)} within +-3 f (OOS for the offset choice? NO: offset fitted on these 5 -> in-sample)'); sys.exit()
if __name__ == '__main__' and 'g142' in sys.argv:
    nb = na = 0
    for v, t0, t1, new, old, traced, lab in G142:
        w = load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0], t0, t1); tf = round(traced * 30)
        dn = plan(w, [new])[0]['key'] - tf; do = plan(w, [old])[0]['key'] - tf; na += abs(dn) <= 3; nb += abs(do) <= 3
        print(f'#{v} {lab:20s} old {old["cls"]:8s} {do:+d}  new {new["cls"]:14s} {dn:+d}')
    for v, t0, t1, turn, traced, lab in JOINS:
        w = load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0], t0, t1); tt = _find(w, turn); tf = round(traced * 30)
        do = round(tt * 30) + 3 - tf; j = join_after_turn(w, tt); dn = round(j[0] * 30) - tf; na += abs(dn) <= 3; nb += abs(do) <= 3
        print(f'#{v} {lab:20s} old turn+3f {do:+d}  new first content word {j[1]!r} {dn:+d}')
    print(f'G142 in-sample: old {nb}/7, new {na}/7 within +-3 f')
    sys.exit()
if __name__ == '__main__':
    ok = 0
    import sys as _s
    for v, t0, t1, a, traced, lab in (OOS if 'oos' in _s.argv else CASES):
        w = load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0], t0, t1)
        e = plan(w, [a])[0]; d = e['key'] - round(traced * 30); ok += abs(d) <= 3
        extra = f" release f{e['release']}" if e['release'] is not None else ''
        print(f"#{v} {lab:38s} anchor f{e['anchor_f']} key f{e['key']} traced f{round(traced*30)} diff {d:+d}{extra}")
    print(f"{ok}/{len(OOS if 'oos' in _s.argv else CASES)} within +-3 f")

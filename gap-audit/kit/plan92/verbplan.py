"""G92 word-timed verb planner (Rick timing table G90 + G91 correction).
plan(words, actions, fps=30) -> list  (v2 G93: classes glint/offer, optional a['cut']=shot start s -> pre-pose) of key events in frames.
words  : [(t_sec, 'word'), ...]  (json3 onsets; load_json3() reads Rick/ours caption files)
actions: [dict(cls='take', anchor='gun', verb='grab', flight=0), ...]  anchor = the word the class keys on
         (object noun for take, FIRST word of the referring phrase for point (G100 O8: 'finger-wide' not 'gap'), stressed word for throw/startle/hit, verb for effort)
Each event: dict(cls, key=frame of the key pose, start=first moving frame, face=frame of the face swap, hold_to, notes)
G166: classes prop_show, sit, stand, airborne, tool_rotary, tool_stroke, sneak, catch, phone, reach (+ style variants in VAR, a['launch'],
a['travel']); each event carries 'phases' (secondary frames) and 'cam' = camplan.cam_event(): a Rick camera move only for classes where
rule 634 / G162 give a default, else {'type': 'drift'|'hold'}. Key it with camplan.cam_key(cam, tg, ev['cam'], L).
Tests: python3 verbplan.py [oos|g142|g144|g166]
"""
import json, glob, sys, os
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path: sys.path.append(_HERE)   # camplan (G166)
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
 # ---- G166: classes from G153 R1-R9, G159 T-B/T-C/S1-S3/K1-K3, G162 phone/reach, G134 reach (all IN-SAMPLE: anchors were read off the same Rick clips)
 'prop_show': (0, 0, 0, 'hold', 'G153 R5 DEFAULT: prop already held at the cut (pre-posed), NO body move; the prop fills the frame ON its noun (0 f); glint +1..+2 f; face swap on the punch word. style arc/flick/thrust = R6 in-shot raise (arm only, head still)'),
 'sit':       (-2, 5, 0, 'freeze', 'G153 R1: 5 f calm / 3 f flop on ones, whole body one pose swap per frame, legs 1 f late, no dip, no hand push; lands on the result word -2 f (#02 open 0..-1, #13 buy -2, #24 -3 before the next word); seated body frozen (R3)'),
 'stand':     (4, 4, 0, 'hold', 'G153 R2: rise starts 0 f on the verb/subject pronoun, standing +4 f (energetic); style calm = starts +3, upright +9 (6 f, arms swing out); hold 3 f, then the next action on its own word'),
 'airborne':  (2, 14, 0, 'hold', 'G153 R7 thrown: rigid flail card; launch +2 f after the subject noun (launch=word), 6 f rise / 3-4 f hang / 4-5 f fall; LANDS +2 f after the result word into a seated splay; prop flies separately (G124). style burst (R8) / hop / swing (R9)'),
 'tool_rotary': (0, 0, 0, 'loop', 'G159 T-B: pre-posed IN MOTION at the cut, one turn per 8-9 f (crank) / 6-8 f (stir, knit), never stops in the shot; working hand only, head sway +-0.05 HW period ~18 f, face fixed; key = the RESULT noun (camera lands on it 0 f); result FX trickle on ones'),
 'tool_stroke': (3, 8, 0, 'hold', 'G159 T-C: load/raise -1..+6 f, short hold 3-5 f, ONE impact/dump frame +3 f after the verb or object word, flash ring 3 f + sparks/clods on ones 8-10 f; follow-through held. style long (roller) = one eased ~22 f stroke from -1 f, ending in a crouch'),
 'sneak':     (0, 1, 0, 'hold', 'G159 S1: frozen with O-eyes from -12 f, head/eyes away -9 f, sweat drop -9 f held; 1 in-between at -1; creep pose ON the verb (0 f); glide 18 f with no head bob; reach-bend +19..+23; contact on the next verb. style guard (S3): side-eye + sweat ON the place noun 0 f; style wide (S2): tiny figure, dissolve in -1 f'),
 'catch':     (0, 5, 0, 'hold', 'G159 K1 reflex: object tumbles 9 f from -14, O-eyes -13, hand pops in under it -5, 5 f lift on ones, ARRIVES on the object pronoun/noun 0 f; head looks down +1, held. style passive (K2): last item bonks the head +5 f; style net (K3): object appears 0 f, scoop +5 f, 6 f rise'),
 'phone':     (-2, 8, 0, 'phrase_end', 'phone to the ear / held up: calm timing (G91 #13 sure -2 f); a narrated phone screen is pre-posed (G153 #12). The camera does the work (G162 DEFAULT push)'),
 'reach':     (0, 6, 0, 'hold', 'G134 #22 / G159 S1: reach-bend ~40 deg from the hips, near-straight legs, 6 f on ones, lands ON the reach verb / pick-up verb (0 f); hand contact ~+4 f (G150); head goes with the torso'),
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
# G166 style variants: (key offset vs anchor, move length) - all from the same Rick clips as the class rows (IN-SAMPLE)
VAR = {
 ('sit', 'flop'): (-2, 3),          # G153 R1 flop 3 f (#13 buy -2 f)
 ('stand', 'calm'): (9, 6),         # G153 #13 goes: starts +3, upright +9
 ('airborne', 'burst'): (0, 5),     # R8 #10 up: standing -1..+1 f, 5 f rise
 ('airborne', 'hop'): (1, 3),       # #10 skip: hop 0..+2 f, 3 f
 ('airborne', 'swing'): (7, 25),    # R9 #04: starts 0 f on the verb (launch=), arrives ~+7 f after the destination noun
 ('prop_show', 'arc'): (-1, 8),     # R6 #05 mirror: 8 f on ones, lands -1 f
 ('prop_show', 'flick'): (0, 3),    # R6 #25 sword: 3 f arc, vertical 0 f
 ('prop_show', 'thrust'): (0, 24),  # R6 #12 emails: 24 f eased approach, fills the frame 0 f
 ('tool_stroke', 'long'): (21, 22), # T-C #02 roller: stroke starts -1 f before the verb, ~22 f
 ('catch', 'passive'): (5, 5),      # K2 #23 up: bonk on the head +5 f
 ('catch', 'net'): (5, 1),          # K3 #08 frog: scoop +5 f after the noun
}
def _phases(cls, style, key, start):
    """Secondary frames the docs give for the new classes (G153/G159)."""
    if cls == 'prop_show': return dict(glint=(key + 1, key + 2), body_move=(style is not None))
    if cls == 'sneak' and style in (None, 'medium'): return dict(o_eyes=key - 12, look_away=key - 9, sweat=key - 9, inbetween=key - 1, stop=key + 18, bend=(key + 19, key + 23))
    if cls == 'catch' and style in (None, 'reflex'): return dict(tumble=key - 14, o_eyes=key - 13, hand_pop=key - 5, look_down=key + 1)
    if cls == 'airborne' and style in (None, 'thrown'): return dict(launch=start, apex=(start + 6, start + 9), land=key, flail=(key, key + 2))
    if cls == 'tool_stroke' and style != 'long': return dict(raise_=(start, start + 3), impact=key, flash=(key, key + 2), fx=(key, key + 9))
    if cls == 'tool_rotary': return dict(turn_period=(8, 9), head_sway_period=18)
    if cls == 'sit': return dict(legs_late=1)
    return {}
def plan(words, actions, fps=30, phrase_end=None, camera=True):
    """G166: each event also carries ev['cam'] (camplan.cam_event: a Rick move for 634/G162-default classes, else drift/hold)."""
    out = []
    for a in actions:
        off, n, lead, hold, note = T[a['cls']]
        style = a.get('style')
        if (a['cls'], style) in VAR: off, n = VAR[(a['cls'], style)]
        ta = _find(words, a['anchor'], a.get('after', -1)); fa = round(ta * fps)
        key = fa + off
        start = key - n if a['cls'] != 'throw' else key - a.get('flight', 2) - 1
        if a['cls'] == 'airborne' and a.get('launch'):   # thrown: launch +2 f after the subject noun; swing: 0 f on the verb
            start = round(_find(words, a['launch'], a.get('after', -1)) * fps) + (0 if style == 'swing' else 2)
        if a['cls'] == 'tool_rotary' and a.get('cut') is not None: start = round(a['cut'] * fps)   # cycling from the cut
        ev = dict(cls=a['cls'], anchor=a['anchor'], anchor_f=fa, key=key, start=start, face=key - lead - (0 if a['cls'] != 'take' else off),
                  release=(key - a.get('flight', 2)) if a['cls'] == 'throw' else None, hold=hold, notes=note)
        if style: ev['style'] = style
        ph = _phases(a['cls'], style, key, start)
        if ph: ev['phases'] = ph
        if a.get('cut') is not None and fa - round(a['cut'] * fps) <= PREPOSE and a['cls'] in ('point', 'gesture', 'effort', 'offer', 'take'):
            ev.update(key=round(a['cut'] * fps), start=round(a['cut'] * fps), accent=fa, notes='PRE-POSED at the cut (G93); anchor gets a face/FX accent. ' + note)
        if a.get('verb'):
            ev['powerup'] = round(_find(words, a['verb'], a.get('after', -1)) * fps)   # face/FX on the verb word (G91 #07)
        if camera:
            import camplan
            ev['cam'] = camplan.cam_event(a['cls'], style, fa, ev['key'], a, words, fps)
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
# ---- G166 (IN-SAMPLE: every row below is a clip the class anchors were read from; traced = doc offset applied to the json3 onset)
G166 = [  # (vid, t0, t1, action, traced key frame, label)
 ('02', 49.0, 50.2, dict(cls='sit', anchor='open'), 1494, 'R1 #02 seated lands 0..-1 f on open'),
 ('13', 56.0, 57.2, dict(cls='sit', anchor='buy', style='flop'), 1700, 'R1 #13 flop lands -2 f before buy'),
 ('24', 19.0, 20.2, dict(cls='sit', anchor='and'), 588, 'R1 #24 lawn chair -3 f before the next word'),
 ('02', 48.0, 49.0, dict(cls='stand', anchor="he's"), 1454, 'R2 #02 standing +4 f'),
 ('13', 17.0, 18.0, dict(cls='stand', anchor='goes,', style='calm'), 531, 'R2 #13 calm rise upright +9 f'),
 ('09', 7.2, 8.2, dict(cls='airborne', anchor='fired', launch='guy'), 236, 'R7 #09 lands +2 f after fired'),
 ('10', 44.0, 45.0, dict(cls='airborne', anchor='up,', style='burst'), 1336, 'R8 #10 standing on up'),
 ('10', 44.6, 45.3, dict(cls='airborne', anchor='skip', style='hop'), 1347, 'R8 #10 skip hop 0..+2 f'),
 ('04', 37.2, 38.5, dict(cls='airborne', anchor='board,', style='swing', launch='swing'), 1147, 'R9 #04 rope swing +7 f'),
 ('02', 18.5, 20.3, dict(cls='prop_show', anchor='minutes,'), 592, 'R5 #02 stopwatch fills frame on minutes'),
 ('05', 9.5, 10.6, dict(cls='prop_show', anchor='mirror.', style='arc'), 305, 'R6 #05 mirror raise -1 f'),
 ('12', 24.0, 25.0, dict(cls='prop_show', anchor='emails', style='thrust'), 738, 'R6 #12 phone thrust 0 f'),
 ('25', 33.0, 33.8, dict(cls='prop_show', anchor='sword,', style='flick'), 1002, 'R6 #25 sword vertical 0 f'),
 ('22', 0.0, 2.0, dict(cls='tool_rotary', anchor='holes', cut=0.0), 36, 'T-B #22 push lands on holes'),
 ('17', 38.3, 39.6, dict(cls='tool_stroke', anchor='both'), 1169, 'T-C #17 hammer strike +3 f'),
 ('10', 55.8, 56.9, dict(cls='tool_stroke', anchor='buried'), 1694, 'T-C #10 shovel dump +3 f'),
 ('02', 0.0, 1.2, dict(cls='tool_stroke', anchor='painted', style='long'), 28, 'T-C #02 roller stroke ends f28'),
 ('25', 25.6, 27.4, dict(cls='sneak', anchor='creeps'), 786, 'S1 #25 creep pose on creeps'),
 ('13', 0.0, 1.0, dict(cls='sneak', anchor='snuck'), 12, 'S #13 caught glance -2..0 f'),
 ('25', 18.0, 19.0, dict(cls='sneak', anchor='gate', style='guard'), 558, 'S3 #25 side-eye on gate'),
 ('07', 40.5, 42.0, dict(cls='catch', anchor='it'), 1230, 'K1 #07 phone arrives on it'),
 ('23', 43.3, 44.3, dict(cls='catch', anchor='up.', style='passive'), 1331, 'K2 #23 bonk +5 f'),
 ('08', 39.5, 40.5, dict(cls='catch', anchor='frog', style='net'), 1205, 'K3 #08 net scoop +5 f'),
 ('13', 11.6, 13.0, dict(cls='phone', anchor='sure'), 372, 'G91 #13 phone to ear'),
 ('22', 24.3, 25.0, dict(cls='reach', anchor='reaches'), 744, 'G134 #22 bend lands on reaches'),
 ('25', 26.8, 27.4, dict(cls='reach', anchor='picks'), 810, 'G159 S1 #25 contact on picks'),
]
G166CAM = [  # (cls, style, Rick move start..land vs the key word [f], Rick family, source) - G162 table, G159, G163 (all IN-SAMPLE)
 ('prop_show', None, -25, -1, 'push', 'G163 #02 minutes f567-591'),
 ('tool_rotary', None, -6, 0, 'push', 'G159 #22 holes f30-36'),
 ('phone', None, -5, -1, 'push', 'G162 #244 lottery'), ('phone', None, 6, 18, 'push', 'G162 #179 body'),
 ('phone', 'slow', -17, 12, 'push', 'G162 #347 losing'), ('phone', 'slow', 3, 23, 'push', 'G162 #319 for'),
 ('reach', None, -9, 43, 'push', 'G162 #134 button'), ('reach', None, -3, 29, 'push', 'G162 #468 crime'), ('reach', None, -20, -1, 'push', 'G162 #598 check'),
 ('airborne', 'swing', -13, 32, 'push', 'G162 #98 swing'), ('airborne', None, -29, 2, 'pan/truck', 'G162 #227 fired'), ('airborne', 'hop', 2, 22, 'push', 'G162 #273 skip'),
 ('airborne', None, -18, 35, 'push', 'G162 #433 storm'), ('airborne', None, -28, 4, 'pan/truck', 'G162 #546 slips'),
 ('sneak', None, -10, 27, 'push', 'G162 #341 every'), ('sneak', None, -11, -6, 'push', 'G162 #735 sneaks'), ('sneak', None, 10, 22, 'push', 'G162 #736 sneaks'),
 ('sit', None, -17, 0, 'push', 'G162 #68 canyon'), ('sit', None, 3, 11, 'tilt/crane', 'G162 #108 sits'), ('sit', None, -5, 23, 'pan/truck', 'G162 #298 waits'), ('sit', 'flop', -11, 20, 'pan/truck', 'G162 #383 buy'),
 ('stand', None, 4, 36, 'push', 'G162 #44 he\'s'), ('stand', None, 2, 19, 'pan/truck', 'G162 #54 every'), ('stand', None, -12, 36, 'push', 'G162 #351 goes'),
 ('tool_stroke', None, None, None, 'hold', 'G159 T-C 4/4 static'), ('catch', 'passive', None, None, 'hold', 'G159 #23 static'),
]
if __name__ == '__main__' and 'g166' in sys.argv:
    import camplan as CP
    ok = 0
    for v, t0, t1, a, tf, lab in G166:
        w = load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0], t0, t1); e = plan(w, [a])[0]; d = e['key'] - tf; ok += abs(d) <= 3
        c = e['cam']; cs = f"{c['type']} {c.get('start_f')}..{c.get('land_f')} {c.get('shape', '')}" if c['type'] not in ('drift', 'hold') else c['type']
        print(f"#{v} {lab:42s} {a['cls']:11s} key f{e['key']} traced f{tf} diff {d:+d} | cam {cs}")
    print(f'G166 body keys: {ok}/{len(G166)} within +-3 f (IN-SAMPLE)')
    fam = st = ln = 0
    for cls, style, m0, m1, rf, lab in G166CAM:
        e = CP.cam_event(cls, style, 0, T[cls][0] if (cls, style) not in VAR else VAR[(cls, style)][0], {})
        if e['type'] in ('drift', 'hold'):
            hit = e['type'] == rf; fam += hit; st += hit; ln += hit
            print(f'{lab:24s} planner {e["type"]:6s} Rick {rf:10s} {"OK" if hit else "X"}'); continue
        f_ok = rf == e['type'] or (e['type'] == 'follow' and rf in ('push', 'pan/truck')); s_ok = abs(e['start_f'] - m0) <= 3; l_ok = abs(e['land_f'] - m1) <= 3
        fam += f_ok; st += s_ok; ln += l_ok
        print(f'{lab:24s} planner {e["type"]:6s} {e["start_f"]:+d}..{e["land_f"]:+d}  Rick {rf:10s} {m0:+d}..{m1:+d}  family {"OK" if f_ok else "X"} start {"OK" if s_ok else "X"} land {"OK" if l_ok else "X"}')
    n = len(G166CAM); print(f'G166 camera (IN-SAMPLE, windows fitted on these rows): family {fam}/{n}, start +-3 f {st}/{n}, land +-3 f {ln}/{n}')
    sys.exit()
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

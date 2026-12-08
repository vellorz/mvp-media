"""G101 class picker: script/shot facts -> planner class + anchor rule (ordered decision table).
Facts a builder knows from the shot plan (Rick's choices inferred from G93+G100, 12 cases, IN-SAMPLE).
f = dict(verb, obj_phrase=[words], held=bool (prop already in hand at the cut), on_screen=bool (object visible at the cut),
         mass=bool (stream/plural mass: bills, sparks, water), self_body=bool (object is the actor's own body part/detail),
         cut_gap=frames from shot start to the anchor word, receiver=bool, stress=sentence stress word, tool_in_use=bool: a held tool acts on the object)
G166 facts: to_lens=bool (prop shown/presented to the lens; lift='arc'|'flick'|'thrust' if it is raised in shot, else pre-posed),
         tool='drill'|'roller'|... (tool noun: rotary / single-stroke / reciprocating), result=the result/posture word,
         airborne=bool (the body flies: thrown, launched, swing, burst up), phone=bool (a narrated phone), wide=bool (sneak seen wide),
         place=place noun (sneak past a guard), style=explicit verbplan style.
pick_action(f) -> verbplan action dict(cls, anchor, style) for the G166 classes (pick() keeps its 3-tuple).
G102: the facts matter more than the table; cut_gap and on_screen (incl. the RECEIVER) must come from the shot plan.
Returns (cls, anchor_word, why)."""
SEND = {'throw', 'toss', 'flick', 'fling', 'chuck', 'hurl'}
TAKE = {'grab', 'take', 'snatch', 'seize', 'pick'}   # G166: catch verbs moved to CATCH
# ---- G166 verb sets (G153 R1-R9, G159, G162, G134)
SIT = {'sit', 'sits', 'sat', 'flop', 'flops', 'flopped', 'plops', 'plopped', 'slumps', 'seated'}
STAND = {'stand', 'stands', 'stood', 'rise', 'rises', 'rose', 'gets', 'jumps'}   # 'gets (up)', 'jumps (up)'
SNEAK = {'sneak', 'sneaks', 'snuck', 'creep', 'creeps', 'crept', 'tiptoe', 'tiptoes', 'sidles'}
CATCH = {'catch', 'catches', 'caught'}
REACH = {'reach', 'reaches', 'reached', 'bend', 'bends', 'bent', 'stoops'}
PHONE = {'call', 'calls', 'called', 'dial', 'dials', 'dialed', 'text', 'texts', 'texted', 'phone', 'phones', 'rings'}
LAUNCH = {'fired', 'thrown', 'launched', 'flung', 'blown', 'knocked', 'swing', 'swings', 'skip', 'skips', 'flies'}
ROTARY_TOOLS = {'drill', 'brace', 'crank', 'ladle', 'spoon', 'stick', 'needles', 'pan', 'whisk', 'grinder'}
STROKE_TOOLS = {'roller', 'hammer', 'shovel', 'axe', 'mallet', 'pickaxe', 'spade'}
RECIP_TOOLS = {'saw', 'hacksaw', 'file', 'rasp', 'plane', 'sandpaper'}
OFFER = {'give', 'open', 'show', 'hand', 'bring', 'offer', 'unwrap'}
POINT = {'point', 'see', 'sees', 'look', 'spot', 'notice'}
PLACE = {'put', 'press', 'place', 'push', 'set', 'insert'}
def first_content(words):
    stop = {'a', 'an', 'the', 'his', 'her', 'your', 'my', 'their', 'that', 'this', 'to', 'at', 'of'}
    for w in words:
        if w.lower().strip('.,!?') not in stop: return w
    return words[-1]
def _norm(w): return w.lower().strip('.,!?"')
def _g166(f, v, ph, noun):
    """G166 classes. Only explicit facts or unambiguous verb sets trigger them, so the G93/G100 table rows are unchanged."""
    res = f.get('result') or noun
    if f.get('phone') or v in PHONE: return 'phone', noun, 'narrated phone: calm timing for the body; camera push to the phone/face (G162 DEFAULT 4/5)'
    if f.get('airborne') or v in LAUNCH: return 'airborne', res, 'airborne body: rigid card, lands +2 f after the result word; camera follows (G153 R7-R9, G162 DEFAULT 5/5)'
    t = _norm(f.get('tool', ''))
    if t in ROTARY_TOOLS: return 'tool_rotary', res, 'rotary tool: cycles from the cut, never stops; push to an ECU landing ON the result noun (G159 T-B, 634)'
    if t in STROKE_TOOLS: return 'tool_stroke', (noun if ph else f['verb']), 'single-stroke tool: ONE impact +3 f after the verb/object word; static camera (G159 T-C)'
    if t in RECIP_TOOLS: return 'tool', noun, 'reciprocating tool: G88 2 strokes x 14 f (G159 T-A)'
    if f.get('to_lens'): return 'prop_show', noun, ('in-shot raise lands ON the noun (G153 R6)' if f.get('lift') else 'pre-posed prop, eased ~22 f push landing ON the prop noun (G153 R5, 634)')
    if v in SIT: return 'sit', res, 'sit/flop: 3-5 f, lands -2 f vs the result word (G153 R1); eased push (634)'
    if v in STAND: return 'stand', f.get('subject') or f['verb'], 'stand: rise starts 0 f on the verb/subject pronoun, standing +4 f (G153 R2); eased push (634)'
    if v in SNEAK: return 'sneak', (f.get('place') or f['verb']), 'sneak: creep pose ON the verb 0 f (G159 S1) / side-eye ON the place noun (S3)'
    if v in CATCH: return 'catch', noun, 'catch = arrival + reaction: the object arrives ON its pronoun/noun 0 f (G159 K1)'
    if v in REACH: return 'reach', f['verb'], 'reach-bend 6 f landing ON the verb (G134 #22); push-in (G162 DEFAULT 3/4)'
    return None
def pick_action(f):
    """Facts -> a verbplan action dict (cls, anchor, style) ready for verbplan.plan()."""
    cls, anchor, why = pick(f); a = dict(cls=cls, anchor=anchor, why=why)
    st = f.get('style')
    if st is None:
        if cls == 'prop_show': st = f.get('lift')
        elif cls == 'sneak': st = 'wide' if f.get('wide') else ('guard' if f.get('place') else None)
        elif cls == 'sit' and _norm(f['verb']) in {'flop', 'flops', 'flopped', 'plops', 'plopped'}: st = 'flop'
        elif cls == 'airborne':
            v = _norm(f['verb']); st = 'swing' if v in {'swing', 'swings'} else ('hop' if v in {'skip', 'skips'} else None)
    if st: a['style'] = st
    if f.get('launch'): a['launch'] = f['launch']
    if f.get('travel') is not None: a['travel'] = f['travel']
    return a
def pick(f):
    v = f['verb'].lower(); ph = f['obj_phrase']; noun = ph[-1] if ph else f['verb']   # G166: verb-only phrases ('he stands')
    if f.get('tool_in_use'): return 'point', first_content(ph), 'held tool used on the object (pen circles, brush, stamp in hand): lands -3 f before the first content word (G111 S12)'
    r = _g166(f, v, ph, noun)
    if r: return r
    if f.get('mass'): return 'shed', noun, 'continuous stream from the cut through the phrase (G100 O9)'
    if not f.get('on_screen', True): return 'reveal', noun, 'camera brings the object in ~1 f before its noun (G100 O11)'
    if f.get('self_body'): return 'present', noun, 'camera push-in presents it; hand stays put (G93 O2)'
    if f.get('cut_gap', 99) <= 30 and v in POINT | OFFER - {'open'} | {'hold'} | PLACE:
        return 'prepose', noun, 'pose arrives with the cut; anchor gets a face accent +1..+5 f, camera pull-back/push (G93 O1, G100 O7, G102 P3-P5)'
    if f.get('held') and v not in SEND | OFFER: return 'glint', noun, 'held prop named: FX on the noun, no body move (G93 O6)'
    if v in SEND: return 'throw', noun, 'prop exits/lands on the stressed word (G89, G93 O3)'
    if v in OFFER and f.get('receiver', True): return 'offer', (ph[-1] if len(ph) == 1 else first_content(ph)), 'on the stressed word of the object phrase (G93 O4, G100 O10)'
    if v in TAKE: return 'take', noun, 'contact on the object noun +0..+9 f (G91, G100 O12)'
    if v in POINT: return 'point', first_content(ph), 'lands -3 f before the FIRST word of the referring phrase (G100 O8)'
    if v in PLACE and noun.lower().strip('.,!?') in {'it', 'them', 'this', 'that'}:
        return 'gesture_verb', f['verb'], 'pronoun object: contact lands -2..-3 f before the VERB (G102 P2)'
    if v in PLACE and f.get('stress'): return 'gesture', f['stress'], 'put-down lands on the sentence stress word (G102 P6 ever)'
    if v in PLACE: return 'gesture', noun, 'put-down/press contact on the end word (G93 O5)'
    return 'gesture', noun, 'default'
CASES = [  # id, facts, Rick's class, Rick's anchor word
 ('O1 #14', dict(verb='point', obj_phrase=['toy', 'guy'], on_screen=True, cut_gap=15), 'prepose', 'guy'),
 ('O2 #23', dict(verb='see', obj_phrase=['your', 'arm,'], on_screen=True, self_body=True), 'present', 'arm,'),
 ('O3 #09', dict(verb='flick', obj_phrase=['so'], on_screen=True, held=True), 'throw', 'so'),
 ('O4 #21', dict(verb='open', obj_phrase=['fat', 'check'], on_screen=True, receiver=True), 'offer', 'fat'),
 ('O5 #11', dict(verb='put', obj_phrase=['wait'], on_screen=True), 'gesture', 'wait'),
 ('O6 #17', dict(verb='hold', obj_phrase=['spear'], on_screen=True, held=True), 'glint', 'spear'),
 ('O7 #02', dict(verb='show', obj_phrase=['stopwatch.'], on_screen=True, held=True, cut_gap=27), 'prepose', 'stopwatch.'),
 ('O8 #03', dict(verb='sees', obj_phrase=['a', 'finger-wide', 'gap'], on_screen=True), 'point', 'finger-wide'),
 ('O9 #05', dict(verb='throw', obj_phrase=['dollar.'], on_screen=True, mass=True), 'shed', 'dollar.'),
 ('O10 #12', dict(verb='open', obj_phrase=['nothing.'], on_screen=True, held=True, receiver=True), 'offer', 'nothing.'),
 ('O11 #22', dict(verb='sharpens', obj_phrase=['swords,'], on_screen=False), 'reveal', 'swords,'),
 ('O12 #04', dict(verb='grab', obj_phrase=['the', 'collar'], on_screen=True), 'take', 'collar'),
]
CASES166 = [  # G166, IN-SAMPLE wiring check: facts written by hand from the doc rows (G153/G159/G162/G134); tests the routing, not Rick's choices
 ('R1 #02 sit', dict(verb='sit', obj_phrase=['the', 'door'], result='open'), 'sit', 'open'),
 ('R1 #13 flop', dict(verb='flops', obj_phrase=['couch'], result='buy'), 'sit', 'buy'),
 ('R2 #02 stand', dict(verb='stands', obj_phrase=[], subject="he's"), 'stand', "he's"),
 ('R5 #02 stopwatch', dict(verb='waits', obj_phrase=['15', 'minutes,'], to_lens=True, held=True), 'prop_show', 'minutes,'),   # the push lands on 'minutes' (G163)
 ('R6 #05 mirror', dict(verb='has', obj_phrase=['a', 'mirror.'], to_lens=True, lift='arc'), 'prop_show', 'mirror.'),
 ('R7 #09 fired', dict(verb='fired', obj_phrase=[], result='fired', airborne=True), 'airborne', 'fired'),
 ('T-B #22 drill', dict(verb='drilled', obj_phrase=['82', 'holes'], tool='drill'), 'tool_rotary', 'holes'),
 ('T-C #17 hammer', dict(verb='made', obj_phrase=['both'], tool='hammer'), 'tool_stroke', 'both'),
 ('S1 #25 creeps', dict(verb='creeps', obj_phrase=['over,']), 'sneak', 'creeps'),
 ('S3 #25 gate', dict(verb='sneaks', obj_phrase=['the', 'gate'], place='gate'), 'sneak', 'gate'),
 ('K1 #07 catch', dict(verb='caught', obj_phrase=['it']), 'catch', 'it'),
 ('#244 phone', dict(verb='calls', obj_phrase=['the', 'lottery.']), 'phone', 'lottery.'),
 ('G134 #22 reach', dict(verb='reaches', obj_phrase=['for', 'it']), 'reach', 'reaches'),
]
if __name__ == '__main__' and 'g166' in __import__('sys').argv:
    ok = 0
    for i, f, c, a in CASES166:
        pc, pa, why = pick(f); hit = pc == c and pa == a; ok += hit
        print(f"{i:18s} pick {pc:11s} '{pa}'  Rick {c:11s} '{a}'  {'OK' if hit else 'X'}  {pick_action(f)}")
    print(f'{ok}/{len(CASES166)} G166 classes (in-sample)'); raise SystemExit
if __name__ == '__main__':
    ok = 0
    for i, f, c, a in CASES:
        pc, pa, why = pick(f); hit = pc == c and pa == a; ok += hit
        print(f"{i:8s} pick {pc:8s} '{pa}'  Rick {c:8s} '{a}'  {'OK' if hit else 'X'}  {why}")
    print(f'{ok}/{len(CASES)} (in-sample)')

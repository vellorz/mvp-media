"""G101 class picker: script/shot facts -> planner class + anchor rule (ordered decision table).
Facts a builder knows from the shot plan (Rick's choices inferred from G93+G100, 12 cases, IN-SAMPLE).
f = dict(verb, obj_phrase=[words], held=bool (prop already in hand at the cut), on_screen=bool (object visible at the cut),
         mass=bool (stream/plural mass: bills, sparks, water), self_body=bool (object is the actor's own body part/detail),
         cut_gap=frames from shot start to the anchor word, receiver=bool, stress=sentence stress word, tool_in_use=bool: a held tool acts on the object)
G102: the facts matter more than the table; cut_gap and on_screen (incl. the RECEIVER) must come from the shot plan.
Returns (cls, anchor_word, why)."""
SEND = {'throw', 'toss', 'flick', 'fling', 'chuck', 'hurl'}
TAKE = {'grab', 'take', 'snatch', 'seize', 'catch', 'pick'}
OFFER = {'give', 'open', 'show', 'hand', 'bring', 'offer', 'unwrap'}
POINT = {'point', 'see', 'sees', 'look', 'spot', 'notice'}
PLACE = {'put', 'press', 'place', 'push', 'set', 'insert'}
def first_content(words):
    stop = {'a', 'an', 'the', 'his', 'her', 'your', 'my', 'their', 'that', 'this', 'to', 'at', 'of'}
    for w in words:
        if w.lower().strip('.,!?') not in stop: return w
    return words[-1]
def pick(f):
    v = f['verb'].lower(); ph = f['obj_phrase']; noun = ph[-1]
    if f.get('tool_in_use'): return 'point', first_content(ph), 'held tool used on the object (pen circles, brush, stamp in hand): lands -3 f before the first content word (G111 S12)'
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
if __name__ == '__main__':
    ok = 0
    for i, f, c, a in CASES:
        pc, pa, why = pick(f); hit = pc == c and pa == a; ok += hit
        print(f"{i:8s} pick {pc:8s} '{pa}'  Rick {c:8s} '{a}'  {'OK' if hit else 'X'}  {why}")
    print(f'{ok}/{len(CASES)} (in-sample)')

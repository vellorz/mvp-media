"""Builds moves.json: the move library mannerplan.py picks from. src 'rick' = seen in his videos (Q15 name, n = times seen in 18 videos);
src 'new' = designed with METHOD.md part 2, 'after' names the Rick moves it borrows from. act = existing narract act, else recipe."""
import json, os
M = {}
def rick(name, n, means, act=None, face='', recipe=None, body=True): M[name] = dict(src='rick', n=n, tags=means.split(), act=act, face=face, recipe=recipe, body=body)
def new(name, verb, means, after, face, recipe, why): M[name] = dict(src='new', act=None, verb=verb, tags=means.split(), after=after.split(), face=face, recipe=recipe, why=why, body=True)
H = lambda to, dx=0, dz=0, **k: dict(to=to, dx=dx, dz=dz, **k)
# --- Rick's own (what triggers them, read from the 263 triggers in Q15) ---
rick('head_tilt', 26, 'listen notice amused doubt', 'head_tilt', 'eyes to the thing')
rick('lean_in', 26, 'inspect effort secret threat curious', 'lean_in', 'narrow eyes')
rick('hand_lift', 15, 'greet evidence call dismiss', 'hand_lift', 'mouth opens')
rick('grin', 13, 'savor joke win pretend', face='grin', body=False)
rick('blink_burst', 12, 'takes_in hesitate composes', face='2 blinks, 16 f apart', body=False)
rick('eyes_widen', 12, 'notice shock realise', face='round eyes', body=False)
rick('present_prop', 11, 'evidence reveal boast', recipe=dict(parts=dict(hand_a=H('out', -.25, .15), torso=dict(tilt=-4))), face='eyes to viewer')
rick('jaw_drop', 10, 'shock payout alarm', face='jaw_drop', body=False)
rick('sweat_drop', 10, 'worry dread', face='sweat', body=False)
rick('arms_up', 9, 'win boast alarm', 'arms_up', 'open mouth')
rick('recoil', 9, 'shock impact', 'recoil', 'squeezed eyes, then round')
rick('slump', 9, 'defeat tired', 'slump', 'half lids, mouth down')
rick('hand_on_hip', 7, 'proud stubborn doubt', 'hand_on_hip', 'one brow up')
rick('laugh_bob', 6, 'joke mock', 'laugh_bob', 'laugh_squeeze')
rick('palm_up', 6, 'explain price dismiss', 'palm_up', 'brows up')
rick('shrug', 5, 'admit unknown empty', 'shrug', 'flat mouth')
rick('startle', 4, 'shock wake', 'startle', 'round eyes')
rick('grimace', 4, 'effort refuse', face='grimace', body=False)
rick('nod', 3, 'agree tired settle', 'nod', 'lids lower')
rick('deadpan', 3, 'cost blow verdict', face='flat stare', body=False)
rick('temple_press', 3, 'pain think', recipe=dict(parts=dict(hand_a=H('temple'), head=dict(tilt=9))), face='squeezed eyes')
rick('belly_laugh', 2, 'mock joke', 'belly_laugh', 'laugh_squeeze held')
rick('side_eye', 2, 'suspect check', face='side look', body=False)
rick('facepalm', 1, 'defeat blow', recipe=dict(parts=dict(hand_a=H('brow'), head=dict(tilt=8, dz=-.06, delay=2))), face='eyes shut')
rick('head_scratch', 1, 'unknown think', recipe=dict(parts=dict(hand_a=H('temple', .05, .1, beat=dict(n=3, period=5, depth=.6)), head=dict(tilt=8))), face='one brow up')
rick('hand_to_mouth', 1, 'eat shock', recipe=dict(parts=dict(hand_a=H('mouth'), head=dict(tilt=5, dz=-.03))), face='cheeks full')
FACE = dict(knock='hopeful, eyes up', puff='proud grin', perk='round eyes, then grin', sneak='side look', heave='gritted teeth', tiptoe='tongue out, eyes up', headshake='eyes shut, mouth down', point='one brow up, sneer')
for k, me in dict(knock='arrive', puff='proud boast', perk='idea hope', sneak='secret hide', heave='effort force', tiptoe='reach small', headshake='refuse', point='accuse direct').items():
    M[k] = dict(src='ours', tags=me.split(), act=k, body=True, face=FACE[k])
# --- designed for the Lisbon script (METHOD.md part 2) ---
new('pillow_hands', 'miss the bed', 'loss_of_bed sleep tired', 'temple_press slump head_tilt', 'eyes shut, then sad',
    dict(parts=dict(hand_a=H('cheek'), hand_b=H('cheek', -.75, -.06, delay=1), head=dict(tilt=-20, delay=2), torso=dict(tilt=-4, delay=2)), attack=6, release=2),
    'Both hands become a pillow under the cheek, then drop: he has no bed.')
new('empty_belly', 'feel the hunger', 'hunger empty', 'belly_laugh slump', 'eyes look down, mouth wobbles',
    dict(parts=dict(hand_a=H('belly', beat=dict(n=2, period=7, depth=.35), dz=.12), head=dict(tilt=6, dz=-.05, delay=2), torso=dict(dz=-.05)), attack=5, release=6),
    'One hand circles the belly twice while the head sinks.')
new('tap_the_head', 'keep it in here', 'idea secret proud', 'temple_press grin', 'smug grin, eyes to viewer',
    dict(parts=dict(hand_a=H('temple', .12, beat=dict(n=2, period=6, depth=.0), dz=.05), head=dict(tilt=-7, delay=1)), attack=5, release=5),
    'The free hand taps the temple: the recipe is in his head.')
new('zip_it', 'guard the secret', 'secret guard', 'hand_to_mouth side_eye', 'side look, mouth small',
    dict(phases=[dict(at=0, parts=dict(hand_a=H('mouth', -.12), head=dict(tilt=6), torso=dict(tilt=5))), dict(at=9, parts=dict(hand_a=H('mouth', .22), head=dict(tilt=-6), torso=dict(tilt=5)))], attack=4, release=4),
    'The hand draws a zip across the mouth while the eyes check the room.')
new('swallowed_laugh', 'choke the laugh back', 'comeuppance never_again', 'laugh_bob hand_to_mouth deadpan', 'laugh starts, then flat stare',
    dict(phases=[dict(at=0, parts=dict(head=dict(tilt=-12, dz=.05), torso=dict(tilt=-6, dz=.04))), dict(at=6, parts=dict(hand_a=H('mouth'), head=dict(tilt=3, dz=-.03), torso=dict(dz=-.02)))], attack=3, release=8),
    'He starts the same belly laugh as before, catches himself, claps a hand over his mouth and goes flat. Pays off the first laugh.')
new('squint_and_pinch', 'judge the tart', 'inspect verdict', 'lean_in deadpan', 'one eye shut, then flat',
    dict(phases=[dict(at=0, parts=dict(torso=dict(tilt=12), head=dict(tilt=8), hand_a=H('chin'))), dict(at=12, parts=dict(torso=dict(tilt=-3), head=dict(tilt=0), hand_a=H('chest', .3, -.1)))], attack=5, release=6),
    'Leans in like an expert, hand on chin, then straightens for the one-word verdict.')
# the drawing(s) facekey.py shows for each move, from track C's kit ("a>b": b for the last 40 %). "" = the face pass already does it
CARDS = dict(head_tilt='look_up', lean_in='squint', hand_lift='open_smile', grin='grin', eyes_widen='surprise', present_prop='eager', jaw_drop='shock',
  sweat_drop='dot_sweat', arms_up='beam_open', recoil='wince>shock', slump='sigh', hand_on_hip='skeptical', laugh_bob='laugh_squeeze', palm_up='innocent',
  shrug='hmm_curly', startle='startle', grimace='angry_teeth', nod='determined', deadpan='deadpan', temple_press='closed_annoyed',
  belly_laugh='laugh_squeeze', side_eye='side_eye', facepalm='closed_annoyed', head_scratch='skeptical', knock='eager', puff='proud', perk='surprise>grin',
  sneak='side_eye', heave='angry_teeth', tiptoe='look_up', headshake='closed_annoyed', point='smug', pillow_hands='asleep>sad_tilt', empty_belly='look_down>sad_tilt',
  tap_the_head='smug_grin', zip_it='side_eye', swallowed_laugh='laugh>deadpan', squint_and_pinch='squint>deadpan')
for k, v in CARDS.items(): M[k]['cards'] = v
json.dump(M, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'moves.json'), 'w'), indent=1); print(len(M), 'moves')

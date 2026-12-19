"""sfxsync: place Rick-style SFX on generated-clip actions and write them into a rickmix plan.

usage: sfxsync.py edl.json plan_in.json plan_out.json [--video assembled.mp4 --auto-pops]

edl.json = {"fps": 30, "clips": [
   {"id": "S04a", "t0": 5.90,            # where the clip starts on the VO timeline (s)
    "speed": 1.5,                       # playback speed-up applied to the generated clip
    "actions": [{"t": 1.20, "kind": "contact", "what": "books"},   # t = seconds INSIDE the generated clip (before speed-up)
                {"t": 2.10, "kind": "face_swap"}]} ...]}
kinds -> sound class (Rick T122/G149: thuds + clicks on the action frame, 0 f offset, ~no SFX on plain cuts):
  contact/put_down/drop/fall/impact -> impact_thud (or paper_book if "what" is paper/book/letter/page)
  face_swap/pop_in/press/sign_pop/click -> pop_click
  page/paper/tear/write -> paper_book
  step -> footstep ; door -> door ; coin/cash -> coin_cash ; crowd/cheer -> crowd ; whoosh/whip/throw -> whoosh
--auto-pops: also add a click on every local 'pop' event found in the assembled video (events.py), unless an
  EDL action already sits within 4 frames of it. Plain cuts never get a sound.
"""
import sys, json, random, os, subprocess
KIND = {'contact': 'impact_thud', 'put_down': 'impact_thud', 'drop': 'impact_thud', 'fall': 'impact_thud',
        'impact': 'impact_thud', 'face_swap': 'pop_click', 'pop_in': 'pop_click', 'press': 'pop_click',
        'sign_pop': 'pop_click', 'click': 'pop_click', 'page': 'paper_book', 'paper': 'paper_book',
        'tear': 'paper_book', 'write': 'paper_book', 'step': 'footstep', 'door': 'door', 'coin': 'coin_cash',
        'cash': 'coin_cash', 'crowd': 'crowd', 'cheer': 'crowd', 'whoosh': 'whoosh', 'whip': 'whoosh', 'throw': 'whoosh'}
PAPER = ('paper', 'book', 'letter', 'page', 'list', 'journal', 'card', 'envelope', 'wrap')
GAIN = {'impact_thud': 0, 'pop_click': -2, 'paper_book': 0, 'footstep': -4, 'door': -1, 'coin_cash': -2,
        'crowd': -6, 'whoosh': -4}
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.environ.get('SFX_KIT', os.path.join(HERE, '..', 'checkpoint', 'sfx_kit'))

def pick(cat, rng, used, hint=''):
    d = os.path.join(KIT, cat)
    fs = sorted(f for f in os.listdir(d) if f.endswith('.wav'))
    h = [f for f in fs if any(w in f.lower() for w in hint.lower().split() if len(w) > 3)]
    fs = h or fs
    fresh = [f for f in fs if f not in used] or fs
    f = rng.choice(fresh); used.add(f); return os.path.join(d, f)

def main():
    a = sys.argv[1:]
    edl, pin, pout = json.load(open(a[0])), json.load(open(a[1])), a[2]
    rng = random.Random(edl.get('seed', 7)); used = set(); fps = edl.get('fps', 30); out = []
    for c in edl['clips']:
        for ac in c.get('actions', []):
            cat = KIND.get(ac['kind'], 'pop_click')
            if cat == 'impact_thud' and any(w in ac.get('what', '').lower() for w in PAPER): cat = 'paper_book'
            t = c['t0'] + ac['t'] / c.get('speed', 1.0)          # 0 f offset: sound starts on the action frame
            out.append(dict(t=round(t, 3), file=(os.path.join(KIT, ac['file']) if ac.get('file') else pick(cat, rng, used, ac.get('what', '').replace('books','book'))), gain_db=GAIN[cat] + ac.get('gain_db', 0),
                            pan=round(rng.uniform(-0.3, 0.3), 2), max_len=ac.get('max_len', 1.6), src=c['id'] + ':' + ac['kind']))
    if '--auto-pops' in a and '--video' in a:
        v = a[a.index('--video') + 1]; ev = '/tmp/_sfxsync_ev.json'
        subprocess.run([sys.executable, os.path.join(HERE, 'events.py'), v, ev, str(edl.get('video_t0', 0.0))], check=True)
        for e in json.load(open(ev))['events']:
            if e['kind'] == 'pop' and all(abs(e['t'] - o['t']) > 4 / fps for o in out):
                out.append(dict(t=e['t'], file=pick('pop_click', rng, used), gain_db=-3, pan=0.0, max_len=0.6, src='auto_pop'))
    out.sort(key=lambda x: x['t'])
    pin['sfx'] = out
    json.dump(pin, open(pout, 'w'), indent=1)
    print(len(out), 'sfx placed;', sum(o['src'] == 'auto_pop' for o in out), 'auto pops')

if __name__ == '__main__':
    main()

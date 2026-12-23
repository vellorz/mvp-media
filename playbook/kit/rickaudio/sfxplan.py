"""sfxplan: contacts -> contact-synced SFX EDL + one ElevenLabs prompt per distinct object (rule 703).
usage: sfxplan.py OUT_DIR contacts.json [contacts_motion.json ...] [--cuts cuts.json]
Every sounded contact gets one SFX starting ON its contact frame (0 f offset; Rick T122 median 0 f).
Plain cuts get nothing (Rick T122: 3-6 % of SFX on cuts). Density target 18-30 per minute (BUILD_ORDER item 11);
if over 30/min, footsteps are thinned first (first + last step of each walk kept)."""
import sys, json, os, re
GROUP = {'step': 'foley', 'put_down': 'thud', 'grab': 'foley', 'release': 'foley', 'press': 'click', 'face_swap': 'click',
         'pop_in': 'click', 'paper': 'foley', 'page': 'foley', 'tear': 'foley', 'door': 'thud', 'impact': 'thud',
         'drop': 'thud', 'contact': 'thud', 'whoosh': 'whoosh', 'crowd': 'foley', 'click': 'click', 'unroll': 'foley',
         'pour': 'foley', 'knock': 'thud', 'slide': 'foley'}
GAIN = {'thud': 0, 'click': -2, 'foley': -1, 'whoosh': -4}   # A1 proxy says clicks +1.8 MAD loud, +2.7 MAD long; -5 dB / 100 ms cap made sfxdist clicks worse (7.62 -> 8.18), so held until stems decide
STEP_DB = -8.0   # INFERRED from Q6 + T122 (2026-12-20): 0 footsteps among 103 detected Rick SFX on 14 videos; Rick sounds 0-7 visible contacts/min.
                 # Steps stay as quiet texture (first + last of each walk only), never as prominent hits.
SURF = {'wood': 'wooden', 'stone': 'stone', 'metal': 'metal', 'grass': 'grass', 'cloth': 'cloth', 'paper': 'paper', 'none': '', '': ''}
def prompt(e):
    k, w, s = e['kind'], e.get('what', ''), SURF.get(e.get('surface', ''), e.get('surface', ''))
    on = f' on a {s} surface' if s else ''
    P = {
     'step': f'Single cartoon footstep{" on " + s + " floor" if s else ""}, soft heel then toe, short and dry, no reverb',
     'put_down': f'{w} set down firmly{on}, one solid short thud, dry close foley',
     'drop': f'{w} dropped{on}, one heavy bouncy thud, slightly exaggerated cartoon weight, dry',
     'impact': f'{w} hits{on}, one punchy cartoon impact thud, dry, no reverb',
     'contact': f'{w} bumps{on}, one short soft thud, dry close foley',
     'knock': f'Knuckles knock on {w or "a wooden door"}, two quick dry knocks',
     'door': f'{w or "Wooden door"} opens and shuts with a short dry clunk',
     'grab': f'Hand grabs {w}, quick firm grip rustle, short and dry',
     'release': f'{w} let go, small light tap and rustle, short and dry',
     'press': f'Press on {w}, one crisp short mechanical click-thump, dry',
     'click': f'One crisp short wooden click, dry, cartoon',
     'face_swap': 'One tiny soft cartoon pop click, very short, dry, subtle',
     'pop_in': 'One short soft cartoon pop, dry, playful',
     'paper': f'{w or "Sheet of paper"} handled, quick crisp paper rustle, short, dry',
     'page': 'One book page flipped quickly, crisp paper flick, dry',
     'tear': f'{w or "Paper"} torn quickly, short crisp rip, dry',
     'unroll': f'{w or "Paper poster"} unrolled quickly and snapped flat, crisp paper whoosh then flap, dry',
     'slide': f'{w} slides{on}, short dry scrape',
     'pour': f'{w} poured, short liquid pour, dry',
     'whoosh': 'Short soft cartoon cloth swish, quick, airy, not loud',
     'crowd': 'Small crowd gasps briefly, short, dry'}
    return P.get(k, f'{w} {k}{on}, one short dry cartoon foley hit')
GENERIC = {'step', 'face_swap', 'pop_in', 'page', 'paper', 'click', 'whoosh', 'grab', 'release', 'tear', 'crowd', 'knock'}
SURF_KINDS = {'step', 'put_down', 'impact', 'drop', 'contact', 'slide'}
def key(e):
    """Generic kinds share one reusable bank key across videos (e.g. step_wood, face_swap); object-specific kinds
    (an unusual prop) get kind_<noun>[_surface] so the prompt names the object. Keep it short: the bank is reused."""
    k = e['kind']; s = e.get('surface', '') if e.get('surface', '') not in ('', 'none') else ''
    if e.get('bank_key'): return e['bank_key']
    if k in GENERIC: return k + ('_' + s if k == 'step' and s else '')
    noun = re.sub(r'[^a-z ]+', ' ', e.get('what', '').lower()).split()
    noun = noun[-1] if noun else ''
    if k in SURF_KINDS and noun in ('', 'crate', 'box', 'thing', 'object'): return f'{k}_{s or "wood"}'
    return re.sub(r'[^a-z0-9]+', '_', f'{k}_{noun}_{s}').strip('_')
def main():
    a = sys.argv[1:]; out = a[0]; cuts = []
    if '--cuts' in a: i = a.index('--cuts'); cuts = json.load(open(a[i + 1])).get('cuts', []); a = a[:i] + a[i + 2:]
    ev, fps = [], 30
    for p in a[1:]:
        if not os.path.exists(p): print('missing (skipped):', p); continue
        J = json.load(open(p))
        if isinstance(J, list): J = dict(fps=30, events=J)   # bare list accepted
        fps = J.get('fps', 30)
        for e in J['events']: e = dict(e); e['src'] = os.path.basename(p); ev.append(e)
    ev.sort(key=lambda e: e['f']); merged = []
    for e in ev:   # dedupe the same contact reported by two tracks (within 2 f, same char + kind)
        if any(abs(e['f'] - m['f']) <= 2 and e['kind'] == m['kind'] and e.get('char') == m.get('char') for m in merged): continue
        if e.get('silent'): continue
        merged.append(e)
    dur_min = (max(e['f'] for e in merged) / fps + 3) / 60 if merged else 1
    def rate(): return len(merged) / dur_min
    first = True
    while first or rate() > 30:   # thin footsteps (always once: Rick sounds no inner steps): keep first+last of each run, drop every other inner step; repeat until <= 30/min or nothing left to drop
        steps = sorted((e for e in merged if e['kind'] == 'step'), key=lambda e: (str(e.get('char')), e['f'])); runs, cur = [], []   # runs per character (walkers interleave)
        for s in steps:
            if cur and (s['f'] - cur[-1]['f'] > 30 or s.get('char') != cur[-1].get('char')): runs.append(cur); cur = []
            cur.append(s)
        if cur: runs.append(cur)
        drop = set()
        for r in runs:
            for j, s in enumerate(r[1:-1], 1):
                if first or j % 2 == 1: drop.add(id(s))
        first = False
        if not drop: break
        merged = [e for e in merged if id(e) not in drop]
    edl, prompts = [], {}
    for e in merged:
        g = GROUP.get(e['kind'], 'foley'); k = key(e); prompts.setdefault(k, dict(prompt=prompt(e), group=g, n=0)); prompts[k]['n'] += 1
        edl.append(dict(frame=int(e['f']), t=round(e['f'] / fps, 4), kind=e['kind'], group=g, what=e.get('what', ''), key=k,
                        pan=float(e.get('pan', 0.0)), surface=e.get('surface', ''), gain_db=GAIN[g] + (STEP_DB if e['kind'] == 'step' else 0) + float(e.get('gain_db', 0)), shot=e.get('shot', ''),
                        char=e.get('char', ''), src=e['src'], hero=bool(e.get('hero', False)),
                        **{k: float(e[k]) for k in ('vo_margin_db', 'boost_db') if k in e}))   # per-hit overrides (owner Dec 21: knocks heard at VO level)
    on_cut = [x for x in edl if any(abs(x['frame'] - c) <= 1 for c in cuts)]
    os.makedirs(out, exist_ok=True)
    json.dump(dict(fps=fps, events=edl, cuts=cuts, per_min=round(rate(), 1)), open(os.path.join(out, 'sfx_edl.json'), 'w'), indent=1)
    json.dump(prompts, open(os.path.join(out, 'sfx_prompts.json'), 'w'), indent=1)
    print(f'{len(edl)} SFX, {rate():.1f}/min (target 18-30), {len(prompts)} distinct prompts, {len(on_cut)} on cut frames (must be real contacts)')
if __name__ == '__main__': main()

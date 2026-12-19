#!/usr/bin/env python3
"""Loop-4 inventory builder (definitions v6, sections 1, 2, 5, 6).

Reads the first-measurer data (merged.json = union of data_f*.json, checked) and frame logs
in new-analysis-2/<video>/, maps every logged action to the fixed v6 action vocabulary
(plus named 'other' actions), adds manner tags, maps every logged asset to an asset type and
behaviour, and writes inventory.json + inventory.csv + occurrences csv files.

Usage: python3 build_inventory.py <new-analysis-2 dir> <out dir>
"""
import json, re, sys, os, csv, glob, collections

VIDEOS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw',
          '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
VOCAB = ['walk', 'run', 'sneak', 'stumble', 'turn',
         'push', 'pull', 'carry', 'hold', 'lift', 'drop', 'throw', 'catch',
         'point', 'wave', 'sit', 'stand', 'fall', 'recoil', 'react', 'talk', 'emote']
VOCAB_GROUP = {**{k: 'locomotion' for k in VOCAB[:5]}, **{k: 'object handling' for k in VOCAB[5:13]},
               **{k: 'body' for k in VOCAB[13:]}}

HELD_OBJ = r'sword|pot\b|bills|board|hammer|newspaper|paper|mug|cup|phone|shovel|torch|lantern|cane|sign|can\b|seed|goblet|sandwich|axe|mallet'

# ---- action mapping: ordered rules. Each returns (label, rule_id). label = vocab word or 'other: <name>'
def map_action(cls, note):
    c = cls.lower().strip(); n = (note or '').lower()
    # direct vocabulary classes (log class == v6 word or trivial synonym)
    if c.startswith('walk'): return 'walk', 'R01 class walk'
    if c == 'run': return 'run', 'R02 class run'
    if c == 'stumble': return 'stumble', 'R03 class stumble'
    if c == 'turn': return 'turn', 'R04 class turn'
    if c == 'push':
        if re.search(r'hands .* to ', n): return 'other: hand over', 'R05b push note "hands X to" = hand-over'
        return 'push', 'R05 class push'
    if c.startswith('pull'): return 'pull', 'R06 class pull'
    if c == 'carry': return 'carry', 'R07 class carry'
    if c == 'hold':
        if re.search(HELD_OBJ, n): return 'hold', 'R08 class hold + held object named in note'
        return 'other: pose hold', 'R08b class hold, no object in note = body pose hold'
    if c == 'lift': return 'lift', 'R09 class lift'
    if c == 'drop':
        if re.search(r'slips|released ~|papers fall', n): return 'drop', 'R10 class drop + object released'
        return 'other: lower', 'R10b class drop but note = lowering arm/object, nothing released'
    if c == 'throw': return 'throw', 'R11 class throw'
    if c == 'catch': return 'catch', 'R12 class catch'
    if c.startswith('point'): return 'point', 'R13 class point'
    if c == 'wave': return 'wave', 'R14 class wave'
    if c == 'sit': return 'sit', 'R15 class sit'
    if c == 'stand-up': return 'stand', 'R16 class stand-up'
    if c == 'fall': return 'fall', 'R17 class fall'
    if c == 'recoil': return 'recoil', 'R18 class recoil'
    if c.startswith('react'): return 'react', 'R19 class react (body)'
    if c.startswith('talk-gesture'): return 'talk', 'R20 class talk-gesture = talk + gesture manner'
    if c.startswith('emote'): return 'emote', 'R21 class emote (arms)'
    # logged classes outside v6 vocabulary -> named other actions
    if c.startswith('reach/grab'):
        if 'hands over' in c: return 'other: hand over', 'R22b reach/grab hands over'
        return 'other: reach/grab', 'R22 class reach/grab'
    if c.startswith('jump'): return 'other: jump', 'R23 class jump'
    if c == 'ride': return 'other: ride', 'R24 class ride'
    if c == 'climb': return 'other: climb', 'R25 class climb'
    if c.startswith('strike/hit'): return 'other: strike/hit', 'R26 class strike/hit'
    if c.startswith('nod/shake'): return 'other: nod/shake head', 'R27 class nod/shake'
    if c.startswith('write'): return 'other: write', 'R28 class write/draw'
    # class 'other ...': name from class text + note
    t = c + ' ' + n
    rules = [
        (r'climb out of car|exits cab', 'other: climb', 'R30 exit vehicle = climb'),
        (r'walks out', 'walk', 'R31 other + note "walks out"'),
        (r'lie down', 'other: lie down', 'R32'),
        (r'hand torch over', 'other: hand over', 'R33'),
        (r'set down', 'other: set down', 'R34'),
        (r'saw\b|hacksaw|drill|crank|sharpen|nail gun', 'other: use tool (saw/drill/crank)', 'R35'),
        (r'dig/scoop', 'other: dig', 'R36'),
        (r'duck', 'other: duck (drop out of view)', 'R37'),
        (r'pop up|pop-in|appear|enter from|arrival|lean-in / head pop', 'other: pop in / enter', 'R38'),
        (r'exits frame|exits left|yanked', 'other: exit (glide / yanked)', 'R39'),
        (r'lean|peer|peek', 'other: lean', 'R40'),
        (r'lower|arm down|arm retract|arm exit|withdraw arm|arm shift', 'other: lower', 'R41'),
        (r'steer', 'other: steer', 'R42'),
        (r'rock', 'other: rock (chair)', 'R43'),
        (r'twirl|cane snap', 'other: twirl / re-pose prop', 'R44'),
        (r'straighten', 'stand', 'R45 straighten (lean->upright) = stand'),
        (r'sway|wobble|wiggle', 'other: idle sway', 'R46'),
        (r'akimbo|fist to belt|knee lift|re-stage|head tilt', 'other: pose change', 'R47'),
        (r'show ', 'other: show object', 'R48'),
        (r'open gift', 'other: open', 'R49'),
        (r'pour', 'other: pour', 'R50'),
        (r'blow on', 'other: blow', 'R51'),
        (r'float', 'other: float', 'R52'),
        (r'ring bell', 'other: ring bell', 'R53'),
        (r'doze', 'other: doze', 'R54'),
        (r'vibrat', 'other: vibrate', 'R55'),
        (r'dragged', 'other: dragged', 'R56'),
        (r'feet up|leg kick', 'other: leg swing', 'R57'),
        (r'wipe brow', 'other: wipe brow', 'R58'),
        (r'plant', 'other: crouch / place', 'R59'),
        (r'pull nightcap', 'pull', 'R60 pull nightcap = pull'),
    ]
    for rx, lab, rid in rules:
        if re.search(rx, t):
            return lab, rid
    return 'other: unnamed', 'R99 no rule'

ASSET_BEHAVIOUR = {
    'fall': 'falls', 'bounce': 'bounces', 'rigid rotate': 'rotates', 'roll': 'rolls (rotates)',
    'scale pop': 'scale pops', 'float/bob': 'drifts / bobs', 'stream/flow': 'flows',
    'particle burst': 'bursts (particles)', 'rigid translate': 'slides (rigid translate)',
    'loop cycle': 'loops', 'drive/ride': 'drives', 'swing': 'sways / swings',
    'cloth flap': 'flaps (sways)', 'wobble/spring': 'wobbles / springs', 'crowd cycle': 'crowd loop',
    'shatter': 'shatters',
}
def asset_behaviour(cls):
    c = cls.lower()
    if c in ASSET_BEHAVIOUR: return ASSET_BEHAVIOUR[c]
    if re.search(r'light|relight|grade|colour|glow|emissive|flash|switch', c): return 'light / colour change'
    if re.search(r'pops in|appears|reveal|fade|grows|opacity', c): return 'appears (pop / fade / grow)'
    return 'state swap / other: ' + c.replace('other', '').strip(' :()')

def asset_type(obj, cls):
    o = obj.lower(); c = cls.lower()
    if re.search(r'thrown inventor|pirate \(parrot|pov arms', o): return 'characters as objects'
    if re.search(r'opacity|light|relight|grade|colour', c) or re.search(r'face fill|blow arcs|signature|flame|\bfire\b(?! button)|brazier|torches|candle|relight', o):
        return '2D FX / light / fire'
    if re.search(r'\b(birds?|pigeon|moth|fly|chicken|jay|bat/bird|spider|flock)\b', o): return 'animals'
    if re.search(r'locomotive|train|coach|ship|boat|suv|minivan|hatchback|sedan|cruiser|\bcar\b|\bcart\b|palanquin|truck\b', o) and not re.search(r'wheel|door|debris|lightbar|hubcap|smoke|plume|steam from|hood steam|steam puff|cover|glow|sparks|wiper|swell|wave|foam|slick|jar on cart|board|torch', o):
        return 'vehicles'
    if re.search(r'smoke|steam|plume|mushroom cloud|dust cloud|dust trail|haze|wisps|dust/smoke|dust layer', o): return 'smoke'
    if re.search(r'crowd|army|extras|crew laugh|ghost figures|pirates_other', o) and not re.search(r'explosion', o): return 'crowds'
    if re.search(r'water|splash|\bsea\b|rain|raindrop|foam|\boil (stream|slick|splash)|coffee|soup|ripple|swell|wave wall|giant wave|breaking wave|wave lip|bowl steam', o): return 'water / liquid'
    if c == 'cloth flap' or re.search(r'cloth|flag|bunting|banner|quilt|coat|cover\b|parasol|\bhair\b', o): return 'cloth / hair'
    if re.search(r'hook swing|speedometer', o): return 'props' if 'hook' in o else 'objects'
    if re.search(r'glow|aura|shockwave|veins|zigzag|lines|\bz\b|z letters|z sleep|iris|sweat|flash|lightning|stars around|whisker|burst lines|bloom|fireball|explosion|muzzle|text|digits|numeral|bulbs|spiky|impact burst|speed', o):
        return '2D FX / light / fire'
    if c == 'particle burst' or re.search(r'spark|glint|debris|dust|snow|flake|chips|shavings|clod|leaves|confetti|specks|motes|embers|pebbles|\bbills\b|cash bundles', o):
        return 'particles'
    if re.search(r'\b(hammer|mallet|cane|sandwich|mug|cup|goblet|phone|key|newspaper|sign card|coin|caliper|pot|can|hook|lantern|lanterns|shovel|hand bell|axe|paper|certificate|\$20 bill|bill|cash bundle|seed|board|sword|drill|arrow|placard|lid|toque|hat|spike/object|marble|leaf|umbrella|lawn chair|rope|calendar|gauge|money pile)\b', o) or '$20' in o:
        return 'props'
    return 'objects'

def norm(s): return re.sub(r'[^a-z0-9]', '', (s or '').lower())

def char_match(a, b):
    a, b = norm(a), norm(b)
    return bool(a) and bool(b) and (a == b or a in b or b in a)

def part_file(vdir, part, kind='frame-log', ext='md'):
    lo, hi = [int(x) for x in part.split('-')]
    return os.path.join(vdir, f'{kind}_f{lo:04d}-{hi:04d}.{ext}')

def find_quote(lines, start, end, who):
    """Return (line_no, text) of the frame-log table row for this entry."""
    s, e = str(start), str(end)
    whos = [w for w in re.split(r'[ +/,()]+', who or '') if len(w) >= 2] or [who or '']
    best = None
    for i, L in enumerate(lines):
        if not L.startswith('|'): continue
        cells = [x.strip() for x in L.strip().strip('|').split('|')]
        if s in cells and (e in cells or s == e):
            score = 2 if any(w.lower() in L.lower() for w in whos) else 1
            if best is None or score > best[0]:
                best = (score, i + 1, L.strip())
    if best: return best[1], best[2][:400]
    for i, L in enumerate(lines):  # prose fallback: frame number + name on one line
        if re.search(r'\bf?%s\b' % s, L) and any(w.lower() in L.lower() for w in whos):
            return i + 1, L.strip()[:400]
    return None, None

def main(src, out):
    os.makedirs(out, exist_ok=True)
    occ_actions, occ_assets, notes = [], [], []
    face_counts, blink_counts = {}, {}
    for v in VIDEOS:
        vdir = os.path.join(src, v)
        d = json.load(open(os.path.join(vdir, 'merged.json')))
        # check merged == union of data parts
        na = sum(len(json.load(open(f)).get('actions', [])) for f in glob.glob(vdir + '/data_f*.json'))
        ns = sum(len(json.load(open(f)).get('assets', [])) for f in glob.glob(vdir + '/data_f*.json'))
        notes.append(f'{v}: merged actions {len(d["actions"])} vs parts {na}; assets {len(d["assets"])} vs parts {ns}')
        logs = {}
        def loglines(part):
            if part not in logs:
                p = part_file(vdir, part)
                logs[part] = open(p, encoding='utf-8').read().splitlines() if os.path.exists(p) else []
            return logs[part]
        faces = d.get('faces', []); lips = d.get('lipsync', [])
        face_counts[v] = len(faces)
        blink_counts[v] = sum(1 for f in faces if re.search(r'blink|eyes[ -]closed|eyes shut', f.get('expression', '') or '', re.I))
        for k, a in enumerate(d['actions']):
            lab, rid = map_action(a['class'], a.get('note'))
            s, e = a['start_f'], a['end_f']
            mt = (a.get('motion_type') or '').lower()
            tags = []
            if mt in ('snap', 'redraw'): tags.append('snap')
            if mt in ('tween',): tags.append('tween')
            if mt == 'redraw': tags.append('redraw (new drawing per frame)')
            if mt == 'cycle': tags.append('cycle')
            fc = [f for f in faces if char_match(f.get('character'), a['character']) and s - 2 <= f.get('frame', -99) <= e + 2]
            if fc: tags.append('face change')
            nn = (a.get('note') or '').lower()
            if any(re.search(r'blink|eyes[ -]closed|eyes shut', f.get('expression', '') or '', re.I) for f in fc) or 'blink' in nn:
                tags.append('blink')
            if any(char_match(l.get('character'), a['character']) and l['start_f'] <= e and l['end_f'] >= s for l in lips) or re.search(r'mouth|lip-sync|lip sync', nn):
                tags.append('mouth change')
            if a['class'].startswith(('talk-gesture', 'emote', 'point', 'wave')) or 'gesture' in nn:
                tags.append('gesture')
            ln, q = find_quote(loglines(a['_part']), s, e, a['character'])
            occ_actions.append(dict(id=f'A-{v[:2]}-{k:03d}', video=v, character=a['character'], log_class=a['class'],
                                    label=lab, vocab=lab if lab in VOCAB else 'other', rule=rid, start_f=s, end_f=e,
                                    motion_type=a.get('motion_type'), manner=tags, source='actions',
                                    log_file=os.path.basename(part_file(vdir, a['_part'])), log_line=ln,
                                    quote=q if q else 'data JSON note: ' + (a.get('note') or ''),
                                    quote_source='frame-log' if q else 'data JSON'))
        for k, l in enumerate(lips):
            ln, q = find_quote(loglines(l['_part']), l['start_f'], l['end_f'], l['character'])
            if not q:  # lip-sync is usually logged in prose
                for i, L in enumerate(loglines(l['_part'])):
                    if re.search(r'lip', L, re.I) and str(l['start_f']) in L:
                        ln, q = i + 1, L.strip()[:400]; break
            occ_actions.append(dict(id=f'L-{v[:2]}-{k:03d}', video=v, character=l['character'], log_class='lipsync',
                                    label='talk', vocab='talk', rule='R70 lipsync record = talk + mouth change',
                                    start_f=l['start_f'], end_f=l['end_f'], motion_type=None,
                                    manner=['mouth change'] + (['face change'] if any(char_match(f.get('character'), l['character']) and l['start_f'] <= f.get('frame', -9) <= l['end_f'] for f in faces) else []),
                                    source='lipsync', log_file=os.path.basename(part_file(vdir, l['_part'])), log_line=ln,
                                    quote=q if q else f'data JSON lipsync {l}', quote_source='frame-log' if q else 'data JSON'))
        for k, a in enumerate(d['assets']):
            beh = asset_behaviour(a['class']); typ = asset_type(a['object'], a['class'])
            ln, q = find_quote(loglines(a['_part']), a['start_f'], a['end_f'], a['object'])
            if not q:
                key = a['object'].split('(')[0].strip().lower()[:18]
                for i, L in enumerate(loglines(a['_part'])):
                    if key and key in L.lower():
                        ln, q = i + 1, L.strip()[:400]; break
            occ_assets.append(dict(id=f'S-{v[:2]}-{k:03d}', video=v, object=a['object'], log_class=a['class'],
                                   asset_type=typ, behaviour=beh, start_f=a['start_f'], end_f=a['end_f'],
                                   easing=a.get('easing'), bounces=a.get('bounces'), rot_deg_per_f=a.get('rot_deg_per_f'),
                                   n_fall_samples=len(a.get('fall_samples') or []),
                                   log_file=os.path.basename(part_file(vdir, a['_part'])), log_line=ln,
                                   quote=q if q else 'data JSON object: ' + a['object'], quote_source='frame-log' if q else 'data JSON'))

    def status(cnt, nv):
        if cnt >= 3 and nv >= 2: return 'evident'
        if cnt == 0: return 'absent'
        return 'thin' if cnt <= 2 else 'thin (>=3 but one video only)'

    def summarise(occs, key):
        g = collections.OrderedDict()
        for o in occs: g.setdefault(o[key], []).append(o)
        res = []
        for k, L in g.items():
            vids = sorted(set(o['video'] for o in L))
            res.append(dict(name=k, count=len(L), n_videos=len(vids), videos=vids,
                            per_video={v: sum(1 for o in L if o['video'] == v) for v in vids},
                            frame_ranges=[f"{o['video'][:2]} f{o['start_f']}-{o['end_f']} ({o.get('character') or o.get('object')})" for o in L],
                            example_quote=dict(id=L[0]['id'], file=L[0]['log_file'], line=L[0]['log_line'], text=L[0]['quote']),
                            status=status(len(L), len(vids)), occurrence_ids=[o['id'] for o in L]))
        return res

    act_vocab = []
    for w in VOCAB:
        L = [o for o in occ_actions if o['label'] == w]
        vids = sorted(set(o['video'] for o in L))
        mt = collections.Counter(t for o in L for t in o['manner'])
        act_vocab.append(dict(name=w, group=VOCAB_GROUP[w], count=len(L), n_videos=len(vids), videos=vids,
                              per_video={v: sum(1 for o in L if o['video'] == v) for v in vids},
                              status=status(len(L), len(vids)), manner_counts=dict(mt),
                              frame_ranges=[f"{o['video'][:2]} f{o['start_f']}-{o['end_f']} ({o['character']})" for o in L],
                              quotes=[dict(id=o['id'], file=o['log_file'], line=o['log_line'], text=o['quote']) for o in L[:3]],
                              occurrence_ids=[o['id'] for o in L],
                              log_classes=dict(collections.Counter(o['log_class'] for o in L))))
    others = summarise([o for o in occ_actions if o['vocab'] == 'other'], 'label')
    for o in others:
        o['manner_counts'] = dict(collections.Counter(t for x in occ_actions if x['label'] == o['name'] for t in x['manner']))
        o['log_classes'] = dict(collections.Counter(x['log_class'] for x in occ_actions if x['label'] == o['name']))
    asset_types = summarise(occ_assets, 'asset_type')
    for t in asset_types:
        t['behaviours'] = dict(collections.Counter(o['behaviour'] for o in occ_assets if o['asset_type'] == t['name']))
    owner_types = ['props', 'vehicles', 'animals', 'objects', 'particles', 'cloth / hair', 'smoke', 'water / liquid', 'crowds']
    have = {t['name'] for t in asset_types}
    for t in owner_types:
        if t not in have:
            asset_types.append(dict(name=t, count=0, n_videos=0, videos=[], status='absent', behaviours={}))
    behaviours = summarise(occ_assets, 'behaviour')
    owner_beh = ['falls', 'bounces', 'rotates', 'scale pops', 'drifts / bobs', 'flows', 'sways / swings']
    cross = {t['name']: dict(collections.Counter(o['behaviour'] for o in occ_assets if o['asset_type'] == t['name'])) for t in asset_types}

    manner_pop = dict(face_change_events_total=sum(face_counts.values()), face_change_events_per_video=face_counts,
                      blink_like_face_events_total=sum(blink_counts.values()), blink_like_per_video=blink_counts,
                      lipsync_records_total=sum(1 for o in occ_actions if o['source'] == 'lipsync'))

    inv = dict(
        definitions='new-analysis-5/_agent-prompts/definitions_v6_2026-11-20.md sections 1, 2, 5, 6',
        source='new-analysis-2/<video>/merged.json (union of data_f*.json, checked) + frame-log_f*.md quotes',
        videos=VIDEOS, status_rule='evident = >=3 occurrences in >=2 videos; thin = 1-2 (or >=3 in one video only, flagged); absent = 0',
        merge_check=notes,
        totals=dict(action_records=sum(1 for o in occ_actions if o['source'] == 'actions'),
                    lipsync_records=sum(1 for o in occ_actions if o['source'] == 'lipsync'),
                    asset_records=len(occ_assets),
                    mapped_to_vocab=sum(1 for o in occ_actions if o['vocab'] != 'other'),
                    named_other=sum(1 for o in occ_actions if o['vocab'] == 'other'),
                    unnamed=sum(1 for o in occ_actions if o['label'] == 'other: unnamed')),
        actions_vocabulary=act_vocab, actions_other_named=others,
        absent_vocab=[a['name'] for a in act_vocab if a['status'] == 'absent'],
        thin_vocab=[a['name'] for a in act_vocab if a['status'].startswith('thin')],
        evident_vocab=[a['name'] for a in act_vocab if a['status'] == 'evident'],
        manner_populations=manner_pop,
        asset_types=asset_types, asset_behaviours=behaviours,
        asset_owner_behaviours_status={b: next((dict(count=x['count'], n_videos=x['n_videos'], status=x['status']) for x in behaviours if x['name'] == b), dict(count=0, n_videos=0, status='absent')) for b in owner_beh},
        asset_type_x_behaviour=cross,
        asset_bounce_field=dict(note='records whose logged bounces >= 1, whatever their class (class "bounce" alone = 2)',
                                count=sum(1 for o in occ_assets if (o['bounces'] or 0) >= 1),
                                videos=sorted(set(o['video'] for o in occ_assets if (o['bounces'] or 0) >= 1)),
                                ids=[o['id'] + ' ' + o['object'][:40] for o in occ_assets if (o['bounces'] or 0) >= 1]),
        spot_check='see verify/score.json (36 items, seed 2026112101)',
        occurrences_actions=occ_actions, occurrences_assets=occ_assets)
    json.dump(inv, open(os.path.join(out, 'inventory.json'), 'w'), indent=1, ensure_ascii=False)
    with open(os.path.join(out, 'inventory.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['kind', 'name', 'group', 'count', 'n_videos', 'videos', 'status', 'manner_or_behaviour', 'frame_ranges', 'example_quote_file:line', 'example_quote'])
        for a in act_vocab:
            q = a['quotes'][0] if a['quotes'] else {}
            w.writerow(['action', a['name'], a['group'], a['count'], a['n_videos'], ' '.join(v[:2] for v in a['videos']), a['status'],
                        json.dumps(a['manner_counts']), '; '.join(a['frame_ranges']), f"{q.get('file','')}:{q.get('line','')}", q.get('text', '')])
        for a in others:
            q = a['example_quote']
            w.writerow(['action', a['name'], 'other (named)', a['count'], a['n_videos'], ' '.join(v[:2] for v in a['videos']), a['status'],
                        json.dumps(a['manner_counts']), '; '.join(a['frame_ranges']), f"{q['file']}:{q['line']}", q['text']])
        for a in asset_types:
            q = a.get('example_quote', {})
            w.writerow(['asset_type', a['name'], '', a['count'], a['n_videos'], ' '.join(v[:2] for v in a['videos']), a['status'],
                        json.dumps(a['behaviours']), '; '.join(a.get('frame_ranges', [])), f"{q.get('file','')}:{q.get('line','')}", q.get('text', '')])
        for a in behaviours:
            q = a['example_quote']
            w.writerow(['asset_behaviour', a['name'], '', a['count'], a['n_videos'], ' '.join(v[:2] for v in a['videos']), a['status'],
                        '', '; '.join(a['frame_ranges']), f"{q['file']}:{q['line']}", q['text']])
    for name, occ in (('occurrences_actions.csv', occ_actions), ('occurrences_assets.csv', occ_assets)):
        with open(os.path.join(out, name), 'w', newline='') as f:
            keys = list(occ[0].keys()); w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
            for o in occ: w.writerow({k: (';'.join(o[k]) if isinstance(o[k], list) else o[k]) for k in keys})
    print(json.dumps(inv['totals']))
    for a in act_vocab: print(f"{a['name']:8s} {a['count']:3d} vids={a['n_videos']} {a['status']:10s} {a['manner_counts']}")
    print('--- other named'); [print(f"{a['name']:40s} {a['count']:3d} vids={a['n_videos']} {a['status']}") for a in others]
    print('--- asset types'); [print(f"{a['name']:16s} {a['count']:3d} vids={a['n_videos']} {a['status']} {a['behaviours']}") for a in asset_types]
    print('--- asset behaviours'); [print(f"{a['name']:28s} {a['count']:3d} vids={a['n_videos']} {a['status']}") for a in behaviours]
    print('quotes from frame-log: actions %d/%d, assets %d/%d' % (sum(o['quote_source'] == 'frame-log' for o in occ_actions), len(occ_actions), sum(o['quote_source'] == 'frame-log' for o in occ_assets), len(occ_assets)))
    print('\n'.join(notes)); print(manner_pop)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

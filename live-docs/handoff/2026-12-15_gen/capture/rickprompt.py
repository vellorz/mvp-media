#!/usr/bin/env python3
"""rickprompt.py - turn kf_pose.json keyframe pairs into Rick-style clip prompts for Wan 2.2 FLF / LTX FLF,
plus the retime plan that rickretime.py applies after generation.

usage: python3 rickprompt.py kf_pose.json SCENE [--model wan|ltx] [--names names.json] [--fps 30] [--seed 0] [--out OUT.json]

names.json (optional): {"postman": "the postman in the blue cap", ...}; default = "the <id>".

Rick motion grammar behind the wording (MEASURED unless marked):
- bodies HOLD most of the time; limb moves are short snaps (reach 4 / lift 6 / lower 5 f at 30 fps, Codex T104),
  NO anticipation (0/9), so the prompt asks for one quick motion and a still hold, never a wind-up.
- facing changes are one-frame drawing swaps (T137/T138): generators can't do that, they rotate/morph the card.
  So a turn is flagged swap=True: the pipeline should hard-cut A->B facing at the snap frame (or render a swap key).
- head leads the arm by 1-2 f in reacts; reaches lead with the hand (catalogue agents).
- walks: legs scissor, torso stays upright and rigid, big bob (body drops ~0.45 head-widths at the widest stride,
  #24 f743), step ~10-12 f.
- the camera does most motion in Rick, but camera moves are added in post (rickretime --camera post), so the
  generated clip keeps a locked camera: fewer warps, and the snap retime stays clean.
"""
import argparse, json, os, random, re

FPS_OUT = 30
NEG = ("morphing, warping body, melting, extra limbs, extra fingers, wobbly or flickering outlines, line boil, "
       "slow motion, floaty smooth motion, wind-up, camera movement, zoom, pan, rotating 3D character, "
       "character turning around, motion blur, blur, text, watermark, photorealistic")
NEG_MOUTH = "talking, lip sync, mouth moving"   # rule 635: Rick never flaps mouths on narration
STYLE = ("flat 2D cartoon characters with thick black ink outlines, round white heads and simple bean bodies, "
         "standing in a colourful 3D storybook set")

ARM_WORDS = {
    'raised out': 'swings {pos} arm up and out', 'raised high': 'shoots {pos} arm straight up high',
    'out to the side': 'flicks {pos} arm out to the side', 'out low': 'drops {pos} arm out low',
    'down at the side': 'drops {pos} arm down to the side', 'forward': 'thrusts {pos} arm forward',
    'pointing': 'points with {pos} arm', 'on hip': 'plants {pos} hand on the hip',
    'to face': 'brings {pos} hand up to the face', 'clasped': 'clasps {pos} hand at the belly', 'holding': 'lifts {pos} arm holding the prop',
}

ING = {'drops': 'is dropping', 'tips': 'is tipping', 'flicks': 'is flicking', 'swings': 'is swinging', 'shoots': 'is shooting',
       'thrusts': 'is thrusting', 'points': 'is pointing', 'plants': 'is planting', 'brings': 'is bringing', 'lifts': 'is lifting',
       'moves': 'is moving', 'keeps walking': 'is still walking', 'takes': 'is taking', 'starts': 'is starting', 'holds it still': 'holding it still', 'holds them still': 'holding them still',
       'stops dead': 'stopping dead', 'holds still': 'is holding still'}

def progressive(s):
    for k in sorted(ING, key=len, reverse=True):
        s = re.sub(r'\b' + k + r'\b', ING[k], s)
    return s.replace(', then is ', ', then ').replace('and is ', 'and ').replace(', is ', ', and ')

def cap(s):
    return s[:1].upper() + s[1:]

def name_of(cid, names):
    return names.get(cid, 'the ' + cid.replace('_', ' '))

def parse_line(line):
    """one 'next' line -> event dict"""
    m = re.match(r'(\S+) arm (screen-left|screen-right): (.+?) -> (.+)$', line)
    if m: return dict(kind='arm', char=m[1], side=m[2], a=m[3], b=m[4])
    m = re.match(r'(\S+) turns (.+?) -> (.+)$', line)
    if m: return dict(kind='turn', char=m[1], a=m[2], b=m[3])
    m = re.match(r'(\S+) leans ([+-]?[\d.]+) deg', line)
    if m: return dict(kind='lean', char=m[1], deg=float(m[2]))
    m = re.match(r'(\S+): (\w+) -> (\w+)', line)
    if m: return dict(kind='state', char=m[1], a=m[2], b=m[3])
    m = re.match(r'(\S+) keeps (\w+)', line)
    if m: return dict(kind='keep', char=m[1], a=m[2])
    return dict(kind='other', char=line.split(' ')[0], text=line)

def arm_phrase(ev):
    pos = 'the left-side' if ev['side'] == 'screen-left' else 'the right-side'
    for k, w in ARM_WORDS.items():
        if k in ev['b']: return w.format(pos=pos)
    return f"moves {pos} arm to {ev['b']}"

def action_label(ev):
    if ev['kind'] in ('state', 'keep') and 'walk' in (ev.get('b', '') + ev.get('a', '')): return 'walk'
    if ev['kind'] == 'arm':
        if 'down' in ev['b'] or 'low' in ev['b']: return 'lower'
        if 'high' in ev['b'] or 'raised' in ev['b']: return 'lift'
        return 'gesture'
    if ev['kind'] == 'turn': return 'turn'
    if ev['kind'] == 'lean': return 'lean'
    return 'gesture'

PRIO = ['walk', 'lift', 'gesture', 'reach', 'lower', 'turn', 'lean']

def plan_for(label, n, rnd):
    """Rick timing per clip: hold -> snap -> hold (walk = even). Spans in final 30 fps frames."""
    if label == 'walk':
        return [('even', n)]
    snap = {'lift': (5, 7), 'reach': (3, 5), 'lower': (4, 6), 'gesture': (2, 4), 'turn': (1, 1), 'lean': (3, 5)}.get(label, (3, 5))
    s = min(rnd.randint(*snap), max(1, n - 2))
    lead = min(rnd.randint(1, max(1, min(6, n // 3))), n - s - 1) if n > s + 1 else 0
    rest = n - lead - s
    out = []
    if lead > 0: out.append(('hold', lead))
    out.append(('snap', s))
    if rest > 0: out.append(('hold', rest))
    return out

def build(kf, scene, model='wan', names=None, seed=0, fps_out=FPS_OUT, talk=()):
    names = names or {}
    keys = kf[scene]; res = []
    rnd = random.Random(seed)
    for i in range(len(keys) - 1):
        A, B = keys[i], keys[i + 1]
        dur = round(B['t'] - A['t'], 3); n = max(2, round(dur * fps_out))
        evs = [parse_line(l) for l in (A.get('next') or [])]
        movers = []
        for e in evs:
            if e['char'] not in movers: movers.append(e['char'])
        still = [c for c in A['chars'] if c not in movers]
        sents, swaps, labels = [], [], []
        for c in movers:
            ce = [e for e in evs if e['char'] == c]
            parts = []
            walk = any(e['kind'] in ('state', 'keep') and 'walk' in (e.get('a', '') + e.get('b', '')) for e in ce)
            stop = any(e['kind'] == 'state' and e['b'] == 'standing' for e in ce)
            start = any(e['kind'] == 'state' and e['b'] == 'walking' for e in ce)
            if walk:
                if stop: parts.append('takes two last stiff steps and stops dead, planting both feet')
                elif start: parts.append('starts walking with short stiff steps, legs scissoring, torso upright and rigid, body dipping down on every step')
                else: parts.append('keeps walking with short stiff steps, legs scissoring, torso upright and rigid, body dipping down on every step')
            ae = [e for e in ce if e['kind'] == 'arm']
            if len(ae) == 2 and ae[0]['b'] == ae[1]['b']:
                arms = [arm_phrase(ae[0]).replace('the left-side arm', 'both arms').replace('the right-side arm', 'both arms').replace('the left-side hand', 'both hands').replace('the right-side hand', 'both hands')]
            else:
                arms = [arm_phrase(e) for e in ae]
            if arms: parts.append(' and '.join(arms) + ' in one quick snap, then holds ' + ('them' if 'both' in arms[0] else 'it') + ' still')
            for e in ce:
                if e['kind'] == 'lean' and abs(e['deg']) >= 8:
                    parts.append('tips the whole body ' + ('forward' if e['deg'] > 0 else 'back') + ' a little')
                if e['kind'] == 'turn':
                    swaps.append(dict(char=c, a=e['a'], b=e['b']))
            labels += [action_label(e) for e in ce]
            if not parts and any(e['kind'] == 'turn' for e in ce):
                parts.append('holds still')
            if parts:
                sents.append(name_of(c, names) + ' ' + ', '.join(parts))
            else:
                still.append(c)   # tiny lean only: reads as still
        lab = min(labels, key=lambda l: PRIO.index(l) if l in PRIO else 99) if labels else 'hold'
        if lab == 'lean' and not sents: lab = 'hold'
        plan = plan_for(lab, n, rnd) if lab != 'hold' else [('hold', n)]
        still_txt = ''
        if still: still_txt = ', '.join(name_of(c, names) for c in still) + (' stays' if len(still) == 1 else ' stay') + ' completely still'
        if model == 'wan':
            # subject -> motion -> camera -> scene; concrete verbs; ~80-120 words
            motion = '. '.join(cap(x) for x in sents) or 'Nobody moves; the picture holds still'
            prompt = f"{STYLE[0].upper() + STYLE[1:]}. {motion}."
            if still_txt: prompt += f" {still_txt[0].upper() + still_txt[1:]}."
            prompt += (" Movements are quick and snappy like hand-drawn key poses, with long still holds; outlines stay crisp."
                       " Static locked camera, no zoom, no pan.")
        else:
            # LTX: describe the change in present progressive, in order; don't re-describe the image
            motion = '. '.join(cap(progressive(x)) for x in sents) or 'Nothing moves'
            prompt = (f"{motion[0].upper() + motion[1:]}. " + (f"{still_txt[0].upper() + still_txt[1:]}. " if still_txt else '') +
                      "Each move happens in one quick snap followed by a still hold. The camera is static. Flat 2D cartoon with crisp ink outlines.")
        moving = [x for x in sents if not x.endswith('holds still')]
        no_gen = not moving  # only facing swaps / tiny leans: no AI clip, Rick-style hard swap A->B at the snap frame
        if talk:
            mouth = ' and '.join(name_of(c, names) for c in talk) + ' talks; everyone else keeps the mouth closed.'
            neg = NEG
        else:
            mouth = 'Mouths stay closed, nobody talks or lip-syncs.'
            neg = NEG + ', ' + NEG_MOUTH
        prompt += ' ' + cap(mouth)
        gen_frames = 49  # 3 s at 16 fps (Wan 4n+1, LTX 8n+1): enough room for one snap; retimed down to n
        res.append(dict(scene=scene, pair=i, kf_a=A['frame'], kf_b=B['frame'], dur_s=dur, out_frames=n,
                        model=model, gen_frames=gen_frames, gen_fps=16 if model == 'wan' else 24,
                        prompt=prompt, negative=neg, words=len(prompt.split()),
                        action=lab, retime_plan=','.join(f'{k}:{v}' for k, v in plan),
                        retime_cmd=f"python3 rickretime.py CLIP.mp4 OUT.mp4 --frames {n} --plan {','.join(f'{k}:{v}' for k, v in plan)} --label {lab} --camera post",
                        facing_swaps=swaps, no_gen=no_gen,
                        notes=('facing change: do NOT let the model rotate the card. Hard-swap the drawing at the snap frame '
                               '(Rick swaps in 1 frame), e.g. first half from clip A->A\', then cut to B-facing.' if swaps else '')))
    return res

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('kf'); ap.add_argument('scene')
    ap.add_argument('--model', default='wan'); ap.add_argument('--names'); ap.add_argument('--fps', type=int, default=FPS_OUT)
    ap.add_argument('--seed', type=int, default=0); ap.add_argument('--out')
    ap.add_argument('--talk', default=os.environ.get('TALK', ''), help='quoted speakers, e.g. "S04:customs,S11:postman" (same as the TALK env of keypose.py)')
    a = ap.parse_args()
    names = json.load(open(a.names)) if a.names else {}
    talk = [x.split(':', 1)[1] for x in a.talk.split(',') if ':' in x and x.split(':', 1)[0] == a.scene]
    res = build(json.load(open(a.kf)), a.scene, a.model, names, a.seed, a.fps, talk)
    if a.out: json.dump(res, open(a.out, 'w'), indent=1)
    for r in res:
        print(f"--- {r['scene']} pair {r['pair']} ({r['kf_a']}->{r['kf_b']}, {r['dur_s']} s, {r['out_frames']} f) action={r['action']} plan={r['retime_plan']} words={r['words']}")
        print(r['prompt'])
        if r['notes']: print('NOTE:', r['notes'])
        if r['no_gen']: print('NO_GEN: nothing but a facing swap/hold -> hold keyframe A, cut to B at the snap frame; skip the generator')

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""framecheck.py FRAMES|FILM.mp4 parts.json words.json OUT [--parts p03,p07] [--every 5] [--max-usd 6] [--dry-run]
Reads the frames of every scene in order on the Claude API (promotional credit, not the plan's usage) and lists what a viewer would call a fault.
It comes BEFORE the two reviews and replaces neither: the reviewers answer every line it prints and still do their three looks.
The key is the environment variable MVP_CLAUDE_KEY. It is never printed. This tool never buys credit; when the credit is used up it says NOT RUN.
Output: OUT/faults.tsv (scene, first, last, sure or maybe, question, what a viewer sees), OUT/spend.jsonl.
Last line FRAMECHECK OK / FRAMECHECK FAIL n / FRAMECHECK NOT RUN why; exit 0 only for OK."""
import argparse, base64, io, json, os, re, subprocess, sys, tempfile, time
MODEL, PRICE = 'claude-opus-5-6', (4.0, 20.0, .20, 5.0)      # dollars a million tokens: in, out, cache read, cache write; a batch costs half
SIZE, RUN = (720, 1280), 8      # frames sent at this size, this many in a row, the last one again as the first of the next row
SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['faults'], 'properties': {'faults': {'type': 'array', 'items': {
    'type': 'object', 'additionalProperties': False, 'required': ['first', 'last', 'sure', 'question', 'what'], 'properties': {
        'first': {'type': 'integer'}, 'last': {'type': 'integer'}, 'sure': {'type': 'boolean'}, 'question': {'type': 'string'}, 'what': {'type': 'string'}}}}}}


class NotRun(Exception): pass


def rules():
    v = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'VIEWER.md'); t = open(v, encoding='utf-8').read(); i, j = t.index('**2. Objects and people'), t.index('## Who catches what')
    return ("You review a vertical cartoon film before its viewers see it: flat ink-outlined people with near-white faces and thin black arms and legs, in a realistic, softly blurred 3D setting. "
            "You get frames in a row from one scene, a few frames apart, with their numbers, and the words spoken meanwhile. Compare each frame with the one before it.\n"
            "Report every fault a viewer could see, also small ones and ones you are not sure of (sure = false). Another reader checks each of them, so a missed fault costs more than a wrong one. "
            "Don't report the style itself: simple faces without noses, thin limbs, soft backgrounds, haze, large heads. Give the frame numbers exactly as written above the pictures. "
            "'what' says in one sentence what is seen and where. 'question' is the number or the first words of the rule below. No fault: an empty list.\n"
            "The rules, written for the reviewers. Leave out what needs other films, reference pictures or plans you don't have.\n\n" + t[i:j])


def pictures(src, want, tmp):
    """frame number -> file"""
    if os.path.isdir(src):
        out = {f: next((p for p in (os.path.join(src, f'f{f:05d}.{e}') for e in ('png', 'jpg')) if os.path.isfile(p)), None) for f in want}
    else:
        if subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={SIZE[0]}:{SIZE[1]}', '-start_number', '0', '-q:v', '2', f'{tmp}/f%05d.jpg']).returncode: raise NotRun('the film can not be read')
        out = {f: p if os.path.isfile(p := f'{tmp}/f{f:05d}.jpg') else None for f in want}
    miss = [f for f, p in out.items() if not p]
    if miss: raise NotRun(f'{len(miss)} frames missing, first {miss[0]}')
    return out


def b64(p):
    from PIL import Image
    im = Image.open(p).convert('RGB'); im.thumbnail(SIZE); b = io.BytesIO(); im.save(b, 'JPEG', quality=88); return base64.standard_b64encode(b.getvalue()).decode()


def spoken(words, a, b):
    """words.json: [[word, start, end], ...] or [{'word'|'w'|'text', 'start'|'s', 'end'|'e'}, ...] in seconds"""
    o = []
    for w in words.get('words', []) if isinstance(words, dict) else words:
        t, s, e = (w[0], w[1], w[2]) if isinstance(w, list) else (w.get('word', w.get('w', w.get('text', ''))), w.get('start', w.get('s', 0)), w.get('end', w.get('e', 0)))
        if e * 30 >= a and s * 30 <= b: o.append(str(t))
    return ' '.join(o)


def rows(a, b, every):
    f = sorted({*range(a, b, every), b - 1}); step = RUN - 1
    return [f[i:i + RUN] for i in range(0, max(1, len(f) - 1), step)]


def ask(client, reqs, wait=time.sleep):
    """batch; {id: message or None}"""
    b = client.messages.batches.create(requests=reqs); print('batch', b.id, len(reqs), 'rows of frames', flush=True); t = time.time()
    while b.processing_status != 'ended':
        if time.time() - t > 3 * 3600: client.messages.batches.cancel(b.id); raise NotRun('no answer in 3 hours')
        wait(30); b = client.messages.batches.retrieve(b.id)
    got = {}
    for r in client.messages.batches.results(b.id):
        got[r.custom_id] = r.result.message if r.result.type == 'succeeded' else None
        if r.result.type == 'errored': print('  ', r.custom_id, r.result.error.error.type, r.result.error.error.message[:160])
    return got


def usd(u): return .5 * (u.input_tokens * PRICE[0] + u.output_tokens * PRICE[1] + (u.cache_read_input_tokens or 0) * PRICE[2] + (u.cache_creation_input_tokens or 0) * PRICE[3]) / 1e6


def read(m, fr):
    """faults of one answer; None = not judged"""
    if m is None or m.stop_reason != 'end_turn': return None
    try: L = json.loads(next(b.text for b in m.content if b.type == 'text'))['faults']
    except (StopIteration, ValueError, KeyError): return None
    for x in L: x['first'] = min(max(x['first'], fr[0]), fr[-1]); x['last'] = min(max(x['last'], x['first']), fr[-1])
    return L


def main(argv, client=None):
    p = argparse.ArgumentParser(); [p.add_argument(x) for x in ('src', 'parts', 'words', 'out')]; p.add_argument('--parts', dest='only'); p.add_argument('--every', type=int, default=5); p.add_argument('--max-usd', type=float, default=6); p.add_argument('--dry-run', action='store_true'); o = p.parse_args(argv)
    P = json.load(open(o.parts)); W = json.load(open(o.words)); only = o.only.split(',') if o.only else list(P); bad = [x for x in only if x not in P]
    if bad: raise NotRun('no such scene ' + bad[0])
    R = {f'{n}_{i}': (n, fr) for n in only for i, fr in enumerate(rows(P[n][0], P[n][1], o.every))}; pics = sum(len(fr) for _, fr in R.values()); est = .5 * (pics * 1300 * PRICE[0] + len(R) * (2500 * PRICE[1] + 4000 * PRICE[2])) / 1e6
    print(f'{len(only)} scenes, {pics} pictures, {len(R)} rows, about ${est:.2f}')
    if est > o.max_usd: raise NotRun(f'would cost about ${est:.2f}, more than --max-usd {o.max_usd}')
    if o.dry_run: raise NotRun('dry run')
    import anthropic
    if client is None:
        if not os.environ.get('MVP_CLAUDE_KEY'): raise NotRun('no MVP_CLAUDE_KEY here: the reviewers read the frames themselves')
        client = anthropic.Anthropic(api_key=os.environ['MVP_CLAUDE_KEY'], base_url='https://api.anthropic.com')
    os.makedirs(o.out, exist_ok=True); system = [{'type': 'text', 'text': rules(), 'cache_control': {'type': 'ephemeral'}}]
    with tempfile.TemporaryDirectory() as tmp:
        pic = pictures(o.src, sorted({f for _, fr in R.values() for f in fr}), tmp); reqs = []
        for k, (n, fr) in R.items():
            c = [{'type': 'text', 'text': f'Scene {n}, frames {fr[0]} to {fr[-1]} at 30 a second. Spoken meanwhile: "{spoken(W, fr[0], fr[-1])}"'}]
            for f in fr: c += [{'type': 'text', 'text': f'frame {f}'}, {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/jpeg', 'data': b64(pic[f])}}]
            reqs.append({'custom_id': k, 'params': {'model': MODEL, 'max_tokens': 16000, 'system': system, 'output_config': {'effort': 'medium', 'format': {'type': 'json_schema', 'schema': SCHEMA}}, 'messages': [{'role': 'user', 'content': c}]}})
    got, spent, F, left = {}, 0, [], reqs
    try:
        for turn in (1, 2):      # an answer that failed is asked for once more
            for k, m in ask(client, left).items():
                if m is not None: spent += usd(m.usage)
                got[k] = read(m, R[k][1])
            left = [r for r in left if got.get(r['custom_id']) is None]
            if not left: break
    except anthropic.APIError as e: raise NotRun(f'{type(e).__name__}: {str(e)[:200]}')
    finally:
        if spent: open(o.out + '/spend.jsonl', 'a').write(json.dumps(dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), scenes=only, usd=round(spent, 4))) + '\n')
    F = [(R[k][0], x) for k in R for x in got.get(k) or []]; line = lambda s: re.sub(r'\s+', ' ', s)
    with open(o.out + '/faults.tsv', 'w') as h:
        for n, x in F: s = '\t'.join([n, str(x['first']), str(x['last']), 'sure' if x['sure'] else 'maybe', line(x['question']), line(x['what'])]); h.write(s + '\n'); print('  ' + s)
    print(f'spent ${spent:.2f}')
    if left: raise NotRun(f'{len(left)} rows not judged, read them yourself: ' + ', '.join(f"{R[r['custom_id']][0]} {R[r['custom_id']][1][0]}-{R[r['custom_id']][1][-1]}" for r in left[:12]))
    print(f'FRAMECHECK FAIL {len(F)}' if F else 'FRAMECHECK OK'); return bool(F)


if __name__ == '__main__':
    try: sys.exit(main(sys.argv[1:]))
    except NotRun as e: print('FRAMECHECK NOT RUN', e); sys.exit(2)

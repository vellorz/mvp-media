"""lipplan.py - which character says which narrated words, and the Rick mouth timing for them (pure python, no bpy).

Owner Dec 21 07:10Z: when the narration quotes what a character said ("...knocked, and said, I can bake."), that character
says it with his face. Rick (master guide v2.80 rows 11/89/877, 2i-13; FM1 27 shots; G171 13 videos):
  - the mouth moves on quoted lines and on reported speech the narration gives a character; the tag ("and said,") stays shut;
  - the mouth opens ~2 f after the first quoted word and takes a new shape every 1.5-4 f (median 2.25 f), 4-6 shapes,
    never A-B-A-B; a short closed mouth between phrases; closed 4-6 f at the end, then the face's own mouth again;
  - only the mouth changes (rule 575); the brows lift on stressed words (R3) - we use the +browup card for that word.

  quotes(words, spec, fps=30, offset=0) -> lines [{ch, f0, f1, words: [[on, off, stressed]]}]
     words: ElevenLabs/whisper list [{word, start, end}] (seconds); spec: [{ch, text, [after]}] - the quoted words in order
     (case/punctuation ignored); 'after' = a word index to search from (for repeated phrases).
  suggest(words) -> candidate quoted spans after said/asked/shouted/laughed... tags and on question sentences, for review.
  schedule(line, seed) -> {frame: mouth} with mouth in D L O T P C ('C' closed) and '+browup' marks for stressed words.

CLI: python3 lipplan.py WORDS.json SPEC.json OUT.json [--fps 30 --offset 0]   (prints suggestions when SPEC is '-')
"""
import json, re, sys, hashlib

OPEN = ['D', 'L', 'O', 'T', 'P']        # talk_D open, talk_lens wide, talk_o, talk_teeth, talk_pursed
TAGS = r"^(said|says|asked|asks|shouted|shouts|yelled|laughed|replied|answered|whispered|cried|called|added|muttered|went)[,:]?$"


def norm(w):
    return re.sub(r"[^a-z0-9']", '', w.lower())


def h(*a):
    return int(hashlib.sha1('|'.join(map(str, a)).encode()).hexdigest()[:8], 16)


def quotes(words, spec, fps=30, offset=0):
    toks = [norm(w['word']) for w in words]
    lines = []
    for q in spec:
        want = [norm(x) for x in q['text'].split() if norm(x)]
        start = int(q.get('after', 0)); hit = None
        for i in range(start, len(toks) - len(want) + 1):
            if toks[i:i + len(want)] == want: hit = i; break
        if hit is None: raise ValueError('quote not found in the VO words: %r' % q['text'])
        ws = words[hit:hit + len(want)]
        fr = [[int(round(w['start'] * fps)) + offset, int(round(w['end'] * fps)) + offset,
               bool(q.get('stress') and norm(w['word']) in [norm(s) for s in q['stress']]) or w['word'].strip().endswith(('!', '?'))]
              for w in ws]
        lines.append(dict(ch=q['ch'], text=q['text'], i0=hit, i1=hit + len(want) - 1, f0=fr[0][0], f1=fr[-1][1], words=fr))
    return lines


def suggest(words):
    out = []
    for i, w in enumerate(words):
        if re.match(TAGS, norm(w['word']) + (',' if w['word'].endswith(',') else '')) or re.match(TAGS, w['word'].lower()):
            j = i + 1; span = []
            while j < len(words):
                span.append(words[j]['word'])
                if words[j]['word'].rstrip().endswith(('.', '!', '?')): break
                j += 1
            if span: out.append(dict(tag=w['word'], after=i, text=' '.join(span)))
    sent = []; s0 = 0
    for i, w in enumerate(words):
        sent.append(w['word'])
        if w['word'].rstrip().endswith(('.', '!', '?')):
            if w['word'].rstrip().endswith('?'): out.append(dict(tag='question', after=s0, text=' '.join(sent)))
            sent = []; s0 = i + 1
    return out


def schedule(line, seed=''):
    """Rick timing for one quoted line -> {frame: shape}; shape 'D'.. 'P' open shapes, 'C' closed; value may end '+b' (browup)."""
    ws = sorted(line['words'])
    f_open = ws[0][0] + 2                    # G171: mouth opens ~2 f after the first word
    f_end = max(ws[-1][1], f_open + 5)       # a one-word line ("Burnt.") still shows at least 3 shapes
    ws[-1] = [ws[-1][0], f_end, ws[-1][2]]
    out = {}
    # phrases: words closer than 6 f run together
    ph = []
    for a, b, s in ws:
        if ph and a - ph[-1][1] <= 6: ph[-1][1] = max(ph[-1][1], b); ph[-1][2] |= s
        else: ph.append([a, b, s])
    last2 = []
    k = 0
    stressed = {f for a, b, s in ws if s for f in range(a, b + 1)}
    la, lb, ls = ws[-1]
    hold0 = la if ls and 9 <= lb - la + 1 <= 24 and la > f_open else 10 ** 9
    for pi, (a, b, s) in enumerate(ph):
        f = max(a, f_open) if pi == 0 else a
        while f <= b:
            step = (3, 4, 4, 5, 5, 6)[h(seed, line.get('ch'), f) % 6]   # Q16: ~6 changes/s, holds 2-10 f, median ~4
            if f >= hold0: step = b - f + 1                                 # Q16: the stressed last word is held 0.4-0.7 s
            choice = [m for m in OPEN if m not in last2] or OPEN
            m = choice[h(seed, line.get('ch'), f, k) % len(choice)]
            if (f in stressed and k % 3 == 0 or f >= hold0) and 'D' in choice: m = 'D'   # open wide on the stressed word onset
            for g in range(f, min(f + step, b + 1)):
                out[g] = m + ('+b' if g in stressed else '')
            last2 = (last2 + [m])[-2:]; k += 1; f += step
        if pi + 1 < len(ph):
            for g in range(b + 1, ph[pi + 1][0]): out[g] = 'C'              # closed between phrases
    for g in range(f_end + 1, f_end + 5): out[g] = 'C'                      # closed 4 f at the end, then the own mouth
    return out


if __name__ == '__main__':
    W = json.load(open(sys.argv[1])); W = W['words'] if isinstance(W, dict) else W
    if sys.argv[2] == '-':
        for s in suggest(W): print(json.dumps(s))
        sys.exit(0)
    fps = float(sys.argv[sys.argv.index('--fps') + 1]) if '--fps' in sys.argv else 30
    off = int(sys.argv[sys.argv.index('--offset') + 1]) if '--offset' in sys.argv else 0
    L = quotes(W, json.load(open(sys.argv[2])), fps, off)
    json.dump({'fps': fps, 'lines': L}, open(sys.argv[3], 'w'), indent=1)
    for l in L: print('LINE', l['ch'], l['f0'], l['f1'], l['text'])

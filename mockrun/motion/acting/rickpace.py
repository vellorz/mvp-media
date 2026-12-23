"""rickpace.py: is a plan or a finished clip as quick as Rick? Works for a whole video and for a short sample.
  python3 rickpace.py PACE.json        or "pace": {...} inside LINES.json, then actline.py check runs it
  python3 rickpace.py --rick           every one of Rick's videos must pass
PACE.json: {"words": [{"w", "s", "e"}...] in seconds (or the name of such a file), or "n_words", "talk": [first, last second],
            "frames": length at 30 fps, "scenes": [first frame of each place], "views": [first frame of each framing]}
Limits come only from Rick, 7 videos: scenes from rick_scenes7.json (105 scenes, read by eye), 3.4-4.1 words a second, one framing 3 to 7 s at most, 7 to 11 framings in the first 15 s, first place left after 10 s at the latest.
A clip under 50 s is laid beside every stretch of the same length in his videos (one start each half second) and must lie inside the middle 90 %; a whole video must lie inside his slowest and quickest video."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(H, 'rick_scenes7.json'))); FPS = 30.
WORDS, VIEW, VIEWS15, FIRST = (3.4, 4.1), 7.0, 7, max((s + [R['frames'][v]])[1] for v, s in R['scene_starts'].items()) / 30.
def stats(starts, n):
    s = sorted(set([0] + [int(x) for x in starts if 0 < x < n])); d = [(b - a) / FPS for a, b in zip(s, s[1:] + [n])]; return len(s) / (n / FPS / 60), sorted(d)[len(d) // 2] if len(d) % 2 else sum(sorted(d)[len(d) // 2 - 1:len(d) // 2 + 1]) / 2, max(d)
def rick(n):
    """Rick's (low, high) for scenes a minute, middle scene, longest scene in a clip of n frames"""
    if n >= 50 * FPS: S, cut = [stats(s, R['frames'][v]) for v, s in R['scene_starts'].items()], 0
    else: S = [stats([x - a for x in s], n) for v, s in R['scene_starts'].items() for a in range(0, R['frames'][v] - n + 1, 15)]; cut = int(len(S) * .05)
    return [(q[cut], q[len(q) - 1 - cut]) for q in (sorted(c) for c in zip(*S))]
def pace(K, base='.'):
    bad, n = [], K['frames']; w = K.get('words')
    if isinstance(w, str): w = json.load(open(os.path.join(base, w)))
    if isinstance(w, dict): w = w['words']
    g = lambda x, *k: float(next(x[q] for q in k if q in x))
    if w: m, (a, b) = len(w), (g(w[0], 's', 'start'), g(w[-1], 'e', 'end'))
    else: m, (a, b) = K.get('n_words', 0), K.get('talk', (0, n / FPS))
    v = m / (b - a)
    if not WORDS[0] <= round(v, 2) <= WORDS[1]: bad.append('%.2f words a second, Rick %.1f to %.1f: %s' % (v, *WORDS, 'take the added pauses out, finish the take quicker, or cut words' if v < WORDS[0] else 'slow the finish down or cut words'))
    for what, x, (lo, hi), i in zip(('scenes a minute', 'the middle scene in seconds', 'the longest scene in seconds'), stats(K['scenes'], n), rick(n), range(3)):
        if x < lo - .05 or x > hi + .05: bad.append('%s: %.1f, Rick %.1f to %.1f in a clip this long' % (what, x, lo, hi))
    one = (sorted(x for x in K['scenes'] if x > 0) + [n])[0] / FPS
    if one > FIRST + .05: bad.append('the first place stays %.1f s, Rick %.1f at most' % (one, FIRST))
    if 'views' in K:
        s = sorted(set([0] + K['views'] + K['scenes'])); d = [(b - a) / FPS for a, b in zip(s, s[1:] + [n])]; k = sum(x < 15 * FPS for x in s)
        if max(d) > VIEW: bad.append('one framing for %.1f s, Rick 7 at most' % max(d))
        if n >= 15 * FPS and k < VIEWS15: bad.append('%d framings in the first 15 s, Rick 7 to 11' % k)
    else: bad.append('no "views": write down the first frame of every framing')
    return bad
def selftest():
    f = 0
    for v, s in R['scene_starts'].items():
        n = R['frames'][v]; b = [x for x in pace(dict(n_words=1, talk=(0, 1 / 3.7), frames=n, scenes=s, views=list(range(0, n, 60)))) ]; f += bool(b); print('Rick', v, 'FAIL ' + '; '.join(b) if b else 'OK')
    return f
if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    if sys.argv[1] == '--rick': f = selftest(); print('RICKPACE', 'FAIL %d' % f if f else 'OK'); sys.exit(bool(f))
    K = json.load(open(sys.argv[1])); b = pace(K.get('pace', K), os.path.dirname(os.path.abspath(sys.argv[1]))); [print('  FAIL', x) for x in b]; print('RICKPACE', 'FAIL %d' % len(b) if b else 'OK'); sys.exit(bool(b))

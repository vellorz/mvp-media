"""timing.py: frames of every spoken word. words.json = [{"w","s","e"}] from the finished take; until it exists the script is spread at 3.9 words a second.
T = Timing(); T.line(4) -> (first frame, last frame); T.at(4, 'enemy') -> frame the word starts; T.say(4) -> [(f0, f1), ...] for a talking mouth"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())


class Timing:
    def __init__(s, script=HERE + '/script.txt', words=HERE + '/words.json', fps=30):
        L = [l.split() for l in open(script) if l.strip()]; s.real = os.path.exists(words)
        if s.real: W = [(norm(w['w']), w['s'], w['e']) for w in json.load(open(words))]
        else:
            t = .1; W = []
            for l in L:
                for w in l: d = .10 + .036 * len(norm(w)); W.append((norm(w), t, t + d)); t += d + (.16 if w[-1] in ',.?"' else .02)
        n = 0; s.L = []
        for l in L:
            r = []
            for w in l:
                assert W[n][0] == norm(w), (n, W[n], w); r.append((norm(w), round(W[n][1] * fps), round(W[n][2] * fps))); n += 1
            s.L.append(r)
        s.end = s.L[-1][-1][2]
    def at(s, line, word, nth=0): return [w for w in s.L[line - 1] if w[0] == norm(word)][nth][1]
    def line(s, line): return s.L[line - 1][0][1], s.L[line - 1][-1][2]
    def say(s, line, a=None, b=None):
        w = s.L[line - 1]; i = 0 if a is None else [x[0] for x in w].index(norm(a)); j = len(w) if b is None else len(w) - [x[0] for x in w][::-1].index(norm(b)); return [(x[1], max(x[2], x[1] + 3)) for x in w[i:j]]

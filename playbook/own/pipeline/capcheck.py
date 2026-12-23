#!/usr/bin/env python3
"""capcheck.py SCRIPT.txt FILM.captions.txt : every spoken word is in the captions, in order, and every line a character says keeps its quotation marks (owner, Dec 23).
FILM.captions.txt is written by joinv.py: the captions as drawn, one a line (start, end, text, tab separated). A caption that holds part of a quote may be split; the first and the last word of the quote carry the marks."""
import re, sys
flat = lambda t: t.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('\u2018', "'")
def words(t):
    """[(word, opens a quote, closes a quote)]"""
    o = []; inside = False
    for x in re.findall(r'"|[A-Za-z0-9]+(?:[\'.,:][A-Za-z0-9]+)*', flat(t)):
        if x == '"':
            if inside and o: o[-1][2] = True
            inside = not inside; first = inside
        else: o.append([x.lower().replace(',', ''), inside and first, False]); first = False
    return o
S = words(open(sys.argv[1], encoding='utf-8').read()); C = words(' '.join(l.split('\t')[-1] for l in open(sys.argv[2], encoding='utf-8').read().splitlines())); bad = []
if not S or not C: print('CAPCHECK NOT RUN empty script or captions'); sys.exit(1)
a, b = [x[0] for x in S], [x[0] for x in C]
if a != b:
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b))); bad.append(f'words differ from word {i + 1}: script "{" ".join(a[i:i + 4])}", captions "{" ".join(b[i:i + 4])}"')
else:
    for i, (s, c) in enumerate(zip(S, C)):
        if s[1] != c[1]: bad.append(f'opening quotation mark {"missing" if s[1] else "too many"} at "{" ".join(a[i:i + 4])}"')
        if s[2] != c[2]: bad.append(f'closing quotation mark {"missing" if s[2] else "too many"} after "{" ".join(a[max(0, i - 3):i + 1])}"')
for x in bad: print('CAPCHECK FAIL', x)
print('CAPCHECK', f'FAIL {len(bad)}' if bad else f'OK {sum(s[1] for s in S)} quoted lines, {len(S)} words'); sys.exit(bool(bad))

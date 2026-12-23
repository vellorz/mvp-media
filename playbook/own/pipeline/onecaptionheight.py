"""onecaptionheight.py JOINV.py : a caption keeps one height from its first to its last frame, whatever frames --low names (two finished films of Dec 23 had captions that jumped while their word was on).
getkit.sh runs it on the join tool; does nothing when it is already in there."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf8').read(); old = 'next((y for a, b, y in LOW if a <= f <= b), None)'
if 'HEIGHT' not in s:
    assert s.count(old) == 1 and s.count('\ndef path(f):') == 1, 'join tool changed'
    s = s.replace(old, 'HEIGHT.get(f)').replace('\ndef path(f):', '''
HEIGHT = {}      # one caption, one height: a --low that touches part of a caption moves the whole caption
for a, b, y in LOW:
    for f in range(a, b + 1):
        if f not in cap or f in HEIGHT: continue
        i, j = f, f
        while cap.get(i - 1) == cap[f]: i -= 1
        while cap.get(j + 1) == cap[f]: j += 1
        HEIGHT.update(dict.fromkeys(range(i, j + 1), y))
def path(f):''', 1)
    open(p, 'w', encoding='utf8').write(s)

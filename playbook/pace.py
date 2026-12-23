"""pace.py WORDS.json : speed and length of the finished voice. Rick's band 3.4-4.1 words a second, video 55-70 s. Words: [{"w"|"word", "s"|"start", "e"|"end"}]"""
import json, sys
w = json.load(open(sys.argv[1])); w = w if isinstance(w, list) else w['words']; g = lambda x, *k: float(next(x[q] for q in k if q in x))
a, b = g(w[0], 's', 'start'), g(w[-1], 'e', 'end'); p = len(w) / (b - a); ok = 3.4 <= p <= 4.1 and 54 <= b <= 70
print(f'PACE {"PASS" if ok else "FAIL"} {p:.2f} words a second, last word ends at {b:.1f} s'); sys.exit(not ok)

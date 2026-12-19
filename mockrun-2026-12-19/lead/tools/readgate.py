#!/usr/bin/env python3
"""readgate.py v2 (rule 725, owner 23:14Z "Simple words, Rick's rhythm"): words a 7-year-old knows
(3+ syllable words not on the allow list <= 2 % of words) AND Rick's rhythm: words/sentence and FK grade
GATE inside Rick min..max, WARN outside p10..p90, AIM at Rick median (35 videos, PC D:/AI/mockrun-2026-12-19/rick_readability.csv:
FK p10 3.90 / median 5.03 / p90 7.43; wps p10 10.85 / median 14.8 / p90 18.15). Pass --band min,p10,med,p90,max for each.
v1 header (superseded): SCRIPT_GATE readability row (owner, mock run Dec 19 2026):
'Simple words a 7-year-old understands: short sentences, no jargon. Flesch-Kincaid grade <= 3.'
Usage: readgate.py script.txt [--max-grade 3] [--max-sent 14] [--rick DIR_OF_TXT]
Gates: FK grade <= max-grade; mean words/sentence <= max-sent; every word of 3+ syllables
listed (must be a name or on the allow list); no sentence over 22 words.
Quoted dialogue counts. Lines starting with # are ignored."""
import re, sys, glob, os, argparse, json
ALLOW = set("""poster posters bakery baker library window windows everybody anybody nobody
remember another family tomorrow yesterday beautiful animals animal banana umbrella
elephant important already""".split())
def syl(w):
    w = w.lower().strip("'")
    if not w: return 0
    if len(w) <= 3: return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    n = len(re.findall(r"[aeiouy]{1,2}", w))
    return max(1, n)
def stats(text):
    text = "\n".join(l for l in text.splitlines() if not l.strip().startswith("#"))
    sents = [s for s in re.split(r"(?<=[.!?])\s+|\n+", text) if re.search(r"[A-Za-z]", s)]
    words = re.findall(r"[A-Za-z][A-Za-z']*", text)
    sy = [syl(w) for w in words]
    W, S, SY = len(words), max(1, len(sents)), sum(sy)
    fk = 0.39 * W / S + 11.8 * SY / max(1, W) - 15.59
    long = sorted({w for w, s in zip(words, sy) if s >= 3 and w.lower() not in ALLOW})
    maxsent = max((len(re.findall(r"[A-Za-z][A-Za-z']*", s)) for s in sents), default=0)
    return dict(words=W, sentences=S, wps=round(W / S, 2), fk=round(fk, 2), long_words=long, max_sentence=maxsent)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("script"); ap.add_argument("--max-grade", type=float, default=3.0)
    ap.add_argument("--max-sent", type=float, default=14.0); ap.add_argument("--rick")
    ap.add_argument("--v1", action="store_true", help="old owner gate FK<=3 (superseded by rule 725)")
    ap.add_argument("--fk-band", default="2.82,3.90,5.03,7.43,9.72"); ap.add_argument("--wps-band", default="0,10.85,14.8,18.15,99")
    ap.add_argument("--long-share", type=float, default=0.02)
    a = ap.parse_args()
    st = stats(open(a.script, encoding="utf-8").read())
    if a.v1:
        ok = st["fk"] <= a.max_grade and st["wps"] <= a.max_sent and st["max_sentence"] <= 22
    else:
        def band(v, b):
            mn, p10, md, p90, mx = map(float, b.split(","))
            return "FAIL" if not (mn <= v <= mx) else ("WARN" if not (p10 <= v <= p90) else "OK")
        st["fk_band"] = band(st["fk"], a.fk_band); st["wps_band"] = band(st["wps"], a.wps_band)
        st["long_share"] = round(len(st["long_words"]) / max(1, st["words"]), 3)
        ok = st["fk_band"] != "FAIL" and st["wps_band"] != "FAIL" and st["long_share"] <= a.long_share
    st["verdict"] = "PASS" if ok else "FAIL"
    if a.rick:
        r = [stats(open(f, encoding="utf-8").read())["fk"] for f in sorted(glob.glob(os.path.join(a.rick, "*.txt")))]
        r.sort(); q = lambda p: r[min(len(r) - 1, int(p * len(r)))]
        st["rick_fk"] = dict(n=len(r), p10=round(q(.1), 2), median=round(q(.5), 2), p90=round(q(.9), 2))
    print(json.dumps(st, indent=1)); sys.exit(0 if ok else 1)

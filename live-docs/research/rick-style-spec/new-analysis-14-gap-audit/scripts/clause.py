#!/usr/bin/env python3
"""Rick: scene length vs narration clause. Uses verified pacing.json joins + words.tsv."""
import json, glob, os, re, statistics as st
R = "/mnt/project-files/modern-vista-social/research/rick-style-spec"
paths = {}
for p in glob.glob(R + "/new-analysis*/**/pacing.json", recursive=True):
    lab = json.load(open(p))["label"]
    if lab[:2].isdigit() and lab not in paths:
        paths[lab] = p
rows, allshots, alljoin, sent_rel = [], [], {"sentence": 0, "clause": 0, "word": 0, "midword": 0}, []
for lab, p in sorted(paths.items()):
    d = json.load(open(p))
    wt = R + f"/transcripts/txt/{lab}.words.tsv"
    if not os.path.exists(wt):
        continue
    words = []
    for line in open(wt):
        t, w = line.rstrip("\n").split("\t")[:2]
        words.append((float(t), w))
    # word end ~= next word start
    ends = [words[i + 1][0] for i in range(len(words) - 1)] + [words[-1][0] + 0.4]
    # sentence/clause boundaries: onset of word after punctuation or pause > .3s
    sent_on, clause_on = [words[0][0]], [words[0][0]]
    for i in range(1, len(words)):
        prev = words[i - 1][1]
        gap = words[i][0] - words[i - 1][0]
        if re.search(r'[.!?]["”]?$', prev):
            sent_on.append(words[i][0]); clause_on.append(words[i][0])
        elif re.search(r'[,;:—-]["”]?$', prev) or gap > 0.55:
            clause_on.append(words[i][0])
    shots = d["shots"]
    vid_cls = {"sentence": 0, "clause": 0, "word": 0, "midword": 0}
    for s in shots[1:]:
        j = s["start_s"]
        ds = min(abs(j - x) for x in sent_on); dc = min(abs(j - x) for x in clause_on)
        dw = min(abs(j - w[0]) for w in words)
        inside = any(w[0] + 0.08 < j < e - 0.08 for w, e in zip(words, ends) if e - w[0] < 0.8)
        c = "sentence" if ds <= 0.25 else "clause" if dc <= 0.25 else "word" if dw <= 0.12 or not inside else "midword"
        vid_cls[c] += 1; alljoin[c] += 1
    for s in shots:
        n = sum(1 for w in words if s["start_s"] <= w[0] < s["end_s"])
        allshots.append((lab, s["dur_s"], n))
    # sentences: duration vs number of joins inside
    for a, b in zip(sent_on, sent_on[1:] + [words[-1][0] + 0.5]):
        k = sum(1 for s in shots[1:] if a + 0.25 < s["start_s"] < b - 0.25)
        sent_rel.append((b - a, k))
    durs = [s["dur_s"] for s in shots]
    rows.append((lab, len(shots), round(st.median(durs), 2), round(min(durs), 2), round(max(durs), 2), vid_cls,
                 round(st.median([n for l, _, n in allshots if l == lab]), 1)))
print("video | shots | median s | min | max | joins at sentence/clause/word-gap/mid-word | median words per shot")
for r in rows:
    print(" | ".join(map(str, r)))
tot = sum(alljoin.values())
print("ALL joins", tot, {k: f"{v} ({v / tot:.0%})" for k, v in alljoin.items()})
d = sorted(x[1] for x in allshots); n = len(d)
print("shot dur p10 %.2f median %.2f p90 %.2f n=%d" % (d[n // 10], d[n // 2], d[9 * n // 10], n))
wn = sorted(x[2] for x in allshots)
print("words/shot p10 %d median %d p90 %d" % (wn[n // 10], wn[n // 2], wn[9 * n // 10]))
print("seconds of narration per shot ~ shot dur; words per second of shot: %.2f" % (sum(wn) / sum(d)))
for lo, hi in [(0, 2), (2, 3.5), (3.5, 5), (5, 99)]:
    g = [k for L, k in sent_rel if lo <= L < hi]
    if g:
        print(f"sentences {lo}-{hi}s: n={len(g)} joins inside mean {st.mean(g):.2f} dist {dict((i, g.count(i)) for i in sorted(set(g)))}")

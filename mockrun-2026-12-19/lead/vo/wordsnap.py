"""Check (and fix) narration word times against the voice itself.

Speech recognition can place a word late or give it almost no length. After every
pause the next word may not start later than the voice, and the word before a pause
may not end before it. Captions, mouths and checks all read this file.

  python wordsnap.py take.mp3 words.json            check only, exit 1 if off
  python wordsnap.py take.mp3 words.json out.json   write a corrected copy
"""
import json
import subprocess
import sys

import numpy as np

HOP = 0.01          # seconds
QUIET_DB = -38.0    # below this is a pause (finished voice)
MIN_PAUSE = 0.06
TOL = 0.067         # 2 frames at 30 fps
MIN_WORD = 0.08


def voice_runs(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    n = int(16000 * HOP)
    x = x[:len(x) // n * n].reshape(-1, n)
    loud = 20 * np.log10(np.sqrt((x ** 2).mean(1)) + 1e-6) > QUIET_DB
    edges = np.flatnonzero(np.diff(np.r_[0, loud.astype(int), 0]))
    runs = [[a * HOP, b * HOP] for a, b in zip(edges[::2], edges[1::2])]
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] < MIN_PAUSE:
            merged[-1][1] = r[1]
        elif r[1] - r[0] >= 0.03:
            merged.append(r)
    return merged


def snap(words, runs):
    out = [dict(w) for w in words]
    groups = {}
    for i, w in enumerate(out):
        mid = (w["start"] + w["end"]) / 2
        k = min(range(len(runs)), key=lambda j: max(runs[j][0] - mid, mid - runs[j][1], 0))
        groups.setdefault(k, []).append(i)
    for k, ids in groups.items():
        # Only pull a start earlier and an end later: soft first sounds (f, s, h) are
        # quieter than QUIET_DB, so a voice onset after the listed start proves nothing.
        first, last = out[ids[0]], out[ids[-1]]
        first["start"] = round(min(first["start"], runs[k][0]), 3)
        last["end"] = round(max(last["end"], runs[k][1]), 3)
        # A word with almost no length borrows time from the longer neighbour in its run.
        for i in ids:
            if out[i]["end"] - out[i]["start"] < MIN_WORD:
                if i + 1 in ids and out[i + 1]["end"] - out[i]["start"] >= 2 * MIN_WORD:
                    out[i]["end"] = out[i + 1]["start"] = round(out[i]["start"] + MIN_WORD, 3)
                elif i - 1 in ids and out[i]["end"] - out[i - 1]["start"] >= 2 * MIN_WORD:
                    out[i]["start"] = out[i - 1]["end"] = round(out[i]["end"] - MIN_WORD, 3)
    for p, q in zip(out, out[1:]):
        if p["end"] > q["start"]:
            q["start"] = p["end"]
            q["end"] = max(q["end"], round(q["start"] + MIN_WORD, 3))
    return out


def main():
    words = json.load(open(sys.argv[2]))
    fixed = snap(words, voice_runs(sys.argv[1]))
    bad = [(a, b) for a, b in zip(words, fixed) if abs(a["start"] - b["start"]) > TOL or b["end"] - a["end"] > 2 * TOL]
    for a, b in bad:
        print(f"{a['word']:12s} listed f{a['start']*30:.0f}-{a['end']*30:.0f}  voice f{b['start']*30:.0f}-{b['end']*30:.0f}")
    order = all(p["start"] < q["start"] and p["end"] <= q["start"] + 1e-6 for p, q in zip(fixed, fixed[1:]))
    print(f"{len(bad)} of {len(words)} words are off; order kept: {order}")
    if len(sys.argv) > 3:
        json.dump(fixed, open(sys.argv[3], "w"), indent=1)
    return 1 if bad or not order else 0


if __name__ == "__main__":
    sys.exit(main())

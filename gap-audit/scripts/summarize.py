import csv, glob, os, statistics as st
import numpy as np
OUT = "/root/gap/out"
ours = ["sth8", "ldn30", "ams2v2", "lyn3", "rvk3v3"]
def load(n):
    r = list(csv.DictReader(open(f"{OUT}/{n}.csv")))
    return {k: np.array([float(x[k]) for x in r]) for k in r[0]}
def summ(d):
    g, p = d["gmot"], d["p90mot"]
    hd = d["hd"]; cuts = int(((hd > 0.45) & (np.r_[0, hd[:-1]] < 0.45)).sum())
    dur = d["t"][-1]
    return dict(luma=np.median(d["luma"]), sat=np.median(d["sat"]), p2=np.median(d["p2"]), p98=np.median(d["p98"]),
                edge=np.median(d["edge"]), ink=np.median(d["ink"]), tex=np.median(d["tex"]), colorful=np.median(d["colorful"]),
                cam_moving=np.mean(g > 0.5), cam_fast=np.mean(g > 3.0), still=np.mean((g < 0.2) & (p < 0.4)),
                subj_motion=np.median(p), hardcuts_per10s=cuts / dur * 10,
                luma_sd=np.std(d["luma"]), sat_sd=np.std(d["sat"]))
R = {}
for f in sorted(glob.glob(f"{OUT}/*.csv")):
    n = os.path.basename(f)[:-4]
    if n in ("audio_stats",): continue
    if n[:2].isdigit() or n in ours: R[n] = summ(load(n))
rick = [n for n in R if n[:2].isdigit()]
keys = list(next(iter(R.values())).keys())
lines = ["| measure | Rick p10 | Rick median | Rick p90 | " + " | ".join(ours) + " |", "|---" * (4 + len(ours)) + "|"]
flags = {}
for k in keys:
    v = np.array([R[n][k] for n in rick]); lo, md, hi = np.percentile(v, [10, 50, 90])
    cells = []
    for o in ours:
        if o not in R: cells.append("-"); continue
        x = R[o][k]; out = x < lo or x > hi
        cells.append(("**%.3f**" if out else "%.3f") % x); flags.setdefault(o, []).append(k) if out else None
    lines.append(f"| {k} | {lo:.3f} | {md:.3f} | {hi:.3f} | " + " | ".join(cells) + " |")
open(f"{OUT}/LOOK_COMPARE.md", "w").write("\n".join(lines) + "\n\nBold = outside Rick's p10-p90 across %d videos.\n" % len(rick))
print("\n".join(lines)); print(flags)
# per-video rick table for reference
with open(f"{OUT}/look_per_video.csv", "w") as fh:
    w = csv.writer(fh); w.writerow(["video"] + keys)
    for n in R: w.writerow([n] + [round(R[n][k], 4) for k in keys])

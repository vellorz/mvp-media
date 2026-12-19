#!/usr/bin/env python3
"""Draw 100 blind labelling windows (definitions v5, Track 2). PRIVATE data; never copy into a repo.

Inputs used (and ONLY these): the 7 videos' frame counts / fps (ffprobe) and the camera
segmentation of new-analysis-3/camera (per_video/v_<id>.json "own" shots + moves of trackers
L and D on band T3, and tracks/<id>_cam{L,D}.csv for per-frame camera speed).
No action log (new-analysis-2 per-video logs, new-analysis-3/motion) is read.

Rules:
- seed 2026112005; windows of W=36 consecutive frames (1-based frame numbers);
- each window lies inside ONE camera-segmentation shot (no cut inside a window);
- stratified by video: 2 videos (picked by the RNG) get 15, the other 5 get 14 -> 100;
- within a video no two windows overlap by more than 6 frames;
- 20 windows "camera nearly still": first drawn at random from STRICT-still candidate
  starts (no frame of the window inside any L.T3 or D.T3 camera move); if fewer than 20 can be
  placed, the rest are the stillest remaining candidates (lowest mean
  camera band-T3 speed of L and D), greedily. At most 5 still windows per video.
- remaining windows: uniformly random valid starts (rejection sampling under the overlap rule);
- window ids w000..w099 assigned by a seeded random permutation (ids do not reveal the video).
"""
import json, math, random, subprocess, csv, sys

SEED = 2026112005
W = 36
MAXOV = 6
N_STILL = 20
STILL_CAP = 5
CAM = "/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/camera/"
VIDS = ["03_7xS87iActkU", "12_0m6G8pDtzNs", "04_Mz72MuPgnGY", "10_GM9UKnZ6JFw",
        "14_VS1Z_Q-Klt8", "22_i4hYq1oSXTg", "24_aD73kaL_PtY"]
OUT = "/root/work/labels/windows.json"


def probe(v):
    o = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                                 "-show_entries", "stream=r_frame_rate,nb_read_packets",
                                 "-of", "json", f"/root/work/src/{v}.mp4"])
    s = json.loads(o)["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return float(a) / float(b), int(s["nb_read_packets"])


def speeds(v):
    sp = {}
    for t in ("L", "D"):
        with open(f"{CAM}tracks/{v}_cam{t}.csv") as f:
            for r in csv.DictReader(f):
                try:
                    x = math.sqrt(float(r["T3_tx"]) ** 2 + float(r["T3_ty"]) ** 2 + (50 * float(r["T3_ls"])) ** 2)
                except (ValueError, KeyError):
                    continue
                sp.setdefault(int(r["frame"]), []).append(x)
    return {k: sum(x) / len(x) for k, x in sp.items()}


def ov(a, b):
    return max(0, min(a + W - 1, b + W - 1) - max(a, b) + 1)


def main():
    rng = random.Random(SEED)
    info = {}
    cands = []  # (video, start, shot_idx, move_frames, mean_speed)
    for v in VIDS:
        fps, nfr = probe(v)
        d = json.load(open(f"{CAM}per_video/v_{v}.json"))["own"]
        shots = d["L.T3"]["shots"]
        moving = set()
        for key in ("L.T3", "D.T3"):
            for s in d[key]["shots"]:
                for m in s["moves"]:
                    moving.update(range(m["start_f"], m["end_f"] + 1))
        sp = speeds(v)
        info[v] = {"fps": fps, "n_frames": nfr, "n_shots": len(shots)}
        for si, s in enumerate(shots):
            lo, hi = s["start"], min(s["end"], nfr)
            for st in range(lo, hi - W + 2):
                fr = range(st, st + W)
                mv = sum(1 for f in fr if f in moving)
                # speed of the pairs inside the window (pair f-1 -> f for f = st+1 .. st+W-1)
                vals = [sp[f] for f in range(st + 1, st + W) if f in sp]
                ms = sum(vals) / len(vals) if vals else 99.0
                cands.append((v, st, si, mv, ms))

    # stratified quotas
    fifteen = set(rng.sample(VIDS, 2))
    quota = {v: (15 if v in fifteen else 14) for v in VIDS}
    chosen = []  # dicts

    def ok(v, st):
        return all(ov(st, c["start"]) <= MAXOV for c in chosen if c["video"] == v)

    def count(v, still=None):
        return sum(1 for c in chosen if c["video"] == v and (still is None or c["still"] == still))

    # 1) strict still, random
    strict = [c for c in cands if c[3] == 0]
    rng.shuffle(strict)
    n_strict = 0
    for v, st, si, mv, ms in strict:
        if len([c for c in chosen if c["still"]]) >= N_STILL:
            break
        if count(v, True) >= STILL_CAP or count(v) >= quota[v] or not ok(v, st):
            continue
        chosen.append(dict(video=v, start=st, shot=si, move_frames=mv, cam_speed=round(ms, 4),
                           still=True, still_how="strict-random"))
        n_strict += 1
    # 2) fill with the stillest remaining
    rest = sorted(cands, key=lambda c: (c[4], c[3], c[0], c[1]))
    for v, st, si, mv, ms in rest:
        if len([c for c in chosen if c["still"]]) >= N_STILL:
            break
        if count(v, True) >= STILL_CAP or count(v) >= quota[v] or not ok(v, st):
            continue
        chosen.append(dict(video=v, start=st, shot=si, move_frames=mv, cam_speed=round(ms, 4),
                           still=True, still_how="stillest-fill"))
    # 3) random windows
    byv = {v: [c for c in cands if c[0] == v] for v in VIDS}
    for v in VIDS:
        pool = byv[v]
        tries = 0
        while count(v) < quota[v]:
            tries += 1
            if tries > 200000:
                sys.exit(f"cannot place windows in {v}")
            _, st, si, mv, ms = pool[rng.randrange(len(pool))]
            if ok(v, st):
                chosen.append(dict(video=v, start=st, shot=si, move_frames=mv, cam_speed=round(ms, 4),
                                   still=False, still_how=None))
    assert len(chosen) == 100
    chosen.sort(key=lambda c: (c["video"], c["start"]))
    perm = list(range(100))
    rng.shuffle(perm)
    for c, wid in zip(chosen, perm):
        c["window_id"] = f"w{wid:03d}"
        c["end"] = c["start"] + W - 1
        c["fps"] = info[c["video"]]["fps"]
    chosen.sort(key=lambda c: c["window_id"])
    out = {
        "seed": SEED, "window_frames": W, "max_overlap_frames": MAXOV, "frame_numbering": "1-based",
        "n_still_target": N_STILL, "n_still_strict": n_strict,
        "n_strict_candidate_starts": len(strict),
        "still_definition": "strict = no frame inside any camera move of trackers L or D (band T3, "
                            "new-analysis-3/camera own segmentation); fill = lowest "
                            "mean band-T3 camera speed (% W per frame, mean of L and D), ties by fewest move frames",
        "quota": quota, "videos": info,
        "windows": [{k: c[k] for k in ("window_id", "video", "start", "end", "fps", "shot", "still",
                                       "still_how", "move_frames", "cam_speed")} for c in chosen],
    }
    json.dump(out, open(OUT, "w"), indent=1)
    print("strict-still candidate starts:", len(strict), "strict placed:", n_strict)
    for v in VIDS:
        print(v, quota[v], count(v), "still", count(v, True))


if __name__ == "__main__":
    main()

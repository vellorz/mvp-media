# 08 Cloud render (CPU-only containers): measured Dec 16

**Verdict: it works.** Blender 4.2.23 Cycles CPU renders our production day blend correctly in a cloud container (4 cores, 15 GB, no GPU). The characters, ink and compositor all come out right. It is about 7x slower than the PC: the PC does about 6.5 s/frame at 2K (from PLAN: about 1100 frames in about 2 h), and the cloud does about 47 s/frame. **1080x1920 with the blend's own settings is the recommended cloud master.** Plan for 3 sessions per video.

## Setup used
- Blender: `curl -sSfO https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz && tar xf blender-4.2.23-linux-x64.tar.xz -C /tmp/blender --strip-components=1`. The download took about 3 s and the proxy did not block it.
- Test blend: `2026-12-15_gen/blend/day_S04S11_..._kfpath.blend`, copied to /tmp first.
- Its stored settings: CYCLES, 1440x2560 at 30 fps, **4 spp**, adaptive sampling at 0.03, OIDN on, auto-tile 2048, bounces 3/1/1/1/vol 0/transparent 8, persistent data on, motion blur on, compositor on (65 nodes, including the `fg_mask_out` File Output node), Freestyle off.
- View layers: `ViewLayer` is on. `hatink` is off (use=False) while `C16_hatink`/`C16_hatink_over` are still wired, and the result is correct as saved. Do **not** toggle view layers.
- Per shot, the driver sets the camera to cam_Sxx, excludes the other CHR_/SHC_ collections and hides the other shots' Sxx_ objects (the same logic as keyframes.py shot_setup).
- Every run used `-t 4`. Times are steady-state: the 2nd frame of a run with persistent data. The 1st frame costs about +5-25 s, and loading the blend about 6 s.

## Measurements (s/frame; peak RSS of the whole Blender process)
| Setting | S04 f244 | S11 f732 | Peak RAM | h per 1800 frames | Sessions for ~6 h |
|---|---|---|---|---|---|
| A: blend as-is, 1440x2560, 4 spp OIDN | 45.7 | 47.9 | 11.3 GB | **23.4 h** | 4 (5.9 h) |
| B: 1080x1920, same samples and look | 24.5 | 27.5 | 10.1 GB | **13.0 h** | 3 (4.3 h); 2 = 6.5 h |
| C: 1080, 4 spp, adaptive 0.1, bounces 2/1/0/1/transp 4, OIDN fast prefilter, tile 512, tex limit 1024 | 19.3 | 23.0 | 9.8 GB | 10.6 h | 2 (5.3 h) |
| C2K: settings of C at 1440x2560 | 32.1 | 37.1 | 10.8 GB | 17.3 h | 3 (5.8 h) |
| E1: EEVEE Next, 1080, 8 TAA, llvmpipe software GL | 162.7 | n/a | 11.3 GB | 81 h | not viable |

- The `cloudrender.py` driver at 1080 gave 12-16 s/frame on S04 305-306 and S06 307-308. Simple shots are therefore about 2x cheaper, and the 13 h figure for B is a busy-shot upper bound.
- EEVEE: with plain `-b` it aborts (no libEGL). With Mesa EGL from the Ubuntu debs extracted to /tmp/gl (see `eglenv.sh`, no system install), it runs. At 1440x2560 it was **OOM-killed at 13.2 GB**. At 1080 with a 1024 texture clamp it took 163 s/frame, the ground was overexposed and the look was different. Do not use it.
- Quality: B is visually the same as A at phone size. C makes contact shadows darker and slightly grainy, because the lower bounces lose fill light under the characters. Compare `cloudbench/compare_full.jpg` and `compare_crop.jpg`, with the PNGs beside them.
- **RAM: one Blender process per container.** Each one uses 10-11 GB of 15 GB, so a second process or an EEVEE run would trigger the OOM killer.
- Size: PNG frames are 4.3 MB at 2K and 2.4 MB at 1080, so 1800 frames come to 7.7 GB or 4.3 GB. That would blow the 10 GB project limit, so **never move PNGs off the container**. x264 crf 14 encodes 120 frames in 8 s at 2K and 5 s at 1080. That is about 1-1.5 MB per second of video for a static test, so expect about 10-40 MB per 200-frame chunk. A 5 MB write to /mnt/project-files took 0.13 s.

## Recommended recipe (B: 1080x1920, blend's own look)
1. **Split** each video's frame range into **chunks of about 200 frames**, cut on shot boundaries (use the cut frames from the shot plan, not the 6-frame handle overlaps). At about 26 s/frame a chunk takes about 1.5 h, which fits a 2 h background task with margin. Use **3 sessions per video**, each rendering 3 chunks one after another, so a video takes about 4.5 h. For 3 videos, run 9 sessions in parallel, or 6 sessions with about 6.5 h of wall time.
2. In each session (the PNGs, the .blend and Blender all stay in /tmp):
```
mkdir -p /tmp/blender /tmp/r && cd /tmp && curl -sSfO https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz && tar xf blender-4.2.23-linux-x64.tar.xz -C /tmp/blender --strip-components=1
cp /mnt/project-files/<blend>.blend /tmp/r/ && cp /mnt/project-files/handoff/2026-12-16_playbook/cloudbench/cloudrender.py /tmp/r/
# run as a background task (<=2 h); rerun the same command after a suspend: existing frames are skipped
FAST=0 /tmp/blender/blender -b /tmp/r/<blend>.blend -t 4 -P /tmp/r/cloudrender.py -- "S04:177-306,S06:307-366" /tmp/r/c03 1080 1920
# chunk complete -> encode -> push only the mp4
ffmpeg -v error -framerate 30 -start_number 177 -i /tmp/r/c03/f%04d.png -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -g 30 /tmp/r/c03.mp4
cp /tmp/r/c03.mp4 /mnt/project-files/<run>/chunks/ && rm -rf /tmp/r/c03
```
   Any post pass (post2d, captions) that needs the fg mask PNGs must run inside the session **before** encoding. The driver writes `fg_mask_out` to the chunk folder.
3. **Assemble** in one session: `ls chunks/c*.mp4 | sed "s/^/file /" > l.txt && ffmpeg -f concat -safe 0 -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest final_1080.mp4`. The concat is a lossless stream copy, which works because every chunk uses the same encoder settings.
4. Frame sharing: share **mp4 chunks via /mnt/project-files** at about 100-150 MB per video, and delete them after assembly. Git is a fallback for the same mp4s only, since mp4s under 50 MB are fine there. **Never** push PNG or EXR, either to git or to the mount.

## Risks / rules
- Only the **day** blend (S04-S11) was measured. Interior and night blends, crowd shots (S24-S26) and enabled hatink/Freestyle layers may cost more. Before committing, render 2 frames of each blend with the driver as a smoke test.
- Lessons carried over: the CPU compositor needs **FAST=0**. Never disable the hatink view layer without also bypassing C16_hatink_over, or the characters go white. The driver changes neither.
- About 7 GB of the 15 GB is free per container while rendering. A heavier blend could OOM. The fallback is `texture_limit_render='1024'`, which cut RAM by 0.3 GB.
- Sessions suspend about 3 min after a turn ends, so every chunk must be resumable: the driver skips existing frames. Push each chunk's mp4 as soon as it is done.
- Loss compared with the PC: 1080 instead of the 1440x2560 master, with the same samples, look and motion blur. That is invisible on phones. A full 2K cloud master needs 4 sessions per video (about 6 h).
- The missing DejaVuSans font path printed at load is harmless, because the text renders. Bench scripts (bench.py, run.py, bench.sh, eglenv.sh, cloudrender.py) are in `cloudbench/`.

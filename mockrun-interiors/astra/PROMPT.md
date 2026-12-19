First, call create_goal with this objective: "Produce D:\AI\mockrun\s2_astra\RICK_INTERIORS.md, rick_interiors.json, METHOD.md and the measuring script, covering every interior shot in all 35 Rick reference videos." Keep working until the goal is fully met; do not stop early or ask questions. Mark the goal complete only when every output below exists and is filled.

ROLE: bounded measurement worker. Question: "Rick's interior sets, measured."

INPUTS (read-only): D:\AI\rick-reference\*.mp4 (35 vertical cartoon shorts, names NN_<id>.mp4). Smaller copies exist in D:\AI\rick-reference\270x480 for some; use full-size for measurement unless too slow.
TOOLS: Python venv D:\AI\venvs\astra-interiors\Scripts\python.exe (numpy, opencv-python-headless, pillow). ffmpeg at C:\Users\artem\Documents\Codex\2026-10-16\inst\work\runtime\ffmpeg-master-latest-win64-gpl\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe (CPU decode only: never use -hwaccel, CUDA, NVENC or any GPU; another job owns the GPU). Do NOT install anything; no network.
WRITE ONLY under D:\AI\mockrun\s2_astra (work files in D:\AI\mockrun\s2_astra\work). Set TEMP/TMP to D:\AI\tmp. Never write to C:. Do not modify or delete anything in D:\AI\rick-reference.

STEPS
1. Shot detection: for each video, detect shot cuts (ffmpeg scene filter or an OpenCV histogram-difference detector; tune the threshold so a typical cartoon short gives roughly 15-40 shots; record the threshold). Sample ONE frame per shot (middle of the shot) to work\frames (scaled to 540 px wide is fine).
2. Interior classification: classify each sampled frame as INTERIOR (shops, kitchens, bakeries, offices, rooms, vaults, corridors, any enclosed built space) vs exterior/other. You can view images directly: look at the frames yourself (contact sheets of many thumbnails per image make this fast) and record the decision per shot; use a heuristic only as a first pass. Also tag interior subtype (shop/counter, kitchen/bakery, office, room/home, vault/dungeon/dim room, other).
3. For each INTERIOR shot write: video, timestamp (s), shot length (s); visible practical light sources by type (window, lamp/ceiling light, fire/candle/lantern, screen/sign, other) counted by looking; key light side (L/R/top/front/none) and whether character faces show shading from it (yes/no/no face visible); warm/cool balance = mean hue (degrees, plus mean of the OpenCV-Lab b* channel) of lit pixels (luma >= p70) vs shadow pixels (luma <= p30); luma p10/p50/p90 (0-255, BT.709) and mean saturation (HSV S, 0-1); prop/dressing density = count of distinct objects you can see (estimate by looking) plus % of frame that is plain untextured wall (measure: large low-gradient regions, e.g. local std of luma < a threshold in 16x16 blocks, restricted to non-floor areas; describe your method); visible ceiling yes/no and % of frame; env FX present (dust motes, steam, smoke, fire flicker, light beams; list); camera framing class (wide/medium/close/insert).
4. Aggregate: Rick p10/median/p90 across all interior shots for every numeric metric (shot length, light-source counts, hue lit/shadow, b* lit/shadow, warm-minus-cool delta, luma p10/p50/p90, saturation, object count, plain-wall %, ceiling %), plus shares for categorical ones (key side, face shading yes %, ceiling visible %, each FX %, framing class %, subtype %).
5. Best examples: list the 5 best interior example frames (video + time) for each of: (a) bakery/shop counter set, (b) oven close-up, (c) small dim locked room with one lantern. If fewer than 5 fit, give the closest and say so.
6. Contact sheets: at most 6 frames per sheet, small (each sheet <= 300 KB, JPEG), only for internal reference, in D:\AI\mockrun\s2_astra\sheets. At most one sheet per example category plus one overview sheet. Never copy whole videos or clips.

OUTPUTS (all in D:\AI\mockrun\s2_astra):
- rick_interiors.json: {"meta": {...thresholds, counts, date}, "shots": [per-interior-shot records], "aggregate": {...}, "examples": {...}}
- RICK_INTERIORS.md: headline p10/median/p90 table first, then categorical shares, then examples, then caveats.
- METHOD.md: exactly how each metric was measured and which are eye-estimated vs computed.
- measure_interiors.py (and any helper scripts) that reproduce the computed parts.
- Delete nothing outside work\; leave work\frames in place (it will not be uploaded).
Final message: the headline table and the output paths.

# Rick interiors, measured: PARTIAL (stopped 2026-12-19 17:05 CT)

Worker: GPT Astra (`gpt-6.3-astra`) in Codex CLI 0.177.4, `codex exec --enable goals` (goals = persistent mode), workspace-write sandbox, CPU only.
Stopped on the coordinator's request because the PC's free RAM was 2.7-3.1 GB (render queue blocked).

## Done
- Shot detection script `measure_interiors.py` (`detect` mode): OpenCV decode, every ~3rd frame (fps/10 step), 72x128 thumbs, score = 0.5 x L1 of an 8x8x8 RGB histogram + mean abs diff / 160. Cut threshold 0.56, min shot 0.32 s.
- Detected and sampled (`sample` mode, middle frame per shot at 540x960) for videos 01-04 only:

| video | shots | median shot length |
|---|---|---|
| 01 | 15 | 4.10 s |
| 02 | 18 | 3.10 s |
| 03 | 25 | 2.20 s |
| 04 | 22 | 2.50 s |

- Per-shot records (start/end frame, timestamp, length): `work/01shots.json` to `work/04shots.json`. Raw cut scores: `work/01.json` to `work/04.json`.

## Not done (left)
1. Shot detection and sampling for videos 05-35.
2. Interior vs exterior classification and subtype tags (not started).
3. All per-shot metrics (light sources, key side, face shading, lit/shadow hue and b*, luma p10/p50/p90, saturation, object count, plain-wall %, ceiling %, env FX, framing).
4. Aggregates (Rick p10/median/p90), the 5 best examples per category, contact sheets.
5. RICK_INTERIORS.md, rick_interiors.json, METHOD.md.

No headline numbers exist yet.

## Resume
- The PC needs >= 5 GB free RAM first. Then run with one process and frames at most 480 px wide, one video at a time:
  `$env:CODEX_HOME='D:\AI\codex\home'; codex exec resume 01a29072-85f1-7ea1-93e9-d955e520a47b` with a message "continue; one process only, frames <= 480 px wide, release each video before the next".
- Or rerun the script directly: `D:\AI\venvs\astra-interiors\Scripts\python.exe measure_interiors.py detect` then `... sample` (change the 540x960 resize to 480x854 first).
- Full task brief: `PROMPT.md`.

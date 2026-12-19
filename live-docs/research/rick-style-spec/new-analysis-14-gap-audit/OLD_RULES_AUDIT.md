# Old-rule audit vs rules 559-571 (Dec 6 2026, owner asked 13:38Z to check every older rule)
Method: full read + keyword grep of RULES_CONSOLIDATED.md 1-558 (1e8kd9) by a review agent, spot-checked (72, 186, 187, 384, 474, 475, 532, 435 verified). Outcome folded into rule 572. Old text stays in the rulebook for history.

| Rule | Old (key numbers) | Conflicts | Action |
|---|---|---|---|
| S5, 8/188 | bed constant ~20 dB under VO; 14.4-18.6 dB | 571 | AMEND: 571 stem probe, swing 8-14.5 dB |
| 9, 186 | Montserrat Black, outline 4-6 px, +3 px shadow, cap 2.8 % H, box bottom 71.7 % H, 1-3 words | 567 | RETIRE -> 567 |
| 51 | DETAIL_STANDARD palettes 0.40-0.48 sat, >= 20 props, travelling transitions | 560/561/564 | AMEND: applies except where 559-571 set numbers |
| 52 | at most 1 hard cut, bridged dissolves | 564 | AMEND -> 564 |
| 72 | edge density >= 28 % (sobel>60) | 560 | RETIRE -> 560 + 563 |
| 74 | bushes rounded cartoon/drawn cards | 560 | AMEND: real 3D foliage |
| 117, 125, 207, 226, 294 | drawn/inked walls, wallpaper patterns, painted grain/AO grime, painted texture on every surface | 560 | AMEND: calm PBR near lens, detail at distance, no grime |
| 134/182, 302 | camera moving >= 85 % | 565 | AMEND -> 565 |
| 137, 180 | every join a dissolve 4-14 f | 564 | RETIRE -> 564 |
| 137/180/181 revise row | dissolves 3-14 f, median 8 | 564 | AMEND: mostly hard cuts, ~8 f dissolves |
| char spec head fill | #fbf4f1 takes scene tint | 562 | AMEND -> (253,244,243) |
| 187 | grade window luma 0.33-0.56, p98 >= 0.84 | 561 | RETIRE -> 561 |
| 187/251 night | night luma 0.25-0.33 | 561/563 | AMEND: deep blue, <= 2 % under 0.25 |
| 188, 246, 409, v1.6 header | 80-160 / 75-100 / 80-100 BPM | 571 | AMEND: 100-135 BPM, bass-heavy, no scoop |
| 192, 395, 508 | SFX 10-12/min; 8-25 peaks/min; 18-32 per 60 s | 571 | AMEND: 6.5-8 strong hits per 10 s |
| 215 | medium-shot f-stop 0.55-0.7 | 570 | AMEND: f-stop by sharpness ratio |
| 274 | p98 lifted to 0.86-0.88, soft knee | 561 | RETIRE |
| 291, 310, 345 | camera >= 0.8 m above eye / >= 0.8 m; group cam 2.4 m up | 568 | AMEND: lens 0.7-1.1 m, stagger in depth |
| 292 | payoff p98 >= 0.84-0.86 | 561 | AMEND: >= 0.98 outside poster quad |
| 307 | Laplacian variance >= 75 | 560 | RETIRE |
| 309, 406 | MS heads 28-36 % W; 15-36 %, CU 35-75 % | 568 | AMEND -> 568 |
| 314 | function words share a card | 567 | AMEND: <= 7 chars together |
| 335 header, 335a, 355, 411 | AgX Punchy skin tuning, G/R 0.92 B/R 0.83-0.86, cream heads | 561/562 | AMEND: Standard+MHC, (253,244,243) |
| 384, 385 | moving >= 80 % (85-95), fast 12-25 % | 565 | RETIRE -> 565 |
| 388, 389 | hook >= 40 px/f; 40-55 % beat changes by camera | 565/564 | AMEND |
| 391, 392, 418(b-c), 519, 527 | dissolves median 10 f, 79 % dissolves; portals >= 2/60 s; carry-across; 49 % hard | 564 | AMEND -> 564 |
| 396, 396a, 434(h), 437 | bed 14-19 dB; range 6-15; dips 20-26 dB | 571 | AMEND: 8-14.5 dB swing |
| 397, 414 | tone envelopes, p98 <= 0.985 | 561/563 | RETIRE |
| 399, 413, 434(f) | ink tiers 1-2, explainer tier | 559/560 | AMEND: PBR tier, 0 px set ink |
| 403, 407 | Montserrat-class; keep 72/307/186 | 567/560 | AMEND |
| 408, 427 | fast floor 8 %, target 01-19 median; caption 71.7-73.5 % with shadow | 559/565/567 | AMEND |
| 417 | classic/modern join presets | 564 | RETIRE |
| 424(b) | world text on every hero prop >= 1 s | 569 | AMEND: ~25 % of frames |
| 426(d-e) | AgX Punchy stays; caption drop shadow | 561/567 | AMEND |
| 432 | Antigravity findings 397-431 blocking | 559-571 | AMEND: except where superseded |
| 434(a,b,d) | detail lap_var >= 600; kinetic >= 80 %; caption shadow + scrim | 560/565/567 | RETIRE |
| 434(c) | B/R > 250 <= 8 %, diffuse <= 0.88 | 561 | AMEND: whites clip |
| 435 | always higher-activity end (1.6 s, fast 20-25 %, 3+ portals) | 559/564/565 | OWNER CARD |
| 436 | 27/28-row matrix | 559-571 | AMEND: re-base on rickcheck |
| 439 | output unsharp mask | 560/567 | AMEND: only if bands hold |
| 460 | pause pocket 8-12 dB | 571 | AMEND: stem probe decides |
| 472 | owner-taste overrides Rick rules | 559 | OWNER CARD (with 474/475) |
| 474 | drone joins >= 75 %, plain cut = FAIL, <= 2 hard cuts | 564/565 | OWNER CARD |
| 475 | scenes 1.5-2.5 s, >= 26/60 s | 564 | OWNER CARD |
| 485, 490 | 2D painted plates for storybook/coastal | 560 | AMEND: 3D + HDRI |
| 532 | >= 20 scenes, mean < 3.2 s | 564 | RETIRE (uniqueness -> 503) |
| 533 | < 3.2 s mean stays a target | 564 | AMEND: no target |
| 546 | bed_under 13-14 dB | 571 | AMEND: ~20 dB |

Unsure / follow-up: 182 (motion median metric), 190/141A (rubric should add rickcheck / newest five), 191 (high-angle quota vs low cameras), 312 (8-12 s take vs long-sentence cut), 398/400/415 (lit-pool relights may dip under 563), 419/487 (Dutch roll vs 565 roll share), 492/511 (inked props vs PBR sets), character ink widths vs G23 guidance, 200/320 poster-only clip limits (kept). Not in RULES_CONSOLIDATED.md and still to check: hicap/outcap in post_*.py, the rule-460 mix scoop presets, RENDER_SPEC_v2.0 numbers.

## Follow-up of the unsure items (Dec 6 ~14:45Z real clock), with data
KEEP unchanged; no conflict once checked:
- 191 dynamic angles: no Rick angle-type count contradicts it. Framing rule 568 already limits high cameras for character shots.
- 312 long take: compatible with the owner's 10:10Z order "scene follows narration". Plan it only where one narration passage carries 8-12 s.
- 419 / 487 Dutch roll: G22 measures roll *motion* (Rick roll-led 0.01-0.07 of frames). A static Dutch tilt of 12 degrees or less on a prop macro is a different thing, so both stand.
- 492 / 511 ink on props: G23 measured head ink only, and props have no data. Keep. T015 / T013 may add data.

AMEND, proposed (goes to the owner with the next approval batch; until then builders read them as guidance):
- 182 "preview motion median >= 4.5": the old metrics.py measure is replaced by rickcheck cam_moving / cam_fast bands (565) plus G22 drift share >= 0.63. "No static camera over 1.5 s" stays.
- 190 rubric gate: add `rickcheck.py` with both columns (24-video band and newest-five median) to the Gate-2 rubric. The 14 old dimensions stay as history.
- 398 / 400 / 415 lit pools and relights: allowed only while the whole video keeps dark_frames <= 0.02 (rule 563; Rick p90 0.016). A pool beat that pushes the total over 2 % is shortened or lifted.

# Characters track: pre-registration (written 2026-11-20 ~19:00 UTC, BEFORE any frame was selected or measured)

Definitions in force: v3 (new-analysis-2/_agent-prompts/definitions_v3_2026-11-20.md, sections 3 and 4) and v4 (new-analysis-3/_agent-prompts/definitions_v4_2026-11-20.md, section 5). Nothing here changes a tolerance; this file only fixes how the written tolerances are applied to each field, so that the application cannot drift after results are seen.

## Field list and how each tolerance is applied
H = head fill width (px at 1080 W) of the item at the frame being measured. When two measurements are compared, H_ref = mean of the two H values.

| field | unit stored | v3 tolerance (as used in motion_agree.py) | v4 tolerance (section 5) |
|---|---|---|---|
| H_px | px | max(2 px, 3 %) | 10 % (ratio-type: within 10 %; the 0.08 H clause does not apply to H itself) |
| head_aspect | h / w | +/-0.08 | within 10 % or +/-0.08 (larger) |
| torso_h_H, torso_w_H, leg_len_H, total_h_H | multiples of H | +/-0.08 H | within 10 % of the larger value or +/-0.08 H (larger) |
| arm_thick, leg_thick | px; also % H | +/-1.5 px | literal: within 10 % or 0.08 H (larger). NOTE stated before measuring: for parts thinner than 0.08 H this literal tolerance always passes; therefore a STRICT v4 line is also printed: within 10 % or 1.5 px (outline-style), and the status uses the STRICT line. |
| hand_pct_H, foot_pct_H | % of H | +/-3 % H | literal: within 10 % or 8 % H (larger); STRICT line printed too: within 10 % or 3 % H; status uses STRICT |
| eye_size_pct_H, eye_spacing_pct_H | % of H | +/-3 (percentage points) | literal 10 % or 8 % H; STRICT: 10 % or 3 % H; status uses STRICT |
| outline_lit_px, outline_shaded_px | px | +/-1.5 px | within 1.5 px or 25 % (larger) |
| arm_class, leg_class | closed list | identical | identical |
| eye_shape | closed list (dot / round / tall oval / wide oval / other) | n/a | identical |

"cannot measure" on one side and a value on the other = disagreement. Both "cannot measure" = not compared (n excludes it) but counted and listed.
Status: rule >= 99 % with n >= 20; guidance 75 to 98.9 %; uncertain < 75 %.

## Frame selection (fixed before measuring)
Script: /root/work/tools4/char_select.py (copied to new-analysis-3/_tools/). Item list = merged.json 'characters' of the 7 videos (first measurer), one item per entry, plus a distinct-character key. The shot containing measure_frame (pacing.json shots) is searched every 2nd frame; heads are found by a flat near-white disc detector; the item's head is the one at measure_frame closest in width to the first measurer's H_px (largest if H_px is null) and is tracked through the shot. A frame is eligible when: head fully inside the frame (>= 8 px from every edge); predicted body box (head top to head top + 3.6 H, width 2.4 H) inside the frame; no other detected head overlaps the body box; no caption text pixels inside the body box. Score = head width; the best eligible frame is frame 1, the best eligible frame at least 12 frames away is frame 2. If no frame is eligible, the best frame by score with the failed tests listed is used and the item is flagged "partial body".

## Known-answer gate
Each method is used on the real frames only for fields where it passes the synthetic known-answer set with error inside the v4 tolerance on at least 90 % of synthetic items; failing fields are reported, not used.

## Amendment S1 (2026-11-20 ~19:35 UTC; after a selection dry run on video 03 only, BEFORE any measurement)
Seen: captions are on in 100 % of frames (pacing.json caption_on_share = 1.0) and sit across the lower body of most characters, so "no caption pixel in the body box" made 21 of 23 items ineligible. Changed: a frame is eligible if caption pixels cover <= 5 % of the body box (the covered share is recorded per frame). Identity: when the first measurer's H_px is null the second measurer's H_px is used as the size hint (identity only, never as a value); an item whose detected head width is outside 0.67..1.5 x the hint is flagged identity_ok = false and reported, not dropped. No tolerance changed.
Amendment S2 (~19:45 UTC, before any measurement): the dry run showed the tracker hopping between neighbouring heads (four different courtiers of #14 f690 ended on the same head). Tracking gate tightened from (max(40 px, 0.8 w), width ratio 0.6..1.6) to (max(12 px, 0.35 w), 0.8..1.25) at half resolution, frame step 2.

## Amendment M1 (~20:25 UTC; after the first real-frame run of A2, no tolerance changed)
Seen on real frames: A2's row/column profile walk bridged across the head OUTLINE into bright backgrounds (white walls, sky) because the bridge test only asked for fill-level luma beyond the dark run; A2 head width read 10-50 % wide on 40 items. Change: a dark run may be bridged only if the far side lies inside the detected head box grown by 5 %. A2 was re-scored on the synthetic set and re-run on all frames; the first A2 results are kept in scratch (measure_AA2_A2v1.json, measure_mf_A2v1.json, known_A2_v1.json) and both are reported.

## Amendment M2 (2026-11-20 ~20:30 UTC; POST-HOC, added AFTER the per-item results of A, A2, B, first and second measurer were seen)
Requested by the orchestrator. It adds population statistics and changes no earlier number or tolerance. Status of anything derived from it: population-level guidance at most, never rule.
- Per field and source (A, A2, B on frame1 of each selected item; first and second measurer on all their logged items, 0/null = not measured): median, P10, P90, n, and a bootstrap 95 % interval of the median (2000 resamples, seed 2026112004).
- Pairwise median differences, each tested against the v4 strict tolerance.
- Per item: does at least one pair of A, A2 and B agree (v4 strict)? Rate = such items / items with >= 2 values. Consensus value = median of the agreeing methods' values.
- Tool: _tools/char_m2.py. Output: m2_population.json; also added under the key M2_population_level in results.json and clone_sheet.json.

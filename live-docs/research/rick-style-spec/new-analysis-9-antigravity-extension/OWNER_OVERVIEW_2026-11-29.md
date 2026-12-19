# Antigravity extension run: what we learned and what changed (Nov 29 2026)

## The surprise first
Antigravity worked from an OUT-OF-DATE copy of our documents on your laptop (guide v1.37, rules up to 396b). It said so itself ("rules 397-412 absent on disk"). So several of what it called "gaps" (tone bands, vignette, ink tiers, relights, cast shadows, hook) were already fixed on Nov 27. I checked each of its 37 findings against the real rulebook first, and I refreshed the laptop copy (rules to 428, guide v1.40) so the next run starts from the truth.

## What I measured myself (not just taking Antigravity's word)
- Brightness of the 9 new Rick videos: my measurer matches Antigravity within 0.01 on every one. Safe to trust.
- Camera speed: the three measurers disagree again. On the same videos Antigravity says 1.3 % of frames are fast, I get 7.2 %, Gemini got 15 % on the older ones. So I did NOT lower our camera-speed floors, which would have loosened the rule written because our renders felt dull.
- Our own finished renders (Barcelona, Nuremberg, Cape Cod): detail is inside Rick's range but about 40 % under his richest videos; and all three are plain daytime grades. Rick's darkest second is 0.07-0.24 brightness, ours is 0.32-0.36. We never "go dark" the way he does for night, tunnel and space scenes.

## Adopted (rules 413-427, all guidance grade, labelled single-measurer where true)
1. Brightness depends on genre: night/space videos 0.22-0.34, daytime/office 0.38-0.62 (old rule said 0.30-0.54).
2. Vignette range widened (0.05 spotlights to 1.05 open sea).
3. Hook: a fast scale flip OR a state shock (iris, wipe, lid lift) in the first 3 s; 4 of 9 new Rick hooks are shocks, not fast moves.
4. Two edit styles named per video: classic (0-2 hard cuts) and modern escalation (5-8 hard cuts after about 25 s). Rick's newest uploads use the second.
5. Portals: up to 250-360 px/f for 10-15 frames are allowed; nine portal types catalogued; one new one per video.
6. Macro prop shots with shallow focus (max 2 per video), one reflective surface (puddle, blade, glass) per night/PBR build.
7. Blasts, steam, sweat as flat inked 2D sprites; long holds only for reading data, wide walk-offs, split screens.
8. Fourth set-ink tier (2.5D explainer), prop-state continuity log, scale-breaking charts, readable world text, hard transient on the first action.
9. Corpus facts in the guide: 4 things never change in 33 of 33 videos (3-beat hook, caption spot and stroke, asymmetric dark outlines, zero grain); three looks; 66 new vocabulary terms.

## Not adopted, with reasons
- Lower camera-speed floors (measurers disagree).
- "Use VP9 All-Intra like Rick" (that is the file format YouTube handed our downloader, not Rick's master).
- Caption dark scrim (Rick does not use one; his black outline does the work).
- Bed ducking of 20-26 dB (it is a voice-minus-music gap, not music swing; sidechain ducking stays banned).
- Raising the detail gates to 600/700 (different measurement than our wall-patch rule; shown as a reference number only).

## Your decisions needed (held, not in any build)
H4. Indoor directional shadows and window light falling across characters (like Rick #26, #29), extending your Nov 27 outdoor-shadow approval indoors.
H5. Comic colour and rubber-limb gags (red panic room, rage-red or plum faces, blush, stretched falling legs) as named 2-4 s FX cards, never made by the grade.
H6. Optional thin pale rim around characters in busy rooms (one Rick video of 33).

## Where everything is
research/rick-style-spec/new-analysis-9-antigravity-extension/ (evidence, spot-check, RENDER_SPEC_v1.8, change report, backups); rules on mvp-media branch claude/project-thread-t8s9uf; gap report entry AD; guide v1.40; task prompts section AM.

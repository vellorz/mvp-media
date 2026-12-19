# Barcelona cast gate (rules 329, 330, 331-336b, 351, 353a)

**Result: PASS (24 of 24 kinds; 10 of 10 asset/set sheets)** on the real rig. Checked Tue Nov 24, 08:40Z.

## Files
- `REFERENCE_SHEETS/cast_sheet.jpg`: all 24 kinds WHOLE (head, torso, both arms with mittens, both legs and feet) rendered by `lib.char()` (the code the video uses), beside Rick frames #10 f606, #10 f771, #23 f665, #22 f1293.
- `REFERENCE_SHEETS/heads_sheet.jpg`: head turns L3..R3 + back view, hats tilted at 3/4, approved facial hair, expression range.
- `REFERENCE_SHEETS/castcheck.txt`: missing-limb + proportion + shoulder-join check output.
- `REFERENCE_SHEETS/A01..A04, S01..S06 *.jpg`: rule 330 sheets for every new asset and set, each beside 2+ Rick frames with a PASS/FAIL list; `RESULTS.json`.

## Body numbers (rule 336(a) build targets on the neutral sheet, H = head width)
| | torso | legs | total | torso width | widest row | hem vs widest |
|---|---|---|---|---|---|---|
| all 24 kinds | 1.00 H | 1.29 H | 3.29 H | 0.80 H | 52 % down the torso (middle third) | narrower |
Targets: torso 0.95-1.05, legs 1.20-1.30, total 3.2-3.35, width 0.6-0.85, widest in the middle third, hem narrower. All PASS.
Rig: DC rule 336 fix (z0l0eh 09eca41) ported onto the d5lr4u motion-library rig; BSY 1.035 (1.045 put legs on the 1.30 edge on this rig); arms ARM_Q 0.91, AW 50, legs LW 30. Rule 341 unlit ink in card_mat.

## Cast (24 kinds; 12 founders + doubters, clerk, team, English side, today's vendor and visitors)
| Kind | Role | Look | Faces |
|---|---|---|---|
| hero / heroH / heroK | the young Swiss guy (boater / hatless / 1899 white shirt) | pencil moustache, side part, bow tie | full library ("all") |
| pal, palK | Swiss pal (street / white shirt) | walrus moustache, bowler | all / named list |
| engA, engB | the two English brothers | toothbrush and chevron moustaches, flat caps | named lists |
| german | the German | curled moustache, bowl cut, bowler | named list |
| locA-locF, swiss2 | local founders | droop, topknot + stubble, curly, cowlick + goatee, bangs + toothbrush | named lists |
| gymA, gymB | gym doubters (quote: lipsync on the quoted words only) | striped gym tops, spiky / messy hair, chevron moustache | named lists incl. talk mouths |
| clerk | night clerk | king moustache, bow tie | named list (sleepy, asleep added) |
| engT1, engT2, keeper | English side (green), our keeper (white) | plain kit1899 shirts, no crest/stripes/number | named lists |
| vendor, tourW, tourM | kiosk vendor and two visitors today | flat cap; bob; trucker cap | named lists |
Rule 351: only hero/heroH/heroK/pal use the full library; everyone else has a named list.
Owner bans honoured: no big beard block (gymB's full beard swapped for a chevron moustache at this gate), no long-hair slab, no sideburns/afro.

## New library items (rule 334)
boater3d hat; kit1899 shirt cue; props ball, dumbbell, suitcase, redrawn newspaper. Logged in FINDINGS.md.

## Fixes made at this gate
- Stadium crowd (S18) read as grey rows on the first stills: now big bright figures on upright stepped cards; reads as a packed crowd (S05_stadium sheet, PASS).
- Sky domes on the velodrome, stadium and Rambla sets were raised so no dome edge shows when the camera looks up.
- gymB's full beard (banned look) swapped for a chevron moustache.
- Heads cut by the frame edge (C4 probe): 324 sampled frames before, 36 after. The 36 left are all walk-ins and runners entering from off frame (S09 arrivals, S13 drill, S17 runners), not standing characters.
- Newsroom/gym window frames sat in front of the window views; moved behind them. S04 and S08 hero reframed into shot; a street lamp that hid the S09 group moved along the pavement.

## Still to run before the render (not part of the cast gate)
Rigcheck and shadow-pair probe (running now), poster quad and post test, skin ratio on the graded frames (355), owner's-eye pass by a non-builder after the render.

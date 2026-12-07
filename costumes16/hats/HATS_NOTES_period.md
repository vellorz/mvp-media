# C16 hats H5 — period + head-wrap types (hats_period.py), Dec 7 2026

Built from the outfit-library notes (LIB_NOTES_22_25 / LIB_NOTES_23_old). Every part has volume (lathes, tubes, solidified shells), with no single flat slab (owner 20:19Z, bicorne). Sheet: new-analysis-16-costumes/hats/c16_hats_period_vs_rick.jpg (Rick | ours front | ours 3/4). Rick crops: /home/user/c16/hats/rkc/<fn>.png. Render: `run_period.sh <fn>...` (hatrig, seat from SEAT); `sheet_period.py OUT fn...`.

| fn | Rick source | seat | verdict | notes |
|---|---|---|---|---|
| spikehelm | #22 t40.3 F (enemy22_yellow) | .36 | near | rounded cone 0.56 D, dark spike, dark band + light rivets (Rick reads dark, not gold as LIB note said), side/back flap shell 0.30 D. Rick flap is an ear flap with a rivet; ours is a continuous skirt |
| kabuto_horns | #22 t40.3 small (warlord22) | .30 | near, INFERRED | seen small. Rick reads as a black bowl with a wide flat brim + gold kuwagata + gold mon; added brim 1.44 D with gold edge. Shikoro lames maybe not in Rick |
| kabuto_antler | #25 t57.3 F (general25_antler) | .30 | near | 2 x (beam + 3 tines), tips 1.45 D; Rick tines curl inward more, beams thinner |
| whitecone | #25 t42.3 F (whitehat25) | .30 | near | 1.0 D cone + 0.12 D dome tip, band, brim. Rick: straighter sides, slightly forward lean, a bit greyer |
| officialplume | #25 t16.3 F (captain25) | .24 | PASS | black brim 1.38 D upturned rim, red ridged fringe dome, gold zigzag, gold knob, teal feather with an eye. The Rick feather leans more and is flatter |
| coif | #22 t7.3 F (soldier22_blue) | .36 | near | white skullcap, rolled hem. Rick's hem sits lower, with hair showing under it (hair card) |
| hachimaki | #25 t36.3 crowd (headband25) | .22 | PASS, INFERRED (small) | FRONT-HALF band (flat head card), Y x0.55, tilted 12 deg, knot + tails on the viewer's right. Band ends overhang the outline by ~0.02 D |
| kettle_soldier | #22 t7.3 F (soldier22_green) | .36 | PASS | crestless kettle, dome 0.48 D, brim 1.41 D, dark band + light rivets (a standalone fn, not a kettle parameter) |
| balaclava | #13 t51 F (burglar13) | .50 (origin = head centre) | PASS | ribbed plum-black shell 1.12 D, Y x0.42, face window 0.60 x 0.32 D. The beard is a FACE item. At 3/4 the static test disc pokes out, so the head card must turn with it |
| goggles_up | #08 t20 F (hawaiian08) | .26 | FAIL/near | mask tilted back 62 deg on the crown, with a front-half strap. Rick's mask is bigger, sits higher and is seen more from above, with the lens reading as a large pale oval. Needs another pass |

Open:
- The red/gold colours are by eye from compressed frames (INFERRED).
- No hat-motion keys are built in. Give each child its own action copy (Reykjavik finding).
- In full scenes, ink with hatink_layer.setup() (not Freestyle on the main layer).

## v2 fixes (Dec 7 ~21:15Z), sheet c16_hats_period_v2_vs_rick.jpg (changed hats only), 2 rounds each
| fn | change | verdict |
|---|---|---|
| goggles_up | oval 0.84 x 0.48 D (was 0.62 x 0.26), frame tube 0.048 D, tilt 56 deg (was 62), centre 0.05 D under the head top; strap 0.075 D tall to the head edges | near-PASS (Rick's frame is paler, and his lens reads more see-through) |
| whitecone | linear taper, band 1.0 D to top 0.48 D, H 1.05 D, low round top, grey (192,192,194), thin dark brim | near-PASS (Rick leans forward a little and his right side is darker) |
| spikehelm | two separate ear flaps (0.85 rad, hanging 0.40 D, centred 0.45 rad forward of the sides, dark rim + 3 rivets), no skirt | near-PASS (Rick's dome is lower and wider) |
| kabuto_horns | kuwagata = a wide tall thin V (tube 0.016 D, tips 1.2 D) instead of loops | near-PASS (INFERRED, small source; tips leave the test frame) |
| kabuto_antler | beams 0.020 D out to 0.78 D, tines 0.016 D curling inward | near-PASS |
Pre-v2 copy: /home/user/c16/hats/hats_period_pre_v2.py (scratch).

## v3 (Dec 7 20:50Z, owner pins on the v1 sheet)
- coif REMOVED (owner: "dont include this").
- balaclava: "side angle bad" -> HEAD-LOCKED (root["headlock"]): never yaws with the body (rule 605, head cards stay front); the 3/4 look slides the face window 0.12 D (G152). Window = boolean rounded rect 0.60 x 0.34 D, r 0.07.
- goggles_up: "both look bad" -> head-locked; the frame sits on the head top (lower rim over the head), tube 0.045 D, oval 0.92 x 0.44 D, clear lens (alpha .22), strap behind the card + side stubs, yellow snorkel on the left. hatrig: HATLOOK env + lookdx/lookyaw for head-locked hats.
- Sheet hats/c16_hats_period_v3_balaclava_goggles.jpg
- v4 (owner 20:50Z "goggles not in front of forehead"): the ring was centred on the card plane, so its back half hid behind the head. Now the whole ring sits 0.26 D in front of the card, over the forehead above the brows (oval 0.64 x 0.34 D, tube 0.04 D), with the strap out to the head edges at ring height. Sheet hats/c16_goggles_v4_vs_rick.jpg

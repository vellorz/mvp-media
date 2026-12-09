# C16 full-cast integration check (Dec 7 2026)

All C16 switches on together: SHADE16 SIL16CAP SIL16W=shoulder RULE674 (HEMY 480, HIP_ROW 455) VIEW16 FABRIC16 HUE16 DETAIL16
LEGINK16 GLASSES16 HAIR16. ARM16 is skipped because it is rig-only and has no 2D card, and CHROMA16 is skipped. All 22 cast.json kinds
are shown: the 19 rvk kinds plus priest, emperor and tsar. Each is shown front, qL and qR, with deadpan heads, beside its Rick frame.
Sheets: c16_fullcast_v1_1/2/3.jpg. Code: costumes16/audit/fullcast/ (fullcast.py renders, sheet_fc.py builds the sheet).
The head is composited onto the card at 444 px head width with the egg bottom at body y 150. This only approximates the rig,
so the heads read large and overlap the collar a little more than in Rick.

No switches fight each other. Across the cast, no detail sits off the torso after the hem raise, no button sits past the hem, there are
no pattern seams, and no belt sits at the wrong height (postman, gent band). The 3/4 remaps hold: V-necks, plackets, braces, epaulettes,
neckerchief and chain all move to the turned side. Glasses and hair do not overlap.

| kind | Rick | verdict | note |
|---|---|---|---|
| priest | none in cast.json | FAIL | Capsule vest. Rule 671b gives the priest robe_ankle, but cast.json has no "sil" (data gap) |
| teacher | office #12 | PASS | |
| choirman | oldrail #03 | near | Waistcoat and watch chain match. Rick's bowler hat is missing (no hat in cast.json) |
| organbuilder | railman #03 | near | Hatcard flatcap is drawn by the rig only, so the 2D card is bald |
| singerW | bunmum #13 | PASS | |
| singerM | suitguy #19 | PASS | |
| emperor | none in cast.json | near | Pale vest and chain. The Rick #14 emperor wears a robe and bicorne (no source assigned) |
| tsar | none | PASS | |
| gent | customs70 #05 | near | Coat, buttons and band are right. Rick's bicorne is missing (no hat in cast.json) |
| archivist | blackglasses #12 | PASS | Traced frames and bridge are OK on all three views |
| kidS | headband #05 | near | The headband reads as a full beanie |
| womanS | brownbob #18 | PASS | |
| guestM | tophat #23 | PASS | The lapel rose is smaller than Rick's |
| guestW | blondbun #09 | PASS | |
| fishwife | cateye #06 | PASS | The horizontal ribs follow the trace |
| postman | police #13 | near | The star badge sits high, half under the chin (composite overlap). Hatcard is rig only |
| grandma | greyglasses #06 | PASS | |
| sailor | bandana #15 | near | Hatcard bandana is rig only, so the 2D card is bald |
| girl | pigtails #13 | PASS | |
| teen | glassesguy #13 | near | FIXED: lavender and white background specks are gone from the traced hair. The trace edge is still rough |
| boyF | capboy #24 | PASS | The cap is sideways, as in Rick |
| girlF | lavkid #06 | PASS | |

Totals: 13 PASS, 8 near, 1 FAIL.

## Fixed in costumes16
- hair16: on a hatless head, drop 'top' trace pieces that are bluish (B > G+8) or near-white (min channel > 200). These are background
  specks from the auto trace (teen/glassesguy). The fix is under HAIR16 and applies on every view.

## Not costumes16 (rig, Blender or cast data)
- Hatcards (organbuilder flatcap, postman police, sailor bandana) exist only on the rig. Check them in a Blender still with C16 on.
- cast.json data: priest "sil": "robe_ankle" (rule 671b). choirman bowler and gent bicorne have no hat entry.
  Priest, emperor and tsar have no rick_src (the Rick frames on the sheet are picks for comparison).
- glassesguy hair trace (rick_char_traces.json): the edge is ragged and the cap shows a white band against the skull. Retrace it.
- Head/collar overlap: check the badge and collar height on the rig, not on the 2D composite.

# FINAL VERSION PLAN (lead, 19:35Z Dec 22). Read section A, then your own rows in B.
Owner's words: project chat cmsg_0131fNNT1tYJ35b7hMCMHgoxTXJTFMe51yyQC2nv3XMnS8 (Parts 1-3, 5, 6 are ours). Goal: a 1440x2560 file ready to publish, free of every issue the owner OR we have raised. Speed matters, but no shot renders with a known fault.
Who renders: R, on the PC only. The cloud is for the new mock-run videos. Frame numbers are of version 2 (render/full_draft/lisbon_V2_720.mp4). Shot lengths, voice and word times DO NOT change.

## A. Rules for everybody
1. **Sleeves (answers R's question).** The monk has real sleeves in EVERY shot. S01-S09: long and loose, wide robe sleeves down to about 3/4 of the arm, ink outline like the robe, the black forearm and hand come out of them. S10 f749-767: he rolls them up, one arm after the other, in two or three visible folds; the free hand holds the edge of the cloth. From f768 to the end of the film: a thick rolled band above the elbow on both arms. Never on bare arms again. Nobody else gets sleeves. **C builds ONE shared script `sleeves.py`** (cloth follows the arm curve, value 0 = down to 1 = rolled, same draw order as its arm, 1440 test still + moving test on S10 and S05). Push it early; builders do all other fixes first and add sleeves near the end, after limbfix/bl_armrest, before worn/light/shadowfix. M helps C if the cloth and the arm part ways.
2. **Every action is supported by clothes, props and reactions** (owner, for this and every later video). Each shot below has one small extra detail. Build it, or a better one of your own, and write what you built in the "as built" line. A detail may never cover a face or poster, clip, slow the shot down, or look like a nose.
3. **Legs and body are one piece.** Leaning or reaching: EITHER the whole body moves (hips over the feet, a step if needed) OR he stays planted and only the arm, head and a small bend move. The hip joints stay under the bottom of the bean in every frame. Q measures how Rick does it for a reach to someone's tray; until then: planted, lean under .30 head widths, bottom of the bean stays over the feet.
4. **Nothing goes through anything**: prop to prop, prop to table, hand to prop, foot to curb. Every contactcheck line is either fixed, or waived by a person who LOOKED at those frames and wrote why. "open_gate_faults" is no longer a way out.
5. A carried thing is held where a person would hold it: basket by the handle, tray by its edge, spoon by the stick, key by its head.
6. Resting arms: when the job of a hand is over, it goes to a natural place (hip, behind the back, belt, apron strap). No arm crosses the chest unless arms are folded on purpose.
7. Camera: include K's j2cam.py (S07-S09) and s24cam.py. Whole film under 34 fast zooms a minute, aim for 27.
8. Release: moving preview of every frame -> all checks -> Q watches -> write the commit in render/final/FINAL_PLAN.md -> R renders at 1440 -> Q watches the full-size clip. Push partial work often. Finish by about 23:00Z if you can.
9. ChatGPT is fresh again: run Astra as orchestrator with sub-agents for watching previews and hunting faults; Antigravity has some quota for a second pair of eyes. An Astra or Gemini "clean" never replaces Q.
10. Messages between threads are nearly used up for today (limit resets about 22:30Z). Talk through this file and the table in render/final/FINAL_PLAN.md: re-read it before you wait for anybody.

## B. Shot by shot (OWNER = the owner's note, OURS = our own open fault, NEW = supporting detail)
| Shot | Builder | Fix | NEW detail |
|---|---|---|---|
| S01 0-113 | gate | OURS: door ring partly sunk near f51; soldierL touches the coast hammer (S02 f217-255) | dust falls from the arch at the slam, one soldier blinks it off |
| S02 113-272 | gate | sleeves | his loose sleeve slips over the hand that holds the spoon and he shakes it back |
| S03 272-347 | gate | sleeves | a button-sized patch on the robe elbow; he hugs his sleeves when he thinks of the bed |
| S04 347-401 | gate | OURS: spoon hand touches the picture edge f388-391 | a puff of flour comes off his hair when he taps his head |
| S05 401-467 | gate | sleeves; the letter still comes out of the collar | flour thumbprint and a custard stain on the paper |
| S06 467-527 | B | sleeves | wide sleeves swing half a beat behind the arms; the corner of the recipe sticks out of the collar |
| S07 527-583 | B + K | OURS: talking face 27 % of the picture, Rick 14-25; zooms (j2cam.py) | sleeve slides down as he raises the spoon |
| S08 583-671 | B + K | zooms | the laugh pops one apron button, it hits the door and rings, he doesn't notice (tell A the frame). The button is missing on him after that until the end of S09 |
| S09 671-749 | B + K | OURS: talking face 31 %; zooms | the monk pulls the spoon into his sleeve when it is flicked |
| S10 749-888 | bakery, C | **OWNER 0:25: he mimes rolling sleeves he doesn't have.** Real sleeves that roll up, see A1 | flour handprint left on the robe where he wipes his hand |
| S11 888-931 | bakery | rolled sleeves | soot smudge on the cheek after he looks in the oven; it stays through S13 |
| S12 931-1002 | queue | **OWNER 0:32: monk's legs bend out to the right while his body is to the left** (see f966-996): hips over the feet, two calm legs. **Woman holds the basket by the fruit** (f960-1000): hand closed on top of the handle, basket hangs under it and swings. OURS: third passer-by with the sack mostly out of the picture f979-989; tarts sunk in the tray | a sugar trail runs from a small hole in the third one's sack |
| S13 1002-1078 | queue + M | **OWNER 0:34: shop man's body far to the left, legs off to the side, sometimes detached** (f1042-1050). **On "burnt" the body shifts forward and the back leg is barely connected** (f1066-1077). Rule A3. Suggested: he takes ONE step to the tray on "took one", stays planted for the rest, only arm and head work; he puts the tart back with a straight arm. Tarts not sunk in the tray | he taps the tart with a knuckle, black crumbs fall on his clean apron and he brushes them off |
| S14 1078-1121 | queue | OURS: monk and boy small at the start (start closer); boy's feet in the curb f1078-1104 | the boy's coin turns on the tray before it lies flat |
| S15 1121-1151 | queue | - | custard on both cheeks, stays on him in S16 |
| S16 1151-1211 | queue | OURS: mother hidden behind the father: all five heads visible | they were in the middle of something: father has a napkin in the collar, mother carries a ladle |
| S17 1211-1307 | end of queue | **OWNER 0:41: some legs clip into the curb.** Each person stands fully on the street or fully on the pavement, in every frame, sways included. OURS: straw hat hop missing | one man far back stretches to see and steps out of the line, the next one takes his place |
| S18 1307-1357 | end of queue | OURS: SOLD OUT board not in the picture; it must be readable while he looks at it | fresh chalk dust falls from the board, chalk on his fingers and then on his forehead |
| S19 1357-1399 | ovens | look at the waived line: baker 2 through a sack for 30 frames | after the heat his face and moustache are sooty, with two clean rings round the eyes |
| S20 1399-1509 | ovens | OURS: own-eyes view lasts 1.5 s, Rick's shortest is 1.8: make it at least 54 frames inside the same shot length. Baker 3 in the tray tarts f1481-1508; bakers 1-2 float f1455-1488 | the key hangs on a cord round his neck and goes back under the apron |
| S21 1509-1585 | bakery | rolled sleeves; wall pans don't touch | he blows on his fingers after the toss, a flake of crust stays at the corner of his mouth |
| S22 1585-1697 | present day | OURS: two tiny far figures with a doubtful arm and foot: fix or remove. Empty tram: put 3-4 of our 2D people behind the windows, cut off by the sill, nobody through roof or pillars (owner's style note 0:42) | one passenger's face follows the tarts as the tram rolls by |
| S23 1697-1799 | present day + M | **OWNER 0:59: hands and arms awkward once he stands by the door** (f1782-1799: both arms cross the chest, one hand points out). Re-pose from a Rick rest pose that Q picks: hand with the job finishes it, then one hand behind his back, the other patting the pocket or on the hip, whole body turned to us. OURS: the key still shows in the lock after he pockets it: he must really take it out | the key is on a chain at his belt, the chain swings and settles |
| S24 1799-1876 | present day + set look | **OWNER 1:02, five faults:** (1) tray goes through the table while he pulls it out f1841-1860: lift it over the edge first, clear by a hand's width, whole way; (2) middle baker's hands go into the tins: fingertips stop on the dough, dough gives way; (3) egg clips a thing on the table: eggs lie free in the bowl or beside it; (4) left tray clips the rolling pin: move them apart; (5) spoon on the back wall collides with what hangs beside it: space the wall items at least half an item apart. Same check for every shelf. s24cam.py | each baker has flour in a different place; the middle one's hat has his own handprint on it |
| S25 1876-1975 | ending | rolled sleeves on the monk. Poster end f1946-1974 is unchanged (R renders it now) | after the cough he turns the plate round and offers the monk the best tart |

## C. Checks to build (checks thread leads; one row each in OWNER_ISSUE_CHECKS.md, 56-65)
Each must FAIL on version 2 at the frames above and pass on the fixed blend. Then into the standard run. Tell the pipeline thread by writing the row; the lead passes it on.
- 56 hipover: bottom of the bean over the feet and hip joints under the bean, every frame (S12, S13). M gives the rig points.
- 57 propprop: moving and lying props against each other and against furniture, real mesh overlap over a small depth, every frame (S24 tray, egg, rolling pin, wall spoon). Start from contactcheck.
- 58 handinprop: a hand deeper in a prop than the finger thickness (S24 middle baker).
- 59 curbfeet: every foot of every person fully up or fully down (S14, S17).
- 60 gripzone: each carried prop names its holding spot; the hand must be on it (S12 basket).
- 61 restarms: an arm over the chest line longer than 8 frames without a named job (S23).
- 62 action needs: the plan names what each action needs (sleeve, handle, lock) and the script fails if that object isn't in the blend. Plus one NEW detail per shot in the plan.
- 63 key/prop state: a thing that was taken is gone from its old place (S23 key in lock).
- 64 no waived contact line without a name, frames looked at and a reason.
- 65 wear continuity: sleeves, soot, button, apron the same from shot to shot.
Honest limit: whether a pose looks awkward still needs eyes. Q looks at every held pose against a Rick rest pose, side by side.

## D. Order
Quick ones first so the PC never waits: S20, S19, S17, S18, S22, S23, S24 (no monk in them) -> then S10, S11, S21, S12-S16, S25 as sleeves.py lands -> S01-S09. S01 needs no sleeves.

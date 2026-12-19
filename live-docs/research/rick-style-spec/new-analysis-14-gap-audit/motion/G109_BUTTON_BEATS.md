# G109 Sentence-end holds and where the next shot starts
Dec 7 2026 13:21Z. Kit plan92/btn.py (Rick) and btn_ours.py (rvk4c + vo_final.words.json). Shot change = hard cut (mean abs frame diff > 22) or dissolve (8-frame diff > 28) on 90x160 grey frames. Dissolves are found late, by about 4 f.

| | N | hold after the sentence-end word (f, from ~word end) | shot change vs the NEXT word's onset (f) |
|---|---|---|---|
| Rick #06, #08, #11, #12 | 66 | median 8 (IQR 3-14) | **median 0 (IQR -3..+4)** |
| ours rvk4c | 18 | median 7 (IQR 0-19) | **median -3.5 (IQR -11..-2)** |

## Findings
1. Rick's sentence-end beat is just the natural VO pause. The next shot arrives ON the first word of the next sentence (0 f, within -3..+4 f). Longer holds (26-80 f) are rare (5/66). They come at a punchline ('happens.' #06, 26 f, the face peeks with eyes open) or on a slow-push story beat.
2. Ours cut a median 3.5 f BEFORE the next sentence, and often 8-20 f before ('bare.', 'Eve.', 'books.', 'worked.'). The picture changes into silence, and the new sentence starts over a shot that has already settled. Rule 564 says "joins sit on a sentence onset" but gives no frame tolerance, so this slips through.
3. Our audio/word alignment in rvk4c is only checked to about 0.2 s. If the VO sits 6 f late in the mp4, ours is even earlier (-9.5 f median).
4. Punchline holds in the bursts (#11 'winner.', #12 'nothing.', #06 'happens.'): the face swaps 0..+5 f after the word (eyes close, a grin, a peek). The camera keeps its slow move; there is no sting, and no new body move.

## Candidate PS15 (not carded; joins/transitions are shared with the sets thread)
Joins on a sentence onset land -3..+4 f of the first word's onset. The gate is btn_ours.py median within -2..+2 and IQR inside -4..+5.

## Dissolves at sentence joins (by eye, 30 fps bursts, 13:24Z; n = 5 dissolves + 1 continuous move)
| join | next sentence | dissolve start | dissolve fully in |
|---|---|---|---|
| #12 'gone.' | 'His chair' 45.04 | 45.14 (+3 f after 'His') | 45.31-45.37 on 'chair' (45.21, +3..+5 f) |
| #08 'rent.' | 'So Jerry goes' 44.10 | 44.20 on 'Jerry' (+3 f) | 44.43 on 'goes' |
| #06 'things.' | 'Under the glass,' 23.00 | 23.20 on 'the' (+6 f) | 23.33 on 'glass,' (0 f) |
| #08 'skull,' | 'Landlords take' 8.40 | 8.53 (+4 f) | 8.73-8.77 (just before 'take' 8.90) |
| #06 'mom.' | 'So when his friends' 30.96 | 31.19 on 'his' | 31.33 on 'friends' (0 f) |
| #12 'went.' | 'You see,' 49.12 | no join: the same shot keeps panning | |

**A dissolve does not start on the sentence onset.** It STARTS 3-7 f after the first word and is FULLY IN on the first content noun of the new sentence (0..+5 f), over 4-8 f. A hard cut lands on the first word (-3..+4 f, n = 10 in btn2.py; that n is small). For PS15, measure a dissolve from its END (fully in) to the first content noun, and a hard cut from its frame to the first word.

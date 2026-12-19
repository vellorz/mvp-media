# G123 Entrances and exits inside shots (Dec 7 15:15Z)
Catalog: 17 of 759 rows (2 %) are in-shot entrances/exits, so Rick mostly CUTS to characters already in place (pre-posed, G93). Bursts (30 fps, /root/g61/v123): #05 10.3, #12 12.3, #22 43.3; catalog rows #16 0.0/16.5, #06 25.5, #03 56.5, #07 5.5, #25 12.5/23.5; earlier G83 (run past lens), G96 (walk toward/away).

| type | example | how | timing |
|---|---|---|---|
| camera brings them in | #05 10.6 'Wait,' | a slow pan/pull reveals the second man ALREADY in his lean-talk pose; he crosses the frame edge f9 and is fully in f13 | settles 1 f before his first word ('Wait,'), mouth starts on the word |
| creep/walk in from the side edge | #12 12.3 'vacation.' | shot opens with the head already at the edge; leaning creep walk in ~10 f, stops in a 20 deg lean-in toward the other character | lean lands -2 f before the stressed word, held ~5 f, back upright in 2 f |
| rise into frame from the bottom (peek) | #22 43.6 'and closer' | new shot opens with only the helmet tip above a parapet; SLOW creep-up ~12 f (tip, then eyes), then a FAST 4-5 f pop to full height with arms out | full reveal lands ON the stressed word (closer), held |
| walk across into a set | #16 0.0, 16.5 | side/3-4 walk from the frame edge to the counter, camera static | stop on the noun of the place / first word of the next phrase |
| exits | #03 56.5, #07 5.5, #25 23.5, G83 | out of frame mid-stride (side), slide out as the camera moves away, dive off frame, run past the lens; the cut usually comes BEFORE the body fully leaves (2-6 f) | exit starts on the verb, cut on the next phrase |

Rules of thumb (INFERRED, n~9): an in-shot entrance is the exception (2 %); the entering body is already in its acting pose at the frame edge (no walk cycle ramp-up from rest); the arrival pose lands on/just before the character's first word or the stressed word; peeks are slow-then-pop; exits get cut before they finish.
Ours: rvk6 shot plan has no entrances/exits (characters placed at the cut), which matches Rick's 98 %. lib.walk(ch,f0,f1,p0,p1) can do walk-ins but has no "already in pose at the edge", lean-in stop or slow-then-pop peek helper. Small gap only if a script needs an entrance.

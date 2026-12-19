# G128 PRE-POSE SHARE (Dec 7 15:39Z)
Question (supports card 626): when the catalog labels a body change (M1/M2), is the pose already held when the shot opens (a), does it change inside the shot on a word (b), or is the label wrong (c)?

Method: seed 128, 22 random ALL.tsv rows with M1/M2, body-change classes, rows used in G61-G127 skipped. For each row, a 5 fps strip (16 frames, t0-1.2 to t0+1.8 s) with caption words per frame, judged by eye (cuts found by eye; ffmpeg scene score missed most cartoon cuts). Strips: /root/g128/sheet0-5.jpg (container only, Rick frames not stored in repo).

| row | class | verdict | note |
|---|---|---|---|
| 08 68.0 | arm gesture | a | sitting, photo held; small arm shifts only |
| 14 35.0 | body turn | a | front facing throughout, camera pulls back (no turn) |
| 17 15.0 | shield raised | a | shield already up, push-in |
| 13 39.0 | wakes | a | CUT lands on 'wakes' (+3 f) to the awake pose |
| 05 7.0 | toss | a | arm out held, bills flutter (FX) |
| 16 32.0 | sword lowered | a | held after cut on 'He took' |
| 01 61.5 | body turn | b | back-of-head shot, head turns 3/4 to lens on 'circle.' (+4 f), sentence end |
| 05 39.0 | push | a | cut on 'The guy', stacks already on counter |
| 12 6.0 | body turn | b? | head turns back on 'desk' (~0 f), small frames |
| 23 4.0 | sit | a | cut on 'His buddy', seated |
| 18 10.0 | hand on head | a | dissolve in on 'headache's', held; released on 'So' |
| 09 26.5 | throw/burst | b | cards burst on 'huge' (0 f, stressed adjective) |
| 22 43.5 | rise into frame | b | peek-rise lands on second 'closer' (+3 f) |
| 23 44.0 | catch | b? | cash flies on 'up.' (~0..+6 f), unclear |
| 21 3.5 | startle in car | c | shot is the crash exterior, no driver visible |
| 25 11.0 | grab | b | captain takes bomb at clause end 'built,' (+3 f) |
| 19 14.0 | arm into tray | a | cut on 'you win', hands held |
| 11 14.5 | tuck into wallet | b | INSERT opens on hands at wallet; fold closes +8 f after 'wallet' |
| 02 55.0 | arms up | a | cut on 'the fight', arms already up |
| 04 16.5 | carry pot | a | dissolve on 'and all', pot at hip held |
| 02 0.0 | paint roller | b | stroke starts on 'painted' (0 f), lands on 'jail' |
| 11 2.5 | lean back react | a | cut on 'a million' into shocked pose; screen turn-away on 'and' |

## Shares (n=22, Wilson 95 %)
- (a) already held at the cut: 13/22 = 59 % (39-77 %). Of valid labels 13/21 = 62 % (41-79 %).
- (b) changes inside the shot: 8/22 = 36 % (20-57 %).
- (c) label wrong: 1/22 = 5 % (1-22 %).

## (b) word offsets
0, 0, 0, ~0, +3, +3, +4, +8 f: median ~+1.5 f, never early. In-shot changes are EVENTS (burst on the stressed adjective, peek-rise, tool stroke on the verb, sentence-end turn to lens, insert completion after the object noun), not ordinary posture changes.

## Takeaways
1. Default = pre-pose at the cut (about 3 in 5 body changes). Card 626 holds.
2. In about 1 in 7 rows the CUT itself carries the change: the new shot opens on the action word in the new pose (#13 'wakes', #02 'the fight', #11 'a million'). Plan the cut, not the move.
3. Animate inside the shot only for event moves; key them 0..+4 f after the word (insert completions up to +8 f after the object noun, = G91).
4. Catalog labels: 1/22 wrong, 2/22 overstate a move that is really held (#14, #19). Matches G113 (~79 %).

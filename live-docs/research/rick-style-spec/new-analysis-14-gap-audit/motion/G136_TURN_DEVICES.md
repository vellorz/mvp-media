# G136 TURN-WORD DEVICES (Dec 7 16:31Z)
G109 and rule 630 already set join TIMING. G136 adds only the CHOICE of device by the kind of turn word.

Method: every sentence-initial turn word in all local Rick videos (n=104), script /root/g136/td.py:
- contrast = 'But';
- consequence = 'So';
- time-skip = Then, Later, Now, Soon, Eventually, The next..., That night, One day, A few days...

On 90x160 grey frames from -0.5 to +1.0 s around the word: hard cut = 1-frame diff > 22, dissolve = 8-frame diff > 28 (the G109 detector), move = mean diff > 2.5 with no cut. Spot check: 6/8 right (/root/g136/check.jpg). One coaster camera pan was read as a dissolve, and one cut belonged to the previous join. Treat the shares as +-15 %.

| word type | n | dissolve | hard cut | camera move | none |
|---|---|---|---|---|---|
| time-skip | 36 | 69 % | 16 % | 8 % | 5 % |
| contrast ('But') | 26 | 57 % | 34 % | 7 % | 0 % |
| consequence ('So') | 42 | 57 % | 30 % | 9 % | 2 % |

Offsets: dissolve start median +3 f after the word for every type (IQR ~+1..+6), which matches G109 (starts 3-7 f after). Hard cuts are scattered (median 0..+2 f, wide IQR); a cut can also land on the first content noun (#16 'A few days' cut on 'days', +9 f).

## Findings
1. Almost every sentence-opening turn word changes the shot: 91-95 % of them, compared with Rick's general ~4 shots per 10 s.
2. Time-skips are mostly DISSOLVES (about 7 in 10), often into a new place or light (night to morning, inside to outside).
3. 'But' and 'So' still dissolve more often than they cut (~57 %), but about a third are hard cuts. A cut fits a contrast or sudden consequence that stays in the same place or story beat.
4. A camera move instead of a change (~8 %) happens when the turn stays on the same subject (#01 coaster 'But it's too' pans along the track).

## For the planner (plan92 / shot plans)
- Time-skip word: dissolve, starting +3 f, fully in on the first content noun (rule 630).
- 'But' / 'So': dissolve by default; hard cut on the word (-3..+4 f) when the next sentence opens with a sudden event or a new character.
- Same subject continues: camera move (pan/crane) instead of a join.

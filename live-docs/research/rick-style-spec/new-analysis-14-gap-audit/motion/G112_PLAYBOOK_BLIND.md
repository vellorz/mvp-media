# G112 Blind test of MOTION_PLAYBOOK (classes not tested before)
Dec 7 2026 14:08Z. Predictions were written BEFORE the frames were read. Hit = within 3 f.

| id | action | class | anchor | predicted key (f) |
|---|---|---|---|---|
| B1 | #14 inventor startle, "all eight at once." | startle | 'eight' 36.12 | f1084, face f1082, freeze |
| B2 | #14 inventor stands up, "a ball dropped." | standup | 'dropped.' 34.24 | f1027 (start f1023) |
| B3 | #14 townsperson turns, "jar and all." | turn | 'jar' 28.56 | f857 |
| B4 | #14 guard turns, "Hey, it's the toy guy." | turn | 'guy.' 41.36 | f1241 |
| B5 | #14 inventor stands up, "a ball fell, but nothing happened." | standup | 'fell,' 18.88 | f566 |
| B6 | #24 red-cap guy stands up, "the second his cruiser's fixed" | standup | 'fixed,' 36.70 | f1101 |

## Results (30 fps bursts, 14:09Z)
| id | Rick | diff | score |
|---|---|---|---|
| B1 | Face worry-blink on 'Then' (35.60), then a HOP on 'eight': up 36.07, hair spikes 36.10-36.17, down 36.23. Arms-out shock pose held on 'once.' | key 36.10 = -1 f | HIT (timing). The startle is a 2 f up / 3 f hang / 2 f down hop, not a freeze |
| B2 | No stand-up. The inventor sleeps (Zs) while the ball drops on 'dropped.'; one eye opens at 34.53, +9 f | n/a | MISS: the catalog label was wrong, and the reaction is a face only, late |
| B3 | Tiny townspeople. A foreground figure turns and waves on 'and all.' (28.93), +11 f after 'jar' | +11 f | MISS: keyed on the next phrase |
| B4 | The speaking guard steps and turns toward the lens on 'guy.' (41.40-41.43) and exits past the lens | +1..+2 f | HIT |
| B5 | The inventor pops up, eyes wide, at 19.00-19.03, +4 f after 'fell,'. He deflates on 'but' (shoulders drop) and his face goes blank on 'nothing' | +4 f | NEAR |
| B6 | No stand-up: the guy is already standing. The cruiser transforms (repaired) at 36.80-36.87, +3..+5 f after 'fixed,' | n/a | MISS: it is an event FX, not a body move |

**Score: 2 hit, 1 near, 3 miss.** Two misses come from wrong catalog labels: the 'stand-up' rows at #14 34.0 and #24 35.5 are not stand-ups.

## Playbook fixes
1. **A reaction to a narrated EVENT lands +3..+5 f after the event word** (B5 +4, B6 FX +4, B2 face +9 when asleep), the same as the listener reaction (G94). Only the event itself, or the narrator's stressed word, keys at 0..-1 f (B1).
2. **Startle has a hop variant:** up 2 f, hang 3 f, down 2 f, hair or hat spikes at the top, then a held shock pose on the next stressed word.
3. **An event that changes a prop** (repaired car, ball drop) is shown on the prop at +3..+5 f, with the bystander's body still.
4. **Deflate beat:** on a contrast word ('but') the shoulders drop 2-3 f and the face goes blank.

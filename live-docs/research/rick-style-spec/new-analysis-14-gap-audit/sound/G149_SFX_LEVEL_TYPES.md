# G149 Rick sound effects: how many, how loud, what kind, when (Dec 7 ~18:15Z; owner 17:46Z asked for sound and special sound effects)
Method: demucs htdemucs two-stem (vocals vs everything else) on Rick #06, #14, #25 and our rvk4c animatic. In the non-vocal stem, an SFX = a burst at least 12 dB over the 3 s rolling bed level (lower bursts are mostly music percussion: #25's 0.3-0.4 s inter-onset peak is the beat). Visual spike = frame-difference peak > 2x its 3 s median within -6..+4 f. Kit gap-audit/kit/sfx149 (sfx.py, rel.py, cuts.py). Rick audio stays local. INFERRED (3 videos, no listening).

| | Rick #06 | Rick #14 | Rick #25 | ours rvk4c |
|---|---|---|---|---|
| SFX per minute | 10 | 22 | 35 | 30 |
| bed level (median, dBFS) | -38 | -39 | -41 | -40 |
| SFX peak vs VO peak (p90), median | -10 dB | -7 dB | -10.5 dB | -13.6 dB |
| SFX peak over the bed, median | 16 dB | 16 dB | 16 dB | 13 dB |
| clicks/pops (< 0.1 s) | 9/11 | 5/24 | 13/35 | 5/30 |
| swishes (>= 0.15 s) | 1/11 | 12/24 | 14/35 | 17/30 |
| on a visual spike (move, impact, flash) | 3/11 | 9/24 | 18/35 | 11/30 |
| SFX vs that spike | +3 f | +1 f | +0.5 f | 0 f |
| inside a VO gap | 1/11 | 2/24 | 3/35 | 7/30 |

Findings:
1. Rate varies with the story: 10-35 SFX per minute (T005 said ~24); ours 30 is inside.
2. LEVEL GAP: Rick's effects sit ~7-10 dB under the voice and ~16 dB over the bed; ours ~13.6 dB under the voice and 13 dB over the bed. Raise our SFX bus ~3-4 dB (keep the VO and bed where they are).
3. MIX OF TYPES: Rick uses short clicks/pops (face pops, presses, ticks, button and prop contacts) about as often as swishes; ours is swish-heavy (17 swish vs 5 clicks). Add short pops on face swaps / prop contacts / sign pops, fewer generic whooshes.
4. TIMING: effects on visual events land 0..+3 f after the event (= rule 394, G107). They are NOT parked in voice gaps (only 6/70); Rick plays them under the voice. The G107 "VO micro-gap" idea is not supported.
5. Bed level -38..-41 dBFS median matches T005 (-38 dB) and ours (-40): no gap.

# Reykjavik VERB table (rule 609, Dec 7 06:00Z, gap thread G61)
Key pose lands -0.3..+0.7 s from the word start (Rick -0.2..+0.3). Poses from gap-audit/kit/poses_g61.py (rule 610) unless noted. "v4c" = what the v4c animatic shows now.
| word (s) | verb | who | pose to act it (Rick ref) | v4c |
|---|---|---|---|---|
| 1.04 | wanted | bookseller | lean in 20 deg toward the window, hands on the glass (#13 16.0 lean-in) | standing, arms down |
| 4.37-5.09 | shops bare | shopkeeper | shrug: arms out, lean back 10 deg, hold | small shrug (ok) |
| 8.55 | kept (out) | customs officer | stamp: wide legs, lean 30 deg over the crate, arm up then down on "kept" | stamping (small) |
| 10.69 | held up | bookseller | wide stance, both arms overhead with the books on "held up" (#25 57.0 hammer overhead) | books low, tiny in frame |
| 12.40 | laughed | fisherman | lean back 25-35 deg, belly laugh face, one hand on belly (#21 7.0 big pose) | face only |
| 17.09 | didn't budge | bookseller | arms crossed, planted wide, hold STILL 1 s (rule 608) | arms crossed (ok) |
| 20.96 | came out | printer | bend 45 deg over the press, lift the Journal up on "out" (#25 27.0 pick up) | small lift |
| 23.16 | went (to every home) | postman | walk, then bend to the mailbox slot on "home" | walks (ok) |
| 25.77 | sat down | family | SIT pose on the sofa on "sat" (pose card needed: sit) | standing in front of the sofa: FAIL |
| 26.54 | read | family | heads down over the open Journal, lean 20 deg forward | standing |
| 27.75 | picked out | family member | point + pen circles, lean in 30 deg | standing |
| 31.50 | tore off | kids | lunge/crouch over the gift, both arms flung up with the paper on "tore" (#25 40.5 swing energy) | one arm up |
| 32.49 | found | kids | rise up holding the book overhead, happy face | small |
| 33.65 | worked | bookseller | fist pump, lean back | static at counter |
| 37.97 | (kids) got one | fisherman's kids | hug the book, bounce (hop card) | standing |
| 44.02 | held back | officer | barrier slam: lean 30 deg, arm down hard on "held" | barrier slams (prop ok) |
| 47.71 | get in | officer | waves paper through: arm sweep, lean 15 deg toward the gate | wave (ok) |
| 48.64 | took over | printer + apprentice | carry a tall stack, wide stance, lean back to balance | standing by stacks |
| 51.33 | lands | kid | sprint in (run legs), crouch/dive to the mat on "lands" (#25 23.5 dive) | runs (ok) |
| 52.32 | start | crowd | everyone looks up + arms up on the lights | stand in a row |
| 54.44 | book flood | kids + grandma | knocked back by the flood: lean back 40 deg, arms up | standing still in a row: FAIL |
| 55.58 | not bad for homework | fisherman | SIT reading the book, grin to camera on "homework" | standing beside poster |
Acted clearly now: about 6 of 22 (27 %); target >= 90 %. Missing pose cards: sit (sofa, window bench), lie/dive, carry-stack. Script note (G61b, guidance only): Rick #25 has ~16 physical verbs per minute, #21 ~15; this script has ~9 truly physical ones, so several lines are abstract ("It was not just a love of stories"); Rick shows those with props/inserts.

## rvk6 status (Dec 7 12:10Z, Reykjavik thread, build only, no render)
Keyed by src/rbr/verbs609.py (VERB609=1, tegld4 7cebdda1, rvk6q sha 866db57b), G64 grammar timing (contact +5..8 f after the word, lowering lean <= 24, lean <= 10 with a raised arm):
wanted (S02 lean 20 + reach), kept (S04 wide stance, 3 stamps on the X's, crate now in frame), held up (S06 wide, both arms up), laughed (S07 lean back 30, belly hand), didn't budge (S08 planted wide), came out (S10 crouch-bend then rise, arms out), tore off + found (S15 two kids crouch/lunge, fling, dig, rise arms overhead), worked (S16 lean back with the fist pump), got one (S17 kids squat then pop up), held back (S20 wind-up then 24 deg throw with the barrier slam), took over (S23 apprentice wide, lean back), book flood (S26 three knocked back, arms up), homework (S27 fisherman SITS on a bench reading).
Already acted before: shrug (S03), went (S11 walk + toss), sat (S12 seat()), get in (S21 stamp), lands (S24 startle_dash).
Not acted: read / picked out (S12 seated: seat() has no lean rig; faces look_down + pen keys only), start (S25 walkers + songbook arms can't rise).
Coverage ~19 of 22 (was 6). Probes: armcheck 0, stretch 0, backhead PASS, root_high S04 5 / S15 7 (borderline lean), legs/HW p50 0.064.

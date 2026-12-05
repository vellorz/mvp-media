# Change report for the next render (Dec 5 2026; first user: Reykjavik animatic rebuild, then every video)
Changes since the last render (rvk3 animatic, Dec 5 morning, old cast):
1. Cast: all roles become traced Rick characters (19 ids), cast.json rick/rick_src keys; old hairdo/stache keys ignored (547-548).
2. Heads: traced v4 template; faces: 60 traced, both brows, audit.py 0 MISSING (549).
3. Facial hair: from traces, follows face angle, never over the mouth (550).
4. Arms: ARM3 + ARM3_ARC rubber hose, 3.7 % HW stroke, outward working elbows, ROOT_AUTO roots (551).
5. Checks added, blocking: armcheck 0 faults per shot; fuzz 0/5 when arm code changes; cast gate sheet vs Rick source frames (552, 554).
6. lib.alive on every character (553).
7. Old blends (rvk3b.blend) banned for style-showing renders; rebuild first (557).
8. Rules 533-546 (owner animatic review) also apply: narration earns cuts, 2.5 s time-setters, say-it-show-it, zero clipping/floating, readable props, object joins, clean walls, payoff >= 4 s, bed 2-3 dB lower, real foley.
Expected verifier impact: cast/face rows of lookcheck re-baselined against Rick source frames; new Gate 2 lines (RICK CAST, AUDIT, ARMCHECK, ALIVE).
Pending inputs: RICK_LIMB_LIMITS (PC) -> clamps; until then T005 + ARM3 limits.

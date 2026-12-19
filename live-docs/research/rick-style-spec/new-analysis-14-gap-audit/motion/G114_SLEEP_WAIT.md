# G114 Quiet beats: sleeping and waiting characters
Dec 7 2026 14:18Z. #14 33.6-34.6 (asleep against the jar; 5 crops at 0.2 s), #14 34.0-35.5 (wake beat, from G112 B1/B2), #24 19.6-21.2 (lawn-chair wait), all at 30 fps.

## Sleep (#14)
- The body and head are completely still, with closed-line eyes. No breathing scale is visible at this size (INFERRED: no breathing).
- **Z FX:** white-outlined grey 'Z' glyphs come from the top of the head and rise almost straight up. A new Z appears about every 0.2-0.3 s, and 3 Zs are visible at once. Each rises ~12 px/f at 540 W (~0.02 W/f; part of this is the camera tilt) and alternates a +-10 deg tilt. The Zs darken as they rise, and the size is ~35-40 px. They keep going through the whole shot; they are not keyed to words.
- The camera moves slowly (tilt and push) all through the shot.
- **Waking:** a ball drops on 'dropped.' and ONE eye opens +9 f later (34.53). On the next shot (35.0) both eyes are open with a small mouth. The full startle comes only on the stressed 'eight' (G112 B1). So waking happens in stages: one eye, then both, then the startle hop.

## Waiting / lounging (#24 lawn chair)
- Seated, with the body still and closed happy eyes; the camera slowly pushes and arcs; background smoke runs continuously.
- On 'made more money' the face swaps to a smirk (20.43, the word 'made' 20.40, +1 f). An arm then flicks bills continuously from 20.43 (shed class) until the shot ends. Sunglasses pop onto the face at 20.80, +3 f after 'money' (20.70): an **accessory pop** with no hand move.

## Ours
cast.py has a static painted 'zzz' face extra (X.extras ... zzz). There is no rising Z FX card, no staged wake and no accessory-pop helper. GAP (small).

## Playbook rows (added)
- sleep: body still, rising Z FX every 0.2-0.3 s, camera drifts; wake in stages: one eye +9 f after the event, then both eyes on the next shot, then a startle hop on the stressed word.
- accessory pop (shades, hat on): it appears on the face/head +3 f after the word, with no hand move.

## G115 probe (Dec 7 14:34Z): rising Z helper + staged wake beside Rick #14 33.6-36.5 s
Kit: gap-audit/kit/fx114/zfx.py (emit_z(origin,f0,f1,period=7,rise,size,drift,rock=10,n_vis=3,c0,c1,font)) + t115.py probe (teacher, asleep -> wink f45 -> stunned f50 -> startle f73 + hop f73-80 -> shock f80; continuous pull-back).
Clips: A/characters/g115_sleep_wake_v1_vs_rick.mp4 (thin light Zs drifting sideways, camera too wide: wrong), g115_sleep_wake_v2_vs_rick.mp4 (ExtraBold dark Zs in a straight column, size 0.2 m at 0.85 m camera, tighter start).
What v2 gets right: spawn every 7 f, 3 visible, rock +-10 deg, darken upward, column straight up from the head top, Zs stop ~20 f before the first eye opens, staged wake (one eye, both, hop on the stress word), one continuous pull-back shot.
Still different from Rick (open, small):
- Rick's Zs are near-ink navy from birth and get SMALLER as they rise (perspective-like taper); ours start mid-blue and keep size. Fix = c0 ~ (0.10,0.10,0.22), size *0.85 per Z age step (not built).
- Rick's sleeper head tilts DOWN ~10 deg and lifts back level on the first eye opening; ours stays level (needs head-tilt key on the combo, rule 608 allows head-only).
- Rick's hop carries a hair-spike/startle burst on the head (hair stands up, small marks) plus flying birds in the set; we have no hair-up card (startle hat/hair FX gap, see G78/G82).
- Rick's opening framing is tighter (head ~55 % W, body cropped at the waist) and ends medium-wide, not a full wide.
No new rule; playbook row updated (status I -> C for the Z helper numbers).

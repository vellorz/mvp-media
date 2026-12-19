# G66 Rick walk study (Dec 7 2026, 30 fps, in progress)

Tools (cloud /root/g61/walk): mk.py / mk2.py (30 fps frame dumps + strips), track.py (head template tracker, NCC, follows the head and crops the legs), grid.py (pixel-grid crops for hand tracing). Generator /root/g61/seq/gen_walk.py (styles brisk / walk / stroll), Blender probe seq_walk.py (PD=outw_<style>).

## Clips read
| clip | what | usable |
|---|---|---|
| #07 21.0 s, #07 24.0 s | cowboy brisk side walk, camera tracks, legs fully visible | yes, main trace |
| #12 53.0 s, 56.0 s | boss bouncy walk toward lens, knees bend, arms at sides | yes (front gait) |
| #19 10.5 s | policeman stroll, side/3-4, upright | partly (only 30 f clip, legs dark) |
| #16 0.0 / 16.5 s | knight side walk to stall | yes, small |
| #02 1.0 s | guard side walk leaning ~15 deg then stops and raises flag | yes |
| #08 52.0 s | carrier walking at lens, legs hidden by box | no legs |

## Brisk side walk (#07 24.0 s, hand-traced frames 0-11, leg L = hip to floor ~120 px, head ~120 px)
- One step every ~11 f (cycle 22-23 f), drawn on ONES.
- Head height: highest at the stride/contact, lowest at passing (tracker: #07 24.0 cy 370 at f11, 388 at f6-7; #07 21.0 peak-to-peak ~35 px at head 118 px). Bob ~0.15-0.3 HW.
- Swing leg path (hip-relative, leg units): lift-off at ~-0.45 L behind -> KICK UP behind: shin horizontal, foot 0.55-0.8 L off the floor (f3-5, held ~3 f) -> passing with the knee forward, foot mid-height (f7-8) -> REACH forward: thigh down-forward, shin near horizontal, foot ~0.4 L up and ~+0.55 L ahead (f10-11) -> lands only ~+0.2-0.3 L ahead (f12-13).
- Stance leg is straight, slides from under/ahead of the hip to ~-0.45 L behind; the foot stays planted (camera tracks, so the ground slides).
- Torso leans ~10 deg forward; head stays FRONT-facing to the lens while the body walks side-on (matches rule 605).
- Feet: mitten feet rotate with the shin (sole up behind at the kick, toe up at the reach).

## Our old walk (gen_pick / lib walks) vs Rick
- PER 7 bob low at contact (opposite phase), 0.07 HW (too small), foot lift 0.12 (Rick 0.55-0.8 behind), no reach, no kick.

## Status
- gen_walk.py brisk built from the trace above (P 11, stride 1.25 HW, kick 0.60 L, reach 0.40 L, bob 0.16 HW high at contact, lean 10). Side-by-side vs #07 next.
- walk and stroll styles are INFERRED (between brisk and the #19 stroll) until traced.

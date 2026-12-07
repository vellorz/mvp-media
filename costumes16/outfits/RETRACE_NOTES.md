# C16 outfit re-traces (rule 621), fork R1

Files: `outfits_c16.json` (8 re-traced ids, src/base/details only; built by `build_c16.py`), `merge_c16.py` -> `rick_outfits_c16.json` (top/glasses kept; /home/user/rvksrc/rick_outfits.json untouched), `sheet_c16.py` -> sheet `.../new-analysis-16-costumes/audit/c16_retrace_v1_vs_rick.jpg` (Rick gridded crop | current | re-traced; coat set to each entry's base for both columns).
Gridded crops and frames are in /home/user/c16/rt/ (g_*.png, v##_t.png).

| id (char) | source | status | change |
|---|---|---|---|
| cateye (fishwife) | #06 t63.0 FRONT close | traced | base 49,132,116 -> 56,154,141; V tip .38 -> .32; 7 horizontal rib lines v .40-.95; buttons at v .38/.54/.70/.86, r .045, cream with dark centres |
| greyglasses (grandma) | #06 t63.0/64.5 background | INFERRED | base 140,170,215; 6 vertical knit ribs added; placket + 2 buttons kept |
| lavkid (girlF) | #06 t63.0 background | INFERRED | base 196,168,210; 6 faint vertical ribs |
| bunmum (singerW) | #13 t52.8 FRONT + t30.0 | traced | plain pink confirmed; base 254,161,174 |
| pigtails (girl) | #13 t52.8 FRONT, behind SOLD sign | INFERRED | plain yellow, base 244,196,35 |
| blondbun (guestW) | #09 t9.4/t60.4 side, cut off | INFERRED | plain teal, base 71,144,132 (no front view found) |
| headband (kidS) | #05 t52.2 FRONT close (lower torso) + t5.2 near-front | traced | base 45,163,150; darker teal band at v ~.71; gold figure-8 bow at u .36 v .72 (was a gold dot at .5,.7); pendant r .07 on a pale V cord at u .33 v .45; placket |
| glassesguy (teen) | #13 t48.6 near-front + t52.8 FRONT | traced | base 48,179,161; white collar button r .035 at (.5,.12) + short dark placket |

Notes
- `base` is NOT read by cast.body (the coat comes from C[name]['coat']). Whoever adopts this must set coat = base, as the sheet does.
- #05 t51.0 is a chalkboard shot with no character; the close front of kidS is t52.2.
- glassesguy: the collar button still reads small at sheet scale because the torso is narrow at v .12.
- Iterations: v1, then v2 (cateye rib/button positions re-measured on the grid; headband pendant and teen button enlarged). The sheet shows v2.

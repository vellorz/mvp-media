# bodycards16b: Rick BEAN torso (Dec 10 2026, costumes16/sil/bean16.py)
Same 342 file names as bodycards16/ (approved Dec 9 stack + BEAN16=1). Not yet owner-approved; pose tests pending with the motion thread.
Rig numbers (card 800x1050, 1 px = 1 mm across, rows x BSY):
- torso: rounded shoulders, round bottom; half-width W kid 128 / short 140 / tall 155 / round 194 px (.60/.65/.72/.90 HW)
- rows: top Y0 132, lowest bottom row Y1 534 (was flat hem 480); whole upper body DROP 34 rows down (legs 1.26 -> 1.18 HW)
- legs: centres +-0.30 W (short 42, tall 46, round 58 px), tube 22 px (r .011 m); start inside the round bottom
- outline 15 px, gloss streak inside the screen-left edge, no dark hem band
Build: bean16.lib_apply(L) before L.char (GEO top/shz -0.034, shx 0.80 W, idle hang -8 -> -2 deg).
Already-built blend: bean16.post(body_of={'fishwife':'short',...}) moves hp/ap pivots + hang keys; swap cards to this dir;
DROP any body16 shoulder x-scale post-pass (bean widths are in the cards).

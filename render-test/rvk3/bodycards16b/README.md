# bodycards16b: Rick BEAN torso (Dec 10 2026, costumes16/sil/bean16.py)
Same 342 file names as bodycards16/ (approved Dec 9 stack + BEAN16=1). Not yet owner-approved; pose tests pending with the motion thread.
Rig numbers (card 800x1050, 1 px = 1 mm across, rows x BSY):
- torso: rounded shoulders, round bottom; half-width W kid 116 / short 130 / tall 139 / round 185 px (v2, pixel-checked on the rig: torso/head ~.62/.70/.86; Rick .64/.72/.89)
- rows: top Y0 132, lowest bottom row Y1 534 (was flat hem 480); whole upper body DROP 34 rows down (legs 1.26 -> 1.18 HW)
- legs: centres +-0.30 W (short 39, tall 42, round 56 px), tube 22 px (r .011 m); start inside the round bottom
- outline 15 px, gloss streak inside the screen-left edge, no dark hem band
Build: bean16.lib_apply(L) before L.char (GEO top -0.034 (shoulder z kept so mittens land at the bottom row), shx 0.70 W, idle hang -8 -> -2 deg).
Already-built blend: bean16.post(body_of={'fishwife':'short',...}) moves hp down, ap x to the bean side, hang keys (shared _SHW actions once); swap cards to this dir;
DROP any body16 shoulder x-scale post-pass (bean widths are in the cards).

Dec 11 01:55Z (faces/costumes thread): regenerated with walk16 (blegswk* = walkcards16, Rick side-walk legs; needs motion walkcad
7vfm7p 01150f6, default in v7+) and seam16 (13 pose/turn leg cards lost pale seam ticks along diagonal legs). The other 209 cards
are byte-identical in pixels. Generator skips existing files: delete before regenerating.

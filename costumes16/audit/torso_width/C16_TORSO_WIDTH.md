# C16 torso width: one method, Rick vs ours (Dec 7 2026 ~21:15Z, costume thread)
Label: MEASURED by eye on native 1080x1920 frames (50 px labelled grids, readings to roughly ±10 px = ±3-4 % HW), one measurer. Our cards are measured by script.
Sheet: audit/c16_torso_width_v1.jpg. Scripts and data: mvp-media costumes16/audit/torso_width/ (rick.py has every reading, rick_tw.json, ours.py, sheet.py).

## Why the earlier numbers disagreed
| source | figure | what it measured |
|---|---|---|
| T008 | .65 | torso W over head W, n=12, mixed types, no fixed height (head/torso 1.54) |
| T019 | .71 (TW/HW) | width "with details", every view and armour included (range .49-.98) |
| T022 | .64 front / .69 3/4 | front median; 3/4 is wider (x1.05) |
| C16_PROPORTIONS | .77 widest / .69 chest | outline included, n=8, mixed front and 3/4, small23 and capt25 at .94-.95 |
The spread is mostly WHICH HEIGHT and WHICH BODIES. The shoulder row is ~15 % narrower than the widest row. 3/4 bodies are ~5 % wider. Round and armoured bodies reach .85-1.0 while slim ones sit at .55-.6. So any mixed median lands anywhere from .64 to .77. Hats were not a factor: HW was always read on the head disc, below the brim.

## Method (use this from now on)
- FRONT-facing adults only, standing. No 3/4, no seated figures, no heads cut by the frame edge.
- HW = head disc width outer ink to outer ink, at the head's widest row, below any hat.
- Collar = bottom of the chin ink. Hem = bottom of the torso outline (where the legs start).
- Torso width, outer ink to outer ink, arms excluded, at three rows: shoulder = 10 % of collar->hem, mid = 50 %, widest = the max over 50-95 %.
- n = 20 figures from 11 videos (#04 #05 #07 #09 #13 #17 #21 #22 #23 #24 #25). Excluded: 3/4 bodies, a seated figure and heads cut by the frame (cowboyR07, green22b, teal23, chef04, glasses12). No kids qualified.

## Rick (median [IQR], HW)
| type | n | shoulder 10 % | mid 50 % | widest | torso H / HW |
|---|---|---|---|---|---|
| regular | 10 | .62 [.61-.67] | .74 [.69-.77] | .74 [.70-.75] | .86 |
| slim | 3 | .57 | .58 | .62 (n=2) | .91 |
| round / armour | 4 | .75 [.75-.80] | .89 [.86-.93] | .91 [.86-.96] | .83 |
| tunic / robe | 3 | .79 | .77 | .75 (n=2) | 1.19 |
| all capsule | 17 | .64 [.61-.74] | .75 [.67-.84] | .74 [.69-.85] | .86 |
Shape: the shoulder row is 0.83-0.90 of the widest row, so the shoulders are square. The regular torso is straight-sided below ~40 % (mid = widest), not widest at the hem.

## Ours now (capsule_r cards, SIL16CAP=1; HW = head 430 px = 0.43 m on a 1 mm/px body card)
| kind | shoulder | mid | widest |
|---|---|---|---|
| tall (our regular) | .47 (-25 %) | .64 (-15 %) | .68 (-8 %) |
| short (slim) | .44 (-23 %) | .57 | .61 |
| round | .60 (-20 %) | .88 | .95 (+5 %) |
| kid | .47 | .61 | .66 (no Rick kid data) |
The main fault is the shoulder cap. Its radius of 0.85 w0 makes a dome, so the 10 % row is far too narrow. Our regular body is also ~8-15 % too narrow.

## Fix, applied behind SIL16W=1 (sil16.py; it also needs SIL16CAP=1 or the capsule class)
- W16_R: shoulder cap radius 0.85 -> 0.40 w0.
- W16_K width factors: tall x1.12, short x1.04, round x0.97. Kid is unchanged.
- New profile class capsule_w: straight-sided below ~40 %.
Result (Rick in brackets): tall .60/.73/.73 (.62/.74/.74); round .73/.89/.90 (.75/.89/.91); short .51/.61/.61 (.57/.58/.62). Everything is within 3 % except the slim shoulder, -10 % on n=3.
Not applied by default. Arm pivots (lib GEO shx) were not moved: the tall outline moves out ~0.03 HW per side, and arm roots inside the body are hidden because the arm cards sit in front.

## Side finding (not acted on)
Torso height from collar to hem: Rick .86 HW here, while C16_PROPORTIONS has 1.04 HH and T019 1.14 HH. Ours is ~1.05. My hem reading (where the legs start) may sit higher than theirs, so torso height needs a separate check with this method before any change.

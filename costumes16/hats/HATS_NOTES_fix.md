
## H4 fixes (tricorn rebuild + navy caps), 2026-12-07
Sheet: research/rick-style-spec/new-analysis-16-costumes/hats/c16_hats_fix_v1.jpg (Rick | before | after). Renders in /home/user/c16/hats/h4/.

### Tricorn (hats_soft.tricorn, SEAT 0.22 -> 0.26)
3 versions. v3 kept: smooth lathed oval dome (0.50 D tall, y*0.82, glossy dark grey felt (58,56,62)), one thin two-sided brim surface
(180x10 grid) whose lift grows with |cos a|^1.3 so it sweeps up to two pointed side tips with a low front "smile", gold tube binding
along the rim (0.014 D), skull 0.085 D on the front of the dome. v1 walls rose too high (hid crown); v2 crown too small.
Still off vs Rick: his tips rise higher and sharper, his crown front has a lighter fold crescent, and his brim sits lower over the brow.

### Navy caps (hats_caps police/kepi/conductor navy base only)
Diagnosis: material, not light. hatrig_lt.py (copy, HATSKY env) at sky 0.3 dropped police by only ~6 L uniformly, lit/shade spread
unchanged and chroma still ~48; the old bases were too light and too violet (a +18..22 vs Rick +7..21).
Crown ROI medians (Lab L/a/b/C), mask b<-10:
| hat | Rick | before | after |
|---|---|---|---|
| police (30,56,140)->(4,22,100) | 21.6/21/-47/51.5 | 34.5/21/-50/54.2 | 25.5/19/-40/44.3 |
| kepi (28,52,132)->(6,26,94) | 27.8/14/-37/39.9 | 39.2/18/-46/49.8 | 31.8/14/-34/36.8 |
| conductor (34,62,140)->(12,46,110) | 39.6/7/-35/35.7 | 46.3/13/-42/44.0 | 42.0/9/-32/33.2 |
L now +2.4..+3.9 of Rick, chroma within 3 for kepi/conductor; police chroma still -7 (Rick frame is a saturated indoor grade;
going darker/more saturated clips in sRGB). Lit/shade quartiles (after): police 28.4/23.4, kepi 46.5/27.1, conductor 45.6/33.0 vs
Rick 36.3/13.4, 58.3/19.0, 57.2/32.2: Rick's spread is wider (gloss streak on top, deep shade under the band). That spread is the
rig's soft front light, not the base colour; left for the rig owner. police now has its own literal instead of shared NAVY.

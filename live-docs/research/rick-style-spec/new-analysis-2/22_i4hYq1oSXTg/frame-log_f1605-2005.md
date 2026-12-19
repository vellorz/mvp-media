# Frame log v3: 22_i4hYq1oSXTg "How One Cart Stopped an Entire Army" (9,235,908 views), frames 1605-2005

- Video: 1080x1920, 30 fps, 2005 frames. Range f1605-2005 = 401 frames (t 53.47-66.80 s); runs to the last frame of the video.
- **All 401 frames viewed** (every frame on the every-frame sheets, plus single-frame strips through all fast motion and every join).
- Sheets opened, in order: sheet_f1561-1584 (context before), sheet_f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1800, f1801-1824, f1825-1848, f1849-1872, f1873-1896, f1897-1920, f1921-1944, f1945-1968, f1969-1992, f1993-2005. No sheet after the range (last frame of the video).
- Single-frame strips made and opened (scratch, /root/work/zoom/22_f1605_*): 1611-1618, 1655-1664, 1660-1667, 1755-1764, 1808-1817, 1820-1835, 1904-1919, 1956-1971, 1972-1979, 1987-1994; character crops at full res: shot 2 1763-1786 and 1787-1810, left face 1765-1777, officer head 1778-1793, shot 5 face 1966-2005; full-res crops f1800 and f1995.
- Tools: PIL/cv2 on frames-1080 (hex sampling, dark-run scans for outline/limbs, connected components for head fill and eyes), dissolve weight fit (least squares of F = (1-w)A + wB on 135x240 frames, caption band masked, 3/97 % rule), camA.csv speed per definitions section 5 (amendment v3.1 threshold 0.05) with segment totals and template ease fit, template-matching change scores on face boxes, Laplacian/Canny 100x100 patches (definitions section 11 grid), k-means palette (k=5). metrics.csv for luma/sat/p2/p98.
- /root/work/out/22_i4hYq1oSXTg/VIDEO.md does **not exist**, so the comparison with its shot boundaries was skipped. The older every-frame log in this folder was not read.
- Coordinates: px at 1080 W; % W = percent of frame width; y down. H = head fill width.

## Shot table

| shot | frames (in range) | dur f / s | in | out | content |
|---|---|---|---|---|---|
| S1 | (starts before range; auto candidate 1520+8 suggests ~1528, not verified) 1605-1756 | 152 f in range / 5.07 s (≈229 f if it starts at 1528) | n/a (before range) | dissolve 1757-1762 | fly-through take: fuse fan, up through the 82 rocket-arrows, one arrow rises with its gunpowder tube, sinks back, tilt down onto the rack |
| S2 | 1757-1809 | 53 f / 1.77 s (clean 1763-1809, 47 f) | dissolve 1757-1762 | dissolve 1810-1814 | two-shot: headband engineer (C1) and helmet officer (C2) in front of the glowing cart |
| S3 | 1810-1906 | 97 f / 3.23 s | dissolve 1810-1814 | dissolve 1907-1918 | cart on the wall fires (muzzle flash 1823), camera flies over the wall after the rocket swarm, army in the valley, trails loop in the sky |
| S4 | 1907-1958 | 52 f / 1.73 s | dissolve 1907-1918 | dissolve 1959-1968 | rockets rain on the packed army, explosions merge into one big fireball; pull-out behind the parapet |
| S5 | 1959-2005 | 47 f / 1.57 s (clean 1969-2005, 37 f) | dissolve 1959-1968 (match: fireball to mushroom cloud) | end of video | payoff: C1, arms crossed, on the wall in front of a mushroom cloud; smug face on "misses." |

Shot partition used in the JSON: a shot starts on the first blended frame of its incoming dissolve and ends on the frame before the first blended frame of the next join.

### Joins (dissolve weights fitted; endpoints A/B given)
| first blend | last blend | len | type | weights | bridge | auto (start,len) | verdict |
|---|---|---|---|---|---|---|---|
| 1757 | 1762 | 6 f | dissolve (during motion: outgoing tilt-down+push ease-in, incoming slow drift) | A1756/B1763: .17 .31 .47 .63 .78 .92 | loose: cart rack (golden arrow grid) → same cart's glowing rack at right of the 2-shot; heads appear where the rack's back panel was | 1760, 4 | confirmed as a join; start corrected to 1757 (3 f earlier), length 6 not 4 |
| 1810 | 1814 | 5 f (1815 at w .97) | dissolve | A1808/B1816: .03(1809) .12 .30 .49 .70 .85 .97(1815) | cart at right of frame → cart at right of frame (same object, new angle), smoke cloud at upper right in both | 1810, 6 | confirmed (length 5-6) |
| 1907 | 1918 | 12 f | dissolve | A1906/B1919: .05 .11 .18 .27 .37 .47 .57 .66 .77 .84 .91 .96 | sky full of white trails → sky full of trails (same trails, lower angle) | 1907, 10 | confirmed; length 12 (fit residual high because both shots move, ±1 f) |
| 1959 | 1968 | 10 f | match dissolve | A1958/B1969: .06 .15 .29 .37 .42 .51 .60 .71 .81 .92 | fireball → mushroom cloud at the same screen place (x 30-70 % W, top half) | 1964, 2 | confirmed as a join but auto timing wrong: it is a 10 f (±2) dissolve starting 1959 |
No missed joins. Checked and rejected as joins: f1614/1615 (fast push through the fuse fan, continuous), f1662/1663 (fast pull-out + the rising arrow snaps upright; background continuous), f1823 (muzzle flash, 1 bright frame), f1832/1833 (wall parapet leaves frame bottom during the fly-over; continuous), f1975 (1-frame FX layer swap), f1991 (1-frame sky grade swap).

---
## S1 (… to 1756): fly-through over the rocket cart
**0. Timing.** In range 1605-1756 (152 f, 5.07 s). In: before range [uncertain, auto candidate 1520 len 8]. Out: dissolve 1757-1762 (6 f). Bridge: rack → rack.

**1. Camera.** Strict definition (speed >= 0.05 %W/f, gaps <= 2 bridged): ONE continuous compound move 1603-1759, 0 still frames in the 152 range frames (minimum speed 0.13 at f1698). It is built from 7 eased beats (camA totals; each confirmed by eye on the sheets):
| beat | frames | type | size | ease (template fit; steps at 10/50/90 %) | what moves / locked |
|---|---|---|---|---|---|
| a | 1603-1617 | push-in + crane up through the fan of fuses | scale x2.85, tilt +71.6 % W (tracker inliers fall to 24, size [uncertain]) | ease-in (err .030; 1.28/5.37/13.0) peak at the last frames | fuse fan grows and slides down; fire point locked at x≈50 % |
| b | 1618-1645 | fly-through between the arrows looking up, decelerating, with roll | scale 1.13, tilt +12.8 % W, roll −6.0° total (−0.71°/f at 1618 → −0.1) | ease-out (err .114; 1.67/0.25/0.30) | arrows radiate from frame centre and stream past; sky locked behind |
| c | 1646-1668 | pull-out + tilt to a level view as one arrow rises | scale 0.67, tilt +39.2 % W | ease-in (err .069; 0.52/0.93/2.81) | radiating arrows flatten into rows; horizon settles at y≈30 % H |
| d | 1669-1681 | push-in on the rising arrow's gunpowder tube | scale 1.52 | ease-in-out (err .039; 0.39/2.48/1.60), peak 1676-1677 | arrow held at x≈42-48 % W (object-follow) |
| e | 1682-1699 | slow pull-out + pan | scale 0.92, pan −2.2 % W | linear (err .070) | arrow held centre-left |
| f | 1700-1716 | tilt (content moves down) | +7.9 % W | ease-out (err .106) | arrow sinks back in frame |
| g | 1717-1759 | tilt down onto the rack + push-in (into the dissolve) | tilt −60 % W, scale 1.16, pan +7.6 % W | ease-in (err .092; 0.74/1.30/2.29), peak at p=.81 | cart box rises into frame; still accelerating when the dissolve starts (speed into the join 2.1-2.4 % W/f) |
Hold frames 0, moving 152. Tracking: beats d-e hold the single arrow in frame (object-follow, no visible lag). Parallax: strong (arrows near the lens fly past, mountains nearly fixed) but no pan/truck >= 8 f with a clean background split; ratio n/a [uncertain]. Depth layers by eye: 4 (near arrows, rack/cart, wall/hills, mountains+sky). Lens: wide (~18-24 mm feel, strong radial convergence f1615-1650), camera at arrow height inside the cart. DOF: near arrows soft 1615-1660; mountains soft (haze). Bloom on the fire points 1605-1614 and on the rocket bands 1693-1716.

**2. Characters.** None.

**3. Actions.** None (no characters). Holds: n/a.

**4. Face log.** n/a.

**5. Asset physics.**
| object | class | frames | notes |
|---|---|---|---|
| fuse fan fire (split into 82 flames) | particle burst / glow | 1605-1614 (from before range) | bright cluster at the fan root, sparkles; leaves frame as the camera pushes through |
| 82 rocket-arrows | static rigid set | whole shot | do not move; all apparent motion is camera |
| single arrow rising out of the rack | rigid translate (up) | 1658-1668 | appears tilted thin 1658-1662, **snaps upright between f1662 and f1663** (1 f, no in-between) [uncertain: may be camera], then rises with the push |
| glow pulse on the arrow's tube bands | glow ramp | 1693-1716 | bands brighten over ~10 f, white-gold, bloom |
| arrow sinks back into its slot | fall (eased drop) | 1717-1734 | slow sink 1717-1728, fast drop 1729-1734; samples read from the sheet (±10 px, camera tilts during it): (1729,740) (1730,760) (1731,788) (1732,888) (1733,1032) (1734,1160): quadratic fit R² 0.994, g ≈ 16.8 screen heights/s² (far above gravity: an animated ease-in, not physics) [uncertain] |
| spark glints running down the fuse lines | particle stream | 1735-1756 | 2-3 white star glints at a time, ~1-2 px/f each, bloom |
On ones (every frame new); no squash/stretch; no motion blur on the arrows except slight streak at 1615-1620.

**6. Graphic style.** True 3D set (cart, rack, arrows modelled). Arrows: yellow-gold #CDAB70 shafts with dark wound bands, no ink outline on the props (no set-edge lines seen). Palette f1700 (k-means): #D8D6D9 21 %, #44534D 21 %, #BB7A2E 21 %, #6F92CF 20 %, #CDAB70 17 %. Grade f1700: luma 0.575, sat 0.456, p2 0.036, p98 0.941. Set detail f1700 grid: Laplacian var 0-660 (median ~71), Canny 0-10.2 % — sky patches 0. Lighting: sun top-left, warm key, bloom on emitters, soft haze on far hills. Flat painted sky with clouds; layered green hills. Props: cart, rack, 82 arrows, wall hooks. In-world lettering: none. FX: fire glow (3D/bloom), sparkle stars (2D). Vignette none.

**7. Captions.** See the caption table at the end (events 1605-1761).

**8. Picture events for sound** [picture only]: 1605-1614 fuse fizz/crackle; 1615-1620 fast push whoosh; 1658-1663 arrow rise whoosh + snap; 1693 glow shimmer; 1729-1734 arrow drop, thunk ~1734; 1735-1756 fizzing glints.

**9. Visual changes.** camera beat changes 1618, 1646, 1669, 1682, 1700, 1717 (6); prop/FX 1605, 1658, 1663, 1693, 1717, 1735 (6); text 15 caption swaps. Nothing is ever still except the caption (camera moving every frame).

**Vocabulary (S1):** T/LM: caption system only (see captions). C: warm gold + sky blue, complementary, high value. S: no outlines on 3D props, rounded rods. CL: centre-axis radial composition, one hero arrow on the centre line. DL: sun key, bloom, haze, DOF on near arrows. CM: as above (7 beats, roll). MD: eased beats chained without holds; object-follow on the hero arrow. CH: n/a. IA: 3D props. AV: drop thunk ~1734 [picture only].

---
## S2 (1757-1809): engineer and officer in front of the cart
**0. Timing.** 1757-1809, 53 f (1.77 s); clean 1763-1809. In dissolve 1757-1762 (6 f), out dissolve 1810-1814 (5 f).

**1. Camera.** One slow linear drift 1757-1812 (strict: 0 still frames): push-in scale 1.054 + content moving down (tilt-up) +9.8 % W, speed 0.13-0.30 % W/f, steps .18/.22/.15 at 10/50/90 %: linear (template err .050). Nothing locked; whole frame creeps. Hold 0, moving 53. Depth layers 3 (characters + cart MG, town/wall, sky). Parallax n/a (no pan). Lens: normal, eye level slightly low (horizon at ~35 % H, characters' heads at 47-55 % H). DOF: background town soft, characters sharp.

**2. Characters (first seen in this range).**
**C1 "headband engineer"** (measure f1800, crop x0-760 y500-1920; head also at f1995 where H is larger)
- Head: round, fill #FEFDF9; fill width H ≈ 200 px at f1800 (18.5 % W; bbox 209, widest clean row 193); at f1995 H ≈ 300 px (27.8 % W). Visible fill aspect 0.79-0.83 (top of head covered by hair/headband, true aspect [uncertain], looks ~0.95).
- Outline: dark violet-black #28222E to #221D29, 10-11 px at f1800 (≈5 % H) and 9-13 px at f1995 (3-4.5 % H), darkest on the inner edge (luma ~3-7) [uncertain, as in guide m.6].
- Hair: dark brown #4A2619 with a lighter brown #845840, spiky tufts above a cream cloth headband #E3DDCE.
- Eyes: black half-lid ovals with a lid line, 41x23 px at H 200 (height 11.5 % H, width 20 % H); f1995 60x37 (12 % H); centre spacing 58 px = 29 % H (f1995: 85 px = 28 % H); eye centre ≈ 50 % of visible face height above the chin. No pupil highlight. Brows: thick black dashes 37x11-13 px, tilt per expression. Nose: none. Mouth: small dark dot/dash, smirk curve. Ears none, neck none.
- Torso: long cream tunic #E4DBC9 (#DFD5CB) with soft vertical fold lines, brown belt #62422F with grey buckle, wooden hammer #B07E3F at left hip, brown pouch #5B402C at right; neck (head outline) y1070 → hem y≈1340: **torso 1.35 H** (≈1.13 H at f1995 above the caption), width ≈ 0.93 H; bean/sack shape, round hem.
- Arms: one dark line per arm #1E1925, 13 px (6.5 % H); hanging arms are a single curved line (class curved noodle in S2); hands dark round mittens ≈ 25 px (≈12.5 % H) [estimate]; no fingers. S5: arms crossed over the chest, forearm drawn as a separate segment (jointed 2-segment).
- Legs: two dark lines 14-16 px (7.5 % H), straight, hem → sole ≈ 265 px = **1.3 H**; feet: no shoe shape, the line ends in a small tip [uncertain size, < 0.1 H].
- Total height (head top est. y≈888 to sole y≈1610) ≈ **3.6 H**.
- Shading: flat fill + soft grey fold lines on the tunic, no cel band; character takes no visible scene tint at f1800; contact with the ground: thin soft shadow [uncertain]. Flat card facing camera; head turns are drawn (face features slide), body never turns in range. Costume cue: headband + hammer.
**C2 "helmet officer"** (measure f1800)
- Head fill H ≈ 205 px (bbox 207, 19 % W), visible aspect 0.76 (top hidden by helmet). Outline 5-6 px on the lit right side, ~15 px on the left where hair joins [uncertain]. Fill #FEFDF9.
- Helmet: grey dome #9FAAB8 with gold rivet rim, gold knob, red crest plume #C21E35 (block shape). Beard: brown #5C3F36 bib under the chin.
- Eyes 41x21 (10 % H), spacing 58 px (28 % H); heavy brows; mouth set includes a gritted-teeth grin 81x31 px (40 % H wide).
- Torso: navy studded armour #34416B with gold dots and buttons, brown belt with gold buckle, armour neck→belt ≈ 1.05 H; dark red skirt #6E1624 to hem ≈ 1.68 H; width 1.1 H (armour) to 1.2 H (skirt). Round bean.
- Arms: right arm a thin dark curved line raised from the shoulder with a round mitten hand (f1785-1809), elbow bend ≈ 90° [estimate]; class curved noodle. Legs: dark lines ≈ 14-15 px, ≈ 0.93 H. Total ≈ 3.4 H [uncertain, head top under helmet].
- Shading: flat colour blocks; studs as dot pattern (texture on costume, as guide m.5 notes for #22).

**3. Action table.**
| char | class | start | end | antic | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | turn (head) | 1765 | 1772 | 0 | 6 | 0 | 1 | tween | head + face slide; body rigid | head swings from looking screen-left with brow up to front; change score peaks 1770-1771 |
| C2 | react (body) + talk-gesture | 1779 | 1787 | 0 | 8 | 0 | 0 | tween (head tilt) + snap (arm 1784-1786, 3 f) | head tilts ~10-15° [estimate], helmet rides with it; right arm appears raised at 1785; torso rigid | face swaps on 1779, 1780, 1781, 1782 inside it |
| C2 | other: idle head wobble | 1788 | 1809 | 0 | 22 | 0 | 0 | tween (continuous) | head + helmet rock a few degrees; arm stays up | change score 10-16 every frame (C1 at the same time 4-6), so it is real motion, not camera |
Holds: C1 body 1772-1809 (38 f, only eyes change); C1 1757-1764 (in dissolve); C2 1763-1778 (16 f; face changes at 1767). Squash/stretch none; smear none; secondary motion none (plume rigid with helmet).

**4. Face log.** C2: 1763 neutral half-lid; 1767 small smile; 1779 open grin; 1780 eyes-closed grin; 1781 half-lid gritted teeth; 1782 worried brows + gritted teeth (held to 1809 with small brow shifts). C1: 1763 smug side-eye, one brow raised; 1767 brow drops; 1770 neutral half-lid; 1773-1775 eyes shift toward C2. Blinks: none. Lip-sync: none (narrator only). Swaps: 8 in 47 clean frames (5.1 per s, bunched 1779-1782: 4 swaps in 4 f).

**5. Assets.** Cart rack glow rays rising 1774-1800 (light streaks, glow ramp); smoke billow behind the cart 1789-1809 (soft round cloud grows, ~10 % W); spark particle burst at the cart's lower right 1797-1810 (fine yellow sparks, on ones).

**6. Style.** 3D set: stone-tile terrace with set-edge seams (dark brown lines ~2-3 px), wooden cart, painted town with orange roofs, flat painted sky with streaky clouds. Palette f1785: #2F6CD2 29 %, #E7D0A4 26 %, #C19B6D 20 %, #789EDD 15 %, #413431 11 %. Grade f1785: luma 0.558, sat 0.531, p2 0.118, p98 0.969. Detail: floor patches Laplacian 1,612-2,634, Canny 15-17 %; sky 0-3. Characters: 2D cards with dark outline. Lighting: sun from front-left, cast shadows of rails on the floor. Props ~8. In-world lettering none.

**7. Captions.** "into a" 1762-1773, "rocket." 1774-1790, "All 82" 1791-1816 (spans the join).

**8. Sound** [picture only]: 1774 glow hum rising; 1781 officer grimace; 1789 smoke puff; 1797 spark crackle.

**9. Visual changes.** pose 2 (1765, 1779); face 8; FX 3; text 3; camera 0 changes (one drift). Longest run with only caption/camera drift: 1788-1809 has the officer's wobble, so none; C1 alone holds 38 f.

**Vocabulary (S2):** C: blue sky + cream/tan floor + navy/red costume accents; CL: two characters on the left third, cart (story object) right third, look-room toward the cart; DL: sun key, cast shadows, soft BG; CM: slow linear push+tilt; MD: holds on C1, continuous wobble on C2; CH: as above; IA: 3D set + 2D cards; AV: glow/sparks [picture only].

---
## S3 (1810-1906): launch and fly-over
**0. Timing.** 1810-1906 (97 f, 3.23 s). In dissolve 1810-1814; out dissolve 1907-1918 (12 f).

**1. Camera.**
| beat | frames | type | size | ease | notes |
|---|---|---|---|---|---|
| a | 1810-1822 | near-hold slow push | scale 1.02 | ease-in (err .090) speed 0.04-0.28 | cart at right, wall FG left |
| b | 1823-1834 | truck/pan right following the rockets | pan +5.1 % W, tilt +3.3 % W | accelerating (steps .23/.60/.76) | starts on the muzzle flash f1823 |
| c | 1835-1866 | fast forward fly over the parapet into the valley, with roll | scale x2.19, pan +24.1 % W, roll +13.3° (+0.4-0.57°/f) | linear (err .046; speed ≈1.45 %W/f constant) | wall slides out of frame bottom 1830-1834; camera follows the rocket swarm (object-follow, swarm held upper-left) |
| d | 1867-1897 | decelerating push + tilt (content down) | scale 1.37, tilt +15 % W | ease-out (steps .97/.92/.36) | settles on the trail-filled sky |
| e | 1898-1906 | near-hold drift | speed 0.08-0.13 | linear | into the dissolve |
Strict definition: one compound move 1810-1906 (1 still frame). Hold 1, moving 96. Depth layers 4 (cart+parapet FG, wall MG, valley with army, mountains+sky). Parallax: obvious during beat b-c (parapet passes under the lens while mountains drift) but the flow split was not clean; ratio [uncertain]. Lens wide; camera at parapet height, then flies out over the drop.

**2. Characters.** Army crowd (tiny figures, unreadable heads; crowd card/instances) in the valley 1833-1906, ≈ 25-30 % W block; not a design-sheet character.

**3. Actions.** Crowd static (no cycle visible) [uncertain at this size].

**4. Faces.** n/a.

**5. Assets.**
| object | class | frames | notes |
|---|---|---|---|
| muzzle flash | scale pop / flash | 1823 (1 f) + afterglow 1824-1825 | p98 0.988 at 1823; bright yellow-white block at the cart's mouth |
| rocket swarm | particle burst → stream | 1825-1866 | white smoke plume with gold spark heads, fans out, grows to fill ~60 % of frame |
| smoke trails | stream/flow | 1835-1906 | thick white trails, then thin wiggly zigzag trails 1859-1906 (looping "every which way") |
| descending rockets | fall (streaks) | 1900-1906 | bright vertical streaks falling; y track not measurable through the trails [uncertain] |
On ones; motion streaks on rockets yes; no squash.

**6. Style.** Stone parapet blocks grey #BAB9C6 with ~2-3 px darker seams; valley in flat patchwork fields (painted, low detail); army as a dense block of tiny figures; flat painted sky. Palette f1860: #6F8958 30 %, #EBE7E5 22 %, #304134 20 %, #BAB9C6 20 %, #537DC9 9 %. Grade f1860: luma 0.563, sat 0.314 (smoke whitens the frame), p2 0.118, p98 0.969. Detail f1860: Laplacian 0-304, Canny 0-5.2 %. Haze on the far valley; sun bloom flare at the horizon (x 15-25 % W, y 50 % H) 1835-1906.

**7. Captions.** "blast" 1817-1829, "off" 1830-1835, "the card" 1836-1845 (VO says "cart": the shipped typo noted in guide m.5 confirmed here), "at" 1846-1847, "once," 1848-1858, "flying" 1859-1870, "every" 1871-1882, "which" 1883-1889, "way." 1890-1899, "But" 1900-1903, "with" 1904-1907.

**8. Sound** [picture only]: 1823 launch blast (flash); 1825-1840 roar/hiss of 82 rockets; 1835 whoosh as the camera clears the wall; 1859-1899 swirling whistles; 1900-1906 incoming whistles.

**9. Visual changes.** camera changes 1823, 1835, 1867, 1898 (4); FX 1823, 1825, 1859, 1900 (4); text 11.

**Vocabulary (S3):** C: cool green/blue + white smoke; CL: diagonal swarm top-left to bottom-right, army low in frame below the caption; DL: sun flare, haze; CM: truck → fly-over with roll; MD: speed held constant during the fly-over (linear), ease-out landing; IA: crowd instances; AV: launch on caption "blast" (word 1819, flash 1823: +4 f after the word).

---
## S4 (1907-1958): impact
**0. Timing.** 1907-1958 (52 f, 1.73 s). In dissolve 1907-1918 (12 f), out dissolve 1959-1968 (10 f).

**1. Camera.** a 1907-1930 slow push-in scale 1.063 (speed 0.07-0.21, linear); b 1931-1958 pull-out + tilt (content down) scale 0.55, tilt +31 % W, peak at p .48, steps .69/2.23/1.21 (ease-in-out by steps; the template fit says linear, err .046). The parapet and its hooks enter the bottom of frame as the camera pulls back behind the wall (1933-1945). Strict: one move 1907-1958 (1 still). Hold 1, moving 51. Layers 4 (parapet FG, grass slope, army/explosions MG, hills+sky). Parallax: parapet FG vs hills visible during b [ratio uncertain].

**2-4.** Army crowd only (no faces).

**5. Assets.**
| object | class | frames | notes |
|---|---|---|---|
| falling rockets | fall (streaks) | 1908-1925 | gold streaks dropping into the army; on ones |
| first explosions | particle burst | 1917-1919 | small orange puffs pop along the line (several 1-2 f pops) |
| explosion line | particle burst / billow | 1919-1932 | line of orange-pink clouds covers the army, grows ~3 % W per f in height |
| big merged fireball | scale pop / billow | 1933-1958 | rises from the centre; fills ~70 % W by 1945 (partly camera pull-out); stepped-colour flat shading (dark orange #BF5D22 cells over yellow core) |
| debris chunks | fall/rotate | 1936-1955 | 2-3 dark chunks inside the cloud |
| orange zigzag streak (one rocket still flying) | rigid translate / flicker | 1937-1956 | wiggly vertical fire streak at x≈60-70 % W, top; jitters each frame |

**6. Style.** Grass slope with painted blade texture (Laplacian 250-586 on the slope, Canny 9-17 %), parapet grey stone. Palette f1935: #A79C7C 25 %, #63725D 23 %, #314C38 23 %, #62912C 16 %, #F2D090 13 %. Grade f1935: luma 0.477, sat 0.402, p2 0.173, p98 0.910. Explosion drawn as flat stepped toon cells (no realistic volume), bloom on the core.

**7. Captions.** "the army" 1908-1919, "packed" 1920-1929, "that" 1930-1938, "tight." 1939-1950, "Not a" 1951-1959.

**8. Sound** [picture only]: 1908 whistle-down; 1917-1919 first pops; 1920-1932 rolling explosions; 1933 big boom; 1937-1956 crackle of the flying streak.

**9. Visual changes.** camera change 1931 (1); FX 1908, 1917, 1919, 1933, 1937 (5); text 5.

**Vocabulary (S4):** C: green + orange fire, complementary; CL: centred fireball, FG parapet frame; DL: emissive core bloom, no shadows readable; CM: push then pull-out reveal; MD: explosion growth eased by the camera; IA: toon FX; AV: big boom 1933 on "that"/before "tight".

---
## S5 (1959-2005): payoff
**0. Timing.** 1959-2005 (47 f, 1.57 s; clean 1969-2005 37 f). In: match dissolve 1959-1968 (10 f, fireball → mushroom cloud). Out: end of video. The video ends 18 f (0.60 s) after the last word "misses." starts (word 1987).

**1. Camera.** a 1959-1964 inside the dissolve (tracker unreliable). b 1965-1982 push-in + tilt down (content up) onto C1: scale 1.453, tilt −23 % W, pan −4.9 % W; steps 1.44/2.10/1.01 (ease-in-out by steps; template linear, err .072). c 1983-2005 hold by eye (23 f, 0.77 s): speed 0.01-0.14 (strict rule marks 1988-2002 as drift; totals scale 1.011, tilt −0.8 % W, i.e. no visible move). Strict: moves 1959-1982 and drift 1988-2002; still frames 14 of 47, longest still run 5. By eye: hold 1983-2005. Subject C1 centred (head at x 36-64 % W, y 55-69 % H). Layers 3 (C1 + parapet, hills, mushroom cloud + sky). Parallax n/a. DOF: hills soft.

**2. Characters.** C1 = same as S2 C1 (headband, hammer, pouch). H = 300 px at f1995 (27.8 % W): outline 9-13 px; eye 60x37 px; spacing 85 px (28 % H).

**3. Actions.** C1 body hold 1969-2005 (37 f; arms crossed, only the face changes). No body action.

**4. Face log.** 1966-1976 half-lid deadpan; 1977-1985 neutral (small "o" mouth); **1986 blink (1 f, eyes as lines)**; **1987 swap to smug: right brow up, smirk** (on the word "misses." at frame 1987 exactly, offset 0 f), held to 2005 (19 f). Lip-sync none.

**5. Assets.**
| object | class | frames | notes |
|---|---|---|---|
| mushroom cloud | float/billow (slow growth) | 1959-2005 | flat stepped orange cells #BF5D22 / dark orange cap, yellow column, cream ring cloud; cap darkens and grows ~5 % W over the shot |
| dust/smoke wall behind C1 | layer swap | 1975 (1 f) | the tan dust layer vanishes in one frame, revealing green hills (histd 0.30); hard FX swap, no fade |
| sky grade | grade swap | 1991 (1 f) | sky jumps from hazy violet to saturated blue in one frame (histd 0.29) |

**6. Style.** Wall: big grey-teal stone blocks #4D5D5F with dark seams ~3-5 px (#2B3438), patchy texture (Laplacian at the wall patch 2,648, Canny 11.4 %); sky flat. Palette f1995: #4D5D5F 25 %, #EBE1D3 22 %, #BF5D22 22 %, #4C71C1 17 %, #2B3438 14 %. Grade f1995: luma 0.483, sat 0.439, p2 0.114, p98 0.976. Composition: symmetrical centre axis, character head directly under the mushroom column (the cloud reads as his "thought"). Caption sits over the chin/chest (caption over the body, as guide m.5 notes for #22 final shot).

**7. Captions.** "single" 1960-1975, "one" 1976-1984, "misses." 1985-2005 (21 f, to the end).

**8. Sound** [picture only]: 1959 rumble under the dissolve; 1975 dust layer drop; 1987 smug face "ding"/sting; end 2005.

**9. Visual changes.** camera start 1965, stop 1983 (2); face 2 (1986, 1987); FX 2 (1975, 1991); text 3. Longest run with nothing changing except slow cloud billow: 1992-2005 (14 f) [the cloud's own slow motion counts as change if strict].

**Vocabulary (S5):** C: blue sky / orange cloud complementary, grey-teal wall; CL: centred hero, symmetric, look straight to camera; DL: back-light from the explosion (no rim on the 2D character), soft hills; CM: eased push onto the face, then hold; MD: blink 1 f then smug swap on the word; CH: smug brow + smirk; AV: face swap on the payoff word, end 0.6 s later.

---
## Character design sheets (summary)
| | C1 headband engineer | C2 helmet officer |
|---|---|---|
| first frame | 1757 (dissolve), clean 1763 | 1757, clean 1763 |
| measure frame | f1800 (body), f1995 (head) | f1800 |
| H | 200 px (f1800), 300 px (f1995) | 205 px |
| head aspect (visible fill) | 0.79-0.83, top hidden by hair | 0.76, top hidden by helmet |
| outline | 9-13 px, #28222E [uncertain] | 5-15 px [uncertain] |
| torso h / w | 1.35 H / 0.93 H (long tunic) | 1.68 H to skirt hem (armour 1.05) / 1.1-1.2 H |
| legs | 1.3 H, 14-16 px lines | 0.93 H, 14-15 px |
| total | ≈3.6 H | ≈3.4 H [uncertain] |
| arms | curved noodle line 13 px (6.5 % H), crossed 2-segment in S5 | curved noodle, raised |
| hands / feet | round dark mittens ≈12.5 % H / line tips | mittens / line tips |
| eyes | 11.5-12 % H tall, spacing 28-29 % H | 10 % H, spacing 28 % H |
| palette | head #FEFDF9, outline #28222E, tunic #E4DBC9, belt #62422F, hair #4A2619, headband #E3DDCE, legs #1E1925 | head #FEFDF9, armour #34416B, skirt #6E1624, helmet #9FAAB8, plume #C21E35, beard #5C3F36 |

## Counts summary (range 1605-2005)
- Shots 5 (S1 starts before range; 4 complete). Joins 4, all dissolves (6, 5, 12, 10 f; mean 8.25 f), 1 of them a shape/position match (fireball → mushroom cloud); all 4 placed while both shots move.
- Camera moves (beats) 17 rows; by the strict definition 6 runs (S1 1, S2 1, S3 1, S4 1, S5 2). Camera still frames: 16 of 401 (all in S5).
- Characters 2 (C1, C2) + army crowd. Actions 3 rows. Holds 4. Face events 14. Lip-sync 0.
- Assets 21 rows. Caption events 37 (36 starting in range + "tiny" carried in). Caption on-offset vs VO word: median −1 f, range −4…+2 f.
- Visual changes: camera 13, pose 2(+1 wobble), face 14, FX/prop 20, text 37.

## NEW vs master guide (with evidence)
1. Final payoff hold is static: camera stops at f1983 and the last 23 f (0.77 s) are a locked hold with only a blink (1986, 1 f) and an expression swap exactly on the payoff word (1987 = "misses." 1987). Rule a7 ("no static hold > 1.5 s") is respected, but the ending is a hold, not a move.
2. Camera ROLL inside moves: +13.3° over 1835-1866 (0.4-0.57°/f) on the fly-over, −6.0° over 1618-1645 in the fly-through (camA rot). The guide says "no roll except a slight roll on dives".
3. A single take of ≥152 f (likely ~229 f) built from 7 chained eased beats with zero still frames (S1), including an object-follow on one arrow (1669-1716) and a tilt-down that is still accelerating into the dissolve (2.1-2.4 % W/f at 1757).
4. Dissolve lengths 12 f and 10 f at the climax (1907-1918, 1959-1968) vs 5-6 f earlier: joins get longer toward the payoff.
5. C1 body proportions differ from m.2 targets: tunic torso 1.35 H and total ≈3.6 H (target torso 0.7-1.05 H, total 2.4-3.2 H); legs 1.3 H agree. C2: armour 1.05 H + skirt to 1.68 H.
6. Two 1-frame FX/grade swaps inside the payoff hold: dust layer removed at f1975 (agrees with guide m.5 "1-frame FX pop f1975") and sky saturation jump at f1991 (new).
7. Officer C2 moves on every frame 1788-1809 (head wobble tween) while C1 holds 38 f: agrees with m.3's "one #22 guard moves almost continuously".
8. The rising arrow snaps upright in 1 f (1662→1663) and drops back into its slot with an ease-in (fit g ≈ 16.8 H/s², R² 0.994) [uncertain].
9. Muzzle flash is 1 frame (1823, p98 0.988), 4 f after the word "blast" (1819).
10. Caption typo "the card" for "cart" f1836-1845 confirmed (guide m.5).
11. Explosions are flat stepped-colour toon cells (#BF5D22 over yellow), mushroom cloud with a cream ring cloud: a flat FX style inside the 3D set.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len_f = 5-6 (mid-story), 10-12 (climax/payoff); evidence 1757-1762, 1810-1814, 1907-1918, 1959-1968.
2. payoff_join = match dissolve 10 f, hero shape at same screen spot (fireball → mushroom cloud, x 30-70 % W); 1959-1968.
3. end_after_last_word_f = 18 (0.60 s); last word 1987, last frame 2005.
4. final_hold_f = 23 (camera speed < 0.15 % W/f), only a 1 f blink then an expression swap on the payoff word (offset 0 f); 1983-2005.
5. take_structure = chained eased beats with 0 still frames, beat length 13-43 f (S1: 15, 28, 23, 13, 18, 17, 43 f).
6. fly_through_push = ease-in to ≈13 % W/f equivalent speed over 15 f, then ease-out 28 f; 1603-1645.
7. camera_roll_deg_per_f = 0.4-0.57 during a fast fly-over (total 13°); 1835-1866.
8. push_onto_payoff_character = scale 1.45 over 18 f + tilt −23 % W, ease-in-out by steps; 1965-1982.
9. head_fill_width_pct_W = 18.5-19 (two-shot), 27.8 (payoff single); f1800, f1995.
10. limb_line_px = arms 13 (6.5 % H), legs 14-16 (7.5 % H), dark #1E1925; f1800.
11. eye_size_pct_H = 10-12 tall, eye_spacing_pct_H = 28-29; f1800, f1995.
12. leg_len_H = 1.3 (C1), 0.93 (C2); torso_h_H = 1.35 (tunic) / 1.05 (armour); f1800.
13. face_swap_burst = 4 swaps in 4 f (1779-1782) on a reaction; blink = 1 f (1986).
14. caption_offset_f = median −1, range −4…+2 vs VO word start; 37 events.
15. muzzle_flash = 1 f full-bright (p98 0.988) + 2 f afterglow; 1823-1825.
16. FX_layer_swap = 1 f hard swaps allowed in a hold (1975 dust, 1991 sky).
17. explosion_style = flat stepped toon cells, palette #BF5D22 / yellow core / cream ring; 1933-2005.

## Open [uncertain] items
- S1 start frame (before range; auto 1520+8 not verified). S1 beat a scale (tracker inliers down to 24).
- Parallax ratios in S1, S3, S4 (no clean FG/BG split in flow); depth layers are by eye.
- Outline widths (shaded side vs lit side; hair contamination), head aspect (tops hidden by hair/helmet), C2 total height, feet size.
- Arrow drop fall samples read from sheets (±10 px) while the camera tilts.
- Ease classes where the template fit and step sizes disagree (S4 b, S5 b).
- Officer head-tilt amplitude (estimate 10-15°, wobble a few degrees).
- Army crowd motion at this size; falling rocket y tracks not measurable.
- Caption cap height/baseline not re-measured here (visually consistent with guide d).

## Caption table (on, off, text, dwell f, VO word frame, offset f)
| on | off | text | dwell | VO | offset |
|---|---|---|---|---|---|
| 1602 | 1614 | tiny | 13 | 1603 | −1 |
| 1615 | 1630 | flames, | 16 | 1618 | −3 |
| 1631 | 1636 | and | 6 | 1633 | −2 |
| 1637 | 1645 | each | 9 | 1639 | −2 |
| 1646 | 1653 | one | 8 | 1645 | +1 |
| 1654 | 1659 | hits | 6 | 1654 | 0 |
| 1660 | 1670 | a tube | 11 | 1660 | 0 |
| 1671 | 1674 | of | 4 | 1672 | −1 |
| 1675 | 1691 | gunpowder | 17 | 1675 | 0 |
| 1692 | 1702 | strapped | 11 | 1693 | −1 |
| 1703 | 1710 | to an | 8 | 1705 | −2 |
| 1711 | 1722 | arrow, | 12 | 1711 | 0 |
| 1723 | 1733 | turning | 11 | 1723 | 0 |
| 1734 | 1746 | every | 13 | 1738 | −4 |
| 1747 | 1761 | one of them | 15 | 1747 | 0 |
| 1762 | 1773 | into a | 12 | 1762 | 0 |
| 1774 | 1790 | rocket. | 17 | 1774 | 0 |
| 1791 | 1816 | All 82 | 26 | 1795 | −4 |
| 1817 | 1829 | blast | 13 | 1819 | −2 |
| 1830 | 1835 | off | 6 | 1831 | −1 |
| 1836 | 1845 | the card (VO "the cart") | 10 | 1834 | +2 |
| 1846 | 1847 | at | 2 | 1846 | 0 |
| 1848 | 1858 | once, | 11 | 1849 | −1 |
| 1859 | 1870 | flying | 12 | 1861 | −2 |
| 1871 | 1882 | every | 12 | 1873 | −2 |
| 1883 | 1889 | which | 7 | 1885 | −2 |
| 1890 | 1899 | way. | 10 | 1891 | −1 |
| 1900 | 1903 | But | 4 | 1903 | −3 |
| 1904 | 1907 | with | 4 | 1906 | −2 |
| 1908 | 1919 | the army | 12 | 1909 | −1 |
| 1920 | 1929 | packed | 10 | 1921 | −1 |
| 1930 | 1938 | that | 9 | 1933 | −3 |
| 1939 | 1950 | tight. | 12 | 1938 | +1 |
| 1951 | 1959 | Not a | 9 | 1951 | 0 |
| 1960 | 1975 | single | 16 | 1960 | 0 |
| 1976 | 1984 | one | 9 | 1978 | −2 |
| 1985 | 2005 | misses. | 21 | 1987 | −2 |
All hard swaps on one frame, no pop/scale/fade; captions stay at full opacity across all 4 dissolves ("one of them" over 1757-1761, "All 82" over 1810-1816, "with"/"the army" over 1907-1918, "Not a"/"single" over 1959-1968). Heavy rounded sans, white with black outline, centred, single line (same system as guide d; cap height not re-measured).

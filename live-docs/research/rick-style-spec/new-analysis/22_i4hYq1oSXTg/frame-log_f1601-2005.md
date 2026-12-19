# Frame log: 22_i4hYq1oSXTg "How One Cart Stopped an Entire Army" (9,235,908 views), frames 1601-2005 (THE ENDING)

- Video: 1080x1920, 30 fps, 2,005 frames (video stream 66.833 s, audio stream 66.897 s, measured with ffprobe). Range: f1601-f2005 (t 53.333-66.800 s), 405 frames, the last 13.5 s of the video.
- Method: I viewed all 405 frames on the contact sheets sheet_f1609-1632 through sheet_f1993-2005 (17 sheets), plus sheet_f1585-1608, which holds f1601-1608 and serves as context before. No sheet exists after f2005. I opened single 540x960 frames in montages at every boundary and event: 1612-1617, 1655-1660, 1661-1682, 1704-1738, 1754-1763, 1808-1815, 1905-1922, 1913-1916, 1958-1977, and face crops of 1762-1809. I pulled full-res PNGs with ffmpeg for f1 (loop check), 1620, 1690, 1750, 1770, 1790, 1800, 1840, 1880, 1930, 1950, 1975, 1990, 2004 and 2005. I measured them with PIL: getpixel hex, row/column runs for outline and caption stroke, luma/sat percentiles, and a 6-colour median-cut palette.
- Tools: `rea-video tiles` at 1/30 s steps over 53.60-54.10, 55.00-55.50, 58.40-58.75, 60.20-60.55, 63.40-64.10, 65.20-65.70 and 65.65-66.00 s (files /root/work/zoom/22_i4hYq1oSXTg_tiles_{1609,1651,1753,1807,1903,1957,1971}_*.jpg). I also wrote my own per-frame metrics over f1591-2005 (/root/work/zoom/22_diff_end.txt): mean absolute diff, 32-bin histogram diff, phase-correlation peak and shift on the top 330 rows at 270x480, and mean luma. For the f1975 event I ran region diffs (character / sky / dust band).
- rea-video decompose package /root/work/out/22_i4hYq1oSXTg/ was complete at the end of this work: VIDEO.md, video/timeline.md, video/rhythm.md, video/shots/09.md and 10.md read; breakdown.json not read. See section R.
- Words: transcripts/txt/22_i4hYq1oSXTg.words.tsv. Word frame = round(t*30)+1.
- Auto join candidates in range (/root/work/joins/22_i4hYq1oSXTg.auto.csv): 1760/4, 1810/6, 1907/10, 1964/2.

## Summary
The range holds **5 shots (A tail, B, C, D, E) and 4 joins. All 4 joins are short cross-dissolves (4-8 f). There are no hard cuts, no wipes and no whips.** Every auto candidate is a real join. Two of them start earlier than the detector says: 1760 really starts at 1757, and 1964 really starts at 1961. I added no missed joins. One 1-frame discontinuity at f1974→1975 is an **FX pop**, not a join: the dust wall behind the parapet vanishes in a single frame while the camera push and the sky continue (region diff: sky 4.5 = unchanged, dust band 5.9→12.0, character 22→25, which is camera motion). Shot A is a long one-take of ≥229 f (≈7.6 s, starting near f1528 per auto 1520/8, outside my range) with 8 camera beats inside my range.

## Shot table
| shot | frames (clean) | start-end s | dur | in | out | camera summary | complete in range |
|---|---|---|---|---|---|---|---|
| A | ≤1585 (rea-video and auto put the start at ~1524-1528; not verified by me) - 1756 | ≤52.800-58.500 | 156 f in range (1601-1756); ≈229 f total | dissolve ~1520-1527 (outside range) | dissolve 1757-1761 | one-take through the lit cart: slow creep → eased crane-up/push into the fuse fan (1604-1623) → rise through the rocket bundle and pitch down to the horizon (1624-1657) → settle (1658-1670) → push-in on the single lifted arrow (1671-1681) → drift/hold while the arrow spins (1682-1717) → pull-back/crane-up as the arrow sinks (1718-1734) → forward creep over the arrow tips (1735-1756) | false |
| B | 1762-1810 | 58.700-60.300 | 49 f (1.63 s) | dissolve 1757-1761 | dissolve 1811-1814 | near-static low-angle two-shot, very slow push/creep (shift 0..-2 px/f @540, pk 0.6-0.7) | true |
| C | 1815-1907 | 60.467-63.500 | 93 f (3.10 s) | dissolve 1811-1814 | dissolve 1908-1915 | hold 1815-1822 → dolly forward over the parapet with the rocket plume (1823-1835, in-shot move) → rise/tilt up following the trails (1836-1860) → slow tilt-up drift into a lattice of smoke trails (1861-1907, decelerating) | true |
| D | 1916-1960 | 63.800-65.300 | 45 f (1.50 s) | dissolve 1908-1915 | dissolve 1961-1967 | high view from the rampart over the army, slow push 1916-1931 → crane-up/tilt as the fireball rises (1932-1941, shift -4…-16 px/f) → slow push (1942-1960) | true |
| E | 1968-2005 (last frame of the video) | 65.600-66.800 | 38 f clean (1.27 s); 45 f counting the in-blend | dissolve 1961-1967 | **none: video ends** | push-in with a slight rise on the inventor (1968-1981, shift +4..+6 px/f), eased to a near-hold 1982-2005 (diff 2.0-2.6, pk 0.84-0.86) | true |

## Joins (first blended frame inside range)
| # | first-last blended | len | type | bridge | auto | VO / phrase |
|---|---|---|---|---|---|---|
| J1 | 1757-1761 (1756 clean; faint heads ghost in from 1757; arrows still ghosted at 1761; 1762 clean) | 5 f | cross-dissolve during motion (both shots moving; the A camera creeps forward) | **same-object bridge**: the cart's glowing orange arrow box (A: centre band y 38-60 % H) → the same cart's yellow arrow rack (B: x 55-85 %, y 38-50 %). The two characters' heads ghost in over the box's back wall. Only partly position-matched. | yes (auto 1760/4; first frame corrected -3 f) | inside "one of them" (one 58.20 s = f1747). The dissolve ends exactly when "into a" (58.70 = f1762) appears |
| J2 | 1811-1814 (1810 clean; 1815 clean) | 4 f | cross-dissolve during motion, angle change (front two-shot → cart from behind on the rampart) | **position-matched smoke-puff bridge**: the beige smoke cloud sits upper right (x 60-95 %, y 30-38 % H) in both shots, and the firing cart is on the right third in both | yes (auto 1810/6 → 1811/4) | the caption "All 82" spans the join. The join sits just before "blast" (60.60 = f1819) |
| J3 | 1908-1915 (1907 clean; old-sky ghost visible to 1915; 1916 clean) | 8 f | cross-dissolve during motion (C tilt drift → D push) | **texture/shape bridge**: the white smoke-trail lattice fills the upper half on both sides. The new shot's sky is also full of trails, so the trails appear to fall onto the army. Not position-matched for the army. | yes (auto 1907/10 → 1908/8) | on "the army" (the 63.60 = f1909). The caption swaps to "the army" at f1908, on the first blended frame |
| J4 | 1961-1967 (1960 clean; wall/character ghost 1962-1967; 1968 clean) | 7 f | cross-dissolve, **shape+position-matched**: fireball → fireball | the mushroom fireball stays at x 50 %, y 25-45 % H on both sides. Only the foreground changes (parapet with hooks → merlon with the inventor) | yes (auto 1964/2 → 1961/7; the detector saw only the middle of the blend) | on "single" (65.30 = f1960) |
Rejected auto candidates: none. Added joins: none. The f1975 pop is logged as FX.

---
## Shot A (tail): fuse fan → rockets → one arrow made into a rocket (f1601-1756, blends out 1757-1761)
**0 Timing.** In range 1601-1756 (53.333-58.500 s), 156 f. Its start is outside the range (rea-video #09 starts 50.767 s = f1524; the auto join 1520/8 → first clean frame ≈1528), so the shot is ≈229 f (7.6 s) in total [start not verified by me]. In: dissolve (outside range). Out: J1 dissolve 1757-1761 (5 f), bridge = cart box.
**1 Typography.** Captions only (list below). There is no in-world text in this shot.
**2 Colour.** Hex (median cut, full res): f1620 #d59639 22 %, #634c31 21 %, #deb670 17 %, #898b99 14 %, #faeebe 13 %, #f0d796 12 %. f1690 #c28235 26 %, #4b4e47 20 %, #6280a0 18 %, #e3dcd6 14 %, #c5b7a7 13 %, #af9e87 9 %. f1750 #b67632, #444540, #496d6b, #b99458, #ccaf7e, #e4cd9c. Grade: f1620 luma 0.632, p2 0.102, p98 0.976, sat 0.532; f1690 0.570/0.141/0.937/0.457; f1750 0.521/0.149/0.902/0.516. Warm golden analogous (bamboo yellow #deb670, box orange #c28235) against complementary sky blue (#6280a0, deeper #286bdb). Bloom on the spark heads (p98 0.976 at f1620). Temperature: warm. The tonal range drops as the camera moves from the fan glow to the hills (luma 0.64 at 1622 → 0.52 at 1742).
**3 Composition.** Strong radial symmetry 1585-1623: the fuse splits into a fan on the centre axis (x 50 %), with leading lines radiating from a vanishing point at frame centre. 1624-1656: the camera is inside the bundle, rockets radiate from the centre and the depth layers are FG rocket ends (blurred), MG shafts and BG sky. 1661-1717: one vertical hero arrow on the centre axis (x 45-55 %), with hills at the 1/3 line (y 30-38 %) and the cart rim at y 58 %. The lower 30 % is busy with arrow tips, but the caption has a black stroke. Density: 82 arrows (VO) + cart box + wall + 4 hooks + hills + sky.
**4 Illustration / set (OWNER PRIORITY A).** **The set surfaces in this shot read as clean CG, not drawn.** Measured: crop f1690 (0-540, 1000-1540) shows the cart wall interior as a smooth orange gradient #c28235→#e7a162, with no ink line on the box edges. The plank seams are rendered geometry, not drawn lines. The parapet stones (crop f1750, 0-540, 350-890) are a light grey slab with a blotchy concrete albedo (#cfc5b6-ish), cast shadows and a straight, perfect edge with no wobble. The arrows are true 3D cylinders with specular highlights and bloom on the gilded heads (1708-1717). The drawn quality comes from the **mountains**, a painted backdrop or low-poly terrain with toon-banded terracing (dark #21343c / #253f47 bands against #558062 green, in hard-edged stripes, f1750). There is no paper grain, hatching or stipple anywhere. The geometry is perfect CG. OWNER PRIORITY B: no characters on screen.
**5 Lighting/camera.** Sun key from the upper left (sun disc visible at f1651-1660 upper left), with bloom on the sparks and lit fuse heads. Soft cast shadows of the planks. Haze on the far hills. Shallow DOF on the FG rocket ends 1615-1656 (blurred). Wide lens feel (≈20-24 mm, strong radial perspective inside the fan). Moves (phase-corr @540): creep (2-4 px/f) 1585-1603; crane-up/push ease-in 1604-1621 (vertical shift rising 4→48 px/f, peak f1621-1622); ease-out 1623-1657 while it pitches down to the horizon; settle 1658-1670 (diff 14.8→2.6); push-in 1671-1681 (the hero arrow grows from ≈18 % H to ≈60 % H in ~10 f [sheet estimate]); near-hold drift 1682-1717 (diff 2.4-7); crane-up / pull-back 1718-1734 (+4..+6 px/f y); forward creep 1735-1756 (+4..+8 px/f).
**6 Motion.** Fuse flames split on ones (every frame). The arrow rises out of the cart 1660-1666 (path animation, ease-out). The gunpowder tubes "grow" on: 1675 one tube → 1677 open tube shell → 1679 two full tubes with strap rings (3-4 f build, no overshoot seen). The strap rings glow 1695-1700. The arrow spins about its long axis 1700-1722 (rotation continuous, ≈1 turn [estimate]). The arrowhead changes material from black to gold 1708-1712 (4 f). The arrow sinks back into the rack 1723-1734. Spark glints run along the shafts 1735-1755 (≈6 glints, 1-3 f each). No squash/stretch, no smear.
**7 Tracking.** None for graphics. The camera follows the hero arrow (it stays at x 45-55 %).
**8 Cuts.** Out J1 dissolve (5 f). Inside: in-shot moves only.
**9 Overlays.** Captions only.
**10 Audio.** VO: "…into 82 [music] tiny flames, and each one hits a tube of gunpowder strapped to an arrow, turning every one of them…". Picture implies fizzing fuse SFX and a glint "ding" on 1735-1755 [uncertain: picture only]. (rea-video sound.md lists an F6 "ding" at 58.4 s = f1753, which agrees with the glints.)
**11 Visual-change log (in range).**
- camera: 1604 crane/push start; 1624 decelerate in the bundle; 1640 pitch down toward the horizon; 1658 settle; 1671 push-in on the arrow; 1682 drift/hold; 1718 pull-back/crane; 1735 forward creep → **8**
- character: 0. face: 0.
- prop/FX: 1601-1614 sparks spread up the 82 fuses; 1660 arrow lifts out; 1675-1679 gunpowder tubes build on; 1695 strap rings glow; 1700 arrow spin; 1708-1712 head turns gold; 1723-1734 arrow sinks back; 1735-1755 glints along the shafts → **8**
- text pops: 15 (captions).
- Longest run with no change except the caption: ≈4 f [estimate]. The spin or the camera drift never stops.

## Shot B: inventor and general beside the firing cart (f1762-1810)
**0 Timing.** 1762-1810, 58.700-60.300 s, 49 f (1.63 s). In: J1 (1757-1761). Out: J2 (1811-1814), bridge = smoke puff upper right.
**1 Typography.** Captions "into a", "rocket.", "All 82". No in-world text.
**2 Colour.** f1790: #547dc0 30 % (sky), #d9ac73 25 % (floor), #2e4b8c 16 % (general's coat / deep sky), #f5dca9 12 %, #d8c4a7 9 %, #8aa2c0 8 %. Luma 0.568, p2 0.102, p98 0.980, sat 0.530. Complementary blue sky vs warm sandstone floor. Accents: red plume/skirt, gold studs and the rocket glow. Floor tile hex at f1790: #edc68d, #d7a56c, #f0ca86, #bd9067.
**3 Composition.** Low-angle (worm's-eye) medium-wide two-shot. Characters on the left half (inventor head centre x≈13 %, general x≈31 %, heads at y 33-45 %), cart rack on the right third (x 55-85 %). The floor lines converge toward the right (leading lines to the cart). Sky takes the upper 45 %. Headroom ≈30 % H over the plume. Depth: FG floor tiles, MG characters + cart, BG town roofs (orange) and hills.
**4 Illustration / characters.**
- SET (Priority A): crop f1790 (500-1040, 1100-1640). The floor stone tiles have a mottled painted albedo (#edc68d→#d7a56c blotches) and sharp CG cast shadows. Joins between tiles are rendered darker grooves of 3-6 px, not drawn ink. The cart wood planks have flat orange albedo with darker plank seams. No outline on any set edge. Perfectly straight geometry. The look is clean stylised CG with painted albedo.
- CHARACTERS (Priority B), measured at f1770 row y=900: inventor head x 35-257 → **222 px = 20.6 % W**, outline 6 px left / 9 px right; general head x 303-525 → **222 px = 20.6 % W**, outline 10-12 px. Head fill #fbfbf8. Outline near-black.
  - Inventor: straight tube/rounded-rectangle tunic (cream #cfc5b6 with a lighter vertical fold texture). Width at the shoulder ≈0.8 head width, at the belt ≈0.9, hem ≈0.95; rounded bottom corners (radius ≈15 % of body width). Stick arms ≈14 px thick, hanging straight. **Stick legs ≈14-16 px, long (≈1.3× head height), straight, no knee bend**, splayed ≈10°. No visible feet (cropped by the frame bottom). Belt with hammer and pouch (costume cue: tools).
  - General: egg/bean upper body in a blue studded coat (#324273 with #d1b084 gold dots), brown beard bib, red drum skirt (hem ≈1.05 head width, slightly flared). Silver bowl helmet with a red plume (cue). Stick legs straight and splayed. **One arm rises 1784→1809** (stick, bent at the elbow upward toward the cart, ≈90° [visual]). **Head/body leans ≈10° to the right 1783-1809** (line of action: a slight C-curve).
  - Faces: general 1762 smug closed smile → 1777 bigger smile → 1779 open grin → 1780 wink (one eye shut) → 1781 eyes squeezed → 1782 gritted teeth with worried brows (held, with the head tilt, to 1810; 1801 brows lower). Inventor: half-lid neutral, 1766 brow raise, 1770 side glance, 1774 back to neutral, 1786 eyes to the cart. **Face changes ≈10 in 49 f (≈6 swaps/s).** Hard swaps, no in-betweens.
  - Poses: inventor 1 pose (49 f). General 3 poses (1762-1782 upright, 1783-1800 lean + arm up, 1801-1810 lean deeper).
**5 Lighting/camera.** Sun key from the upper right, behind the cart. Cast leg shadows fall toward the camera-left. Characters take scene light only slightly (flat fill). Bloom on the cart glow from 1775. Light lens flare/haze around the smoke. Camera: very slow push/creep 1762-1810 (phase shift 0..-2 px/f, pk 0.6-0.7). No DOF blur (all sharp). Lens ≈24 mm, low angle.
**6 Motion.** Pose-to-pose snaps on the general (1-2 f). Head tilt on ones. Spark spray on ones. Smoke puff grows 1790-1810.
**7 Tracking.** None.
**8 Cuts.** In J1, out J2 (both dissolves).
**9 Overlays.** Captions only.
**10 Audio.** VO "into a rocket. All 82…". Picture implies a fizz/whoosh as the rockets start [uncertain: picture only].
**11 Visual-change log.**
- camera: 1762 slow push → **1**
- character: 1783 general leans; 1784 arm up; 1801 deeper lean → **3**
- face: general 1777, 1779, 1780, 1781, 1782, 1801; inventor 1766, 1770, 1774, 1786 → **10**
- prop/FX: 1774 rack glints; 1775 first rocket glow streak; 1783 multiple flames; 1790 smoke puff; 1795 spark spray → **5**
- Longest run with no change except the caption: ≈8 f (1767-1773/1774) [estimate].

## Shot C: the launch from the rampart, camera rides the plume (f1815-1907)
**0 Timing.** 1815-1907, 60.467-63.500 s, 93 f (3.10 s). In: J2. Out: J3 (1908-1915), bridge = smoke-trail lattice.
**1 Typography.** Captions "blast", "off", "the card" [sic, the VO says "cart"], "at", "once,", "flying", "every", "which", "way.", "But", "with".
**2 Colour.** f1840: #3d5b4f 24 %, #a1a8b1 20 %, #689d5e 17 %, #faf7f1 14 % (smoke), #578465 14 %, #ceced6 12 %. Luma 0.568, p2 0.114, p98 0.992, sat 0.416. f1880: #3e565e, #5e8480, #dbd6d7, #f1eae6, #beb7b9, #8ba2a2; luma 0.591, p2 0.184, p98 0.953, **sat 0.309**. The smoke desaturates the frame. Palette shift from warm sandstone to cool greens and whites.
**3 Composition.** 1815-1822: cart on the right third (x 75-100 %), parapet horizontal at y 52-60 %, smoke puff upper right. 1823-1835: the plume of rockets leads from the centre-left over the wall. 1836-1907: the army mass in the bottom 25 % (x 0-80 %), a winding road (S-curve leading line), a tree at the right third, smoke trails radiating diagonally upper left→lower right. By 1880 the army leaves the frame bottom and the sky trails fill 60 % of the frame.
**4 Illustration / set.**
- SET (Priority A): crop f1840 (0-540, 1300-1840): the grass is many alpha-card blades on a flat green ground (#689d5e / #578465), and the army is a mass of tiny instanced figures (silver helmets, orange bodies; heads ≈1.5 % W). The parapet stone is light grey with a blotchy albedo, a perfect edge and no ink line. Farmland is flat colour patches (#c2b484 wheat, greens) with thin dark field borders, map-like. The terraced painted hills are the only drawn-feeling surface. Smoke trails are thick white volumetric ribbons with a soft edge (#faf7f1).
- CHARACTERS (Priority B): the crowd only. Tiny figures, no readable limbs. The pose is static (soldiers standing).
**5 Lighting/camera.** Sun key upper left, with a strong sun glint/bloom on the river (x 10-20 %, y 60 %, f1849-1900). Aerial haze on the far hills. Camera: hold 1815-1822 (diff ≈2); **dolly forward over the parapet 1823-1835** (in-shot move; the wall slides out of the frame bottom by 1833); rise/tilt following the trails 1836-1860 (shift -4,-4 px/f); slow decelerating tilt-up 1861-1907 (shift → 0 by 1896). Lens wide ≈24 mm.
**6 Motion.** Muzzle flash f1823 (1 f peak, diff 22.6). Rockets emerge as a spray over the wall 1826-1835. Streaks fly out 1837-1848. Trails curl and spiral 1849-1907 (comic zig-zag / loop paths on the trails, e.g. 1873-1900). Sparks fall back down 1903-1907.
**7 Tracking.** The camera follows the plume (no graphic tracking).
**8 Cuts.** In J2, out J3.
**9 Overlays.** Captions only.
**10 Audio.** VO "blast off the cart at once, flying every which way. But with…". Picture implies a launch whoosh/fizz on "blast" (f1819-1823) [uncertain: picture only]. rea-video lists a "ding" at 60.7 s = f1822 and sfx near the "blast" label.
**11 Visual-change log.**
- camera: 1815 hold; 1823 dolly forward; 1836 rise/tilt; 1861 slow tilt-up; 1896 near-settle → **5**
- character: 0. face: 0.
- prop/FX: 1823 flash; 1826 spray over the wall; 1837 streaks; 1843 smoke burst fills the upper half; 1849 trails curl/spiral; 1903 sparks fall → **6**
- Longest run with no change except the caption: ≈2 f (the smoke never stops).

## Shot D: rockets rain on the packed army, fireball rises (f1916-1960)
**0 Timing.** 1916-1960, 63.800-65.300 s, 45 f (1.50 s). In: J3. Out: J4 (1961-1967), bridge = fireball at the same spot.
**1 Typography.** Captions "the army" (from 1908), "packed", "that", "tight.", "Not a".
**2 Colour.** f1930: #457333 22 %, #3b4e3a 19 %, #c2b484 17 %, #75745a 17 %, #9a9d66 13 %, #828d59 11 %. **Luma 0.463, p98 only 0.792** (the frame is under a smoke haze, the dimmest highlight in the range). f1950: #e3b478 24 % (fire), #4a484a 19 %, #b18665 18 %, #5777a2 17 %, #ead4ae 12 %, #ca9f75 9 %; luma 0.562, p98 0.925. Accent: the orange explosion (#e3b478 → #ca9f75), complementary to the sky blue.
**3 Composition.** High angle from the rampart. FG: the grey parapet rail at the bottom 10 % with two hooks (x 30-90 %). MG: the army band at y 45-55 %, then the fireball centred at x 50 %. BG: farmland and hills. The fireball grows to fill 60 % of the frame centre by 1950 (focal point at the frame centre). The caption sits on the grass below the explosion.
**4 Illustration / set.**
- SET (Priority A): crop f1930 (400-940, 1380-1920): grass alpha-card blades on a flat green; the concrete rail is a smooth light grey (#c8c8c8-ish) slab with a straight seam and no ink line; a soft blurred FG. Explosions are **stylised toon-shaded puffs**: flat orange lobes #e3b478 with darker #b18665 / brown lobes and hard-edged cel steps, which are the most "drawn" element here. Flying debris chunks are small dark polygons.
- CHARACTERS (Priority B): the crowd only, then hidden by the fire.
**5 Lighting/camera.** Explosion emissive, with bloom (f1936-1940 luma rises 0.50→0.55). A flaming rocket spiral trail (orange, top centre, 1937-1960). Camera: slow push 1916-1931; **crane-up/tilt-up 1932-1941** (shift -4…-16 px/f, the parapet drops out of the frame bottom); slow push 1942-1960. FG rail blurred (DOF).
**6 Motion.** Explosion chain: first pops at 1917 (2-3 small blasts) → 1920 a dozen along the army → 1928 merge into one band → 1934-1945 single fireball billows upward (eased growth) → 1952 mushroom cap forming. Golden streaks (rockets) hit the band 1924-1926. On ones.
**7 Tracking.** None.
**8 Cuts.** In J3, out J4.
**9 Overlays.** Captions only.
**10 Audio.** VO "the army packed that tight. Not a…". Picture implies explosion booms 1917-1935 [uncertain: picture only]. rea-video lists a "ding" at 64.3 s = f1930.
**11 Visual-change log.**
- camera: 1916 push; 1932 crane-up/tilt; 1942 push → **3**
- character: 0. face: 0.
- prop/FX: 1917 first explosions; 1920 chain along the army; 1928 merge; 1934 fireball rises; 1937 burning spiral trail; 1952 mushroom cap → **6**
- Longest run with no change except the caption: ≈2 f.

## Shot E (final): the inventor's smug face before the mushroom cloud (f1968-2005, blends in 1961-1967)
**0 Timing.** Clean 1968-2005, 65.600-66.800 s, 38 f (1.27 s); 45 f counting the in-blend 1961-1967. In: J4 (7 f, fireball→fireball). Out: **none, the video ends on f2005** (no fade, no black, no end card).
**1 Typography.** Captions "single" (from 1960), "one", "misses." "misses." stays on through the last frame (21 f).
**2 Colour.** f1990: #2b425f 31 % (shadowed wall), #4974a8 19 % (sky), #cf7b3c 18 % (fireball), #fbf3e0 16 % (head/smoke ring), #745446 9 %, #d4c0ac 7 %. Luma 0.492, p2 0.110, p98 0.980, sat 0.438. f2005: luma 0.475. Wall hex f1990: #735d55, #786054 (warm-lit stone), #495e67, #1f2e34 (shadow), #33504d. Complementary orange fireball vs blue sky and wall. Corner/edge darkening on the wall: the column at x 200 falls from luma 113 to 35 over 30 px, which reads as a shadowed merlon or vignette [uncertain].
**3 Composition.** **Symmetric centre-axis framing**: the inventor at x 50 % (head x 37-65 %), mushroom stem on the same axis directly above his head, a **smoke ring** framing his head like a halo (y 27-40 %). The merlon wall is a frame-within-frame behind his body. Headroom is filled by the fireball. The caption "misses." sits on his chest (y 69-72 %), overlapping the body. This breaks the "keep caption clear of characters" habit, but not the face.
**4 Illustration / characters.**
- SET (Priority A): crop f1990 (0-540, 1150-1690): the merlon stones are flat blue-grey slabs with a mottled noise albedo (#495e67 → #33504d) and thin dark joint lines ≈6-8 px (#1f2e34), which are geometry seams, not wobble ink. The edges are perfectly straight. Hills behind use painted toon terracing. The mushroom cloud is a toon-stepped puff (flat orange lobes, brown cel shadows, cream ring).
- CHARACTER (Priority B), measured at f1990 row y=1180: head ≈398-706 px → **≈308-330 px ≈ 29-30 % W** (MS). Outline ≈13-15 px (right edge 15 px run) = **≈4.5 % of head width, thicker than the guide's 2-2.5 %**. Head fill #fcfaf6/#fdfbf7.
  - Body: straight **tube/rounded rectangle**, cream tunic with a vertical fold texture. Width ≈0.70 head width at the shoulder and belt (crop: body 230 px vs head 330 px); bottom corners rounded. Belt with a hammer (left) and a pouch (right).
  - **Arms crossed** in front: sticks ≈20 px thick, with the elbows bent ≈90-120° and hands hidden (the only bent limbs in the range).
  - Stick legs ≈16-18 px, straight, parallel, cropped at the frame bottom. One pose for the whole shot (45 f). No lean.
  - Faces: 1968-1974 neutral half-lid with a raised brow → 1975 wide neutral (eyes open, flat mouth) [uncertain, ±1 f] → 1985 squint → 1986 wink → **1987-2005 smug side-smirk with a raised brow** (held 19 f to the end). 4 face changes in 38 f.
**5 Lighting/camera.** Backlit by the fireball (emissive, warm). Character flat-lit. The wall gets a warm rim on the lit side (#735d55) and a cool shadow. Bloom on the fireball stem. Camera: **push-in with a slight rise 1968-1981** (phase shift +4..+6 px/f; head grows), **ease-out to a near-hold 1982-2005** (diff 2.0-2.6, pk 0.84-0.86). Only the fireball churns slowly. Lens ≈35 mm, eye level.
**6 Motion.** At 1974→1975 the dust wall behind the parapet disappears in 1 f (FX pop; region diff dust band 5.9→12.0 while the sky stays at 4.5) and the cream smoke ring is fully formed. Fireball churn continues to the last frame. Face swaps are hard.
**7 Tracking.** None.
**8 Cuts.** In J4 only.
**9 Overlays.** Captions only. **No end card, logo, subscribe prompt, CTA or fade.**
**10 Audio.** VO "single [music] one misses." The picture implies a deep boom/rumble under the fireball [uncertain: picture only]. Audio runs 66.897 s, 0.063 s past the last video frame end (ffprobe).
**11 Visual-change log.**
- camera: 1968 push-in/rise; 1982 ease to hold → **2**
- character: 0 (one pose). face: 1975, 1985, 1986, 1987 → **4**
- prop/FX: 1975 dust clears / smoke ring → **1**
- Longest run with no change except the caption: **19 f (1987-2005)**. The face is held, the camera near-still, and only the fireball churns.

---
## HOW THE VIDEO ENDS (asked by the brief)
- **Last word:** "misses." starts at 66.20 s = **f1987**. The caption "misses." appears on f1985 (-2 f).
- **Last frame:** f2005 (t 66.800 s; video stream ends 66.833 s; audio 66.897 s).
- **Last word start → last frame = 18 f = 0.600 s** (0.633 s to the end of the stream). This is within guide rule 19 (≤ 1.2 s).
- **Final image:** the inventor in MS on the centre axis, arms crossed, **smug side-smirk with a raised brow** (from f1987), backed by a mushroom cloud with a cream smoke ring around his head, on the rampart merlons, caption "misses." on screen. The payoff image lands on the last word, and the smirk swap is on the word (f1987 = word frame, 0 f offset).
- **End card / logo / CTA / fade:** none. The last frame is an ordinary frame of the shot. The camera has been eased to a near-hold since ≈f1982 (≈0.8 s hold at the end).
- **Loop relation to frame 1:** frame 1 shows the **same inventor** (headband, brown curly hair, smug half-lid face) at the cart on grass in front of a castle, caption "He". The last frame shows him smug again, on the centre axis. It is a **character/expression bookend, not a seamless visual loop**: the set, palette (green/grey castle vs orange/blue fireball), framing (he sits left-of-centre at f1 vs centred at f2005) and costume (red diamond tunic at f1 vs cream tunic in f1762-2005 [uncertain whether a deliberate costume change]) all differ. As text, "…not a single one misses. / He …" would only read as a weak loop [uncertain].

## Caption events (f1601-2005)
Word frame = round(t*30)+1. Offset = caption on − word frame (negative = early). All captions: white heavy rounded sans, black outline, centred, baseline y 1376 (71.7 % H), hard swap, one line.
| on | off | text | dwell f | VO word t (s) | word f | offset f |
|---|---|---|---|---|---|---|
| ≤1585 | 1601 | into 82 | ≥17 | into 52.50 / 82 52.80 | 1576/1585 | (on before range) |
| 1602 | 1614 | tiny | 13 | 53.40 | 1603 | -1 |
| 1615 | 1630 | flames, | 16 | 53.90 | 1618 | -3 |
| 1631 | 1636 | and | 6 | 54.40 | 1633 | -2 |
| 1637 | 1645 | each | 9 | 54.60 | 1639 | -2 |
| 1646 | 1653 | one | 8 | 54.80 | 1645 | +1 |
| 1654 | 1659 | hits | 6 | 55.10 | 1654 | 0 |
| 1660 | 1670 | a tube | 11 | 55.30 | 1660 | 0 |
| 1671 | 1674 | of | 4 | 55.70 | 1672 | -1 |
| 1675 | 1691 | gunpowder | 17 | 55.80 | 1675 | 0 |
| 1692 | 1702 | strapped | 11 | 56.40 | 1693 | -1 |
| 1703 | 1710 | to an | 8 | 56.80 | 1705 | -2 |
| 1711 | 1722 | arrow, | 12 | 57.00 | 1711 | 0 |
| 1723 | 1733 | turning | 11 | 57.40 | 1723 | 0 |
| 1734 | 1746 | every | 13 | 57.90 | 1738 | -4 |
| 1747 | 1761 | one of them | 15 | 58.20 | 1747 | 0 |
| 1762 | 1773 | into a | 12 | 58.70 | 1762 | 0 |
| 1774 | 1790 | rocket. | 17 | 59.10 | 1774 | 0 |
| 1791 | 1816 | All 82 | 26 | 59.80 | 1795 | -4 |
| 1817 | 1829 | blast | 13 | 60.60 | 1819 | -2 |
| 1830 | 1835 | off | 6 | 61.00 | 1831 | -1 |
| 1836 | 1845 | the card [sic; VO "cart"] | 10 | 61.10 | 1834 | +2 |
| 1846 | 1847 | at | 2 | 61.50 | 1846 | 0 |
| 1848 | 1858 | once, | 11 | 61.60 | 1849 | -1 |
| 1859 | 1870 | flying | 12 | 62.00 | 1861 | -2 |
| 1871 | 1882 | every | 12 | 62.40 | 1873 | -2 |
| 1883 | 1889 | which | 7 | 62.80 | 1885 | -2 |
| 1890 | 1899 | way. | 10 | 63.00 | 1891 | -1 |
| 1900 | 1903 | But | 4 | 63.40 | 1903 | -3 |
| 1904 | 1907 | with | 4 | 63.50 | 1906 | -2 |
| 1908 | 1919 | the army | 12 | 63.60 | 1909 | -1 |
| 1920 | 1929 | packed | 10 | 64.00 | 1921 | -1 |
| 1930 | 1938 | that | 9 | 64.40 | 1933 | -3 |
| 1939 | 1950 | tight. | 12 | 64.60 | 1939 | 0 |
| 1951 | 1959 | Not a | 9 | 65.00 | 1951 | 0 |
| 1960 | 1975 | single | 16 | 65.30 | 1960 | 0 |
| 1976 | 1984 | one | 9 | 65.90 | 1978 | -2 |
| 1985 | 2005 (end) | misses. | 21 | 66.20 | 1987 | -2 |
Stats (37 events fully in range, excluding "into 82"): dwell 2-26 f (mean ≈10.6 f); offset -4…+2 f (median -1); 1-3 words; **no gaps** (each swap is on the next frame). Captions run over all 4 dissolves at full opacity (e.g. "All 82" spans J2, "the army" starts on J3's first blend frame, "single" spans J4). Rate ≈2.7 captions/s.
Measured typography (full res): "that" f1930 box y 1324-1376 (**ascender/cap height 53 px = 2.8 % H**), width 151 px (14 % W), centre x 49.9 %. "tight." f1950 width 190 px, centre 50.0 %. "gunpowder" f1690 width 416 px (38.5 % W), centre 50.0 %. Glyph stem 14-15 px white (Black weight). **Outer black stroke 6-7 px** plus a dark drop shadow below (≈+3 px y, near-black #000c00). Tracking ≈0 (default sidebearings). Word space ≈ default. Baseline y 1376 = 71.7 % H, stable across all shots.
In-world text: none in this range (cart has no labels).

## Visual-change log (totals, f1601-2005)
| shot | frames in range | camera | character | face | prop/FX | text pops | longest static run (f) |
|---|---|---|---|---|---|---|---|
| A (tail) | 156 | 8 | 0 | 0 | 8 | 15 | ≈4 |
| B | 49 | 1 | 3 | 10 | 5 | 3 | ≈8 |
| C | 93 | 5 | 0 | 0 | 6 | 11 | ≈2 |
| D | 45 | 3 | 0 | 0 | 6 | 4 | ≈2 |
| E | 38 (+7 blend) | 2 | 0 | 4 | 1 | 2 | 19 (1987-2005) |
| total | 405 (incl. 24 blend frames) | 19 | 3 | 14 | 26 | 37 (+1 continuing) | — |
Visible changes (non-text) ≈62 in 405 f = **≈4.6 per second**. In the last 13.5 s, only one stretch exceeds 10 f without a non-text change: the final 19 f hold.

## R. rea-video agreement (package /root/work/out/22_i4hYq1oSXTg/)
rea-video shots overlapping the range: **#09 50.767-60.4 s (f1524-1813)** and **#10 60.4-66.833 s (f1813-2005)**.
- **#09 boundaries:** start outside my range. Its end at 60.4 s = f1813 falls inside my J2 dissolve (1811-1814), so **I agree** within ±2 f. But #09 **merges my shots A and B**: rea-video missed J1 (1757-1761, 5 f, a clear ghosting of two faces over the arrow box on sheet_f1753-1776). **Disagree** on the internal boundary.
- **#10 boundaries:** start f1813 agrees with J2. The end at the last frame agrees. But #10 **merges C, D and E**: it misses J3 (1908-1915) and J4 (1961-1967). Its "transition_in: zoom 59.03-61.87 s" is wrong. The join into #10 is a 4 f dissolve (1811-1814). The 59.0-61.9 s span is the shot B creep plus the shot C dolly over the wall, which are camera moves, not a zoom transition.
- **Class call (#09 and #10 = "live action" 64 % / 62 %, runner-up AI video): DISAGREE.** Evidence: hard flat toon-stepped explosions (f1950 flat lobes #e3b478/#b18665), alpha-card grass, instanced crowd, perfect straight geometry, 2D drawn characters with 6-15 px uniform black outlines (f1770, f1990), white captions. This is a **3D real-time/CG render with 2D drawn character cards composited in**, not camera footage. rea-video's own VIDEO.md says no VLM ran and the call is from pixel statistics only. Its "noise σ / 30 fps native" basis points to a clean 30 fps render, not to a phone.
- rhythm.md key frames for #10 (61.9, 62.4 … 66.167, 66.8 s) are every 0.5 s and look like sampling, not detected events. 66.167 s = f1986 matches my 1985-1987 caption/face swap.
- sound.md says "no sustained music bed detected". The transcript has "[music]" tokens at 53.05 and 65.50 s, so music is at least audible there [uncertain: audio not measured by me].
- The packaging subtitle track in shot 10.md reads "thae çrd" (OCR) for the caption I read as "the card", which confirms the caption itself is mis-spelled (VO "cart").

## NEW vs master guide
1. **Sets are clean CG here, with no ink lines on set edges** (f1690, 1790, 1840, 1930, 1990 crops: no outline on cart, floor, parapet or merlons; perfectly straight geometry; real cast shadows; specular on the arrows). The "drawn" feel comes only from (a) the painted toon-terraced mountains, (b) toon-stepped flat-lobe explosions and smoke, and (c) the 2D outlined characters. This answers OWNER PRIORITY A for this video: Rick's newest sets do not hide CG with linework. They hide it with painted stylised albedo, toon FX and the character layer. This refines guide §e "sets are 3D boxes with painted/drawn textures".
2. **Caption typo shipped**: "the card" for "cart" (f1836-1845). The captions are evidently auto-generated and not proofread.
3. **Caption lead up to -4 f** ("every" f1734 vs word f1738; "All 82" f1791 vs word f1795), outside the guide's -3…+4 window on the early side. Median here is -1 f.
4. **Thicker outline in the final MS**: 13-15 px on a ≈310-330 px head (≈4.5 % of head width) at f1990, versus the guide's 6-10 px (2-2.5 %). In the 21 %-W two-shot (f1770) the outline is 6-12 px.
5. **Two-shot head size 20.6 % W** (f1770) for a low-angle medium-wide. The guide's MS range of 30-39 % applies only to single MS (f1990 is 29-30 %, at the low edge).
6. **One-frame FX pop at f1974→1975** (dust wall vanishes, smoke ring complete) during a push, used as a "clear the air before the payoff" beat 13 f before the last word. Not in the guide.
7. **Ending specifics**: final shot only 38 clean frames (1.27 s) after a 7 f fireball→fireball dissolve. The payoff face swap (smirk) is on the exact word frame f1987. The final hold is 19 f with the camera eased to near-still (the only >10 f static run in 13.5 s). The video ends 18 f after the last word starts. **Character bookend with frame 1** (same inventor, smug face) but not a seamless loop.
8. **Long first take**: shot A ≈229 f (7.6 s) with 8 beats in 156 f, including flying the camera *through* a fan of 82 fuses/rockets. Two in-shot "fly-through" moves in this range: through the fuse fan (1604-1657) and over the parapet with the plume (1823-1835).
9. **"Transformation" shown as an in-place material/assembly change**: the gunpowder tubes build onto the arrow in 3-4 f (1675-1679) and the arrowhead turns black→gold in 4 f (1708-1712) on "arrow,". It is a prop morph, not a cut.
10. **Caption over the body**: in the final symmetric MS the caption sits on the character's chest (f1985-2005). The guide's "lower band kept clear of faces" still holds (the face is above), but bodies are not avoided.
11. All four joins here are 4-8 f, shorter than the guide's default 6-12 f median (here mean 6 f). Two of four are shape/position-matched (smoke puff J2, fireball J4).
12. Saturation dips to 0.309 in the smoke-filled sky (f1880) and p98 to 0.792 under the haze (f1930), below the guide's grade bands (sat ≥ 0.37, p98 ≥ 0.84) for single frames. The rest of the range is within the bands.

## Vocabulary coverage (per group; "same as" where unchanged)
- **T Typography**: heavy rounded geometric sans (Montserrat Black / Arial-Rounded-Black class), sans, weight 900, normal width, roman, sentence case as spoken, single level, cap/ascender 53 px (2.8 % H), tracking ≈0 % (no animation), kerning default, leading n/a (one line), word space default (~0.3 em), baseline 1376 px no shift, centred x 50 %, 1-3 words, no rag/orphans/ligatures/glyph variants, outline 6-7 px #000000, fill #FFFFFF, no gradient/glow/bevel/extrusion/path/warp/mask, drop shadow ≈+3 px y dark, no word emphasis. Same in all shots A-E.
- **LM Lettering motion**: hard swap, 0 f in/out, no easing/overshoot/stagger, hold 2-26 f (mean ≈10.6), sync -4…+2 f (median -1), safe placement x 50 % / baseline 71.7 % H, ≈0.37 s per word. Same A-E.
- **C Colour**: per shot above. Per-scene palette shift: warm gold (A) → blue/sand (B) → cool green/white (C) → green haze + orange (D) → blue + orange complementary (E). No gradients overlaid.
- **S Shape+line**: characters round heads, tube/bean bodies, monoline black outline 6-15 px, no taper. Sets: no outlines, hard CG edges. Explosions: lobed toon shapes with cel steps. Texture: mottled albedo, no paper/grain/halftone/hatching.
- **CL Composition**: radial symmetry (A), low-angle two-shot on thirds (B), diagonal leading trails (C), centred focal fireball (D), symmetric centre axis with halo ring (E). Depth layers FG/MG/BG in every shot. Caption band busy but readable through the stroke.
- **DL Depth+lighting**: sun key upper left/right, cast shadows, bloom on sparks/fire, haze on the far hills, FG DOF blur (A 1615-1656, D rail), no film grain, possible wall shadow/vignette in E [uncertain].
- **CM Camera**: crane/push/fly-through (A), creep (B), dolly over the wall + tilt (C), crane-up (D), push-in to hold (E). No handheld, no roll, no zoom. Graphic tracking none.
- **MD Motion design**: dissolves 4-8 f; in-shot fly-throughs; prop assembly 3-4 f; material swap 4 f; FX pop 1 f; no squash/stretch or smear; the camera eases in and out on every move.
- **CH Character**: head:body ≈1:2.3 (two-shot), outline 6-15 px, dot/half-lid eyes, brows, mouth set (smile, grin, wink, gritted teeth, smirk), face swaps ≈6/s (B) and 4 in 38 f (E), no blinks seen, costume cues = helmet+plume (general) and headband+tools belt (inventor).
- **IA Imagery**: 3D CG sets with painted albedo, painted/toon terrain, instanced crowd, toon FX, 2D character cards. No maps, icons or documents in this range.
- **AV sync**: payoff smirk on the last word (f1987); "blast" caption 4 f before the muzzle flash (f1819 word vs f1823 flash); explosions on "packed" (f1917-1920 vs word 1921). Music and SFX not measured here.
- **EXTRA**: caption typo; 1-f FX pop; no end card; audio tail 0.063 s past the last video frame.

## Counts summary
- Frames analysed: 405 (f1601-2005), on 17 sheets + 1 context sheet.
- Shots: 5 (A partial, B, C, D, E). Joins: 4, all dissolves (5, 4, 8, 7 f; mean 6.0 f), 4/4 auto-detected (2 start-corrected), 0 added, 0 rejected.
- Joins per 10 s in range: 4 / 13.47 s = 3.0.
- Caption events: 37 started in range + 1 carried in; median offset -1 f.
- Visible non-text changes ≈62 (4.6/s). Face changes 14. Camera beats 19.
- Ending: last word start f1987 → last frame f2005 = 18 f (0.60 s); no end card; character bookend with f1.

## Open [uncertain] items
- Shot A start frame (≈1524-1528) not verified (outside range).
- Exact frame of the inventor's 1975 face swap (±1 f) and whether the 1974/1975 event is a cut-in layer change or a rendered dust dissipation (no composition change, so it is treated as FX).
- Whether the inventor's red tunic (f1) vs cream tunic (f1762-2005) is a deliberate costume change or a second character with the same head.
- Wall darkening in E: shadow or vignette.
- Music/SFX: picture-only inferences. The transcript "[music]" tokens disagree with rea-video's "no sustained music bed".
- Arrow push-in scale (1671-1681) and spin count are sheet estimates.

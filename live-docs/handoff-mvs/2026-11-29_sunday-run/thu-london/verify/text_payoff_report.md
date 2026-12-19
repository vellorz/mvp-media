# London TEXT + PAYOFF verifier report (Nov 30 2026)
Video: round2/ldn_r2_2k.mp4 (1440x2560, 30 fps, 1867 f, 62.233 s video, 62.233 s audio). Slices: TEXT and PAYOFF only.
Method: 63 frames at every 30th frame (sheet review), mid-frame of every one of the 176 captions at full 2K (pixel measurement), every 2nd frame 1806-1842 and every 6th frame 1680-1866 at full size, poster pixel comparison, caption list in ldn_r2.post.json vs audio/vo_trim.wav.words.json (+0.1 s mix delay) and vo_text.txt.

## Counts
CRITICAL 0 | MAJOR 1 | MINOR 7

## CRITICAL
None. Poster is whole, real, and never covered; no caption on a black/empty frame; no render-level critical found in my slice.

## MAJOR
M1 (post/owner decision, not a render fix). Claims outside the allowed-facts list. Allowed list covers: 1947 gift, plaque 1940-45, first tree 1942, November cut with ambassador/mayor/Lord Mayor, >20 m, 2026 tree 21 m "Jolly Cheery", public vote, lights 6 PM Dec 3. The video also states or shows:
- Norwegian commando arrives in London with two spruces "from a raid" (0-5 s); king in exile and one tree a gift for him ("TIL KONGEN / God Jul!" tag, f 270-330).
- Dock workers laugh "A Christmas tree in the middle of a war?" (f 313-423). The script itself marks this as dramatized.
- Navy spy officers after a "fancy dinner at the Savoy" drag the other tree into Trafalgar Square; "one of them later wrote spy novels you might know" (SPY NOVEL books, f 690-704). That is Ian Fleming, role only.
- "Local kids even sang carols while they sawed" (2026), single source (londonxlondon.com) per script.md.
- Tree is shipped across the sea; "stands it up right under Nelson, who still gets to look down on it"; "Oslo's mayor and London's officials hike into the woods"; the plaque second line "A tree has been given annually since 1947" (f 1396-1481) is not in the allowed list.
script.md carries a source table (Wikipedia / The Times / londonxlondon) marking all of these Verified; I did not re-verify them online (see "Could not check"). Tree age is correctly not claimed (good, contested). "21 m" sign and caption "21 metres" agree with allowed fact. Decision needed: accept the sourced extras or cut. If kept, the dock-laugh is the only invented beat and should stay flagged as dramatized.

## MINOR
m1. Caption text differs from vo_text.txt: f 1135-1152 "saw it." vs script "sawed." (VO file, SCRIPT_GATE and FINDINGS F3 say whisper small.en hears "saw it" on raw and trimmed alike; medium.en hears "sawed"). If the voice says "sawed", the caption is wrong by one word. Words.json has "saw ... it." at 37.76 / 37.98 s. Post fix: change card to "sawed." (or confirm by ear).
m2. Caption covers in-world sign text: f ~690-700 caption "you might" lies across the red SPY NOVEL book ("NOVEL" partly hidden). Gag still reads from the first two books. Post fix (move cards in that shot) or accept.
m3. Caption covers a prop/knob: f 1375-1392 "a drawer." over the drawer knob. Cosmetic only.
m4. f 0-10: only in-world text on the hook frame is the "WHARF NO. 4" painted sign, upside-down and cut off at the frame corner (f 0, crop checked at full size). Not readable; cosmetic.
m5. "at 6." (f 1713-1738) has no PM marker; allowed fact is 6 PM, and the VO says "six". Reads as time only because the clock and dusk tree are on screen. Acceptable; flag as a thin number caption.
m6. Plaque smaller lines ("for their assistance during the years 1940-45", "A tree has been given annually since 1947") are tiny (about 1 % cap height) on a 360 px sheet and soft at 1440 wide; the three bold lines read fine. Legibility on a phone is marginal for the 1940-45 line, which is the key allowed fact.
m7. Payoff caption band: cards drop from the normal 71.7 % baseline to 76.6-79.5 % (glyph bottoms at y 1960-2035, f 1826-1858). The bottom UI zone starts at 80 % (y 2048), so descenders sit 13 px above it. Also f 1824 "tree": poster mat bottom y 1741, caption white top y 1767 (26 px gap, no overlap but tight). Post-level, intentional (FINDINGS F9 S18 fix); fine on Reels/Shorts, tight on TikTok.

## TEXT scorecard (measured)
- T1 caption bottom: glyph baseline row 1835 = 71.7 % H on 110 of 176 cards; descender cards 72.3-72.4 % (the y/g/p bottoms). PASS. Payoff cards deliberately lower (m7).
- T2 cap height: font_px 102 (post.json); measured cap-letter run about 68-71 px on t/d ascender frames, caps like "During" 71 px. PASS (70-84, lower edge).
- T3 centred: centre 49.7-50.1 % across all 176 cards (median 49.9). PASS.
- T4 words per card: max 3 ("World War II," counted as 3, "a Norwegian" 2, "Every November," 2). No card over 3. Width: median 20.2 % W; max 64.8 % W ("Every November," f 916-933, 2 words); next 50.3 % ("World War II,"), 48.1 % ("a Norwegian"). Median passes 50 %; one card widest at 64.8 %, still inside the 12 % side gutters (17.6-82.4 %).
- T5 timing vs word start (+0.1 s mix delay), all 176 cards matched to their first word: caption appears 0 f before the word on 106 cards, 1 f before on 69, 3 f before on 1. Never after. Lag distribution after the word: 0 f for all (PASS, v1.4 spec max +2 f). On screen: 96.0 % of runtime (79 % floor PASS); only gaps over 8 f are 11 f (f 29-40) and 10 f (f 933-943), both in natural pauses. Cards per word 176/213 = 0.826 (0.77-0.85 PASS). Dwell mean 0.340 s (0.32-0.35 PASS), P90 0.567 s (0.53-0.57 PASS).
- T6 style: Montserrat Black white, thick black outline and shadow, crisp. Checked across the clock-to-lit-tree-to-stall dissolve (f 1712-1742) and the other 30-frame samples: cards stay sharp over every dissolve. PASS.
- T7 caption never covers a face or the poster: checked every card frame; caption sits over legs, torsos, props and floors, never on a face (tallest face-to-band proximity: f 450-480 officers, bodies only). Poster: never covered (below). PASS with m2, m3.
- S8/R11 digits: "1947", "21", "3rd", "6" are digits; "World War II" numeral; no spelled-out numbers in captions. PASS. VO spells them (two, twenty-one, third, six): fine.
- Safe areas: no caption or key subject in top 12 % or in the bottom 20 % except the payoff band note m7. Poster top at 24.3 %, poster bottom 75.6 % at the end. PASS.
- No caption over a black or empty frame: PASS (frame 0 sits on wood; last caption ends f 1858, final 8 frames have no card, poster only).

## In-world text read (frame: text)
f 0 "WHARF NO. 4" upside-down/cropped (m4); f 270-330 tag "TIL KONGEN / God Jul!" (correct Norwegian); f 450-480 none; f 690-705 "SPY NOVEL" x3 (spelled right); f 720-780 "FRED! 1945" (correct Norwegian "peace"); f 810-870 year signs "1947, 1948, 1950, 1960, 1990, 2000"-style row, spelled/numbered right; f 1260-1330 small "JOLLY CHEERY" sign at tree base; f 1410-1481 plaque "This tree is given by the city of Oslo / as a token of Norwegian gratitude / to the people of London / for their assistance during the years 1940-45. / A tree has been given annually since 1947." (spelled right; matches the allowed 1940-45 line); f 1500-1650 "JOLLY CHEERY / 21 m . Oslo . 2026" (right; head overlaps the sign end for a few frames at f 1620-1650, MINOR cosmetic); f 1680-1720 clock face reads 6:00; f 1740-1866 "LONDON" and "UNITED KINGDOM" on the poster. No misspellings found.

## PAYOFF (poster)
- E1 in-world: the real poster hangs on the wood back wall of the lit market stall (gift boxes below, string lights, lit tree behind); the shot pushes in to the wall. Not a floating overlay. PASS.
- E2 whole poster, border, UNITED KINGDOM line: visible and uncropped in every sampled frame 1740-1866 (every 6th, every 2nd for 1806-1842). Edge measured: at f 1866 mat x 262-1176, y 623-1936; art (cream border plus image) x 316-1125, y 674-1887. In the earlier stall frames (1740-1800) the poster is small (about 20-35 % W) but whole. f 1716-1735 is the clock-to-lit-tree-to-stall transition, no poster. No caption on the poster at any frame; closest approach f 1824 (26 px gap). PASS. (Poster visible earlier at f ~1230-1290, small in the stall; fine.)
- E4 move lands: camera is still pushing in through f 1842 (mat top y 634) and has settled by f 1860; last word "war." starts at 61.38 s (f 1841); poster at final scale from f 1860. Landing lands about 0.6 s after the last word's start, before the cut. PASS (move completes on the final line). Final 7 frames (1860-1866) are a static hold.
- E5 real file at true aspect: art area 809 x 1213 px = 0.667 (london.png 1024x1536 = 0.667). Grayscale correlation 64x96 against the real poster 0.998 (MAE 8 on 0-255), full-res 0.935 (colour grade). Sharpness (Laplacian variance) 869 vs 885 for the file: sharp, not blurred. The white mat around it is added by the scene; the poster's own cream border is intact. PASS.
- Readability: final poster width 63.5 % of frame with mat (56.2 % art only), height 51.3 %, brightest and sharpest object, centred in the upper two thirds. PASS.
- Ending on last word: last word "war." starts 61.38 s (with delay) and ends 61.68 s; video and audio both end 62.233 s = 0.85 s after the start of the last word and 0.55 s after its end (limit 1.2 s). PASS.
- Never "on your wall": no "wall" in vo_text.txt, words.json or any caption. PASS.

## Render-level vs post-level
Render-level (needs a shot re-render): none from my slice.
Post-level (caption/cards only): m1, m2, m3, m5, m7. Owner decision: M1.

## Could not check
- Did not verify the cold-open facts online (commando/Savoy/Fleming/kids carols/plaque wording); only compared them with COMMON_LDN allowed list and script.md sources.
- Did not listen to the audio; "sawed" vs "saw it" rests on the words.json transcription and notes in FINDINGS/SCRIPT_GATE.
- Caption position was measured from white glyph pixels with a black-outline filter; widths are accurate to a few px, cap-height edge case (68-71 px) to about 1 px. I did not run captions.py (engine path not on this mount).
- Poster bbox for f 1680-1740 was read visually (the automatic mask is polluted by the clock face); frames between the 6-frame samples are not each inspected.
- Visual quality of the shots (posterized hook frame, tilted Nelson shot) is outside this slice.

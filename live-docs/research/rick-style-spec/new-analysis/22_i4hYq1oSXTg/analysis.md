# 22_i4hYq1oSXTg: "How One Cart Stopped an Entire Army": authoritative per-video record

- Channel: Ricks Clips (private reference, analysis only). 9,235,908 views, published 2026-11-11.
- 1080x1920, 30 fps, 2005 frames, 66.83 s. Frame n = (n-1)/30 s.
- Author: opus-synthesis (design-synthesis analyst). Date: 2026-11-19.

## a. Method and sources

**Sources merged**
- Five frame logs, all read completely: frame-log_f0001-0400.md (L1), f0401-0800 (L2), f0801-1200 (L3), f1201-1600 (L4), f1601-2005 (L5).
- Their shots_f*.json files.
- The orchestrator's joins.verified.csv (18 cross-dissolves), pacing.json / pacing_print.txt, and audio.json / audio_print.txt.
- words.tsv and the transcript txt.
- rick-master-guide.md and VOCABULARY.md.
- The rea-video package /root/work/out/22_i4hYq1oSXTg/. I read VIDEO.md, video/*.md, shots/*.md, storyboard.jpg and audio.png, ran `rea-video review`, wrote review_answers.json and ran `apply-review --by opus-synthesis --lang en`.

**Conventions**
- Citations use the form "L3 f960" (log + frame) or "own look f1290" (my own check of a frame or a full-res still in /root/work/zoom/).
- Measurements in px are at 1080 width unless marked otherwise.
- Shot boundaries: the "first-last f" columns use pacing.json's join midpoints. "Clean f" means frames with no dissolve ghost.

**My own checks, made where logs disagreed or the brief asked**
1. **No join inside f435-865.** Sheets f745-888 show continuous motion. A frame-diff spike scan over f430-870 (/root/work/zoom/diff22s.py) finds only three spikes, and each is an in-shot event: f442 glow pulse, f549-550 foreground bolt passing the lens, f775 screen shake. The dissolve to the night rampart starts at f866-867: the lantern ghost is clear at f868 and the old set is gone by f874. So shot 6 is one take of 14.7 s.
2. **Shot 15 is f1530-1756 with no joins.** It runs clean from f1530 after the f1522-1529 dissolve, and the spike scan over f1525-1762 finds no spike. The dissolve out runs f1757-1761, clean at f1762.
3. **The caption at f1836-1845 reads "the card".** Confirmed on the full-res frame f1840 (/root/work/zoom/22_cap1840.png). words.tsv has "cart" at 61.20 s, so this typo shipped.
4. **Outline thickness.** I re-measured on full-res frames f20, f640, f1290 and f1770 (scripts prof2.py, outline2.py).
   - I reject L4's 7-10 px at f1290: my chin column scans give 15-18 px.
5. **Character identity.** L3 called the red-coat headband character "the general" at f865-936. Own look at f865/f874: he is the inventor. He has the headband and the crimson diamond-quilted coat, and he throws the coat over the cart at f916. Under it he wears a cream tunic, which answers L5's open question about the "cream tunic": it is a costume change made by taking the coat off.
6. **Shot 5 static run.** L2 claimed a static run of f401-411. The sheets show the officer's eyes shifting at f403 and the inventor's eyes closing at f404 and reopening at f409. So the longest run is about 5 f [uncertain].

**Nothing copied.** No footage, lines or music were copied anywhere. Quoted lines appear only as analysis of the transcript.

## b. MASTER SHOT TABLE (19 shots, 18 joins, all cross-dissolves, 0 hard cuts)

- Music level: audio.json 3 s music-LUFS curve, averaged over the shot. Gap = VO LUFS minus music LUFS over the same windows.
- SFX candidates: audio.json sfx_candidates and strong onsets inside the shot. All are [heuristic].
- Camera takes: camera beats inside the one continuous shot, from L1-L5.

| # | first-last f (mid) | clean f | start-end | dur f / s | join in (type, f, bridge) | cam takes | content | VO words | music LUFS mean (min/max) | VO-music gap dB | SFX candidates [heuristic] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-144 | 1-139 | 0:00.00-0:04.80 | 144 / 4.783 | video start | 6 | Inventor cranks a drill into the plank (MS) > crash push to drill CU > whip-crane over the fort > valley + marching army > push to enemy general under umbrella | "He drilled 82 holes into the wood because down the hill an army is marching straight" | -28.9 (-31.0/-27.0) | 14.1 | sfx_candidates: none; strong onsets: 0.09, 2.30, 2.95, 3.60, 4.67 |
| 2 | 145-180 | 149-173 | 0:04.80-0:06.00 | 36 / 1.200 | dissolve 9 f from f140; general + umbrella | 1 | Low angle on the enemy general on his red palanquin-cart, soldier walks FG, fort wall BG | "for his fort. And while everyone" | -30.7 (-31.0/-30.3) | 15.2 | sfx_candidates: none; strong onsets: 5.71, 5.97 |
| 3 | 181-238 | 187-235 | 0:06.00-0:07.93 | 58 / 1.950 | dissolve 13 f from f174; dust puff to round head (shape match) | 1 | Fort soldiers at a grindstone inside the gateway; truck left reveals blond + kettle-helmet soldiers | "else sharpens swords, he's in the" | -30.1 (-30.7/-29.2) | 14.2 | sfx_candidates: none; strong onsets: 6.76, 7.25 |
| 4 | 239-391 | 242-388 | 0:07.93-0:13.03 | 153 / 5.100 | dissolve 6 f from f236; head to head | 4 | Inventor alone in sunbeam corner still drilling; commander enters, asks lip-synced 'grating cheese?'; wood-shaving gag | "corner still drilling. His commander asks, are we fighting them or grating cheese? But it" | -30.4 (-32.9/-28.2) | 14.7 | sfx_candidates: none; strong onsets: 12.28, 12.86 |
| 5 | 392-428 | 395-423 | 0:13.03-0:14.27 | 37 / 1.250 | dissolve 6 f from f389; commander head | 2 | Commander leans in; inventor holds up the lit hole-grid plank (reads as a grater); red-cone tower BG | "gets weirder. He bolts" | -29.1 (-29.2/-29.1) | 14.1 | sfx_candidates: none; strong onsets: none |
| 6 | 429-870 | 435-865 | 0:14.27-0:29.00 | 442 / 14.717 | dissolve 11 f from f424; the board itself (shape match) | 10 | One 14.7 s take: inventor bolts plank to cart, threads rope through all 82 holes, twists rope ends; soldier reaches, rage FX, slap, shockwave ring, screen shake, crane-up | "the [music] wood onto a cart and into every hole goes something long and thin wrapped in paper, each with a string. Then he twists all the strings into one rope nobody's allowed to touch. One soldier reaches for it and he slaps his hand so hard the whole fort hears it. That night" | -28.1 (-32.0/-19.5) | 13.5 | sfx_candidates: 18.60 s (f559), 25.12 s (f755); strong onsets: 14.65, 15.23, 16.46, 17.09, 17.34, 18.41, 18.60, 19.18, 21.06, 21.85, 22.64, 23.82, 25.12, 26.10, 27.45, 27.75 |
| 7 | 871-1104 | 876-1099 | 0:29.00-0:36.80 | 234 / 7.800 | dissolve 10 f from f866; inventor held at same spot + rope coil to wheel (shape/position match); day to rainy night; missed by auto detection, added in verification | 9 | Rainy night on the rampart: inventor throws his crimson coat over the cart ('human umbrella'), speaks his own lip-synced line | "it pours. So [music] he throws his coat over the cart and lies on top of it like a human umbrella. One drop gets in there and we're all dead. The next" | -29.3 (-31.3/-28.3) | 14.0 | sfx_candidates: none; strong onsets: 29.40, 29.54, 30.51, 33.37 |
| 8 | 1105-1172 | 1110-1170 | 0:36.80-0:39.07 | 68 / 2.283 | dissolve 10 f from f1100; same cart, night to dawn | 2 | Dawn on the rampart, coat-covered cart; ladders slam against the walls | "morning ladders slam against the walls and the" | -29.6 (-30.1/-29.2) | 15.9 | sfx_candidates: none; strong onsets: none |
| 9 | 1173-1214 | 1176-1209 | 0:39.07-0:40.47 | 42 / 1.367 | dissolve 5 f from f1171; thematic: coat 'umbrella' to parasol | 1 | Enemy army charges (spiked helmets, chevron shields) | "army charges. Everyone" | -30.8 (-31.4/-30.1) | 18.2 | sfx_candidates: none; strong onsets: none |
| 10 | 1215-1303 | 1219-1300 | 0:40.47-0:43.43 | 89 / 2.983 | dissolve 9 f from f1210; weak | 4 | Row of fort soldiers screaming at the calm inventor (non-quoted mouth flaps) | "screams at him to do something, but he just watches them get" | -32.2 (-32.7/-31.4) | 18.4 | sfx_candidates: none; strong onsets: none |
| 11 | 1304-1356 | 1307-1352 | 0:43.43-0:45.20 | 53 / 1.750 | dissolve 6 f from f1301; weak: heads row to army band | 1 | Inventor at the parapet watching the army come closer | "closer and closer until they're packed" | -30.5 (-32.2/-29.0) | 15.5 | sfx_candidates: 43.51 s (f1306); strong onsets: 43.51, 44.35, 44.88 |
| 12 | 1357-1407 | 1360-1404 | 0:45.20-0:46.90 | 51 / 1.717 | dissolve 7 f from f1353; none | 1 | High wide over the packed army with banners, truck move | "shoulder to shoulder, close enough" | -28.9 (-29.0/-28.7) | 14.4 | sfx_candidates: 46.67 s (f1401); strong onsets: 45.49, 46.46, 46.67 |
| 13 | 1408-1452 | 1411-1449 | 0:46.90-0:48.40 | 45 / 1.517 | dissolve 6 f from f1405; helmets to helmets, shield (shape match) | 1 | Closer on the front rank: helmets and teeth | "to see their teeth. That's" | -29.2 (-29.9/-28.7) | 14.9 | sfx_candidates: none; strong onsets: 47.25, 48.04 |
| 14 | 1453-1525 | 1457-1521 | 0:48.40-0:50.83 | 73 / 2.417 | dissolve 7 f from f1450; weak: helmet | 1 | Inventor rips off the coat (cream tunic underneath) and lights the rope | "when he rips off the coat and lights the rope. The spark" | -29.6 (-29.9/-29.2) | 15.7 | sfx_candidates: none; strong onsets: 48.67, 49.97, 50.18 |
| 15 | 1526-1758 | 1530-1756 | 0:50.83-0:58.60 | 233 / 7.783 | dissolve 8 f from f1522; board + rope (shape match) | 11 | 7.8 s macro fly-through following the spark along the rope through the holes; rods turn into rockets | "races down it and splits into 82 [music] tiny flames and each one hits a tube of gunpowder strapped to an arrow, turning every one of them" | -31.9 (-33.0/-29.8) | 17.6 | sfx_candidates: 55.15 s (f1655), 57.38 s (f1722); strong onsets: 52.80, 55.15, 55.82, 55.98, 56.77, 57.38 |
| 16 | 1759-1812 | 1762-1810 | 0:58.60-1:00.40 | 54 / 1.783 | dissolve 5 f from f1757; same cart, heads ghost | 1 | Cart bristling with rockets, soldiers' heads reacting | "into a rocket. All 82" | -26.8 (-31.0/-22.8) | 13.1 | sfx_candidates: 59.88 s (f1797); strong onsets: 59.14, 59.88 |
| 17 | 1813-1911 | 1815-1907 | 1:00.40-1:03.70 | 99 / 3.300 | dissolve 4 f from f1811; smoke puff, position match | 4 | All rockets blast off at once, smoke-trail lattice over the army | "blast off the cart at once, flying every which way. But with the" | -24.0 (-26.4/-22.8) | 9.3 | sfx_candidates: 62.67 s (f1881); strong onsets: 60.74, 62.67 |
| 18 | 1912-1964 | 1916-1960 | 1:03.70-1:05.47 | 53 / 1.750 | dissolve 8 f from f1908; smoke-trail lattice | 3 | Explosions on the packed army, fireball | "army packed that tight, not a single" | -22.7 (-23.9/-21.5) | 7.4 | sfx_candidates: none; strong onsets: 63.76, 65.46 |
| 19 | 1965-2005 | 1968-2005 | 1:05.47-1:06.83 | 41 / 1.383 | dissolve 7 f from f1961; fireball to fireball (shape match) | 2 | Inventor close, satisfied; final fireball; end 0.63 s after last word | "[music] one misses." | -21.5 (-21.5/-21.5) | n/a | sfx_candidates: none; strong onsets: 66.29 |

Notes:
- **Shot 7.** L3 saw it clean from f874.
- **Shot 19 gap.** It has no full 3 s window. The last window (64.5 s) gives a gap of 6.8 dB and music at -21.5 LUFS. The per-second music energy rises -26.0 to -24.0 dB in s64-65.
- **Join rate.** 18 joins in 66.8 s = 2.69 per 10 s (pacing.json). The rate is uneven:
  - 0 joins from f429 to f865 (14.7 s);
  - 0 joins from f1530 to f1756 (7.6 s);
  - 6 joins between f1100 and f1522 (14 s, about 4.3 per 10 s).
- **Shape or position matched bridges:** 7 of 18 (39 %): f174, f424, f866, f1405, f1522, f1811, f1961.
- **Same-subject continuity bridges:** 4 (f140, f389, f1100, f1757).
- **Weak or no bridge:** f1210, f1301, f1353, f1450.

## c. FULL SHOT RECORDS

### The global caption system (holds for every shot unless the shot says otherwise)

- **Typeface.** Heavy rounded sans of the Arial Black / Montserrat Black class (L1 f290). Own look: f292 "commander" and f1840 "card" both have a double-storey "a".
- **Style.** Weight 900, roman, white fill #FFFFFF with a black outside stroke of about 4 px. The soft drop shadow is [uncertain] (L1).
- **Size.** Cap height 52-55 px (2.8 % H), x-height 40 px.
- **Position.** Baseline y = 1376 px (71.7 % H), centred on a single line. Tracking is about 0 and the word space is 24-26 px (L1 f160/f290).
- **Swap behaviour.** Words swap hard, with no animation. Captions are 1-3 words, spoken case, numerals as digits, punctuation kept. A quoted line gets no quote marks and no style change (L1 S4).
- **Lock.** Captions are screen-locked and stay at full opacity through dissolves (L1-L5).
- **Counts.** 190 caption events across the video (merged list in shots_master.json "captions").
  - Dwell: mean 10.55 f, median 10, range 2-26 f.
  - Swap rate: 2.81 per second (pacing.json: 188 swaps).
- **Offset against the VO.** Mean -1.2 f in f1-400 (L1), range -5 to +1 f. words.tsv is quantised to 0.1 s.
- **Typo.** "the card" at f1836-1845 should read "cart" (own look at full-res f1840).

### Shot 1. f1-144 (clean 1-139), 0.00-4.80 s, 4.78 s, 6 camera takes
- **Typography:**
  - Global system. 16 caption swaps, "He" ... "straight". "82" is set in digits and dwells 20 f (f15-34). Cap offsets run 0 to -2 f (L1 §4).
  - In-world text: none. The banners carry a tiger pictogram (L1).
- **Color:**
  - Sampled hues (f1): sky #4f75b8, wall #847a6f, grass #a0c050, tunic #ad304c, wood #867d6b.
  - f1 levels: luma 0.563, sat 0.395, p2 0.075, p98 0.944.
  - Valley at f80: sat 0.489, p2 0.139 (haze lifts the blacks).
  - Overall: warm-neutral day. Complementary pairs: crimson against green, blue banner against warm wood. No LUT tint (L1).
- **Composition and layout:**
  - T1: the hero sits on the left third (head x 22-55 %), the plank on the right third.
  - T3: the drill chuck sits on a third point and the plank diagonal leads the eye.
  - T6: the road is an S-curve leading line to the army.
  - T7: the general is centred under the umbrella.
  - Depth: FG grass blurred, MG character, BG wall and sky. The valley has 4 layers.
  - Headroom is small: the hero's head top is at 35 % H.
  - The caption band sits over grass and the plank base (L1).
- **Illustration and character:**
  - Hero head: 355 px = 33 % W (L1 f20). Own look f20: the outline is 11-13 px, dark violet-black #221526, with a 1-2 px bright inner rim (L1 row 860).
  - Hero costume: crimson quilted tunic with a diamond pattern and a belt.
  - Hero build:
    - pear/bean body; shoulder about 0.9x head width, hem about 1.0x;
    - noodle legs 11-12 px with knees bent 130-150 deg;
    - noodle arms and dark round mitt hands;
    - a forward lean of about 15 deg into the drill (L1).
  - General: bell lamellar armour, horned kabuto, grimace, head about 13 % W.
  - Faces: 0 changes.
  - Sets (Priority A):
    - Bricks: ink mortar 3-4 px (luma 13-17) plus a 2-3 px bevel highlight; mottled faces at luma 150-190 (L1 f20, x=150).
    - Pagoda roof tile rows have ink lines.
    - The valley is painted terrain.
    - The plank, drill and grass are clean CG (L1).
- **Lighting, 3D and camera:**
  - Light: high sun from the upper right, soft shadows, a contact shadow under the plank, no vignette (corner/centre ratio 0.98).
  - Depth of field: FG grass blurred. The valley has haze.
  - Lens: about 28 mm, then macro, then about 24 mm wide.
  - Moves:
    1. drift f1-25;
    2. crash push f26-46, peaking at f35;
    3. hold f47-56;
    4. whip tilt + crane f61-78 (content moves up to 216 px/f, motion blur);
    5. push/descent f79-108, arriving at f109 exactly on "army";
    6. slow push f109-140.
  - No roll and no zoom (L1).
- **Motion:**
  - Characters animate on ones; the crank loop cycles every 8-10 f.
  - Prop smear: a 3-4-copy auger smear at f58-59.
  - Wood-chip particles fall f40-60. The army marches as a crowd loop and its dust plume drifts.
  - The push has 3-4 f of anticipation. No squash or stretch (L1).
- **TRACKING (motion):** none. Captions are screen-locked and nothing is pinned to an object (L1).
- **Cuts and transitions:**
  - In: video start.
  - Out: cross-dissolve f140-148, 9 f, with soft shoulders (alpha 0.11 to 0.85). The bridge is the general + umbrella (subject continuity).
  - The whip-crane at f61-78 changes the scene inside the shot. It is not a join (L1 §6).
- **Overlays:** captions only. No arrows, maps, counters, logo or grain (L1).
- **Audio per shot:**
  - VO from f1 to f146.
  - Music: about -28.9 LUFS mean. Window 1.5 s: music -27.1, gap 12.4 dB.
  - The intro rise lifts the music from -46.3 to -32.2 dB inside the first second (audio.json).
  - The first music onset comes at 0.093 s, together with the VO.
  - Riser end at 1.51 s and whoosh candidate at 1.14 s [heuristic]. The whoosh may be tied to the push peak at f35 = 1.13 s.
  - Strong onsets at 2.30, 2.95, 3.60 (f109, "army", the camera arrival) and 4.67 s [heuristic].

### Shot 2. f145-180 (clean 149-173), 4.80-6.00 s, 1.2 s, 1 take
- **Typography:** global system. "for his fort." (3 words, 21 f), "And", "while". No in-world text (L1).
- **Color:**
  - Quantised palette (f160): #806e53 33 %, #564e46 20 %, #d6d5cc 14 %, #a3b6a2 14 %, #6f9393 13 %.
  - Levels: luma 0.513, sat 0.390, p2 0.083, p98 0.960.
  - Corners at 0.76 of the centre: this comes from the dark foreground path, not a lens vignette (L1).
- **Composition and layout:**
  - Low 3/4 angle. The general sits on the left third with his head at y 55-62 %.
  - The umbrella fills the top-left. The wall diagonal is the leading line.
  - A FG soldier stands at x 40-55 %. The caption sits over the dirt path (L1).
- **Illustration and character:**
  - General: head about 18 % W; bell body with the hem about 1.6x head width and shoulders about 1.0x; a noodle arm raises the sword at 45 deg.
  - Soldier: tube body, steel cap, a 2-pose walk.
  - Face change at f152: the general goes from an "o" mouth to a moustache grimace with teeth.
  - Sets:
    - the wall carries brick-course strokes of about 2 px;
    - the crenels are irregular;
    - the clouds are painted;
    - the dust puff is a painted billboard;
    - the cart rail is red lacquer with dark outlines (L1).
- **Lighting, 3D and camera:** soft sun from the upper left. Slow push, scale 1.01 over f150-172. About 28 mm lens, low angle, no DOF (L1).
- **Motion:** the soldier's walk cycle runs on ones or twos [uncertain]. The dust drifts (L1).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve from f140, 9 f.
  - Out: dissolve f174-186, 13 f. Bridge: the round dust puff becomes a round head at the same x,y (shape match, verified in L1's crop j2crop.jpg). The join falls on "And while" (L1).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "for his fort. And while".
  - Music -30.7 LUFS, gap 15.2 dB.
  - No SFX candidate.

### Shot 3. f181-238 (clean 187-235), 6.00-7.95 s, 1.95 s, 1 take
- **Typography:** global system. "everyone", "else", "sharpens", "swords,", "he's in". No in-world text (L1).
- **Color:**
  - Quantised palette (f200): #5b5d5c / #32363f / #707574 / #504139 / #574b45 / #a9a6a1.
  - Levels: f200 luma 0.354, sat 0.265, p2 0.048 (just under the guide's 0.05); f230 luma 0.371.
  - The palette flips across the join, from warm green to cool grey stone.
  - Corner/centre ratio 0.59-0.61 [uncertain: vignette or set lighting] (L1).
- **Composition and layout:**
  - Eye level. The arch frames the painted valley (frame in frame). The characters span y 40-70 %.
  - The truck reveal ends on a 2-shot with each head at 31 % W (L1 f229).
- **Illustration and character:**
  - Characters:
    - chainmail-hood pair: bell/pear silhouette with the hood and body as one shape, scale texture;
    - bearded soldier: green pleated tunic, orange beard;
    - blond soldier in a blue tunic;
    - kettle-helmet soldier in a green tunic.
  - Heads grow from 22-26 % W to 31 % W. Limbs are noodles of 8-10 px with elbows at 90-120 deg. Bodies are rounded tubes, hem 1.0-1.1x head width.
  - Faces: 9 changes in 68 f (4.0/s): winks, grins, blink (L1).
  - Sets:
    - ink mortar 2-4 px plus tapered black crack strokes;
    - uneven voussoirs and ink vault ribs;
    - a flat painted backdrop seen through the arch;
    - painted cobbles (L1).
- **Lighting, 3D and camera:** soft key from the upper left, the gate opening reads as a bright rim. Continuous truck left at 16-48 px/f with an ease-out after f224. About 35 mm lens, FG grass blurred (L1).
- **Motion:** characters pop between poses (exits and entries). Grindstone sparks are particles (f181-206). Sword glints f211-216 (L1).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f174-186.
  - Out: dissolve f236-241, 6 f. Bridge: head to head, roughly at the same place, with a blue banner at the top (approximate match). The join falls on "the corner," (L1).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "else sharpens swords, he's in the".
  - Music -30.1 LUFS, gap 14.2 dB.
  - No SFX candidate. Grinding is implied by the picture only.

### Shot 4. f239-391 (clean 242-388), 7.95-13.03 s, 5.1 s, 4 takes
- **Typography:**
  - Global system, 12 swaps: "the corner," ... "But".
  - The quoted line starts with a capital ("Are we") and has no quote marks (L1).
- **Color:**
  - Quantised palette (f300): #1c262d 26 % / #404d3c / #625651 / #493439 / #bfb9b1 / #737a7e.
  - Levels:

    | Frame | luma | p2 | p98 |
    |---|---|---|---|
    | f250 | 0.322 | 0.021 | — |
    | f300 | 0.325 | 0.024 | 0.977 |
    | f340 | 0.325 | 0.021 | 0.980 |

    The blacks are crushed below the guide.
  - Corner darkening 0.57-0.64. A warm sunbeam plays against cool shadow stone (L1).
- **Composition and layout:**
  - T1: the hero is small (head 18 % W), with the sunbeam behind his head acting as a spotlight.
  - T3: 2-shot. The commander is on the left third (head 28-31 % W, 330 px at f300) and the hero right of centre.
  - Look-room points right. The caption sits over the commander's skirt (L1).
- **Illustration and character:**
  - Commander:
    - steel dome helmet with a gold rivet band and red crest;
    - navy studded coat and red pleated skirt;
    - barrel body, shoulder 1.1x head width, hem 1.2x;
    - stick legs of about 10 px.
  - Outline: 6-10 px on the lit side (L1 [uncertain]).
  - Lip-sync on the quoted line (f313-361): mouth swaps every 2-4 f, using 6 visemes.
  - Faces: about 32 changes (6.0/s). Hero: a blink at f368-370, then hidden behind the plank.
  - Sets:
    - dark bricks with ink mortar of about 3 px;
    - a painted cone glow for the sunbeam;
    - the cart and plank are clean 3D with no outlines;
    - the grass is realistic 3D blades, the most CG-looking element (L1).
- **Lighting, 3D and camera:**
  - Low warm sun backlights through the arch, with rim light on the hero and grass tips and stripe shadows across the grass.
  - Takes:
    - T1: truck + push f241-292;
    - T2: pull-out reveal f293-299;
    - T3: locked camera f305-371, 67 f = 2.23 s;
    - T4: arc/pull f372-394.
  - About 30 mm lens, slightly low (L1).
- **Motion:**
  - Wood-shaving gag: a path animation with a gravity arc. The shaving appears at f338, reaches the chin at f349, flips at f370 and lands on the helmet at f375.
  - The plank turns toward camera at f376-388. The crank loops throughout (L1).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f236-241.
  - Out: dissolve f389-394, 6 f. The commander's head stays on the left third across the join (continuity) (L1).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "corner still drilling. His commander asks, are we fighting them or grating cheese? But it". The quote is lip-synced.
  - Music -30.4 LUFS, gap 14.7 dB.
  - The music rise R2 at 7.5-8.5 s (+2-3 dB, gap 12.6) lands as the hero is revealed in the sunbeam corner.
  - Riser end at 11.91 s [heuristic].
  - No SFX candidate. A comic pop when the shaving lands is implied by the picture only (L1).

### Shot 5. f392-428 (clean 395-423), 13.03-14.27 s, 1.25 s, 2 takes
- **Typography:**
  - Global system. Captions: "it gets" (389-398), "weirder." (399-417), "He" (418-422), "bolts" (423-432, held at full opacity over the dissolve) (L1, L2).
  - In-world text: none.
- **Color:**
  - Quantised palette (f410): #2f3529 31 % / #5e4534 20 % / #9298a3 20 % / #5f705a 12 % / #cdc6bd 10 % / #867d78 7 %.
  - Levels: luma 0.411, p2 0.061, p98 0.980, sat 0.444. This is inside the guide's grade (L2).
  - L1 f400 agrees: luma 0.405.
  - Accents: blue sky #7a83c4, red cone roof, gold board highlights around #cfa040.
  - Brightness lifts across the join, from luma 0.325 to 0.41.
- **Composition and layout:**
  - Two-shot MS. The officer is on the left third (head x 20 %, y 33 %). The inventor is right of centre, behind the gold board, which is the brightest element and the focal point.
  - The round tower is centred on the vertical axis (symmetric background).
  - The trestle and the palisade top line converge on the board.
  - Headroom is about 25 %. The lower 30 % is calm (L2).
- **Illustration and character:**
  - Head widths: officer about 27 % W, inventor about 21 % W (L2, read @540).
  - Outlines are about 10-14 px (L2).
  - Officer build: bean/tube body, shoulder about 1.1x head width, hem about 1.15x with a flared skirt.
  - Officer pose: leans forward about 20 deg in a C-curve over f399-411, then straightens over f412-416. The gold ribbon trails his head (secondary motion).
  - Inventor: his body is mostly hidden behind the board. He lifts it over f418-426.
  - Faces:

    | Character | Frame | Change |
    |---|---|---|
    | Officer | f397 | "o" |
    | Officer | f403 | eyes down |
    | Inventor | f404 | eyes close (own look) |
    | Inventor | f409 | eyes open (own look) |
    | Inventor | f413 | glance aside |
    | Inventor | f421 | smug, toward camera |

  - Sets:
    - the palisade has 3-5 px near-black plank seams and a painted vertical gradient;
    - the tower is a cylinder mesh with a 4 px ink line at the roof rim;
    - the grass is photoreal 3D;
    - the board is flat ochre with an ink frame (L2).
- **Lighting, 3D and camera:**
  - Sun key from the upper left, contact shadows under the trestle.
  - Mild bloom on the gold rim during the dissolve. No vignette, no DOF. About 28-35 mm lens.
  - Camera: near-static f395-405, then an ease-in tilt/pedestal that accelerates into the join. The phase shift grows -1 to -7 px per 5 f, and the outgoing move starts about 18 f before the join (L2).
- **Motion:**
  - Pose-to-pose: the officer straightens in about 4 f, and the board rotates over about 8 f with easing.
  - No squash and no blur (L2).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve from f389, 6 f. L2 put it at f390-393 (4 f). joins.verified.csv has 389 / 6, which I keep.
  - Out: dissolve f424-434, 11 f, with a soft-shoulder weight curve (0.05 to 0.98).
  - Bridge: the board itself, thrown up on the outgoing side and sitting on the cart with a gold glow on the incoming side (shape match).
  - The join starts exactly on "bolts" (f424) (L2).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "gets weirder. He bolts".
  - Music -29.1 LUFS, gap 14.1 dB.
  - Music rise R3 at 13.5 s: +3.3 dB over the window before it, on "But it gets weirder", as the board lifts.
  - A [music] token in words.tsv at 14.42 s (f434) marks the end of the dissolve.
  - No SFX candidate.

### Shot 6. f429-870 (clean 435-865), 14.27-28.98 s, 14.72 s, ONE take with 10 camera beats
I checked this myself: there is no join inside f435-865 (see a.). L2 and L3 both agree.

- **Typography:**
  - Global system. 40+ captions from "the wood" to "That" / "night,".
  - "Wrapped" is capitalised where the transcript starts a new sentence.
  - Measured at f600 on "with a string.": 44.6 % W, centre x 538. The shadow is about 6-8 px below the stroke (L2).
  - At f1120 the stroke is 6 px on an "l" stem (L3).
  - Offsets: the mean is -1.6 f. "Wrapped" and "so hard" both run at -5 f.
  - In-world text:
    - the banners carry beast pictograms only;
    - each paper-wrapped bolt has a red maker's mark, which is unreadable (L2 f541-575).
- **Color:**
  - Levels by frame (L2, L3):

    | Frame | luma | p2 | p98 | sat | Note |
    |---|---|---|---|---|---|
    | f440 | 0.274 | 0.031 | 0.782 | — | |
    | f520 | 0.301 | 0.055 | 0.775 | — | board ochre #69451c / #7d4f1c |
    | f560 | 0.412 | — | 0.840 | — | |
    | f600 | 0.283 | — | 0.680 | — | |
    | f640 | 0.321 | 0.061 | 0.973 | — | |
    | f690 | 0.346 | 0.042 | — | 0.473 | |
    | f760 | 0.396 | — | — | 0.348 | lilac sky #a892b7 |
    | f800 | 0.445 | — | 0.880 | 0.337 | |
    | f820 | 0.39 | 0.056 | 0.873 | — | (L3) |

  - The macro section f440-600 is dark: below the guide's luma and p98 floors.
  - The sky shifts inside the one take, from blue (#7a83c4) to lilac/pink dusk from about f703. Saturation drops from 0.47 to 0.34 [uncertain: sky-dome side vs animated time-of-day] (L2).
  - The archway is a warm amber emitter set against the cool grey-violet wall (complementary).
  - Accents:
    - gold "attach" glow on the board (f429-443), the wheel (f451-458) and the string loop (f579-601);
    - red rage scribbles (f754-777);
    - magenta shockwave ring (f779-782).
- **Composition and layout:**
  - T1: the cart and board at left-centre, the inventor on the right third, the warm archway as a frame in the frame.
  - T2-T4: the hole grid fills the frame (about 10x10 = about 100 holes, f487-500). The bolts converge diagonally in an extreme low-angle macro. The caption sits on the busy stick texture and stays readable thanks to its stroke and shadow.
  - T5-T6: the inventor in MS on the right third, then a group with 4-7 soldiers in a row. A dirt trail makes an S-curve.
  - T7-T8: low camera with FG grass filling the bottom 35 %.
  - Final wide: the inventor tiny on a raised grass disc at frame centre (symmetry), with about 25 props on screen (L2 f800).
  - Tail f801-865: the inventor on the stump at centre, x 50-58 %, with 8-10 soldiers in an arc behind and a wall diagonal leading line (L3; L3 calls him "the general", corrected, see a.).
- **Illustration and character:**
  - Inventor at f640:
    - head 340 px = 31.5 % W (L2);
    - outline: own look 14-15 px; L2 measured 12-17 px;
    - face: thick angled brows, almond eyes.
  - Inventor body, Priority B (L2 f640 crop): a leaning bean/teardrop with a pointed hem flap.
    - Shoulder is about 60-65 % of head width, mid-belly about 68 %, hem 55-60 %.
    - Lean of 15-25 deg in a forward C-curve while cranking and walking.
    - Noodle limbs 12-16 px. Elbow bent 90-110 deg on the crank. Knees bend in the walk, with stride poses every 6-10 f.
    - About 10 body poses, each held 20-40 f. The headband tails provide secondary motion.
  - Green soldier: tube body, about 0.9x head width at the shoulders.
    - His crouch bends the whole body about 35 deg (f742-753).
    - He recoils with arms up (f779-792).
    - His helmet flies off as a separate prop (f779-806) and lands back on him at about f820 (L3).
  - Faces: about 37 states in 366 f = 3.0/s (L2). The tail f801-865 adds 5 more (L3).
  - Sets, Priority A:
    - Gate wall: near-black ink mortar lines 4-7 px (luma 0-11) around uneven blocks 57-97 px tall. Faces are mottled at luma 53-83 with lighter top edges (L2 f440 x=150). In the wide (f800) the joints are 2-3 px.
    - A zig-zag ink crack runs down the wall at f845-865 (L3).
    - The archway voussoirs are outlined in ink and the interior is a painted amber gradient.
    - The board is a flat ochre fill with ink frame lines 6-10 px at CU and dark ellipse holes with a light rim.
    - Clean CG elements: the cart (straight geometry), the bamboo-node bolts with specular glints (f479-573), the photoreal grass, and the untextured flat-shaded low-poly ground slabs after the slap (f780+).
    - Render artifact kept in: a one-frame shadow/LOD pop at f488-489 (L2).
- **Lighting, 3D and camera:**
  - Light: sun from the upper left/back, long cast shadows, amber archway practical, AO under the cart, bloom on the glows.
  - Depth of field: shallow in the macro, deep in the wides. Haze on the mountains.
  - Lens: about 18-24 mm in the macro, 28-35 mm elsewhere.
  - Beats (L2, L3):
    1. T1 near-hold f435-458.
    2. T2 eased push-in plus descent f459-552 (94 f).
    3. T3 under the board f553-576.
    4. T4 tilt down the sticks f577-605, following the string loop.
    5. T5 pull back + truck right f606-640.
    6. T6 pull-out + arc left f641-707.
    7. T7 orbit left with a burst f708-719, near-hold f758-773.
    8. T8 screen shake f776-781 (+/-19 px @540, alternating every 2 f), then crane-up + pull-out.
    9. Pull-out + crane-down settling at f836-839.
    10. Push-in from f840 that runs into the join (L3).
- **Motion:**
  - Bolts fly in on eased arcs with a stagger: the first at f479-498, building to 2-3 every 6 f, each with a glint.
  - The string loop descends over f579-601. The rope coil and dirt trail pop on at f659-672.
  - Rage FX f754-777:
    - red scribble veins boil on twos;
    - a dark aura;
    - levitating pebbles;
    - scorched grass;
    - a white quill pops up at f760.
  - Slap: a 1-frame red smear arc at f778, a magenta ring over 4 f (f779-782), the helmet arc, and the ground fracturing.
  - Walks run on twos/threes and faces are hard-swapped. No squash (L2).
- **TRACKING (motion):** no graphic tracking. The camera follows objects instead: the bolt into its hole in T2, the string loop in T4 (L2).
- **Cuts and transitions:**
  - In: dissolve f424-434.
  - Inside: none. Every scene change (MS cart > macro board > strings > MS > group > wide fort) is made by the camera.
  - Out: dissolve f866-875, 10 f. Auto-detection MISSED it and L3 added it.
  - Bridge: the inventor keeps his screen spot (head x about 55 %, y 35-45 %), and the rope coil (x 40 %, y 66 %) becomes the cart wheel (x 35 %, y 78 %), round to round.
  - The join starts 1 f after "night" (f865) (L3).
- **Overlays:** captions only. All FX are in-world and sit behind the caption.
- **Audio per shot:**
  - VO: 49+ words from "the wood onto a cart" to "That night" (4.0 w/s).
  - Music -28.1 LUFS mean (min -32.0, max -19.5), gap 13.5 dB.
  - **R4, the major music rise:**
    - window 23.5: -32.0, then 24.5: -23.4, 25.5: **-19.5** (gap **6.7 dB**), 26.5: -20.3, 27.5: -25.5;
    - per-second music energy at t25 is -20.6 dB;
    - audio.json section 25.84-26.91 s is at -22.8 dB, against about -34 around it;
    - riser end at 25.4 s (f763) [heuristic];
    - strong onsets at 25.124 (f755, the rage veins start at f754) and 26.099 s (f784, the after-shock).
  - The swell peaks on the rage build, the slap (f778 = 25.9 s), the shockwave and the crane-up.
  - SFX candidates at 18.6 s (f559, the bolt stream and the FG bolt wipe at f549) and 25.12 s (f755, the rage onset) [heuristic].

### Shot 7. f871-1104 (clean 876-1099; L3 clean from 874), 28.98-36.80 s, 7.8 s, 9 camera beats
- **Typography:**
  - Global system. 29 captions, "it" ... "The", "next".
  - f960 "lies on": box 22 % W (L3).
  - The quoted line "One drop gets in there and we're all dead." has no marks and no bubble.
  - In-world text: none.
- **Color:**
  - Levels by frame (L3):

    | Frame | luma | p2 | p98 | sat | Note |
    |---|---|---|---|---|---|
    | f890 | 0.28 | 0.070 | 0.898 | 0.44 | sky #444f79 |
    | f960 | **0.21** | **0.032** | **0.749** | — | all below the guide floors |
    | f1060 | 0.37 | 0.068 | 0.936 | 0.32 | |

  - Night blue-violet with warm square paper lanterns that bloom (complementary).
  - Faces read cream (#fde1cc-#ffe1cd) at f890 [uncertain: lantern-lit white vs a cream skin colour]. The heads are white in daylight (own look f640).
  - Corner/centre: 0.25 on the f890 CU (strong vignette), 0.74 on f960.
  - Rain streaks are thin blue-white lines.
- **Composition and layout:**
  - f874-904: CU single, the inventor's head 43-50 % W (f890: 50 % W), with the caption over his chest.
  - f916-1008: MS/wide with the cart as the hero object. The pagoda roof fills the top 35 %. Two onlookers enter left at f949.
  - f1034-1081: two-shot. A soldier with a lantern in FG left (head 30 % W) and the inventor lying on the cart MG right (31 % W), with a diagonal look line between them.
  - Density about 18 (L3).
- **Illustration and character:**
  - Outline: the head in CU at f890 has a dark #221418-#261928 band of 9-12 px, about 3.5 % of head width. It is warm violet-brown, not pure black (L3).
  - Coat body (L3; the character is the inventor): a long tube/bean, shoulder 1.0x head width, hip 1.05x, hem 1.1x, with the diamond quilt.
  - After the coat comes off at f916: a beige bean/pear, shoulders about 0.7x head width, belly about 0.9x, with two straps.
  - Arms are 8-10 px sticks that bend:
    - about 90 deg while climbing (f949-960);
    - 100-120 deg while lying;
    - in a wave gesture at f1082-1086.
  - Knee about 100 deg while climbing.
  - Soldier: tall tube coat about 1.1x head width with chevron trim. A kettle hat 1.6x head width. One bent arm holds the lantern.
  - Poses: inventor 6 (about 37 f each), soldier 2.
  - Faces: about 18 swaps, plus lip-sync over f1024-1081 with about 30 mouth swaps (about one every 2 f, 5 visemes).
  - Sets, Priority A:
    - painted slabs with ink joints;
    - **thin bright blue-white 2-3 px rim strokes on every hard edge** of the cart, wheel, steps and railing (L3 f960);
    - the arrow bundle reads as a cross-hatch;
    - painted ring-splash rain decals instead of reflections;
    - the mountain ridge is a flat silhouette card;
    - the pagoda has painted tile rows.
- **Lighting, 3D and camera:**
  - Light: cool moon key from the top-left, warm lantern fills with bloom, hard contact shadows, AO, rain fog.
  - DOF: soft background in the two-shot.
  - Beats (L3):
    1. crash push-in f874-884: the head grows from 12 % to 43 % W in 10 f and lands on "pours.";
    2. hold-creep f884-897;
    3. push f898-904;
    4. fast pull-out/truck-left f905-915;
    5. drift f916-977;
    6. hold-creep +7.5 % over f978-1008;
    7. arc-right + push f1009-1033, landing on "One";
    8. hold-creep +6 % over f1034-1081;
    9. creep f1082-1099.
  - The camera never fully stops: the minimum diff is 1.9.
- **Motion:**
  - The coat throw is a 21 f cloth arc on ones (f916-936).
  - A raindrop bounces off his forehead (f885-900). It is parented to the head.
  - Characters move on 2s-3s and the lip-sync runs on 2s (L3).
- **TRACKING (motion):** none. The raindrop FX is parented to the head layer, not tracked (L3).
- **Cuts and transitions:**
  - In: dissolve from f866 (missed by auto).
  - Out: time dissolve f1100-1109, 10 f, night to dawn. It starts on "next" (f1099). The bridge is the same cart and the same character, though not at the same screen position (L3).
  - f905 is a camera move, not a cut (checked on 1/30 s tiles).
- **Overlays:** captions. The rain-streak FX layer covers everything except the caption.
- **Audio per shot:**
  - VO: "it pours. So he throws his coat over the cart and lies on top of it like a human umbrella. One drop gets in there and we're all dead. The next". The hero's line is character-voiced and lip-synced.
  - Music -29.3 LUFS, gap 14.0 dB.
  - **R5 (minor):** about +3 dB at 30.5-31.5 s (window 31.5: -28.3, gap 12.8), on the coat throw (f916-936). A [music] token falls at 30.13 s.
  - Risers ending at 37.27 s [heuristic] fall in the next shot.
  - No SFX candidate in this shot.

### Shot 8. f1105-1172 (clean 1110-1170), 36.80-39.07 s, 2.28 s, 2 takes
- **Typography:**
  - Global system: "morning," "ladders" "slam" "against" "the walls" "and the".
  - f1120: x-height 40 px, stroke 6 px, shadow 4-6 px down-right merged with the stroke (L3).
- **Color:**
  - f1120: luma 0.40, sat 0.30, **p2 0.023**, p98 0.973.
  - The dawn sky (#f7e5d8) takes 15 % of the frame. Peach/mauve sky against blue-violet stone.
  - Corner/centre 1.09 (no vignette). Accents: cobalt banner, vermilion columns (L3).
- **Composition and layout:**
  - The cart sits at left-centre. The inventor is small (head 12 % W).
  - Ladders appear on the parapet at the right (x 70-90 %).
  - Long cast shadows run diagonally to the bottom-right. Density about 12 (L3).
- **Illustration and character:**
  - The inventor (beige body, about 0.9x head width) lies on his side with the knee bent about 90 deg, then stands up in a 3 f snap (f1150-1152).
  - Faces: asleep with sweat-line eyes, one eye opens at f1138, wide at f1140, smug at f1151, deadpan at f1155.
  - Sets:
    - parapet grout lines 4-6 px, #01001c, on a slightly uneven grid;
    - fill #373454 with blotch texture (std 3);
    - painted floor slabs;
    - the ridge is a backdrop card with a glow gradient;
    - drawn wood grain on the cart;
    - specular sparkles on the wheel hubs only (L3).
- **Lighting, 3D and camera:**
  - Light: low warm sun from the back-right, a rim on the cart edges, horizon bloom, haze.
  - Camera: near-static with a creep of +2.5 % over f1110-1137.
  - **1-frame jolt at f1138** (+9/+5 px @540), 3 f after "slam". Then creep +1.5 % (L3).
- **Motion:** the ladders hard-pop in at f1115 and f1141 with no slide. The impact is sold by the camera jolt, not by squash (L3).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve from f1100.
  - Out: dissolve f1171-1175, 5 f. The bridge is thematic: the coat "human umbrella" becomes the general's real parasol. It is not position-matched. The caption swaps to "army" mid-blend at f1174 (L3).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "morning ladders slam against the walls and the".
  - Music -29.6 LUFS, gap 15.9 dB.
  - Riser end at 37.27 s (f1119, on "ladders") [heuristic].
  - No SFX candidate. A ladder impact is implied at f1138-1141 [uncertain: picture only].

### Shot 9. f1173-1214 (clean 1176-1209), 39.07-40.47 s, 1.37 s, 1 take
- **Typography:**
  - Global system: "army" (1174-1184, swaps mid-dissolve), "charges." (1185-1204), "Everyone" (1205-1217) (L3, L4).
  - In-world text: none. The boar pictograms on the banners are not text.
- **Color:**
  - f1190: luma 0.45, sat 0.44, p2 0.039, p98 0.956 (L3).
  - f1205: luma 0.437, **p2 0.022**, p98 0.971 (L4).
  - Sky gradient from lavender #b9acca to cobalt #6277d0.
  - Saturated yellow livery (around #e8b820 [uncertain]) and a warm gold dust cloud against the cool sky (complementary).
  - The palette flips across the join from dawn peach to bright day.
- **Composition and layout:**
  - Low worm's-eye view from inside the grass. FG grass takes 40 % of the frame.
  - MG: ranks of soldiers with heads at y 52-58 %.
  - The general on the palanquin under the parasol is the focal point (parasol x 55-80 %). He drifts from x 52 % to 78 % and exits right at about f1212.
  - BG: mountains and dust. About 25-30 figures and 6 banners (L3, L4).
- **Illustration and character:**
  - Soldiers: short tube/bean bodies, shoulder 1.0-1.1x head width, hem about 1.2x, rounded hems, stick legs. Big chevron shields. One rigid charge pose each.
  - FG soldier head about 17 % W.
  - The general: tall bell lamellar coat, hem about 1.6x head width, horned helmet, open shouting "O" mouth.
  - Faces: 2 swaps (f1188, f1197) (L3).
  - Sets (Priority A): real 3D grass, CG terrain with painted gradients, a volumetric dust band. **No ink on any set edge**: only the characters and banners read as drawn (L3, L4).
- **Lighting, 3D and camera:**
  - Low sun from the back-left with rim light on the helmets. Sky bloom.
  - Slight DOF. About 24 mm, at ground level.
  - Camera: low dolly forward plus a truck/arc, continuous (L3, L4).
- **Motion:** the army bobs in a loop on 2s and the parasol sways. No squash.
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1171-1175 (thematic umbrella > parasol).
  - Out: dissolve f1210-1218, 9 f. The bridge is weak: a dark FG helmet becomes a cap at the same spot, and the parasol at top-right becomes a pagoda roof at top-right (L4).
  - "Everyone" lands mid-join.
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "army charges. Everyone".
  - Music -30.8 LUFS, gap 18.2 dB. The music is low here.
  - Riser end at 39.38 s [heuristic].
  - No SFX candidate. A charge roar is implied by the picture only.

### Shot 10. f1215-1303 (clean 1219-1300), 40.47-43.43 s, 2.98 s, 4 takes
- **Typography:**
  - Global system. 10 captions, "screams" ... "get".
  - f1240 "at him" and f1500 "lights" are centred at 50.1 % W.
  - Stroke 5-7 px. Shadow down-right about +3 px. Word space 22-26 px (L4).
- **Color:**
  - f1240: luma 0.511, p2 0.060, p98 0.979, sat 0.443.
  - f1290: luma 0.482, p2 0.045, p98 0.985.
  - Saturated cobalt sky #2a64c3 / #276fda against a warm sandstone floor #97743f-#f0cd96 (complementary).
  - Red accents: the plume and the roof beam #95192d.
  - Inside the guide's grade (L4).
- **Composition and layout:**
  - T1: a row of four heads at y about 45 %: scholar with glasses, officer, inventor, green soldier. The cart sits behind them.
  - A dark pagoda roof mass at top-right and a lit torch emitter at top-left.
  - The floor seams run diagonally as leading lines.
  - T3/T4: MCU two-shot with the officer on the left third and the inventor at x 55 %. Headroom 30 %.
  - The caption sits on the bodies (L4).
- **Illustration and character:**
  - Inventor head: 375 px = 34.7 % W at f1290.
  - Outline at f1290: L4 measured the right edge of the head at 7-10 px (2.3 % of head width). **My own chin column scans at x 580 and 640 give 15-18 px.** I keep 15-18 px for the chin and lower outline. The 7-10 px side edge may be real variation around the head [uncertain]. Line colour #201e2e.
  - Stick limbs are 20-22 px thick at MCU (L4 row 1700).
  - Faces:
    - the inventor holds ONE deadpan face for the whole shot (82 f) as the joke;
    - the officer's mouth flaps about 9 times, the green soldier's about 8, the scholar's about 4;
    - these mouths move on a NON-quoted line ("Everyone screams");
    - the officer side-glances at about f1293 (L4).
  - Bodies:
    - officer: pear/bean, shoulder 1.05x head width, hip 1.15x, hem 1.2x, corner radius about 30 % of body width;
    - green soldier: leans 15-20 deg forward and points with a straight stick arm ending in a ball hand;
    - inventor: narrow tube (0.95-1.0x), bolt upright, one pose.
  - Sets:
    - floor seam lines 9-12 px measured perpendicular, #6b5138 / #57453c, irregular spacing and width;
    - tiles with blotchy painted fill under real 3D sun shadows;
    - wall mortar 5 px, evenly spaced;
    - the pagoda underside is crisp CG #111621 (L4 f1240).
- **Lighting, 3D and camera:**
  - Sun from front-left high, cool sky fill, a flickering torch emitter with bloom.
  - Takes (L4):
    - T1 near-hold f1219-1240;
    - T2 slow push + arc f1241-1272;
    - T3 eased crash push-in f1273-1292: diff 8 to 20.6 to 9.5, head from 15 % to 35 % W, peak speed at f1282-1285 = "watches" (f1285);
    - T4 settle f1293-1300.
  - Lens about 28 mm, pushing in to a 50 mm-equivalent framing.
- **Motion:** mouth flaps on twos to fours. The torch runs on ones. The lean takes 4-6 f with easing (L4).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1210-1218, 9 f.
  - Out: dissolve f1301-1306, 6 f. The bridge is weak: the row of heads becomes the army band at the same height.
  - rea-video's "zoom" transition here is wrong: it is a dissolve plus the camera push (L4).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "screams at him to do something, but he just watches them get".
  - Music -32.2 LUFS, gap 18.4 dB. This is the quietest music shot: the bed dips under the "nobody helps" beat.
  - No SFX candidate. Strong onsets are listed in rows.json [heuristic].

### Shot 11. f1304-1356 (clean 1307-1352), 43.43-45.17 s, 1.75 s, 1 take
- **Typography:**
  - Global system: "closer", "and closer", "until", "they're" (3 f).
  - From f1325 the caption sits directly over the soldier's helmet and face. Nothing moves the caption out of his way (L4).
- **Color:**
  - f1330: luma 0.486, **p2 0.019**, p98 0.969, sat 0.441.
  - An analogous yellow-green palette: wheat #bca669, meadow #529a3f. One blue accent, the river #5179a4. Yellow army banners (L4).
- **Composition and layout:**
  - High angle over the parapet.
  - Patchwork farmland fills the top 45 %. The army is a dense band at y 45-62 % (300+ figures, about 20 banners). The parapet with iron hooks is FG.
  - A soldier pops up at centre: symmetric, head about 33 % W (L4).
- **Illustration and character:**
  - The soldier: grey spiked helmet, toothy grin (one face from f1324), yellow tunic with a boar emblem.
  - Arms are 12-14 px noodles with about 90 deg elbows (hands behind the head, f1325-1327), then straight arms angled 30 deg down and out (f1328-1352). 3 poses.
  - Faces: 1.
  - Sets: painted farmland backdrop and low-poly terrain with painted stripes and blotches, lollipop trees, no ink. The parapet is painted mottled stone (L4).
- **Lighting, 3D and camera:** flat overhead sun, soft short shadows, slight haze. About 35 mm, looking down 30-40 deg. The camera is essentially locked (0.2-0.4 px/f) (L4).
- **Motion:** an eased 6 f rise with no overshoot (f1321-1326), a 3 f arm snap, then a hold. The crowd jitters.
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1301-1306.
  - Out: dissolve f1353-1359, 7 f. There is no bridge: the dissolve goes from the crowd to the same crowd closer.
  - The join lands on "packed" (f1354) (L4).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "closer and closer until they're packed".
  - Music -30.5 LUFS, gap 15.5 dB. Music at the 41.5 s window is the lowest of the video (-32.7, gap 19.4).
  - SFX candidate at 43.51 s (f1306), at the start of the shot. Riser end at 43.61 s [heuristic].
  - The pop-up "boing" is implied by the picture only.
- **Static run:** **f1331-1350 = 20 f**, the longest in the video's middle section.

### Shot 12. f1357-1407 (clean 1360-1404), 45.20-46.87 s, 1.72 s, 1 take
- **Typography:**
  - Global system: "packed", "shoulder", "to" (held only 2 f, the shortest caption), "shoulder,".
  - "close" leads its word by -5 f (L4).
- **Color:**
  - f1380: luma 0.399, **p2 0.018** (the darkest in the range), p98 0.972, sat 0.509.
  - A cool green-teal world with the yellow army as the accent (15-20 %) (L4).
- **Composition and layout:**
  - Eye level in the grass. FG grass 35 %, blurred.
  - The army band at y 40-62 % fills the full width (150+ figures). Valley and mountains above.
  - Boar banners enter from the right at f1372 and rise to the upper-right third as the new focal point. The repetition of identical soldiers is the point of the line (L4).
- **Illustration and character:**
  - Heads 3-4 % W. Faces too small to count [uncertain]. Identical tube cards.
  - Sets:
    - the 3D grass is the most CG-looking surface;
    - the banners are flat cloth cards with a printed pictogram and a 6-8 px black ink border;
    - farmland is the same asset as in shot 11 (L4).
- **Lighting, 3D and camera:**
  - Sun from back-left. Strong DOF. About 24-28 mm.
  - A linear truck right at about 4 px/f @540 with parallax of about 3:2:1 (L4).
- **Motion:** the crowd bobs and the banners sway.
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1353-1359.
  - Out: dissolve f1405-1410, 6 f, starting exactly on "enough" (f1405). The small crowd helmets become the large helmets of the MS soldiers in the same band, and yellow shield matches yellow shield (shape match).
  - rea-video merged shots 12 and 13 into one (L4).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "shoulder to shoulder, close enough".
  - Music -28.9 LUFS, gap 14.4 dB.
  - **R6 (minor):** the 46.5 s window rises +3.5 dB from the 41.5 s low (-32.7 to -28.7). Per second: t45 -29.8, t46 -28.9.
  - SFX candidate at 46.67 s (f1401) [heuristic], on "close" and the banners.

### Shot 13. f1408-1452 (clean 1411-1449), 46.90-48.40 s, 1.52 s, 1 take
- **Typography:** global system: "to see", "their", "teeth." (16 f), "That's" (-4 f) (L4).
- **Color:**
  - f1430: luma 0.477, p2 0.032, p98 0.980, sat 0.441.
  - Yellow coats (around #e5b51f where lit) against the blue sky #b6bad3 (complementary) (L4).
- **Composition and layout:**
  - Low-angle MS of four soldiers in a row, heads at y 38-50 % and about 28 % W.
  - The left soldier exits left at about f1429. The caption sits on the coats (L4).
- **Illustration and character:**
  - Faces: about 5 changes. The toothy grins arrive at f1427-1437, around the caption "teeth." (f1424) and the VO word (f1426). The picture illustrates the word literally (L4).
  - Bodies: tall rounded tubes, shoulder 1.1x head width, hem 1.15x, corner radius 15-20 %. Limbs hidden, no lean.
  - Helmets have a 6-8 px ink outline and a soft specular band.
  - Sets: 3D grass, CG mountains, no ink (L4).
- **Lighting, 3D and camera:** sun from front-left, about 10 deg up, about 35 mm. Slow truck right that speeds up at f1421 (L4).
- **Motion:** hard face swaps, a slight bob.
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1405-1410.
  - Out: dissolve f1450-1456, 7 f, centred on "when" (f1453). The bridge is weak: the left soldier's helmet becomes the officer's helmet in about the same place (L4).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "to see their teeth. That's".
  - Music -29.2 LUFS, gap 14.9 dB.
  - No SFX candidate.

### Shot 14. f1453-1525 (clean 1457-1521), 48.40-50.80 s, 2.42 s, 1 take (locked)
- **Typography:**
  - Global system. 9 captions, "he rips" ... "The spark". "The spark" leads by -5 f and spans the join.
  - rea-video's OCR "百福": L4 could not find it, and I did not locate it either. It is not a caption [uncertain: probably a misread of in-scene shapes].
- **Color:**
  - f1470: luma 0.542, p2 0.109, p98 0.969.
  - f1500: luma 0.570, p2 0.110, sat 0.507.
  - The brightest and most lifted shot.
  - Accents: magenta quilted coat, gold board, red plume, torch (L4).
- **Composition and layout:**
  - Two-shot MS-wide. The officer on the left third, the inventor centre-left, the cart and board centre-right (board 30 % W). Heads about 18 % W.
  - The coat exits diagonally top-right (f1468-1477).
  - The rope coil on the floor is a leading line from the inventor's hand to the cart (L4).
- **Illustration and character:**
  - Faces:
    - officer: shock, with about 6 changes;
    - inventor: turns to camera at f1465, then deadpan.
  - Bodies:
    - the inventor's noodle arms bend 100-120 deg on the rip and on the torch-down;
    - he leans back about 10 deg on the rip;
    - inventor 4 poses, officer 2.
  - Costume: the inventor is in his light (cream/white, L4 "white") tunic. The magenta coat that comes off here is the one he threw over the cart in shot 7 (own look f916).
  - Sets:
    - floor as in shot 10;
    - large hard cast shadows;
    - fence posts in ink-dark;
    - the board has a 6-8 px ink edge frame;
    - the coat is a soft 3D cloth sim with a white dot/quilt pattern (L4).
- **Lighting, 3D and camera:** hard sun from front-left high (the crispest shadows in the video), a torch emitter, a spark glow at f1500-1513. Locked camera (L4).
- **Motion:**
  - The rip is a 6 f snap. The cloth follows through for about 10 f after the pull.
  - The torch hand-over is eased over about 6 f (L4).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1450-1456.
  - Out: dissolve f1522-1529, 8 f. The bridge is the board itself, seen from below, with the rope matching rope (shape match).
  - Only the incoming side moves (L4).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "when he rips off the coat and lights the rope. The spark". **This is the turn and the start of the reveal (48.1 s = 72 % of the runtime).**
  - Music -29.6 LUFS, gap 15.7 dB.
  - Whoosh candidate at 50.16 s (f1506, on the ignition) [heuristic].
  - Strong onsets are in rows.json [heuristic].

### Shot 15. f1526-1758 (clean 1530-1756), 50.83-58.60 s, 7.78 s, ONE take with 11 camera beats (no characters)
L4 covered f1530-1600 and L5 covered f1601-1756. I checked the whole span myself: no join anywhere in it (see a.).

- **Typography:**
  - Global system, from "races" to "one of them". "into 82" holds 26 f (f1576-1601), the longest dwell in the video.
  - Measured at f1690: "gunpowder" is 38.5 % W, centred at 50.0 %; the outer stroke is 6-7 px plus a +3 px shadow (L5).
  - In-world text: none.
- **Color:**
  - Levels by frame (L4, L5):

    | Frame | luma | p2 | p98 | sat |
    |---|---|---|---|---|
    | f1560 | 0.609 | 0.124 | 0.905 | 0.528 |
    | f1590 | 0.598 | — | 0.964 | — |
    | f1620 | 0.632 | — | 0.976 | 0.532 |
    | f1690 | 0.570 | — | 0.937 | — |
    | f1750 | 0.521 | — | 0.902 | — |

  - Palette: warm amber/gold analogous. Box orange #c28235, bamboo #deb670, against a complementary sky #6280a0 / #286bdb.
  - This is a full palette flip from the blue/green of shots 11-13 to saturated gold for the payoff mechanism.
- **Composition and layout:**
  - Worm's-eye macro. The rope runs vertically up the centre to the fan base at y 35 %. About 80+ arrows fan out radially from that ignition point (radial symmetry, centre axis).
  - The camera flies through the bundle with FG rocket ends blurred.
  - Then one vertical hero arrow sits on the centre axis, with the hills on the 1/3 line (L4, L5).
- **Illustration and character:**
  - No characters.
  - Sets and props: **the most clean-CG shot of the video**.
    - The arrows are true 3D cylinders with glossy gold specular and bloom.
    - The rope is a twisted mesh that chars black behind the spark.
    - The cart interior is a smooth orange gradient with no ink on the box edges (L5 f1690).
    - The parapet is a light slab with a perfect edge (L5 f1750).
  - The only drawn-feeling surface is the mountains: painted toon-banded terracing in hard-edged stripes, #21343c / #253f47 against #558062 (L5 f1750).
- **Lighting, 3D and camera:**
  - The sun disc is visible at the upper left (f1651-1660). The spark is emissive, with a bloom radius of 20-40 px @540 at f1561-1565. Haze on the hills. Shallow DOF on the FG ends. About 20-24 mm.
  - Beats:
    1. tilt-up following the spark f1530-1545;
    2. tilt accelerates f1546-1564;
    3. flare at the fan base, tilt + truck f1565-1583;
    4. push-in f1584-1603;
    5. crane-up/push ease-in, peaking at 48 px/f at f1621;
    6. inside the bundle, ease-out f1624-1639;
    7. pitch down to the horizon f1640-1657;
    8. settle f1658-1670;
    9. push-in on the hero arrow f1671-1681;
    10. drift/hold while it spins f1682-1717, then pull-back/crane f1718-1734;
    11. forward creep f1735-1756 (L4, L5).
- **Motion:**
  - The spark climbs the rope in about 34 f (f1530-1564), accelerating with the camera.
  - The fuses light across the fan in a staggered burst over about 35 f.
  - The arrow rises (f1660-1666). The gunpowder tubes build on in 3-4 f (f1675-1679). The strap rings glow (f1695).
  - The arrow spins about once (f1700-1722). The head turns from black to gold in 4 f (f1708-1712). The arrow sinks back (f1723-1734).
  - About 6 glints run along the shafts (f1735-1755). No smear (L5).
- **TRACKING (motion):** the camera follows the object: the spark first, then the hero arrow at x 45-55 %. No graphic tracking.
- **Cuts and transitions:**
  - In: dissolve f1522-1529 (board bridge).
  - Out: dissolve f1757-1761, 5 f. Auto had it at 1760, so the start is corrected by -3 f.
  - Same-object bridge: the cart's arrow box, with the two heads ghosting in over its back wall (L5).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "races down it and splits into 82 [music] tiny flames, and each one hits a tube of gunpowder strapped to an arrow, turning every one of them".
  - Music -31.9 LUFS, gap 17.6 dB. The bed sits LOW under the explanation.
  - Window 54.5 s: -33.0, gap 18.7.
  - A [music] token at 53.05 s (f1592), as the fan blazes.
  - Riser end at 52.06 s (f1563, the spark flare at the fan base) [heuristic].
  - SFX candidates at 55.15 s (f1655, "hits", as the arrow lifts at 1660) and 57.38 s (f1722, the end of the spin) [heuristic].
  - rea-video's "ding" at 58.4 s = f1753, on the glints.

### Shot 16. f1759-1812 (clean 1762-1810), 58.60-60.37 s, 1.78 s, 1 take
- **Typography:**
  - Global system: "into a", "rocket.", "All 82". "All 82" holds 26 f, leads by -4 f and spans the join (L5).
- **Color:**
  - f1790: luma 0.568, p2 0.102, p98 0.980, sat 0.530.
  - Palette: sky #547dc0 30 %, floor #d9ac73 25 %, coat #2e4b8c 16 % (complementary blue/sand).
  - Accents: the red plume, gold studs and the rocket glow (L5).
- **Composition and layout:**
  - Low-angle medium-wide two-shot. The characters are on the left half (heads at y 33-45 %) and the cart rack on the right third.
  - The floor lines converge on the cart. Sky takes 45 %, headroom 30 % (L5).
- **Illustration and character:**
  - Head sizes (L5 f1770, row 900):
    - inventor head 222 px = 20.6 % W, outline 6 px left / 9 px right;
    - commander head 20.6 % W, outline 10-12 px.
  - Own look f1770: about 10-12 px on both.
  - Inventor body:
    - straight tube in a cream tunic, about 0.8x head width at the shoulder, 0.9x at the belt, 0.95x at the hem;
    - corner radius 15 %;
    - straight 14 px stick arms;
    - long straight 14-16 px stick legs, about 1.3x head height, splayed 10 deg.
  - Commander: egg/bean in the blue studded coat (#324273 with #d1b084 dots). He leans 10 deg right and raises an arm bent about 90 deg (f1783-1809).
  - Faces: about 10 changes in 49 f (about 6/s) (L5).
  - Sets: mottled painted floor albedo with sharp CG shadows. The tile joints are 3-6 px rendered grooves, not ink. **No set outline**: this is clean stylised CG (L5 f1790).
- **Lighting, 3D and camera:** sun from the upper right behind the cart, bloom on the cart glow from f1775, haze around the smoke. Very slow push. No DOF. About 24 mm, low angle (L5).
- **Motion:** the commander's poses snap in 1-2 f. Spark spray and the smoke puff grow over f1790-1810 (L5).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1757-1761.
  - Out: dissolve f1811-1814, 4 f, the shortest of the video. The bridge is position-matched: the smoke puff stays at the upper right and the cart stays on the right third.
  - rea-video's "zoom" transition here is wrong (L5).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "into a rocket. All 82". **"rocket" at 59.1 s = 88 % of the runtime is the reveal word.**
  - Music -26.8 LUFS, gap 13.1 dB.
  - **R7 begins here:** window 59.5: -26.6, gap 13.3.
  - SFX candidate at 59.88 s (f1797, on "All 82" and the rocket glow and flames) [heuristic].

### Shot 17. f1813-1911 (clean 1815-1907), 60.37-63.67 s, 3.3 s, 4 takes
- **Typography:**
  - Global system: "blast", "off", **"the card" [sic; the VO says "cart"] f1836-1845** (own look f1840), "at" (2 f), "once,", "flying", "every", "which", "way.", "But", "with" (L5).
- **Color:**
  - f1840: luma 0.568, p2 0.114, p98 0.992.
  - f1880: luma 0.591, **sat 0.309**. The smoke desaturates the frame.
  - The palette shifts to cool greens and whites (L5).
- **Composition and layout:**
  - The cart is on the right third and the parapet runs horizontal. The plume leads over the wall.
  - Then the army mass sits in the bottom 25 %, an S-curve road and a tree on the third.
  - The smoke trails radiate diagonally and fill 60 % by f1880 (L5).
- **Illustration and character:**
  - The crowd only (heads about 1.5 % W, static).
  - Sets:
    - alpha-card grass;
    - a light parapet with no ink;
    - map-like farmland with thin dark borders;
    - the terraced painted hills are the only drawn surface;
    - the smoke trails are soft white volumetric ribbons (L5 f1840).
- **Lighting, 3D and camera:**
  - Sun glint and bloom on the river. Aerial haze.
  - Takes: hold f1815-1822; dolly forward over the parapet f1823-1835; rise/tilt following the trails f1836-1860; decelerating tilt-up f1861-1907. About 24 mm (L5).
- **Motion:**
  - Muzzle flash at f1823, a 1 f peak.
  - The rocket spray clears the wall over f1826-1835.
  - Trails curl and spiral in comic loops (f1849-1907). Sparks fall at f1903-1907 (L5).
- **TRACKING (motion):** the camera follows the plume. No graphic tracking.
- **Cuts and transitions:**
  - In: dissolve f1811-1814.
  - Out: dissolve f1908-1915, 8 f. The smoke-trail lattice fills the upper half on both sides (texture bridge). The caption "the army" appears on the first blended frame (L5).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "blast off the cart at once, flying every which way. But with the".
  - Music -24.0 LUFS, gap **9.3 dB**.
  - **R7 peak:** windows 60.5 and 61.5 at -22.8 dB, gap 8.9 / 8.8. Per second: t60 -27.8, t61 -27.1.
  - Riser end at 61.0 s (f1831, "off", rockets clearing the wall) [heuristic].
  - Structure section boundary at 61.35 s (f1841): the final section at -29.2 dB.
  - SFX candidate at 62.67 s (f1881, the trails spiralling) [heuristic].
  - rea-video's "ding" at 60.7 s (f1822) sits 1 f before the muzzle flash.

### Shot 18. f1912-1964 (clean 1916-1960), 63.67-65.43 s, 1.75 s, 3 takes
- **Typography:** global system: "the army", "packed", "that", "tight.", "Not a". "that" is 14 % W and "tight." is centred at 50.0 % (L5).
- **Color:**
  - f1930: luma 0.463, **p98 0.792** (under the smoke haze).
  - f1950: luma 0.562, p98 0.925.
  - The orange fireball (#e3b478 to #ca9f75) is complementary to the sky (L5).
- **Composition and layout:**
  - High angle from the rampart: the rail at the bottom 10 % with hooks, the army band at y 45-55 %.
  - The fireball is centred at x 50 % and fills 60 % by f1950. The caption sits on the grass below the blast (L5).
- **Illustration and character:**
  - The crowd only, then hidden by the fire.
  - Sets:
    - alpha-card grass;
    - a smooth light-grey rail with no ink;
    - **explosions as toon-shaded puffs**: flat orange lobes #e3b478 with darker #b18665 lobes and hard cel steps, the most drawn element here;
    - debris as dark polygons (L5 f1930).
- **Lighting, 3D and camera:** an emissive explosion with bloom (luma 0.50 to 0.55 over f1936-1940). Slow push f1916-1931; crane-up/tilt f1932-1941 (-4 to -16 px/f); slow push f1942-1960. FG rail blurred (L5).
- **Motion:**
  - Explosion chain: first pops at f1917, a dozen along the army at f1920, they merge at f1928, a single fireball billows at f1934-1945, the mushroom cap forms at f1952.
  - Golden rocket streaks hit at f1924-1926. A burning spiral trail runs f1937-1960. Animated on ones (L5).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1908-1915.
  - Out: dissolve f1961-1967, 7 f. **The fireball matches the fireball at x 50 %, y 25-45 %** (shape + position). The join falls on "single" (L5).
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "army packed that tight, not a single". **The payoff line starts at 63.4 s (94.9 %).**
  - Music -22.7 LUFS, gap **7.4 dB**.
  - **R8:** window 63.5 at -23.9, gap 8.1.
  - No SFX candidate listed. rea-video has a "ding" at 64.3 s (f1930).

### Shot 19. f1965-2005 (clean 1968-2005), 65.43-66.83 s, 1.38 s, 2 takes, LAST SHOT
- **Typography:**
  - Global system: "single", "one", "misses." (f1985-2005, -2 f, held to the last frame).
  - The caption sits on the inventor's chest (y 69-72 %), over the body but not the face (L5).
- **Color:**
  - f1990: luma 0.492, p2 0.110, p98 0.980, sat 0.438. f2005: luma 0.475.
  - Shadowed wall #2b425f 31 %, sky #4974a8, fireball #cf7b3c.
  - Complementary orange against blue.
  - The wall darkens toward the edge [uncertain: shadow or vignette] (L5).
- **Composition and layout:**
  - **Symmetric centre axis.** The inventor is at x 50 % (head x 37-65 %), the mushroom stem sits directly above his head, and a cream smoke ring frames his head like a halo.
  - The merlon is a frame in the frame. Headroom is filled by the fireball (L5).
- **Illustration and character:**
  - Head: about 308-330 px = 29-30 % W (L5 row 1180). Own look: 29.5 %.
  - Outline 13-15 px = about 4.5 % of head width (L5). My own measure was blocked by the hair; I accept L5's value.
  - Body:
    - a straight tube in a cream tunic, about 0.70x head width;
    - belt with hammer and pouch;
    - **arms crossed**: 20 px sticks with elbows at 90-120 deg;
    - straight 16-18 px legs;
    - one pose.
  - Faces: neutral half-lid at f1968, wide at f1975, squint at f1985, wink at f1986, **smug smirk from f1987 (the last-word frame) to the end** (19 f).
  - Sets:
    - flat blue-grey merlon slabs with noise albedo;
    - 6-8 px joint lines that are geometry seams, not wobbly ink;
    - painted toon terracing on the hills;
    - a toon-stepped mushroom cloud (L5 f1990).
- **Lighting, 3D and camera:** backlit by the emissive fireball. The character is flat-lit with a warm rim on the wall. Push-in with a slight rise over f1968-1981, then an ease-out to a near-hold over f1982-2005. About 35 mm, eye level (L5).
- **Motion:** **1 f FX pop at f1974-1975**: the dust wall vanishes and the smoke ring appears complete, while the sky stays unchanged (region diff). The fireball churns to the end (L5).
- **TRACKING (motion):** none.
- **Cuts and transitions:**
  - In: dissolve f1961-1967 (fireball bridge).
  - Out: **none, the video simply ends at f2005**. No fade, no black, no end card, no CTA.
- **Overlays:** captions only.
- **Audio per shot:**
  - VO: "[music] one misses."
  - Music about -21.5 LUFS (window 64.5, gap **6.8 dB**, the second-lowest gap of the video). Per second: t64 -26.0, t65 -24.0.
  - The music is still rising at the cut-off.
  - A [music] token at 65.50 s (f1966, the fireball join).
  - Strong onset at 66.29 s (f1990) [heuristic].
  - The last word starts at 66.20 s (f1987). The video ends 0.633 s later (pacing.json).
  - The audio stream runs 0.063 s past the last frame (L5).

## d. VISUAL-CHANGE summary per shot (frame logs vs pacing.json automatic counts)

Log counts are merged from L1-L5. Where a shot spans two logs, the counts are added; tails were re-split at the pacing boundaries. Lip-sync visemes count as face events per word group (L3 method).
- **Auto cam / auto obj:** pacing.json camera_event_frames and object_event_frames that fall inside the shot's mid-join span.
- **Longest static run:** frames in which nothing but the caption changes.

| # | dur s | log camera | log character | log face | log prop/FX | log total | auto cam | auto obj | auto total | longest static run (f) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.78 | 8 | 6 | 0 | 3 | 17 | 8 | 9 | 17 | 2 |
| 2 | 1.20 | 1 | 2 | 1 | 1 | 5 | 2 | 2 | 4 | 0 |
| 3 | 1.95 | 3 | 4 | 9 | 2 | 18 | 2 | 3 | 5 | 0 |
| 4 | 5.10 | 5 | 5 | 32 | 4 | 46 | 5 | 4 | 9 | 3 |
| 5 | 1.25 | 3 | 3 | 6 | 2 | 14 | 2 | 2 | 4 | 5 |
| 6 | 14.72 | 16 | 18 | 42 | 27 | 103 | 25 | 27 | 52 | 8 |
| 7 | 7.80 | 9 | 7 | 26 | 4 | 46 | 8 | 12 | 20 | 4 |
| 8 | 2.28 | 2 | 1 | 4 | 2 | 9 | 1 | 3 | 4 | 22 |
| 9 | 1.37 | 1 | 2 | 2 | 0 | 5 | 4 | 4 | 8 | 0 |
| 10 | 2.98 | 3 | 2 | 22 | 1 | 28 | 3 | 2 | 5 | 6 |
| 11 | 1.75 | 0 | 3 | 1 | 0 | 4 | 1 | 1 | 2 | 20 |
| 12 | 1.72 | 1 | 0 | 0 | 1 | 2 | 3 | 4 | 7 | 0 |
| 13 | 1.52 | 2 | 1 | 5 | 0 | 8 | 3 | 4 | 7 | 0 |
| 14 | 2.42 | 0 | 5 | 7 | 3 | 15 | 4 | 2 | 6 | 9 |
| 15 | 7.78 | 11 | 0 | 0 | 11 | 22 | 12 | 14 | 26 | 4 |
| 16 | 1.78 | 1 | 3 | 10 | 5 | 19 | 2 | 3 | 5 | 8 |
| 17 | 3.30 | 5 | 0 | 0 | 6 | 11 | 6 | 5 | 11 | 2 |
| 18 | 1.75 | 3 | 0 | 0 | 6 | 9 | 3 | 3 | 6 | 2 |
| 19 | 1.38 | 2 | 0 | 4 | 1 | 7 | 1 | 2 | 3 | 19 |
| **total** | 66.83 | **76** | **62** | **171** | **79** | **388** | **95** | **106** | **201** | max 22 (shot 8) |

Rates:
- Logs: 388 non-caption changes in 66.83 s = 348.3 per minute (5.81 per second).
- pacing.json: 95 camera + 106 object = 201 events. It reports 196.6 changes per minute without captions and a camera-moving share of 0.849. Its still-frame share is 0, with a longest still run of 0.
- Captions: 188 swaps (pacing.json); the merged log list has 190 events.

**Why the counts disagree**
1. **Faces explain most of the gap.** The logs count 171 face changes, mostly hard swaps of small face drawings plus lip-sync word groups. pacing.json's object events come from motion energy, and a mouth or eye swap on a face 20-35 % W wide is too small to register.
   - Take faces out and the logs give 217 against the auto's 201. That is close.
   - Shots 3, 4, 7, 10 and 16 show the biggest gap (for example shot 4: log 46, auto 9). All five are dialogue or reaction shots.
2. **Camera: auto 95 against logs 76.** The auto counts every speed change of its tracker. The logs count named beats. Most of the extra auto camera events fall in the long takes:
   - shot 6: log 16, auto 25;
   - shot 7: log 9, auto 8;
   - shot 15: log 11, auto 12.
   The two counts are consistent in kind: both find the camera moving almost all the time (camera_moving_share 0.849).
3. **Shots 9 and 12-13 are crowd shots.** The auto counts more there (8 vs 5, 7 vs 2, 7 vs 8) because the crowd bob and banner sway register as object motion, while the logs count the crowd loop once.
4. **Static runs.** pacing.json finds no still frame at all (longest still run 0). The logs find runs of 19-22 f in which nothing but the caption changes:
   - shot 8, f1116-1137, near-static creep;
   - shot 11, f1331-1350;
   - shot 19, f1987-2005, the final hold.
   The auto metric is not wrong: rain, torch flicker, fireball churn and a 0.1 %/f camera creep keep the pixel motion above its still threshold. The guide's "no static hold > 1.5 s" holds either way: the longest log run is 22 f = 0.73 s.
   - The longest **locked-camera** span is 67 f (f305-371, shot 4). It is kept alive by lip-sync and the shaving gag.

**Video totals (logs)**
- 18 joins, all dissolves.
- 76 camera beats, 62 character moves, 171 face events, 79 prop/FX events, 190 captions.
- About 5.8 non-caption changes per second.
- A visible non-caption change at least every 22 f throughout.

## e. Transcript, story template and words

235 spoken words (239 tokens including 4 [music] tags), 16 sentences, 3.59 words/s overall (pacing.json). The first 3 s carry 11 words (3.67 w/s, L1).

| # | start s | frame | % of runtime | template beat | sentence |
|---|---|---|---|---|---|
| 1 | 0.00 | f1 | 0.0 | **HOOK** (strange act + exact number + threat) | He drilled 82 holes into the wood because down the hill an army is marching straight for his fort. |
| 2 | 5.70 | f172 | 8.5 | **DOUBTER (crowd contrast)** | And while everyone else sharpens swords, he's in the corner still drilling. |
| 3 | 9.40 | f283 | 14.1 | **DOUBTER (quoted, lip-synced)** | His commander asks, are we fighting them or grating cheese? |
| 4 | 12.80 | f385 | 19.2 | **ESCALATION marker** | But it gets weirder. |
| 5 | 14.00 | f421 | 20.9 | ESCALATION 1 (the build) | He bolts the wood onto a cart and into every hole goes something long and thin wrapped in paper, each with a string. |
| 6 | 20.30 | f610 | 30.4 | ESCALATION 2 (the rule) | Then he twists all the strings into one rope nobody's allowed to touch. |
| 7 | 24.20 | f727 | 36.2 | ESCALATION 3 (the slap; music swell R4) | One soldier reaches for it and he slaps his hand so hard the whole fort hears it. |
| 8 | 28.60 | f859 | 42.8 | ESCALATION 4 (time jump) | That night it pours. |
| 9 | 30.10 | f904 | 45.0 | ESCALATION 4 cont. | So he throws his coat over the cart and lies on top of it like a human umbrella. |
| 10 | 34.10 | f1024 | 51.0 | **stakes line (quoted, lip-synced, the hero)** | One drop gets in there and we're all dead. |
| 11 | 36.50 | f1096 | 54.6 | THREAT ARRIVES | The next morning ladders slam against the walls and the army charges. |
| 12 | 40.20 | f1207 | 60.1 | DOUBTER again + tension hold | Everyone screams at him to do something, but he just watches them get closer and closer until they're packed shoulder to shoulder, close enough to see their teeth. |
| 13 | 48.10 | f1444 | 72.0 | **TURN** | That's when he rips off the coat and lights the rope. |
| 14 | 50.60 | f1519 | 75.7 | **REVEAL** (mechanism; the word "rocket" at 59.1 s = 88.4 %) | The spark races down it and splits into 82 tiny flames and each one hits a tube of gunpowder strapped to an arrow, turning every one of them into a rocket. |
| 15 | 59.80 | f1795 | 89.5 | REVEAL > action | All 82 blast off the cart at once, flying every which way. |
| 16 | 63.40 | f1903 | 94.9 | **PAYOFF** (explains why the waiting mattered) | But with the army packed that tight, not a single one misses. |

**Template fit**
- **World rule:** there is no "You see," world-rule line. Instead the story plants its own rule in sentence 12: "packed shoulder to shoulder". The payoff calls it back ("packed that tight").
- **Reveal position:**
  - the mechanism reveal starts at 48.1 s (72 %, sentence 13, the turn) and 50.6 s (75.7 %);
  - the named answer "rocket" comes at 59.1 s = **88 %**;
  - the payoff starts at 63.4 s = 94.9 % (pacing.json payoff_start).
- **Hook type:** "strange act + exact number, then the threat that makes it urgent" (in-medias-res mystery). The picture shows the act before the number is explained. It is not a question hook.
- **Quoted lines:**
  - the commander's question (f313-361);
  - the hero's line "One drop gets in there and we're all dead." (f1024-1081).
  Both are lip-synced, and both are captioned without quote marks.
- **Numbers used:** "82" three times (0.5 s, 52.8 s, 59.8 s). The number is the spine of the story. No other numbers.
- **Words per second by part:**
  - hook 3.67 (0-3 s);
  - the cart take about 4.0 w/s (L2);
  - 3.59 overall.
- **How it ends:**
  - the last word "misses." starts at 66.20 s (f1987);
  - the video ends at f2005, 0.633 s after the last word starts (guide: ≤ 1.2 s);
  - the final image is the inventor in symmetric MS with arms crossed and a smug smirk (the swap lands on the last-word frame f1987), with a mushroom cloud and a smoke-ring halo behind him;
  - no end card, no CTA, no fade.
  - It is a character bookend with f1 (same smug inventor), not a seamless loop (L5).

## f. Music and SFX (attributes only; source audio.json / audio_print.txt)

**Character of the bed**
- Genre [uncertain, inferred from numbers only]: a dark, low cinematic / orchestral-hybrid percussion bed with a march-like pulse.
  - The spectrum sits very low: sub (<60 Hz) 22.6 %, bass (60-250) 46.2 %, low-mid 23.8 %, mid 5.7 %, high 1.6 %. Spectral centroid 1606 Hz. Flatness 0.0089 (tonal, not noisy).
  - Percussive/harmonic energy is 0.505, so pulse and tone are about equal.
  - Instrument names cannot be measured [uncertain].
- **Tempo:** 112.3 BPM (beat tracker = tempogram mean). Per 10 s: 117.5, 107.7, then 112.3 through 50 s, 110.0 at 60 s. Inter-beat std 31.9 ms. Half-time is 56 and double-time 225 [octave uncertain].
- **Key/mode:** D minor 0.589, with F major (its relative major) close at 0.573 [uncertain].
- **Onsets:** 271 (4.05/s), of which 55 are strong (8.2 per 10 s).
- **Loop:** the most likely repeat is 24 beats = 12.82 s [heuristic]. That gives about 5 loops over the video.

**Loudness**

| Stem | Value |
|---|---|
| Mix | -14.1 LUFS integrated, LRA 2.9 LU, true peak -2.0 dBTP |
| VO stem | -14.43 LUFS |
| Music stem | -27.55 LUFS |

- Music-to-VO gap: mean 14.56 dB, median 15.1, min 5.72, max 19.6, std 3.06. By integrated loudness it is 13.1 dB.
- Music level stability: std 3.12 dB, range 13.56 dB. The largest step is 5.78 dB per 0.5 s.
- **Compared with the guide:** the guide's "bed about 20 dB under the VO" is too deep for this video. Here the median is 15 dB and it drops to 6-7 dB twice.

**Ducking:** none.
- Music is -33.7 dB while the VO speaks and -34.03 dB in VO gaps. Duck depth is -0.33 dB, and the envelope correlation between VO and music is 0.033. This is a constant bed.
- Every level change is composed into the music or automated by the editor. None is a side-chain reaction to the voice.
- The VO is active 96 % of the time.

**Structure sections (audio.json)**

| Section | Time (s) | Mean level | What happens |
|---|---|---|---|
| 1 | 0.09-0.58 | -38.0 dB | fade-in |
| 2 | 0.58-3.6 | -33.7 | hook |
| 3 | 3.6-25.84 | -34.6 | setup / build |
| 4 | **25.84-26.91** | **-22.8** | THE SWELL: slap and shockwave |
| 5 | 26.91-61.35 | -33.6 | night, attack, turn, reveal |
| 6 | **61.35-66.9** | **-29.2** | the finale lift to the end |

**Energy curve (music dB per second; window centre: music LUFS / gap)**
- 0-1 s: -38.2 rising to -32.2.
- 1-24 s: mostly -31 to -38. The dips are -40.3 at s20 and -38.4 at s11.
- **s25 -20.6, s26 -24.4.**
- 27-58 s: -32 to -37.
- s45-46: -29.8 / -28.9.
- s59-61: -31.4 / **-27.8 / -27.1**.
- s64-65: **-26.0 / -24.0**, at the end.

**MUSIC RISES TOWARD THE VOICE (gap closing), with picture and story at each moment**

| Rise | Time | Music level and gap | Picture (frames) | Story beat |
|---|---|---|---|---|
| R1 | 0.0-1.0 s | -46.3 to -32.2 dB. Reaches its median -3 dB at 0.418 s. Window 1.5 s gap 12.4 dB | f1-30: hook take, drilling and the start of the crash push | Fade-in under the first words. Music and VO start together (0.093 / 0.09 s) |
| R2 | 7.5-8.5 s | -30.3 to -28.2 (+2 dB). Gap 12.6 at 8.5 s | f226-256: dissolve to the hero alone in the sunbeam corner | "he's in the corner, still drilling": the hero is singled out |
| R3 | 13.5 s | -32.4 to -29.1 (+3.3 dB). Gap 14.1 | f392-434: officer leans, hero lifts the board; [music] token at 14.42 s (f434) | "But it gets weirder. He bolts": the escalation marker |
| **R4 (major)** | 24.5-27.5 s | -32.0 to -23.4 to **-19.5 (gap 6.7 dB at 25.5 s)** to -20.3 to -25.5. Per second: s25 -20.6. Section 25.84-26.91 at -22.8. Riser end 25.4 s [heuristic]. Strong onsets 25.124 s (f755) and 26.099 s (f784) | f754 rage veins start; f757 aura and levitating rocks; f765 wind-up; **f778 slap smear; f779-782 magenta shockwave; f776-781 screen shake**; f782+ crane-up wide over the fort | "One soldier reaches for it and he slaps his hand so hard the whole fort hears it": the hero's rule is defended. The biggest swell of the video sits on the comic violence, not on the payoff |
| R5 (minor) | 29.5-31.5 s | -31.3 to -28.3 (+3 dB). Gap 12.8 at 31.5 s. [music] token at 30.13 s | f874-884 crash push on "pours."; f916-936 coat throw over the cart | "That night it pours. So he throws his coat over the cart": the time jump and the umbrella gag |
| R6 (minor) | 44.5-46.5 s | -32.7 (41.5 s) to -28.7 (+4 dB). Per second: s45 -29.8, s46 -28.9. Strong onsets 45.488 and 46.463 s; SFX candidate 46.67 s | f1360-1404: truck along the packed army, boar banners enter at f1372 | "packed shoulder to shoulder, close enough": the condition the payoff needs |
| **R7 (major)** | 58.5-61.5 s | -31.0 to -26.6 to **-22.8 / -22.8 (gap 8.9 / 8.8)**. Per second: s60 -27.8, s61 -27.1. Riser end 61.0 s (f1831). **Strong onsets 59.141 s (f1775) and 60.743 s (f1823)** | f1775: first rocket glow streak, on the word "rocket" (f1774); **f1823: muzzle flash**; f1826-1835 rockets clear the wall | "turning every one of them into a rocket. All 82 blast off the cart": the reveal word and the launch |
| **R8 (finale)** | 63.5-66.9 s | -23.9 (gap 8.1) to **-21.5 (gap 6.8)**. Per second: s64 -26.0, s65 -24.0, still rising at the end. Section 61.35-66.9 at -29.2. Strong onsets 63.762 s (f1914, explosions start f1917), **65.457 s (f1965, the fireball-to-fireball join)** and 66.293 s (f1990). [music] token at 65.50 s | f1917-1952 explosion chain and mushroom cloud; f1961-1967 fireball join; f1987 smirk | "But with the army packed that tight, not a single one misses": the payoff. The music rises into the last frame. There is no button and no stop |

**Low points (gap at its widest)**
- 41.5 s: gap 19.4, music -32.7 (shot 10, "Everyone screams ... he just watches").
- 12.5 s: gap 17.1 (the commander's quoted line).
- 23.5 s: gap 18.7 (just before the slap).
- 54.5 s: gap 18.7 (the spark explanation).

The bed drops under dialogue and under explanation, and comes up on the action beats. Because there is no ducking, these level moves are composed or hand-automated.

**Hits, risers and breaks [heuristic]**
- Riser ends at 1.51, 11.91, 25.4, 37.27, 39.38, 43.61, 52.06 and 61.0 s. Four of them line up with picture events:
  - 25.4 s: the rage build;
  - 37.27 s: "ladders";
  - 52.06 s: the spark flare at the fan base, f1563;
  - 61.0 s: the rockets clear the wall.
- Whoosh candidates at 1.14 s (the crash-push peak, f35) and 50.16 s (the ignition, f1506).
- Breaks: none. The music is never below -12 dB relative for more than 1.3 % of the time.
- Low impacts: 0.

**SFX candidates [heuristic; music and SFX share one stem]**

| Time | Frame | Picture |
|---|---|---|
| 18.6 s | f559 | bolt stream; the FG bolt crossed the lens at f549 |
| 25.12 s | f755 | rage FX onset |
| 43.51 s | f1306 | dissolve into the parapet shot |
| 46.67 s | f1401 | "close", banners |
| 55.15 s | f1655 | "hits", the arrow lifts |
| 57.38 s | f1722 | end of the arrow spin |
| 59.88 s | f1797 | "All 82", flames |
| 62.67 s | f1881 | spiral trails |

- rea-video's sound.md also lists "dings" at 58.4 s (f1753, glints), 60.7 s (f1822, muzzle flash) and 64.3 s (f1930, explosions).
- rea-video counted 30 SFX hits mostly on caption pops [uncertain]. This conflicts with audio.json's caption-to-beat lift of 0.84, which means no sync.

**Sync lift against chance (±2 f, from 200 random shifts)**

| Event pair | Lift |
|---|---|
| join mid to beat | 0.90 |
| join start to beat | 1.32 |
| join mid to strong onset | 1.53 |
| join mid to any onset | 1.50 |
| camera event to beat | 1.21 |
| camera event to strong onset | 1.30 |
| object event to strong onset | 1.11 |
| caption swap to beat | 0.84 |
| caption swap to strong onset | 1.17 |

- None of these is strong. The edit is cut to the VO, not to the beat.
- The real sync is on story events. The strong onsets fall on:
  - "rocket" (f1775);
  - the muzzle flash (f1823);
  - the fireball join (f1965);
  - the rage onset (f755).

**The first 3 s**
- Music level: -46.3 dB (0-0.25 s), -37.5 (0.25-0.5), -34.4 (0.5-1), -32.2 (1-2), -33.1 (2-3).
- First music onset 0.093 s, which is also the first strong onset. First VO sound 0.09 s.
- Music and voice start together, with no cold open and no silence. The music reaches its median within 0.42 s.

## g. OWNER PRIORITY A and B: build instructions consolidated across L1-L5

### A. What makes the sets read as drawn or painted rather than clean CG
Measures are at 1080 width.

1. **Ink mortar or grout lines on masonry, sized by distance.** Draw near-black lines (luma 0-17, about #01001c-#221526) around every block.
   - Width: 3-4 px at MS (L1 f20, x=150), 4-7 px on a close gate wall (L2 f440), 4-6 px on the parapet (L3 f1120), 2-3 px in a wide (L2 f800).
   - Keep each line straight-ish but offset a little from block to block, with a slight wobble (L3).
2. **A bevel highlight lip under each mortar line.** Add a 2-3 px bright band (luma 188-211) on the lower or top edge of each block (L1 f20). This is what makes a brick read as painted with a lit edge.
3. **Uneven hand-laid blocks.** Vary block heights by up to about 1.7x (57-97 px, L2 f440) and widths too. Never use a tiling brick map (L1, L2).
4. **Mottled painted faces.** Paint luma variation of 150-190 inside one brick in daylight (L1 f20), or 53-83 on a dark wall (L2). Night stone uses #373454 with std 3 (L3 f1120). Add lighter top edges and blotches.
5. **Hand-drawn crack strokes.** Add thin, tapered, broken black strokes across bricks (L1 S3 f200-250), and an ink zig-zag crack down a wall (L3 f845-865).
6. **Floor seams as painted bands.** On sandstone floors, paint dark brown seams (#6b5138 / #57453c) 9-12 px wide measured perpendicular. Space them irregularly and vary their width. Paint blotchy tile fills (#97743f to #f0cd96) and let real 3D sun shadows fall over them (L4 f1240).
7. **Night rim strokes.** At night, draw a thin bright blue-white 2-3 px stroke on every hard edge of props and architecture: cart, wheel, steps, rope, rail (L3 f960). This is the strongest single drawn-look device in the video.
8. **Ink outlines on roofs and architecture trim.** Pagoda tile rows, roof rims (about 4 px, L2 f410), voussoirs, vault ribs and fence posts all get ink lines. Add a lacquer rail with dark outlines (L1).
9. **Painted backdrops behind openings and on the horizon.**
   - A flat painted valley through the arch (L1 f200).
   - A flat silhouette card for the mountain ridge at night (L3).
   - Toon-banded terraced mountains in hard-edged stripes, dark #21343c / #253f47 against #558062 (L5 f1750).
   - A painted patchwork farmland map with thin dark field borders (L4 f1330, L5 f1840).
10. **Painted FX instead of physical FX.**
    - Ring-splash rain decals instead of reflections (L3 f960).
    - Soft painted dust billboards (L1 S2).
    - A painted cone of light for a sunbeam (L1 S4).
    - **Toon-shaded explosions**: flat orange lobes #e3b478 with darker #b18665 lobes and hard cel steps (L5 f1950).
11. **Board and prop graphics drawn flat.** The hole board is a flat ochre fill (#69451c-#7d4f1c) with a 6-10 px ink frame at CU and dark ellipse holes with one light rim. It has no specular (L2 f520).
12. **Characters carry the drawn read when the set cannot.** In crowd or field shots with no set ink (shots 9, 12, 13, 15-19), the drawn feel comes only from the outlined 2D cards, the flat banners with 6-8 px ink borders and the toon FX (L4, L5).

**Where Rick's sets ARE clean CG (honest list)**
- **Grass:** dense, near-photoreal 3D blade grass with DOF and sun stripes, in shots 1, 4, 5, 6, 9, 12 and 13. In the finale it is alpha-card grass. In every case it is the most CG-looking surface (L1, L2, L4, L5).
- **Clean props:**
  - the plank, drill and cart beams (straight geometry, soft-lit, no outline);
  - the bamboo bolts with specular star glints (L1, L2);
  - the arrows in shot 15, which are true 3D glossy cylinders with bloom (L4, L5).
- **The finale sets (shots 15-19):** cart interior, floor, parapet and merlons have **no ink lines at all**. They have perfect straight edges, rendered grooves of 3-8 px and real cast shadows (L5 f1690, 1750, 1790, 1840, 1930, 1990). The drawn feel there comes from the terraced hills, the toon explosions and the characters only.
- **Untextured low-poly ground slabs** after the slap (f780+, L2).
- **Render artifacts left in:** a one-frame shadow/LOD pop at f488-489 (L2).

**Rule:** in this video Rick inks the sets of the build and setup (shots 1-8, 10, 14). He lets the payoff run as clean stylised CG, held together by painted albedo, toon FX and the character layer.

### B. How bodies are built: silhouettes, widths against the head, limbs, bends, line of action
1. **Heads.**
   - White round heads, fill #F5F0EB-#fcfaf6. At night they read cream (#fde1cc) under lantern light [uncertain].
   - Single MS: head width 29-35 % W (f20 33 %, f640 31.5 %, f1290 34.7 %, f1990 29-30 %).
   - CU: 43-50 % W (f890).
   - Two-shot or medium-wide: 18-21 % W (f1240 16.7 %, f1470 18 %, f1770 20.6 %).
   - Wide: 5-13 %. Crowd: 1.5-4 %.
2. **Outline.**
   - One dark monoline, never pure black: violet-black #221526 / #201e2e or warm #221418-#261928. No taper.
   - Thickness at MS: 11-18 px, about 3.5-4.8 % of head width. Measured values:

     | Frame | Thickness | Source |
     |---|---|---|
     | f20 | 11-13 px | own look |
     | f640 | 14-15 px | own look; L2 12-17 |
     | f1290 chin | 15-18 px | own look; L4 side edge 7-10 |
     | f890 CU | 9-12 px | L3 |
     | f1990 | 13-15 px | L5 |
     | f1770 two-shot | 6-12 px | L5 |

   - Add a 1-2 px bright inner rim just inside the outline (L1 f20).
3. **Body silhouettes.** Three types (widths are relative to head width):

   | Character | Shoulder | Hem | Shape notes | Source |
   |---|---|---|---|---|
   | Hero in coat | 0.9-1.0x | 1.0-1.1x | pear/bean/teardrop; corner radius about half the body width; pointed hem flap | L1 f20, L3 f890 |
   | Hero in coat (L2 measure) | 0.6-0.68x | — | narrower | L2 f640 |
   | Hero tunic only | 0.7-0.8x | 0.95x | straight tube / rounded rectangle; corner radius about 15 % | L3 f916, L5 f1770/f1990 |
   | Officer | 1.05-1.1x | 1.15-1.2x | barrel/pear with flared skirt; corner radius 25-30 % | L1 f300, L4 f1290 |
   | Enemy general | 1.0-1.3x | 1.6x | tall bell | L1, L3 |
   | Soldiers | 0.9-1.1x | 1.0-1.2x | tubes / beans with rounded hems | L1, L3, L4 |

4. **Limbs.** Black noodle or stick lines.
   - Thickness: 8-12 px in MS group shots, 12-16 px in hero MS, 14-22 px at MCU (f1290 row 1700: 20-22 px). Thickness scales with the shot size.
   - Hands are dark round mitts or ball ends. Feet are small dark ovals.
5. **Bends.** Limbs DO bend, at clear angles:
   - elbows 90-110 deg on the crank (f640) and on climbing (f949-960);
   - elbows 100-120 deg on the coat rip and the torch-down (f1461-1500), and arms crossed (f1990);
   - elbows about 90 deg with hands behind the head (f1325);
   - knees 130-150 deg in a crouch (f20), about 100 deg climbing, about 90 deg lying (f1110).
   - In standing reaction shots the legs stay straight sticks (f1240, f1770).
6. **Line of action.**
   - Forward C-curve leans of 15-25 deg for effort or confrontation: hero drilling (f20) and cranking (f620-640), the officer's suspicious lean of about 20 deg (f399-411), the green soldier pointing (f1238).
   - Whole-body bends of about 35 deg for reaching (f742-753).
   - Back-lean of about 10 deg on a pull (f1461).
   - Lean of about 10 deg for a gloating tilt (f1783-1809).
7. **Pose economy.** Hold each body pose about 20-40 f (shot 6: about 10 poses; shot 7: 6 poses averaging 37 f). Move between poses as snaps of 1-6 f.
   - Secondary motion goes on props: headband tails, helmet ribbon, coat cloth, a helmet knocked off.
   - No squash and stretch on bodies.
8. **Costume texture.**
   - Pattern-filled fills, not flat blocks: diamond quilt (hero coat), gold studs (officer), chainmail scales, pleat lines, chevron trim, boar emblems.
   - One dominant colour per character: magenta/crimson hero, navy officer, green, blue, yellow army.

## h. NEW vs master guide (deduplicated; each with evidence and a proposed rule wording)

1. **Very long one-take sequences.**
   - Evidence: shot 6, f429-870, is 14.7 s with 10 camera beats and no join (own spike scan; L2, L3). Shot 15, f1530-1756, is 7.6 s with 11 beats (own look; L4, L5).
   - The join rate alternates: 0 per 10 s over f429-865, against 4.5 per 10 s over f1210-1522 (L4).
   - Guide: shots 1.5-8.5 s.
   - Proposed rule: *"A build-up or mechanism beat may play as ONE camera path of up to 15 s with 8-11 camera beats (hold, push, under, tilt, pull, arc, orbit, crane) instead of joins. Follow it with a burst of 1.5-3 s dissolve shots at about 4.5 joins per 10 s."*
2. **Outline thickness at MS is about twice the guide's.**
   - Evidence (own measures): 11-13 px at f20 (head 33 % W), 14-15 px at f640, 15-18 px at f1290 (chin). L5 gives 13-15 px at f1990 (4.5 % of head width).
   - Guide: 6-10 px (2-2.5 % of head width).
   - Proposed rule: *"Character outline 11-18 px at MS (3.5-4.8 % of head width), 9-12 px in CU, 6-12 px in two-shots. Colour dark violet-black #201e2e-#221526, never #000. Add a 1-2 px bright inner rim."*
3. **The music bed swells toward the voice.**
   - Evidence: gap 6.7 dB at 25.5 s (slap, f778) and 6.8 dB at 64.5 s (payoff). The median is 15.1 dB and the range 13.6 dB, with no ducking (correlation 0.033) (audio.json).
   - Guide: about 20 dB under the VO, no swells.
   - Proposed rule: *"Hold the bed about 15 dB under the VO. Raise it by 8-12 dB (to a 6-9 dB gap) for exactly two moments: the escalation's comic violence or climax and the payoff. Dip it to an 18-19 dB gap under dialogue and explanation. Automate by hand, never side-chain duck."*
4. **Crushed blacks and dark nights are allowed.**
   - Evidence: p2 0.018-0.032 in the grass shots (f1205, f1330, f1380, f1430; L4) and in S4 (f250-340, 0.021-0.024; L1). Night f960: luma 0.21, p2 0.032, p98 0.749 (L3). Macro f440-600: luma 0.27-0.30, p98 0.68-0.78 (L2).
   - Guide: p2 ≥ 0.05, p98 ≥ 0.84, luma ≥ 0.33.
   - Proposed rule: *"Grade floors apply to cart, wall and sky shots. Grass-heavy shots may crush to p2 of about 0.02. A rainy night may drop to luma 0.21 and p98 0.75 if warm lanterns bloom in the frame."*
5. **Screen shake and a camera jolt as impact hits.**
   - Evidence: an alternating shake of ±19 px @540 over f776-781 on the slap (L2). A 1-frame jolt of +9/+5 px @540 at f1138, 3 f after "slam" (L3).
   - Guide: never shake or handheld.
   - Proposed rule: *"For a physical impact, allow one 6 f alternating shake or a single displaced frame, 0-6 f after the impact word. At most two per video."*
6. **A stylised FX layer for emotion.**
   - Evidence:
     - red rage-vein scribbles boiling on twos (f754-777), dark aura, levitating pebbles, scorched grass;
     - a white quill pop (f760);
     - a 1-frame red slap smear (f778) and a magenta shockwave ring over 4 f (f779-782);
     - toon-stepped explosions (f1917-1952) and a 1 f FX pop (f1975) (L2, L5).
   - Guide: dust and snow secondary motion only.
   - Proposed rule: *"Emotion peaks get a 2D FX layer composited in 3D space: boiling scribbles on twos for about 24 f, a 1 f smear on the strike, and a 4 f expanding ring."*
7. **Smear and whip are used on props and inside a shot.**
   - Evidence: a drill auger smear of 3-4 copies (f58-59). A whip tilt + crane f61-78 (up to 216 px/f) changes the scene inside the hook take (L1).
   - Guide: smear on the camera only; never whip pans.
   - Proposed rule: *"Allow one in-shot whip-crane as the hook's scene change, provided the set stays continuous through it (no join). Allow prop smears of 2 f on fast tool actions."*
8. **Costumes are textured.**
   - Evidence: diamond quilt on the hero coat (f20), gold studs on the officer, chainmail scales (S3), pleat lines and chevron trim, boar emblems (L1-L4).
   - Guide: one flat costume colour block.
   - Proposed rule: *"Each costume keeps one dominant colour, filled with a drawn pattern (quilt, studs, scales, pleats) at about 10-20 % contrast."*
9. **The set-ink recipe, with an honest clean-CG finale.**
   - Evidence: mortar 3-7 px plus a 2-3 px bevel highlight (f20, f440), crack strokes, floor seams 9-12 px (f1240), night rim strokes 2-3 px (f960). Shots 15-19 have no set ink at all (L5 crops).
   - Guide: sets are 3D boxes with painted textures (no numbers).
   - Proposed rule: see g.A items 1-11. Add: *"The payoff mechanism may go clean CG (glossy props, bloom) if the hills are toon-banded and the FX toon-stepped."*
10. **Caption timing and placement.**
    - Evidence:
      - leads of -4 to -5 f ("But" f380, "Wrapped" f548, "so hard" f794, "close" f1394, "The spark" f1514);
      - captions over bodies and faces (shot 11 from f1325 over the face; shot 19 over the chest; shot 10 over the bodies);
      - 2 f captions ("the", "to", "at");
      - quotes with no marks;
      - a typo shipped: "the card" (f1836-1845, own look).
    - Guide: on 0-3 f early (range -3 to +4), lower band clear of faces.
    - Proposed rule: *"Captions lead the word by 0-5 f (median -1). The 71.7 % baseline is fixed and never moves out of a character's way. Proof-read the auto captions: Rick's own pipeline ships ASR typos."*
11. **Mouths flap on a non-quoted line.**
    - Evidence: "Everyone screams at him" (f1219-1270): officer about 9, green soldier about 8 and scholar about 4 mouth swaps (L4).
    - Guide: lips move only on quoted lines.
    - Proposed rule: *"Lips move on quoted lines (2-4 f per viseme) AND on narrated crowd speech (screams, shouts), as unsynced flaps every 4-8 f."*
12. **A locked camera of 2.2 s during lip-sync, and a deadpan face as the joke.**
    - Evidence: locked camera f305-371 (67 f) while the commander speaks (L1). The hero holds one face for 82 f while everyone around him changes (f1219-1300; L4).
    - Guide: no static hold > 1.5 s.
    - Proposed rule: *"A locked camera may hold up to 2.3 s while a character lip-syncs. The hero's unchanged face against a changing crowd is a valid punchline."*
13. **The palette shifts inside one take.**
    - Evidence: blue sky #7a83c4 turns lilac #a892b7 from about f703 during the orbit, and saturation drops from 0.47 to 0.34 (L2).
    - Guide: palette flips happen across joins.
    - Proposed rule: *"A long take may drift its palette (sky hue, saturation) as the camera orbits, to mark rising tension."*
14. **A gold "attach" glow cue.**
    - Evidence: the board (f429-443), the wheel (f451-458) and the string loop (f579-601) each glow when added. Specular star glints on the bolts (f479-573) (L2).
    - Proposed rule: *"Every 'he adds X' line gets a 10-15 f gold rim glow on X."*
15. **Few shape-matched joins; thematic bridges count.**
    - Evidence: 7 of 18 joins (39 %) are shape or position matched; 4 are same-subject; 4 are weak or none. A thematic bridge (coat 'umbrella' to parasol, f1171). Dust puff to round head (f174). An FX bridge (smoke-trail lattice, f1908) (L1-L5).
    - Guide: bridge object in ≥ 50 % of dissolves.
    - Proposed rule: *"Aim for a bridge in 60-75 % of dissolves, counting shape, position, same-subject and thematic (idea) bridges."*
16. **Short dissolves during the escalation.**
    - Evidence: the 6 joins in f1210-1522 run 6-9 f (median 7), and the finale's run 4-8 f (f1811 is 4 f) (L4, L5). The early joins are 9-13 f.
    - Proposed rule: *"Dissolve length shrinks as the story speeds up: 9-13 f in the setup, 6-9 f in the escalation, 4-8 f in the payoff."*
17. **Literal illustration on the word.**
    - Evidence: "teeth." brings toothy grins at f1427-1437; "watches" brings a crash push peaking at f1282-1285; "army" brings the camera arrival at f109 (0 f); "pours." brings the crash push landing at f882; "rocket" brings the first rocket glow at f1775 and a strong music onset at 59.141 s (L1, L3, L4, audio.json).
    - Proposed rule: *"Land the visual of each concrete noun or verb within 0-3 f of its spoken onset."*
18. **The ending.**
    - Evidence: the smirk swap lands on the last-word frame f1987. A 19 f near-hold. The end comes 0.63 s after the last word. No end card. A character bookend with f1 (L5).
    - Proposed rule: *"End on the hero's smug face in symmetric MS with the payoff FX behind. Swap the face on the last word, hold 15-20 f, cut to nothing."*
19. **A costume change carries the plot.**
    - Evidence: the coat thrown over the cart (f916-936) reveals the cream tunic and becomes the cart cover, which is ripped off at the turn (f1461-1477) (own look f916; L3, L4).
    - Proposed rule: *"A costume piece can become a prop that the turn removes."*

## i. rea-video fields: every heading and field, value, and whether I agree (before and after the review)

The review ran `rea-video review`, then review_answers.json for all 10 rea-video shots, then `apply-review --by opus-synthesis --lang en` (applied 3 times; the last run is the one recorded). Before/after summaries are in rea-video/summary.txt.

**VIDEO.md front matter**

| Field | Before | After | Agree? |
|---|---|---|---|
| name | 22-i4hyq1osxtg | same | yes |
| description | "live action 100 %" | "live action 65 %, 3D render 35 %" | **no**: it should be cg_3d about 86 % + anim_2d about 13 % for 100 % of the runtime |
| source.file / sha256 / duration 66.833 / size 1080x1920 / fps 30.0 / aspect 9:16 | — | same | yes |
| shots | 10 | 10 | **no**: 19 shots (18 dissolves). The split suggestions are recorded in shots 02, 07, 09 and 10 |
| lang | en | en | yes |
| made_mix | live_action 1.0 | live_action 0.6469 / cg_3d 0.3531 | **no**, as above |
| confidence | 0.695 | 0.732 | the number is the tool's own; the verdict is still wrong |
| readers | tools | tools + agent | yes |
| open_questions | — | 6 | yes: 5 are "disputed" shots, plus "no AI listened to the soundtrack" |
| generator | rea-video 0.1.0 | same | yes |

**Why five shots stayed live action**
- The fusion "follows the tools on the AI / live-action axis (eval-calibrated)".
- My answers (cg_3d 0.86, anim_2d 0.13, ai_video 0.01, live_action 0.0) flipped shots 03, 05, 08, 09 and 10. They did not flip shots 01, 02, 04, 06 and 07, where the tool's live_action confidence was 0.65-0.88.
- The tool's own note says the platform transcode made its noise evidence unusable. Its "photographic texture" evidence is the dense 3D grass and painted textures.
- I cannot override the tool's fusion, so these five stay disputed. This is recorded as open item j1.

**VIDEO.md body**

| Field | Value now | Agree? |
|---|---|---|
| Verdict | "live action 65 % + 3D render 35 %; overlays text labels, subtitles; real material live footage (43.2 s); audio voice + 30 sound effects; packaging 71 subtitle lines, text labels x52, 24 SFX land on text / sticker pops" | Partly. **No:** live action, real material, and "text labels x52" (they are subtitles after 37.9 s that the review task did not list). **Yes:** subtitles. **Uncertain:** the 30 SFX on caption pops (caption-to-beat lift 0.84). |
| Narrative | #01 grab attention, #02 set the scene, #03 turn, #04-07 add information, #08 turn, #09-10 deliver the conclusion | Yes. This is my review's role list. In the template mapping, #08 is the TURN and #09 the REVEAL. |
| Made with | live action 65 %, 3D render 35 % | No |
| Remake | 5 3D render shots into 4 generation units; 5 live-action shots into 4 scenes / 4 camera setups | No: nothing should be reshot. All 10 are generation or 3D builds |
| Real material to collect | 5 shots (65 %) | No: none |
| Next steps / Open questions / Map / How to read | navigation text | n/a (structural) |

**video/timeline.md** (one line per shot)
- `story`, `seen` and `act` are my review text: **agree**.
- `camera smooth move`: **agree** (pacing camera_moving_share 0.849).
- `transition`:
  - #02 dissolve 1.0 s, #03 0.4 s, #06 0.1 s, #08 0.2 s, #09 0.3 s: **agree on type**. The verified lengths are 4-13 f (0.13-0.43 s); the 1.0 s for #02 is too long.
  - #05 and #10 "zoom 1.8 s / 2.8 s": **disagree**. Both are dissolves (f1210 9 f; f1811 4 f) plus camera pushes.
- `overlay subtitle, text`: agree on subtitles. "text" = OCR of scene pictograms.
- `made~`: agree for #03, #05, #08, #09, #10; **disagree** for #01, #02, #04, #06, #07.
- `material~`: same split.
- `remake reshoot`: disagree.
- `flag disputed`: correct as a flag.

**video/content.md**
- **Narrative line table:** agree (my roles and points).
- **Script table:** ASR with errors:
  - "graating" should be "grating";
  - "Gets weirder he bolts" drops "But it";
  - "sharpened" should be "sharpens";
  - "they' packed" should be "they're packed".
  - Delivery: "rate fast 3.5-3.8 w/s" agrees with pacing.json's 3.59 w/s.
  - The delivery column repeats my voice note on rows where it does not belong (a tool artefact).
  - Who: "narration" is right, except the two quoted lines, which are character lines voiced by the narrator with lip-sync.

**video/cast.md**
- Characters A-E, scenes S1-S6 and props: **agree** (my review; before the review it was empty).
- Shot numbers use rea-video's 10-shot numbering.

**video/sound.md**

| Field | Value | Agree? |
|---|---|---|
| Loudness | -17.2 dBFS, peak -2.4 dBFS | Different measure. audio.json has -14.1 LUFS and -2.0 dBTP. |
| Bed note | "laid in post as one bed" | Yes |
| Sources | "live footage, location sound" | **No**: narrated VO plus a music bed plus SFX, all post |
| Voice | 72 % of the duration, about 210 Hz, "human recording 73 % / TTS 20 %" | [uncertain]. I did not listen. The 96 % VO-active share in audio.json conflicts with 72 %. |
| Music | "No sustained music bed detected" | **No**: music stem -27.55 LUFS, 112 BPM, D minor, constant bed with two swells |
| SFX | 30 hits / 15 sounds, mostly on caption pops | [uncertain] |
| Remake advice ("record on a phone") | — | n/a |

**video/rhythm.md**
- Key frames every 0.5 s: **sampling, not events** (agrees with L5's note).
- Shot starts match the join midpoints: agree for the boundaries it has. It misses 9 joins:
  - inside #02: f174, f236, f389, f424, f866;
  - inside #07: f1405;
  - inside #09: f1757;
  - inside #10: f1908, f1961.

**video/look.md**

| Field | Value | Agree? |
|---|---|---|
| Visual style | my review text | yes |
| Framing | MCU 100 % | **No**: wides, MS, CU and macro all occur (L1-L5) |
| Camera | "gimbal / handheld pan 100 %" | **No**: a virtual 3D camera |
| Lighting | three-quarter key + fill, 1.4:1, warm 3000-4000 K, background blurred | Partly: there is a sun key and DOF, but it is CG light, not a lamp set-up |
| Grade | natural, normal blacks | **No**: high saturation, crushed blacks in the grass and night shots |
| Editing | 8.1 cuts/min, 8.65 s ASL | **No**: 16.2 joins/min (18 in 66.8 s), ASL 3.52 s |
| Format | "handheld product shots" | **No**. The image-reader line I added ("narrated cartoon story short") is right. |
| Shooting plan / Gear | — | n/a: nothing to shoot |
| Per-item table rows marked "agent review" | my values | yes |

**video/packaging.md**
- 71 subtitle lines, white text, black outline, hard in: **agree** on style. The count differs: 190 caption events by frame logs.
- "line height 5.0 %": agrees roughly (cap height 2.8 % H; the box including the stroke is about 3.5 %).
- "keywords highlighted in green", "blue box", "fade in", "slide out" on single rows: **disagree**. These are OCR or background artefacts; every caption is a hard swap in white with a black stroke (L1-L5).
- "text label x52" after 37.9 s: these are subtitles. The review task listed only text_001-080 (to 37.9 s), so they could not be reclassified [open item].
- text_001-080: I set them to subtitle, except the 9 scene pictogram reads (高, 香, Y, 人, 00, in, 00, 00, 11), which I set to "scene".
- sticker_01 (37.0-40.4 s): set is_overlay = false. It is the cart wheel in the 3D scene.
- SFX on subtitle pops: [uncertain].

**video/remake.md**
- Its plan has 4 generation units plus 4 live-action shoots and treats the video as "tabletop / unboxing / product": **disagree**.
- The right route is the cartoon-3d-short pipeline (3D sets plus 2D cards, all generated or built), 19 shots.
- The "one reference image per character" step and the 5 named characters are right (from my cast).

**video/shots/01-10.md**
- Each shot page now carries my description, evidence, narrative, performance and replication prompts.
- Split suggestions are on 02 (cuts 5.983, 7.933, 13.033, 14.283, 29.0), 07 (46.9), 09 (58.617) and 10 (63.7, 65.45). The pages carry the line "This shot looks like several cuts merged" (verified in shots/02.md).
- Per-shot `made` for 01, 02, 04, 06 and 07 still reads live_action, flagged disputed.

## j. Open [uncertain] items
1. rea-video's fusion keeps shots #01, #02, #04, #06 and #07 as "live action" against the review. The tool's eval-calibrated rule cannot be overridden from review_answers.json. Every analyst and I judge all 19 shots as 3D CG sets with 2D toon cards.
2. rea-video packaging "text labels" after 37.9 s (about 52 items) are subtitles but were not in the review task list, so they were not reclassified.
3. Outline at f1290: my chin scan gives 15-18 px; L4's side edge gives 7-10 px. Either the outline varies around the head or one scan caught the shading [uncertain].
4. Shot 5's longest static run is about 5 f (L2 said 11 f; blinks at f403, f404 and f409 seen on the sheets).
5. Night faces read cream (#fde1cc) at f890: lantern light on white heads, or a hero skin tint.
6. Blue to lilac sky inside shot 6 (about f703): a different side of the sky dome, or an animated time-of-day ramp.
7. Corner darkening in shots 3-4 (0.57-0.64) and at the shot 19 wall: set lighting or a vignette.
8. Genre and instrument names for the music are inferred from spectrum numbers only. Key D minor against F major is a near tie.
9. All SFX times are heuristic (music and SFX share one stem). rea-video's 30 caption-pop SFX were not listen-checked.
10. Caption drop-shadow offset (+3 to +8 px) is not separable from the 4-7 px stroke. The stroke itself measures 4 px (L1), 5-7 px (L4) and 6-7 px (L5).
11. Face counts for crowd shots 9, 12 and 17-18 (heads 1.5-4 % W) are not countable.
12. The rea-video OCR "百福" in rea-video shot #08: not located by L4 or by me.
13. Lens focal lengths are visual estimates.

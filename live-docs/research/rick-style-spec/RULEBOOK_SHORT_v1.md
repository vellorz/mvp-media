# RULEBOOK_SHORT v1 — the condensed rulebook (2026-12-19; v1.1 Dec 20: SP5/D17 hub share re-measured on 35 Rick videos)

**Read this instead of the 724 numbered rules.** 222 short rules in 15 topics replace rules S1-S10, 1-691a and addenda 692-724. Every old number is mapped in `RULE_MAP_v1.tsv` (status LIVE / AMENDED / SUPERSEDED / RETIRED / OBSOLETE / DUPLICATE, plus the short rule that now carries it). The old texts are kept unchanged as the archive (`RULES_ARCHIVE_2026-12-19_full.md`, same folder; never delete or shrink it). Look up an old rule there only when a short rule's numbers are unclear; cite short-rule ids (e.g. CF4) from now on.

**How to use:** read all of it before a build (about 10 minutes). BUILD_ORDER (newest vN) still sets the step order and gates; this file sets WHAT each step must meet. **[C]** = critical: a failure blocks Gate 2.

**Precedence (when anything disagrees):** the owner's newest word > Rick-measured facts (rule 604: Rick overrides older owner taste) > this rulebook > the archive. Owner's Dec 19 calls are built in: no cap on parallel workers; the PC is always on (render there at 1440x2560); lamp/window light shades faces and bodies (723, replaces 714); camera full-range follow gate (724).

**New rules:** add them here as the next id in their topic (e.g. CF25), append-only, with the date and the owner's words or Rick measurement as source; also log them in the gap report. Next legacy number, if one is still wanted for cross-reference: 725.

**Critical rules (115):** ST1, ST2, ST3, ST4, ST5, ST6, ST8, ST9, ST10, ST11, ST12, ST15, ST16, VO1, VO2, VO3, VO4, VO5, VO7, CT1, CT2, CT4, CT5, CT7, CT8, CT10, AU1, AU2, AU3, AU4, AU7, AU8, AU13, PP1, PP2, IP1, IP2, IP3, IP4, CF1, CF4, CF5, CF7, CF8, CF9, CF10, CF12, CF13, CF14, CF21, CF22, BM1, BM2, BM8, BM9, BM10, BM12, BM18, BM19, BM20, LC1, LC5, LC6, LC11, CJ1, CJ2, CJ3, CJ9, CJ10, CJ11, CJ15, CJ19, SP1, SP3, SP5, SP13, SP14, SP15, SP16, SP17, SP18, RP1, RP4, RP5, RP6, RP8, RP9, RP10, RP11, QA1, QA2, QA3, QA4, QA5, QA6, QA7, QA8, QA9, QA10, QA11, QA12, QA13, QA14, QA15, QA16, QA17, QA19, QA20, QA21, PD1, PD4, PD5, PD6, PD9, PD10

---

## Story & script

- **ST1** **[C]** Story gate first. Before scripting, write a 6-line story card (protagonist role + goal, the strange act, the doubter, the mechanism/reveal, the payoff poster scene, 3 search phrases for the *act*, not the place). Then search: Tier 1 is cloud web search; Tier 2 (binding) runs on the PC: yt-dlp `ytsearch30:<phrase> shorts` plus a logged-in browser search of TikTok, Instagram, Facebook and Pinterest, and Rick's titles and competitors' titles. That is 3 phrases × 5 platforms = 15 rows in `STORY_GATE/<story>.md` ("none found" counts). The PASS must be dated before SCRIPT_GATE. (src 692, STORYGATE)
- **ST2** **[C]** Reject the story if a short of 90 s or less on any of the 5 platforms has the same protagonist type, the same act and the same reveal, or if Rick told it in any similar way. Long-form or text-only coverage is ADJACENT: allowed only with a new angle written on the card. If the PC is off, the story stays CANDIDATE: script on paper, no VO. Never loosen "similar". (src 692, STORYGATE)
- **ST3** **[C]** Check `USED_STORIES.md` and `REJECTED.md` first. Log every finished story there (title, hook act, date) and every rejected one. (src 693)
- **ST4** **[C]** Before any VO, `SCRIPT_GATE.md` must pass, dated: template A-D named (SCRIPT_WRITING_RECIPES.md) and checked against its beat list; narrator mode named (third-person past by default, second-person experiencer, or zero-hero explainer); "You see," slot; ending type; every row ST5-ST11 plus humour rows H1-H12. Any FAIL = rewrite. (src 323, 451, 456, 458, 694, HUMOUR)
- **ST5** **[C]** Structure: the hook is a strange concrete act in sentence 1 from t=0 (0-3 s, 9-21 words). It is one run-on picture sentence: no greeting, no "did you know", no date-first or place-first opener, no year or place list. Then 2-3 escalations, the turn at 70-75 %, the reveal at 70-90 %, and the payoff on the last word with nothing after it. No CTA and no "[place], on your wall" tag. (src 173, 174, 177, 325, 694 H4/H8, HUMOUR)
- **ST6** **[C]** Doubter (required in Template A only): one quoted, character-voiced joke line of 6-12 words, target 8-15 s (4-19 s accepted; a miss is flagged yellow to the owner). The line returns once as a callback inside an escalation. (src 325, 450, 694 H2/H9)
- **ST7** "You see," goes in Slot A (3.7-14.3 % of words), in Slot B (64.4-86.6 %, with a 250-370 ms breath before it) or is omitted. The mechanism stays withheld until the reveal. (src 452, 694 H10)
- **ST8** **[C]** Text shape: 160-245 words; 13-18 sentences; median sentence 11-16 words; at least 2 lines of 6 words or fewer and none over 32; FK grade 3.5-6.0; at least 25 % of sentences open with a hinge word (and/so/but/then/"The next morning"). Lay the beats at 3.75 words/s. (src 325, 455, HUMOUR)
- **ST9** **[C]** Facts: use roles, not names ("a young priest"); speak each real name at most once. Use 1-4 spoken concrete numbers (aim 3), never a list of statistics. Every fact needs two sources; leave disputed figures out. Jokes sit on top of facts, never replace them. Put dates inside the story. (src 174, 175, 176, 337, 455, 456, 694 H7)
- **ST10** **[C]** Humour: 4-6 joke beats per 225 words, none more than 15 s apart. Tag each beat (quote / literal consequence / escalation absurdity / visual gag). Use the rule of three at most once (two normal, third absurd). State consequences flatly. Every joke must be drawable by the card rig (a prop, face or contact). No 4+ word overlap with Rick transcripts and no copied meme lines. (src 694 H1/H3/H5/H6, HUMOUR)
- **ST11** **[C]** Fit the script to the voice: an over-length script is cut in words, never fixed with faster VO. (src 694 H11, 338)
- **ST12** **[C]** Before building, write a beat table mapping every VO phrase to its on-screen picture. Every gag gets a row with its spoken anchor word and direction: slow before, fast during, react after. Show abstract lines with an in-world sign or prop, an insert, a reaction or a POV, never diagrams or maps. (src 566, 694 H12, 135)
- **ST13** Every shot shows what its line says and has a purpose the viewer gets in 1 s. If you can't say it in one line, cut or redesign the shot. No filler shots. Beats under 1.5 s must still read. (src 105, 133)
- **ST14** A place must read in one second: add unmistakable cues until a viewer can name it at a glance. (src 104)
- **ST15** **[C]** A new scene needs new action in the narration (a verb, object, place or character); otherwise extend the shot or move the camera. There is no scene-count or mean-length target, and the cut list names the word that earns each cut. Scene length follows the narration: picture never outpaces the VO, and each visual beat lasts as long as its words. (src 520, 525, 533)
- **ST16** **[C]** Every join and key visual change lands on the VO word that names it, using real word timings: cuts -3..+4 f, verbs per 613. (src 500)
- **ST17** A character whose line is quoted is on screen lip-syncing for the whole line, with no cut before the line ends. (src 521)
- **ST18** Year/era beats hold ≥ 2.5 s, with the date legible for ≥ 1.5 s and mounted on a 3D object, never floating. (src 534)

## Voice

- **VO1** **[C]** Narrator: ElevenLabs "MVP Narrator (Rick-style)", voice id `Aq10mIsYczmkxnkgtcvX`, on `eleven_v4`. Tag `[energetic, playful storytelling]`, never `[warm, intrigued]`, `[cozy]` or `[soft]`. Drew is retired. (src S3, 690)
- **VO2** **[C]** Run every take through `rickvo.sh`: silences capped at 0.14 s, EQ, compression 4:1, -14 LUFS, asetrate 0.94. This gives a voiced-frame level std of 2.5-3.8 dB, with the pitch range unchanged. (src 690, 598)
- **VO3** **[C]** Measure the raw take right after recording, from word times, before any scene work, and write `VO_PACE.txt`. Pace must be 3.35-4.08 w/s (target 3.55-3.75). If it fails, shorten the script and re-record; don't shrink pauses. (src 179, 324, 338, 453)
- **VO4** **[C]** Final VO: no gap over 600 ms and ≤ 4 silences ≥ 250 ms (`gaps.py`). Tighten pauses first. Only then may you time-stretch, and only by 1.0-1.08. Never speed up past that and never uniform-speed a VO. (src 92, 179, 324, 453, 597, S3)
- **VO5** **[C]** Never cut voice. Pause cuts remove only silence (≤ -45 dBFS) or breath, never sibilants, with 20 ms minimum silence and 10 ms guards/crossfades, so voiced seconds stay unchanged. (src 92, 339)
- **VO6** Pitch: p5-p95 span ≥ 15 st (target 18-23), checked with parselmouth at both 60-500 and 65-450 Hz bounds; otherwise re-record. (src 454)
- **VO7** **[C]** When a VO changes (re-record or retime), warp every keyframe, caption, SFX and cut through an old-to-new word-time map (`salwarp.py`) and re-run all checks. (src 171, 92)

## Captions & on-screen text

- **CT1** **[C]** Captions are made with `captions_rick.py`: Poppins Bold white, black stroke 0.0072 W, no halo, box or shadow, x-height 0.0205 H, centre y 0.703 H. One word per card, or two only when together they are ≤ 7 characters. (src 567, 9/186(R), 314)
- **CT2** **[C]** Caption timing is measured on-frame, not estimated. A card appears on its word or 0-1 f before, never later than +2 f. Use hard swaps with no gaps. Rate 2.7-3.1 cards/s, dwell median ~10 f, mean 0.32-0.35 s, P90 ≤ 0.57 s; single-word cards may be as short as 3 f. (src 9/186(R), 241(5), 282(5), 314)
- **CT3** Captions use the script's punctuation: a hyphenated compound is one token, quotes keep their quote marks, scripted "!" is kept, and there is no capital after a comma break. (src 212)
- **CT4** **[C]** Captions clear faces by staging. Any face meeting the centre column (0.37-0.63 W) ends above 0.665 H (`facebox.py`). Move the baseline only as a last resort; the FACECUT list must be empty. (src 344)
- **CT5** **[C]** No floating 2D graphics (titles, arrows, maps, diagrams, date cards, overlay numbers); the only exception is a device HUD in a POV shot. Facts and numbers live on lit 3D world objects: signs, certificates, boards, labels, animated props. (src 189, 403, 656)
- **CT6** Readable world text appears on 10-20 % of frames where narration needs it: cap height ≥ 24 px at 1080, textures ≥ 2K, world type in serif/stencil/mono/cursive/chalk classes. One hero sign changes state. A number-heavy video gets one scale-breaking physical data prop. (src 403, 424, 656)
- **CT7** **[C]** Every numeral, year, sign or tag is fully in frame, ≥ 3 % frame height, for ≥ 30 frames and for the whole line it illustrates (propcheck DWELL=0). Hero text (headlines, totals, slogans) is shown whole for ≥ 12 f at least once. Poster, newspaper and document inserts stay fully visible for ≥ 1.0 s, not counting dissolves. Signs that repeat the narration are fully in frame while their line is spoken. (src 37, 78, 197, 444)
- **CT8** **[C]** Lettering is fully in or fully out of frame, including on the first, middle and last frame of its shot. Run `signprobe.py` on every frame: lettering > 2 % H that crosses a frame edge during a move gets reframed or becomes a pictogram. Shop signs default to pictograms. (src 197, 206, 347)
- **CT9** Nothing crosses sign lettering in camera view: no bands, beams, awnings, posts, props, doors, windows or frames. Draw the board in front, or cut the band. Hanging signs have both cords meeting one hook on a visible bracket. (src 63, 84)
- **CT10** **[C]** Text stays inside its prop's border (fit long words by measured width) and is centred: margins ≥ 8 % of the box on each side, opposite-side imbalance ≤ 8 % (text_margin check). (src 24, 197, 442)
- **CT11** Hero text sits outside 66-73 % H, the caption band, whenever it is on screen (`regionprobe.py`). (src 196)
- **CT12** Ledger and notebook writing sits on ruled lines, with totals in their own band; `ledgercheck.py` reports 0 glyph-rule crossings. (src 273)

## Audio

- **AU1** **[C]** Final mix: -14 LUFS, LRA ≤ 3.2 LU, true peak -1.9 to -2.2 dBTP. Voice is 17.4-21.4 dB over the bed (aim ~20, stem probe). No character-noise spikes. (src 8, 188, 8/188(R), 248(5), 508, 546, 571)
- **AU2** **[C]** Bed shape: 50-67 % of energy below 250 Hz and 1-2 % above 4 kHz. The bed swings with the story within 8-14.5 dB and is never silent except at the one allowed stop. The pre-twist dip is a written beat: a 200-370 ms pause with ramps ≥ 150 ms; a 3-7 dB rise in pauses is OK. No pumping, no sidechain, and never dip the bed for an SFX. The mid-speech pause pocket (8-12 dB under VO p75) is printed for info only. (src 342, 396a, 460, 508, 571, S5)
- **AU3** **[C]** Music source: ElevenLabs `eleven_music_v2_5` (full Elevenlabs_MCP connector), Rick recipe: minor key, 110-125 BPM prompt, pizzicato/upright bass/marimba family, with instruments coloured to the story's era/place. Make 2 takes per cue and keep takes that are minor in ≥ 2/3 windows (`keyest.py`). Fallback is CC0 FreePD. No chart songs; the owner does nothing music-related. Acceptance band: 86-138 BPM, plucked. (src 702, 396b, 188, S5; D5)
- **AU4** **[C]** Under narration the bed has no readable steady beat: thin eighth-note percussion, bass share at 40-120 Hz between -13 and -18 dB, `period.py` ≤ 0.05, `low.py` kick ≤ 0.10. (src 628, 188)
- **AU5** Cue plan: 4-5 music cues per video, each a 4-bar loop of 3-4 chords with its own key, tempo and instruments. Never one 3-chord loop for the whole video (`harm.py`), and at least one swap per video. Swap cues instantly on major tone/time cuts. Allowed at most: 1 crossfade, and 1 stop (≤ 2.7 s, only on a physical shock beat); use 1-3 stingers. `keyseg.py` tempo-steady share ≤ 0.65. (src 588, 590, 591, 622)
- **AU6** If the owner rejects a bed, offer ≥ 2 Rick-style options (per AU3) under the real VO; the owner picks before the final mix. (src 328)
- **AU7** **[C]** Source SFX from ElevenLabs Sound Effects v3: 4 takes per object, 1.2 s, influence 0.7. Prep each take (mono, low-pass, trim, cap at 1 s) and pick the take nearest the Rick class median. CC0 is the backup; log every licence. (src 703, 496)
- **AU8** **[C]** SFX mixer: peak each SFX 6 dB under the VO p99.9 peak, pan it, add a 6 ms Haas copy at ×0.3, then auto-trim to ≥ 8.5 dB under VO. Check: 4th-order low-pass at ~6 kHz, no pure tones > 2 kHz, no screech, and each event's 400 ms loudness ≥ 8 LU under VO. `SFX_WORST` must PASS. Listen once. (src 192, 704, 705, 342)
- **AU9** Every sounding on-screen action gets a non-synth SFX, plus ambience. Explosions are 3-4 layers (cause, body, sub, tail) with a 1.1-1.8 s tail. (src 496, 508, 546)
- **AU10** Density: ~4-5.5 nameable contact SFX per 10 s, each on a picture event and ~85 % on the key word (`sfxthin.py`). Full-mix strong onsets: 6.5-8 per 10 s. A whoosh on a join only when something moves through it. (src 586, 571, 508; D2)
- **AU11** SFX sync: peaks land -130 to +150 ms around their event; whooshes lead peak camera speed by 20-180 ms; dissolve pops at +15-200 ms; impacts 0-2 f after contact. (src 394)
- **AU12** Continuous location ambience runs under the music in every scene. It switches in ~20 ms at location cuts, sits ~10 dB under the bed RMS, and never masks the VO. (src 587)
- **AU13** **[C]** The VO starts at 0.00-0.10 s, with an SFX transient within 60 ms (2 f) of frames 0-2 (spectral-flux z ≥ 10). (src 457)

## Poster payoff

- **PP1** **[C]** The poster is an in-world object inside the payoff scene, with a reason to look at it. It is shown whole (border and bottom text) at ≥ 35 % of frame height and held ≥ 4 s while the last VO line plays over it. The video ends 0.3-0.9 s after the last word. No CTA. (src 178, 546, 458; D1)
- **PP2** **[C]** Whenever the poster is shown, it is shown whole: no crop-zooms (use magnifier circles for details), never hidden or cropped. (src S2, 405)
- **PP3** The ending is either a burst of short shots or one long reveal take of 6.8-10.9 s; name the type in SCRIPT_GATE. The framed wall poster stays as the MVP brand insertion. (src 233(5), 458)
- **PP4** Payoff brightness comes from the set (bright frame, lit bulbs, warm light): final frames p98 ≥ 0.98 outside the poster quad. Poster mean luma ≥ the rest-of-frame mean at the end. (src 292, 320)
- **PP5** The poster close-up gets its own grade with no highlight stretch: < 2 % of poster pixels clipped at 250+, greyscale similarity to the shop file ≥ 0.9, paste gain ≤ 1.25, poster p98 ≤ 0.95, gilt ring ≤ 0.9. (src 200, 320)
- **PP6** Place 1-2 persistent props or signs per act that link the setup to the payoff, and name them in the shot list. (src 405)
- **PP7** The payoff audio has the voice ~20 dB over the bed, with recorded layered foley (per AU1/AU9). (src 546)

## Legal & IP

- **IP1** **[C]** No official logos, uniforms, real people or implied endorsement. Trend names and hashtags are allowed in post text. (src S8)
- **IP2** **[C]** Never publish Rick reference frames, videos or transcripts. (src S10)
- **IP3** **[C]** Characters, outfits, faces, bodies and motion are copied from Rick; the story, script, shot list, names and lines stay ours. (src 558)
- **IP4** **[C]** Assets are CC0/public domain or self-modelled only, never CC-BY or attribution-required (CC-BY models are look reference only); log every licence. Free sources: Poly Haven, Kenney, Quaternius, KayKit, Tiny Treats, Poly Pizza, Khronos, ambientCG, ShareTextures, Smithsonian 3D. (src 514, 517)

## Posting

- **PO1** Post text is only an SEO title, a keyword description, tags and hashtags (buyer tags only); no story-style captions. Facebook keeps the Etsy link. (src S6)
- **PO2** Pinterest: up to 10 tagged topics per pin. Scheduling clicks on Pinterest or YouTube need the owner's own words. (src S7)

## Characters & faces

Units: HW = head width, D = head diameter, W = frame width, f = frame at 30 fps.

- **CF1** **[C]** Every on-screen person is a traced Rick character (head, face, hair, facial hair, glasses, outfit, build, limb motion). Copy them as exactly as you can. Story, script, shot list and names stay ours. Never copy his footage, lines or music. cast.json roles carry "rick" and "rick_src". Any look Rick's characters have is allowed once traced. Invented-only designs and the old look menus stay out. (src S9, 547, 555)
- **CF2** Cast from the 19 traced Rick ids first. Every build takes faces, hair, hats and props from the library. Add a missing item first: trace it with handtrace.py from >=2 Rick frames on a 330 sheet, sample its colours, log rick_src and add it to both json files. Vary only along Rick's axes. (src 548, 334)
- **CF3** Trace every uniform, hat and accessory from a Rick FRONT frame of the same role. Build roles Rick never shows from G70 parts and label them "inferred". Use no random colours and no post recolouring. Use period garment classes (tunic_flare, skirt_flare, robe_ankle, robe_floor, dress_long, cape) only where Rick uses them; everyday torsos are the bean. (src 22, 621, 671)
- **CF4** **[C]** A character is one flat 2D camera-facing card placed at true world coordinates in the 3D scene, so it is occluded, reflected and lit like the rest. Never a 2D overlay, never PBR, 3D rims or mesh yaw. Keep >= 0.4 m wall clearance over the whole billboard sweep. Give proportions in HW units. (src 481, P1, 489)
- **CF5** **[C]** Turns are drawn on the card (715/716):
  - The outfit slides with cylinder foreshortening; card width = 0.62 + 0.38·|cos yaw|.
  - The face swaps in 1 frame between angle bands <22, 22-55, 55-110 and >110 deg, with a front frame between L and R.
  - Small re-angles slide the features over 8-12 f on ones while the expression holds.
  - Make >= 1 angle change per 10 s, and pair each turn with a body move.
  - Turn to the back: blink + 2 f dip, then snap. The hat does not turn.
  
  (src 715/716, 353a, 576, 616)
- **CF6** 3/4 views take about half of screen time: 3/4 body, head front, outfit traced per view.
  - Outfit details: centre line at u .28/.72; details move, never squash; far pockets vanish; belts stay straight; dark back-side band ~27 %.
  - The active arm's root is on the facing side. The far arm stays hidden unless raised.
  - Put the gate sheet (front + 3/4) beside Rick.
  - In shots with 2+ characters, >= half are turned, with mouth_side matching. Mouths sit off-centre toward the lean/look side.
  
  (src 605, 673, 674, 333, 333a)
- **CF7** **[C]** Everyday torsos are Rick's bean v3 (no box bodies):
  - width/HW: short .64, regular .72, round .89, kid .60
  - height/width ~1.43; sides rise from .80 W; widest at .68 of height; round bottom (BEAN16V=3)
  - measured on the RENDERED rig: torso chin-to-bottom .90-.96 HW; legs ~.05 HW tubes, 1.1-1.2 HW long; standing foot oval .19-.20 HW (FOOT16=1)
  - idle mittens sit at the bottom corners
  
  Check every new cast member on a turnaround still. (src 691, 691a, 674, 160)
- **CF8** **[C]** Limbs and hands:
  - Arms and legs are one smooth dark hose stroke 0.055-0.065 HW, with no fixed elbow (ARM3+ARM3_ARC). Use equal widths for all characters at the same scale.
  - Hands are fingerless dark mittens 0.09-0.12 HW. Fingers appear only when gripping or presenting a prop, never as an empty splayed claw.
  - Limb sheet at a 200 px head: limbs 11-13 px, mittens 18-24 px.
  - The mitten goes over the object edge (the object goes over the hand only for wide flat sheets). Held objects are rigid.
  
  (src C-hands, C-arms, 505, 607, 524)
- **CF9** **[C]** Ink:
  - One character outline 0.05-0.065 HW in warm dark brown ~(36,25,30), never violet or magenta; check with the ink sampler.
  - The line material is unlit emissive, so light, shot tint and saturation never touch ink pixels. Post ink keys are only a patch on raw frames.
  - Outlines are never pixelated or doubled: grow the ink ring from a hard matte eroded 2 px.
  
  (src 603, 308, 341, 498)
- **CF10** **[C]** No white, pale or cream outline, rim or halo on characters. The 3 px band outside the ink is never > 8 % luma lighter than the adjacent background. (src 479)
- **CF11** Faces read near-white: fill (253,244,243) ±8 on the lit side, L 95-98, never grey or beige. Features are ink-dark. Indoor card emission <= 0.35. Hair uses Rick's colour plus a highlight, and dark clothes keep their colour. Scene-light shading follows LC1. (src 562, 603)
- **CF12** **[C]** Heads use the v4 traced template (H/W 0.965, no nose). face2 builds the face cards from the traced library, with both brows always visible. face2/qa.py and the audit must show 0 faults at F/L2/R2 before render. Drawing specs: eye line 0.47-0.48 W above the chin; strokes ~0.041 W; side looks slide the feature group 0.09/0.125 W. (src 549, 636, 633)
- **CF13** **[C]** Faces and backs of heads:
  - Every on-screen person, background included, has a full face (eyes, brows, mouth).
  - Every visible head shows exactly one face every frame (check_faces.py prints CHECK_FACES PASS).
  - Use back-of-head cards, drawn from behind, only on back or 3/4-back torsos; front bodies always show a face (backhead.py BACKHEAD_GATE PASS).
  - A haired head from behind shows hair colour (crop ~45 %, rounded nape, gloss arc, no edge ink). Bald or hatted heads show a plain disc.
  
  (src 127, 168, 606, 617)
- **CF14** **[C]** occprobe.py (MIN 0.08) must report nothing: no face is covered > 8 % by any object, prop, arm or character. Move the set dressing or remove the extra; don't make faces dodge it. (src 204)
- **CF15** Clean faces:
  - No stray lines, no hair-parting strokes, no brows drawn on hair.
  - One mouth per face: no dark costume blob (knot, collar, button, beard) near the mouth or chin.
  - Long hair runs continuously from crown to behind the shoulders, never a lump under the chin.
  - Facial hair comes only from the Rick trace. The moustache sits above the mouth, follows the face angle (±25 deg) and never covers the mouth; shrink or drop it when there is no room.
  - (Also: never two ground/paving layers at the same height.)
  
  (src 21, 41, 93, 161, 550)
- **CF16** Hats:
  - Every hat is a 3D mesh from the C16 hat library, seated 0.22-0.36 D under the head top. The peak or band ends above the brow line, so both brows stay visible.
  - Hats tilt ~15 deg with depth.
  - Freestyle ink ~0.026 D, set up with hatink_layer.setup() on a hats-only layer.
  - Build folded parts with volume. Each hat part gets its own action copy, and head-covering items are head-locked.
  - Build new hat types beside a Rick crop.
  
  (src 1, 672, 672n, 333, 333a)
- **CF17** Distinct cast:
  - No two on-screen characters share head shape, hair, colours and build (or a Rick id) in one scene, and no two featured characters share hair + facial hair + hat. Mix heights, widths and silhouettes, and never repeat a stance.
  - Extras (D7): same-role extras may share outfit and body. Near (readable) extras get different face cards and accessories, neighbours never share a face, and age, build and hair vary. Far crowds may be identical.
  
  (src 545, 333a, 524, 129, 713)
- **CF18** Face counts:
  - Each featured character has a library of 30+ faces.
  - Per video: >= 14 distinct faces, >= 4 per featured character, with fear/doubter/reveal face families.
  - The main character shows 6-12 faces, mixed ~40 % happy, 20 % neutral, 18 % sad, 9 % angry, 9 % shock. About 1 change in 5 is a 3-8 f flash.
  
  (src 502, 332, 602)
- **CF19** Expressions:
  - Changes are motivated by the line or action and stay in sync; a face swap never changes the audio.
  - Swaps: ~70 % hidden under a blink, ~20 % a drawn morph over 5-10 f, ~10 % a pop on a stressed word.
  - A face may hold 1-2.5 s (1-2 holds per video up to ~4.5 s), but no drawing goes > 2 s without a blink or drift (0.1-0.65 px/f). No sibling flicks.
  - The resting face is deadpan_tick.
  
  (src 131, 574, 577, 633, 636)
- **CF20** Blinks are irregular and clustered: ~0.95 lid closures/s, ~1 in 4 a double, closed 1-3 f, with half-lid frames on close-ups. Use faces_rick.blink_plan/facemotion. (src 573, 636)
- **CF21** **[C]** Mouths:
  - Mouths move only on spoken lines and reported-speech verbs, opening ~2 f after the first word.
  - Never on narration, asides or "and says" tags. Listeners keep their mouths shut.
  - Key mouths on ones/twos with 4-6 drawings, no A-B-A-B, peaks every 4-6 f. Eyes and brows stay still while talking.
  
  (src 635, 575)
- **CF22** **[C]** DOF and motion blur never blur featured faces. Character rigs carry no object motion blur, and face crops stay crisp. (src 578)
- **CF23** The biggest head per frame is p50 ~0.22 W and p75 ~0.29 W. About 25 % of shots are face close-ups or MCUs. (src 406)
- **CF24** Head FX: pale-blue sweat drop with ink and highlight; ~8 ink startle strands; rage as a salmon ramp over 6 f with steam; blush ovals; sleep Zs every 7 f. Animals get the same ink detail and features as people (eyes, texture, shading), never flat blobs. (src 631, 132)

## Body & motion

- **BM1** **[C]** Characters hold still between actions; only face, blinks and talk move.
  - lib.alive is off; no idle fidget or noise drift.
  - charmotion.py: still >= 15 %, slow <= 46 %, big >= 8 %.
  - Keep >= 1.5 character/prop/FX events per second overall and >= 1 per 2 s per shot (face changes count).
  - Every turn or gesture needs an in-scene reason, or cut it.
  
  (src 608, 313, 700)
- **BM2** **[C]** Key all limb, head and torso animation on ones at 30 fps with Bezier curves. No 2s, except flagged POP_GAG_2S (<= 2 per 60 s, <= 12 f each). Still holds between actions are fine. (src 470)
- **BM3** Combo library:
  - Featured turns, gestures and leans come from named combos (lib.combo), placed as beat anchors and chained into the following strokes.
  - Skip the retraction when beats are < 15 f apart.
  - No gesture silhouette repeats within 3.0 s; alternate the dominant side.
  - Build a missing move from >= 2 Rick frames (or label it INFERRED), preview it (366b), add it to the library and self-check it frame by frame.
  - When motion looks wrong, check the authored pose before tuning curves.
  
  (src 362, 366, 462, 700)
- **BM4** Arms change through drawn poses, not shoulder rotation > 30 deg.
  - Per video: >= 12 arm actions using >= 7 poses; the same pose <= 3 times per character.
  - Dialogue 0-1.5 key arm poses/s with long holds; action 1.5-3.0/s.
  - Faces carry dialogue, so arms mostly rest.
  
  (src 354a, 506)
- **BM5** Gestures rise on ones within ±3 f of their meaning word: 3 f (energetic) or 5-6 f (calm).
  - One arm moves in ~75 % of gestures.
  - Hold the end pose and return in 2-3 f at the next phrase; no auto-return.
  - Settles <= 1 in 8. Hands rest at hip/chest between meaning beats.
  
  (src 361, 623, 581)
- **BM6** Talkers and listeners:
  - Talkers: 2-4 distinct arm poses per 5 s, mostly asymmetric, still between poses.
  - Listeners: 1-2 poses per 5 s, holds 2.5-5 s, 75-85 % symmetric.
  - Each character has one anchor rest pose (sides, belly clasp, desk/lap rest), returned to 1-3 times per 8-12 s scene. No akimbo and no bowed-out elbow as the default; arms hang loose.
  - Talking/idle hands stay at hip or higher (probe4 HAND_LOW = 0).
  
  (src 529, 530, 531, 544, 580)
- **BM7** Head and torso:
  - Head tilts of 5-8 deg (median ~5) are the most common head change; pair them with talk, laugh, point or reach.
  - A head turn/tilt and its torso lean start on the same frame (lib.combo), and the paired arm move starts within 3 f of the head.
  - No keyed lean on talk or shout. Leans of 10-30 deg, drawn in 2-3 f, are only for reach/laugh/run accents. A quick laugh accent goes 4-5 f in to 20-25 deg, holds 2-3 f and takes 4-5 f back.
  
  (src 356, 357, 360, 254(5), 359, 632)
- **BM8** **[C]** Arms are an ARM3+ARM3_ARC fixed-length hose curve that never stretches or kinks.
  - Arm length 0.26-0.36 × body height.
  - Point/wave/reach 0.90-1.05× relaxed length, never > 1.10× (probe4 worst_len).
  - Sell reach with lean, step or bend.
  - Working arms bow outward, never with an inward elbow. Roots follow the measured root map.
  
  (src 497, 504, 551, 583)
- **BM9** **[C]** Standing legs are straight: sagitta <= 2 % of leg length, feet splay <= 0.10 HW (legcheck blocks render).
  - Legs stay planted while the upper body moves; only walk, sit or a step shift moves them.
  - Legs bend only along the travel direction.
  - Landing dip 1-3 px (2 f knee dip). Hips may bob ±1-2 px.
  
  (src 473, 358, 464)
- **BM10** **[C]** Travel:
  - A root moving > 0.15 HW within a shot runs a walk/jog/sprint, stride-locked within 15 %; rigcheck SLIDE blocks render (explain any deliberate glide).
  - The walk faces the path direction on every frame (walk_far checks the sign); no backwards walking.
  - Walk swing keys only free arms, never a working arm. Side/3/4 walkers keep the far arm behind the torso.
  - People pulling apart step with planted feet.
  
  (src 102, 373, 540, 217, 620, 522)
- **BM11** Fast and secondary motion:
  - Anticipation 4-6 f, action 1-2 f, overshoot 0.2-0.3, settle 6-10 f.
  - On fast sweeps the forearm/prop trails the shoulder by 1-3 f. Stopped props get a damped wobble (~7 f decay).
  - Reactions chain +3..+9 f.
  - Hats pivot 1.1-1.4 D wide with drag follow-through (omega 1.2, zeta 0.8), ~+8 deg world tilt.
  - Limb smears: 2-3 f (max 4), only above a 25 px/f sweep, with an optional 3 f impact ring. At most 1 per video, default none (D12).
  
  (src 721, 464, 620, 465)
- **BM12** **[C]** When the VO names a physical verb, its on-screen subject performs it (props in hand), with the key pose -0.3..+0.7 s of the word.
  - Use one of Rick's modes: M1 snap+hold, M2 phrased hit/reach, M3 travel, M4 camera/FX staged.
  - Build a VO-action table with VERB and MODE columns; >= 90 % acted.
  - Never act abstract verbs.
  
  (src 535, 609, 612)
- **BM13** Timing from verb onset (probe within ±3 f):
  - shot change -0.3..+0.1 s; snaps -0.1..0; contact 0..+0.4 s; impacts 0..+0.1 s; faces ~+0.1 s; end pose on the end-state word
  - point/throw/offer land 2-4 f before their word; take/press land on the object noun +0..+9 f
  - the face leads 1-2 f; tool verbs: 2 strokes, then hold
  
  (src 613, 627)
- **BM14** Rick body recipes:
  - Lower through bent knees with lowered hips (lean 20-26 deg), never stiff stick legs.
  - Push with straight arms at 35-45 deg; rigid falls ~0.3 s; startle hop 0.1-0.2 s; straight-arm point.
  - Pose library: crouch, lunge, sneak, wide, squat, kneel, sit, lie, torso lean up to 75 deg, arms hang plumb.
  - Show each new pose beside a Rick frame first and label it INFERRED.
  
  (src 33, 614, 610)
- **BM15** Sitting:
  - Sit: face cue 1 f before, drop 2-3 f, lean back 15-40 deg, settle 1-2 f, hold. Stand: 3-4 f startled, ~6 f calm. The head keeps ~½ of the body lean.
  - Seated pose: thighs level, shins down, soles on the floor, back on the chair back.
  - Front-on: lap, shins and feet sit in front of the seat (kids' feet dangle), hips at seat top.
  - The body stays behind or beside furniture, with only forearms over the top. The chair back stays behind the torso and below the head.
  - Show a pose sheet before re-rendering a new seated pose.
  
  (src 618, 40, 48, 68)
- **BM16** Startles and cheers:
  - Startle: the face swaps 1-2 f before the body, one in-between, lands on the word ±1 f, then freezes. Add a sweat drop; on big startles the hat flies off spinning. Groups stagger 3-4 f.
  - Cheer/laugh: the face leads 3-6 f, 2 f dip, arms rise with one in-between, end pose ~2 f before the payoff word, held with a small bounce every 3-4 f.
  
  (src 624, 625)
- **BM17** Tool hits and effort verbs:
  - Tool hit: raise 4-5 f, wind-up hold >= 6 f with wobble, ONE swing frame, contact on the verb with FX on the same frame, hold >= 5 f, then deadpan.
  - Push/pull/drag/rip/climb are never cycled. Cut or ~6 f dissolve onto the strained end pose (push 30-45 deg, pull 15-30 deg) and hold. Sell the strain with camera, FX and face.
  
  (src 619, 626)
- **BM18** **[C]** Tools and work contact (check on the 374 sheet, >= 3 frames per stroke):
  - Tools touch their target every frame (shovel in soil, jack under beam, brush on surface) and point at it, with the worker facing it. No tool part crosses a body.
  - Grip by the handle, working end outward. Hold lenses between eye and target.
  - Tools move as they work: saw strokes, hands on grips with 0 px gap, bodies rock, partners in opposite phase.
  - Strikes make contact within 2 f of the sound. Impact marks land exactly on the struck object.
  - Hands doing a job are in view and touch the material, and the result shows (paint, mark).
  - Writing: tip on paper within 2 mm with small strokes (verify in Blender). Chalk/pen reveals one letter at a time under the tool.
  - Instruments are played: strumming hand over the sound hole with quick small strokes, fretting hand on the neck.
  
  (src 15, 23, 29, 65, 155, 166, 167, 202, 374, 374f, 447)
- **BM19** **[C]** Holding and handing over:
  - Two-handed objects sit in both hands, keyed to the mitten tips every frame (each hand centre within 0.02 m of its grip, solved from shoulder and arm length). Mittens go over the edges, and the object moves with the pull. No hovering hands.
  - Prop trades are a baton relay: A retracts, >= 2 f clearance, then B reaches. Run limbcheck_v2 before packing.
  - Build undocumented actions the way real people do them: size the prop to the characters first, close carrying hands on the load, show weight, angle held props out of the fist, and name the contacts.
  
  (src 497, 271, 468, 441)
- **BM20** **[C]** Script only contact the card rig can sell: the prop is parented to the mitten or within reach, and narrated props stay visible the whole beat.
  - Show contact via a tight insert (25-45 f), then a 6-16 f move out to the actor, or have it already done at the cut.
  - Hands in shot only for throws, grabs and pronoun presses.
  
  (src 346, 629)
- **BM21** Bodies in the world:
  - Soles sit exactly on the surface; meeting surfaces are level or visibly stepped. On stairs every foot rests on a real tread every frame.
  - Animals touch the ground every frame; check each contact point per shot. A character sunk in mud, water or snow shows the material ring.
  - No body crosses floors, porches, ceilings or beams. Keep >= 5 cm head clearance under raised floors. Lower-street people are fully visible or fully hidden.
  - Cards never cut into walls (>= 0.4 m over the billboard sweep); check stills at walls, tables and counters.
  - People stay clear of convoy vehicles: the crew zone ends >= 1 m before the next stern.
  
  (src 60, 103, 118, 80, 88, 53, 98)
- **BM22** Gags show cause and effect in frame; props never appear or fall from mid-air or through floors. Effects (glow, beam, highlight) arrive on the same frame as their object. Nobody pops in: enter from a doorway, from behind a set piece or from the frame edge. (src 100, 156, 165)
- **BM23** Crowds look alive:
  - Groups of 2-4, couples, kids, walkers both ways at mixed speeds, spread wide. Festival streets get stalls on both sides and garlands.
  - Run crowdopt.py: no face covered > 15 % by a nearer face (occprobe's 8 % in CF14 still binds), no face in the caption band, extras >= 0.85 m apart.
  
  (src 115, 214)
- **BM24** Comic colour or rubber-limb gags:
  - At most 2 per video, 2-4 s each, never in a speaking shot.
  - Each is a named FX card drawn into the card or lights, never made by the grade, and previewed beside its Rick frame.
  - Stretched limbs never read wacky-long, and everything returns to normal afterwards.
  
  (src 430)

## Light & colour

- **LC1** **[C]** Every motivated light (sun, window, lamp, fire) shades the face AND body cards of each character it reaches, from its real screen direction (D16).
  - Cartoon-flat: 2-3 tone bands, soft terminator 8-15 % HW, no distance falloff, no specular.
  - shade/lit 0.55-0.80, so eyes and mouth stay legible.
  - The shade swaps on the same frame as a face-view swap and follows the light as the character passes it.
  - lightonchar check: face gradient within 45 deg of the key, cast shadow within 30 deg.
  
  (src 723, 720)
- **LC2** Cards use lit materials (roughness ~0.85+) under real point/area lights. Luminance and tint change smoothly with lamp distance; no sprite swap. Bodies take light as rounded form (bent normals). Torso shading changes L only, so dark clothes keep their colour: lit edge +8..+12 % L, soft core shadow on the shade side, no tinted rim. (src 495, 720, 670)
- **LC3** Check skin on the rendered, graded frame (Standard + Medium High Contrast, after bloom); misses block render.
  - Face disc (253,244,243) ±8 on the lit side; G/R and B/R ~0.96.
  - Grade saturation gain <= 1.0 on skin; graded face medians within 0.04 of raw.
  
  (src 335a, 355, 404)
- **LC4** On warm pixels, saturation gain falls to 1.0 as pixel saturation rises 0.30-0.62. Hot orange stays < 0.5 % per face or garment. Never recolour clothing. (src 369)
- **LC5** **[C]** Shadows:
  - Each scene gives each character ONE shadow mode, never both: a soft blob (soft ambient/night) or a card-silhouette cast shadow (visible window/lamp/blinds/hard light).
  - The cast shadow is the card's own alpha silhouette sheared along each light's direction, one per visible light. Never a rectangle or blob; no 3D proxy.
  - Every foot gets a contact shadow. A gobo may cross characters. No shadow flicker > 3 f.
  - Check on the step-8 still.
  
  (src 491, 494, 429, 717)
- **LC6** **[C]** Practicals:
  - Every lamp, screen or window is a visible emitter + a real light throwing a warm pool and cast shadow + a soft halo/glare + dust motes in its beam. Never whole-frame post-bloom.
  - About half of shots show a lit practical (PRACTICALS_AUDIT >= 45 % of sampled frames; median 2 per shot; night/interiors always have some).
  - The shared finishing pass adds motes only in beams, plus haze by distance. The step-8 still shows them.
  
  (src 208, 595, 711, 719, 653)
- **LC7** Atmosphere and lens:
  - Side key in ~60 % of shots.
  - Haze none ~55 %, light ~40 %, strong < 10 %; aerial haze only on deep exteriors.
  - Bloom light in ~half of shots; heavy only on fires, explosions, headlights and bulb signs. Volumetrics in ~1 shot in 4.
  - Exposure locked. No chromatic aberration, anamorphic streaks, lens vignette or camera motion blur.
  - Lenses wide ~60 %, normal ~30 %.
  
  (src 653)
- **LC8** Keep FG/MG/BG depth layers. Render set shots with DOF off or f/11+: ~90 % of shots show no visible DOF, and a soft background appears only on macros/close-ups. The acting plane is always sharp. (src 57)
- **LC9** Give hero vehicles, metal, wet streets and clearcoat roughness 0.08-0.22, so the p98 0.93-1.0 highlights are real. Emissives get a halo. Use bloom only where Rick does. (src 404)
- **LC10** Grade: Standard view + Medium High Contrast, saturation 1.05-1.12, p98 >= 0.98. Per video: luma 0.51-0.69, colourfulness 54-84, p2 0.12-0.24. (src 561)
- **LC11** **[C]** Darkness limits:
  - Per frame, pixels under luma 0.07 (outside ink and intended shadows) <= 3 %.
  - <= 5 % of frames below 0.02 edge density; <= 2 % of frames below 0.25 luma.
  - Light or texture dark rooms rather than leaving them black. Night is deep saturated blue with warm windows.
  
  (src 317, 563)
- **LC12** Use 1-2 in-shot relights per video, on a time skip or emotional turn: 15-33 f uncut, sky/ambient -40 % to +60 %, hero lamps hot. (src 400)
- **LC13** Measure vignette as corner/centre luma on graded frames; it comes from the lighting, scripted, never a grade accident.
  - Daylight interiors and exteriors 0.70-0.90.
  - Lit-pool/iris/spotlight beats 0.05-0.40.
  - Open sea/sky <= 1.05.
  
  (src 201, 415)
- **LC14** Frame colour layout (check with colstats.py at Gate 2):
  - Bottom-third median chroma is within 6 of the top third. Ground is warm/coloured, never a grey slab (saturation >= 0.32, chroma >= 15).
  - The frame top is 8-15 L darker than the band at 27-30 % height: build it with set/lights first, else a ~20 % grade falloff. Top clutter <= 12.
  - Shadows (L < 35) are neutral-cool (Lab a 3-14, b -7..+2), never orange. Highlights are warm (b +8..+11). Cool fill, warm key.
  
  (src 599, 600, 601)

## Camera & joins

- **CJ1** **[C]** Camera energy: camera moving (>0.5 px/f at 240 px width) on 16-41 % of frames, fast moves on 1-12 % (aim ~8 %); slow drift (>=0.05 % W/frame) on nearly every shot, otherwise a declared hold <=30 f; ending hold 23-86 f. Pans/tilts lead, roll <=0.07; 1-3 fast moves per video, each with a whoosh. No blanket "never static" rule. (src 565, 302, 318, 182, 134)
- **CJ2** **[C]** Plan shots near Rick's median on the 4 camera numbers (moving %, per-shot motion, crash zooms/min, follow share of travel events) in camera_plan.json. Every travel-verb line gets a camera follow (camplan_check.py, camfollow.apply_plan: pans/tilts with lead room, never trucks through deep sets; camfollow_check.py per frame). camgate.py on the final: FAIL outside Rick min..max +10 %, WARN outside p10-p90 (look by eye). (src 724, 302)
- **CJ3** **[C]** Hook: open in medias res, word 1 on frame 0-3; by 2.5 s show a scale/POV flip >=25 px/f or a state shock done in 0.5-3.0 s. The opening may be one take with >=3 eased camera beats in 0-3 s. hookgate.py must pass: first-3 s picture change mean >=8.3, still share <=54 %, dead rest/still run <=15 f. (src 416, 232(5), 182)
- **CJ4** Never a dead shot: any scene >5.5 s carries a continuous camera move and 2-4 action beats on key words. Use one packed 8-12 s take with >=10 events only where one narration passage really runs 8-12 s. (src 585, 134, 312)
- **CJ5** Move timing: eased moves start on word starts; push-ins start 0.3-0.6 s before the verb and peak on the stressed noun within 0-3 f; big moves go to the aftermath. Eased stops land on nouns/names: >=12 of 14 stops (and every stop >20 f) within 2 f of the onset (camlanding.py, 0.1 s mix delay); delete keys that land on function words. Pushes land on a face, a hand with a prop or the hero prop, never a torso. (src 183, 183(R), 293, 315, 615, 5)
- **CJ6** Crash push: one per video, 8-13 f, on the climax/payoff noun (+-2 f) after a slow drift, never settling on a filler word; crash zoom ~4 f on punchlines. Impact = one-frame punch-in +3..+7 % eased back over 6-10 f; shakes only on real impacts. (src 183(R), 225, 615, 256(5))
- **CJ7** Whips (they count among the 1-3 fast moves): 10-25 f, bell-shaped ease, ease-out settle on the noun, never through geometry, no motion blur over featured faces. (src 390)
- **CJ8** [guidance] Move durations: push-in 23-142 f (median 57), pull-out 25-120, orbit/truck/pan 11-70, drift 5-34, crash push 8-13, jolt 6-7 f. Push-ins linear or ease-in-out, pull-outs ease-out; pan/tilt sizes per recipe table, scale and roll soft targets; use the 3D scene's own parallax. (src 303, 304, 305)
- **CJ9** **[C]** Action camera copies Rick per action class (playbook: ~22 f push-in on prop shows, insert-then-crane for contact, track vehicles); classes Rick hasn't been measured on get NO invented move. Camera follows attention lines and travellers. (src 634, 615)
- **CJ10** **[C]** Smooth paths: no camera/target key within 10 f of an existing path key; camprobe.py shows no unplanned view change >0.8 deg/f at >2.5x the shot median; no orphan key around cuts. The last 20 f of a shot and first 20 f of the next never both push the same way (joincheck flags spikes >3x local median). Boat + crew + camera ride one smooth curve, crew parented to the deck, bob cycle >=2 s. (src 199, 77, 77(R), 306, 377)
- **CJ11** **[C]** Clearance: sample every camera path every frame; the lens is never inside or within 0.3 m of geometry (awnings, ceilings, floors), aim >=1 m from walls and trees; indoors stay below the ceiling; check_campath.py prints no NEAR line. Move the set piece, not the beat. Cranes/pans never sweep past large near objects; no blurred kit trees at high-camera edges or bird cards in blurred skies. (src 153, 87, 73)
- **CJ12** Join mix: 2.0-3.6 joins per 10 s, mostly hard cuts on sentence/key-noun onsets (rickcheck hard cuts 0.46-2.7 per 10 s, no other max); pick one style per video (dissolve-led or cut-led); dissolves for time/place shifts; never split a sentence shorter than 2 s; no quotas for match/bridge devices. (src 564, 137/180/181(R), 181, 290, 393, 519, 655)
- **CJ13** Join timing: hard cut -3..+4 f of the next sentence's first word (turn words: cut 3-6 f before; cuts may land mid-clause on a reveal word). Dissolves 4-8 f, smoothstep weight (linear only as exception), start 3-7 f after the sentence's first word and are fully in on its first content noun (0..+5 f); time jumps get a 9 f dissolve on the time word; payoff dissolve 9 f. (src 630, 296, 295, 181, 585, 655)
- **CJ14** Device joins are optional: both sides show the identical, recognisable object from the outgoing scene at matching size (never a flat coloured slab; readable at 30 % size), ideas drawn from script objects (pupil zoom, window push-through, match cut, carried prop, throw-at-lens). Never the same device twice back to back; one FX wipe at climax max; no whip pans or 2D wipes at place changes. A 10-15 f portal extraction may peak 250-360 px/f if >=3 frames track one way and the next framing matches. (src 501, 541, 519, 527, 528, 418, 655)
- **CJ15** **[C]** Cut hygiene: shortest shot 10 f; no sub-second flashes (never start a retimed segment inside a dissolve); frame-diff every cut +-3 f and view those frames. Any unplanned isolated frame jump is a pop: fix it (cut detectors skip frames whose neighbours move >=20 px/f). An in-shot reframe may be a 7-8 f rigid eased move (softcut). (src 12, 77, 77(R), 393, 290)
- **CJ16** Framing: biggest head per frame p50 ~0.22 W, p75 ~0.29 W, head centres ~0.44 H; lens 0.7-1.1 m, level or slightly up; main character median height 0.33-0.56 H; ~1 shot in 5 may go <0.15 H but the next lands >=0.35 H, never hold a person beat <0.15 H. Full-body frames: legs <=1.40 H, total <=3.5 H; mediums 15-36 % W (soft). (src 568, 309, 310, 579, 291)
- **CJ17** Shot mix: ~25 % face close-ups/MCU, ~20 % no-character inserts, in-world text on 10-20 % of frames, rest mediums/wides; no diagram/map overlays. Use >=4 of low, high, top-down, macro/ECU prop, through-object, orbit per video, vary angle every beat, no frontal row-of-characters stage shot. Frame famous landmarks far enough back that the silhouette reads against sky, people in front. (src 569, 191, 16, 116)
- **CJ18** Hero prop named in ~35-50 % of shots; 2-4 prop inserts per video: prop 45-70 % frame height, camera 25-45 deg down, push 3-6 %, held >=1 s. Models, plans, maps and displays are shot within ~20 deg of front-on. (src 594, 82)
- **CJ19** **[C]** Groups in real depth: one character near (head size per CJ16), the rest >=1 m back, 3+ characters staggered so heads never share one screen row; no arm crosses a face. Two-person shots keep both heads and upper bodies in frame (check first/middle/last frame per named character). (src 345, 291, 154)
- **CJ20** People in frame: characters whole or cut naturally by edge/foreground (never a floating torso); edge characters fully in or out for the whole move, nobody peeks round a frame-filling prop; subject above the caption band; nobody vanishes or pops near the lens (cull whole cards); no person ~1 m from the lens (check crowds against every camera); no rail/fence/table edge behind a character at waist/chest height in close/medium shots; check every still for cut-off people and half-off signs. (src 11, 56, 109, 128, 7, 69)
- **CJ21** No shot opens on a blank, mostly one-colour surface; open wider on the set first. (src 278)
- **CJ22** Steep angles: when the camera looks >~20 deg up/down at a character, the card tilts toward the lens (pitch_billboard.py); past ~60 deg use foreshortened body + billboard head, a 1-frame top-down sprite snap, or a 6-10 f dissolve; never edge-on. A crane that would reveal a seated head from behind objects becomes a hard cut. (src 584, 493, 222)
- **CJ23** Lens/DOF: a real 3D rig (dolly/crane/orbit), Dutch roll <=12 deg, no sticker rim; DOF off or f/11+ on ~90 % of shots, soft background only on macro/close-ups/through windows; focus on the speaker. Max 2 prop macros per video: 50-85 mm, f/1.4-2.0, camera 0.35-0.6 m, no sharp face, reason written in the shot list. (src 487, 651, 570, 419)

## Sets & props

- **SP1** **[C]** Look: sets are a stylised-real 3D diorama (stylised PBR, real relief) with a 3D backdrop and a stylised cloud sky; never photo-scanned surfaces, photo skies, painted plates, procedural grit or whole-frame grain. Ground near the lens is the most real. Effects only where Rick uses them; render cost is never a reason to drop a Rick-look feature. Creative freedom only where the story needs it. (src 650, 490, 560, 589, 478, 478(d-e), 379)
- **SP2** Surfaces: near walls/floors are calm PBR with thin dark joints, no grime; pattern and clutter only at distance; never a flat untextured slab or blank wall; walls read as brick/stone, lit, distinct from water/sky; interiors carry wall props (notice board, clock, pictures, shelf). Style-frame non-edge texture 3.6-5.7, edge density 0.047-0.093. No stretched/moire textures: texel stretch <1.5 px/texel, render each wall at 50 % to check moire. (src 117, 125, 207, 294, 560, 542)
- **SP3** **[C]** No ink on sets, props, vehicles or buildings (0 px, no exceptions; decals noink); characters keep ink, hats inked via Freestyle; visible non-character hulls = 0. (src 592, 511, 596)
- **SP4** Apply DETAIL_STANDARD.md and run detail_metrics.py except where the Rick look/grade/join rules override; report the numbers in the Gate 2 note. (src 51)
- **SP5** **[C]** Places: ~5-8 places; one hub set carries about 30-60 % of runtime (Rick median 45 %), shot from ~8-17 camera stations (median 13), returned to 1-5 times (median 2), and usually opens the video (Rick 35-video census Q12, Dec 20). Hub sets are full 360 worlds with no void or set edge; pass a five-station still check (aerial, low close, insert, reverse, approach) before build. A return to the hub uses a new angle, composition or light, never the same room+light+framing. (src 611, 657, 503, 16)
- **SP6** Space: ~3 shots in 4 show open space (sky >=5 % or horizon), interiors ~1/4 of shots and showing depth (skyshare.py); no flat wall behind a character except brief close-ups. Backgrounds never empty (town, trees, people, props); close every vista with buildings at the end/across, no grey void at frame edges. (src 582, 18, 210)
- **SP7** Scale: sets and props real-world size, characters slightly short: adult ~0.70-0.75x doorway, ~0.95x sedan, ~1.05x fence post; storey 3.0-3.5 m, street 6-12 m; no empty ground span >6 character heights; scalecheck +-15 %. (src 477, 654)
- **SP8** Buildings: towns look planned (no houses in roads, roads marked with dashes + edges, trees on lawns); landmarks detailed (lattice, levels, ornament), one copy per scene; from every camera roofs closed, buildings whole (scrub moves past landmarks), undersides closed (arches one solid), floors opaque; bases sink into terrain (check low-angle still). Doors have a frame and a lit or dark interior; awnings' lowest edge >=0.15 m above the door top; lamps stand inside the walkway; posters/pictures on clear wall piers, never over windows/doors/glass. (src 3, 17, 26, 101, 107, 111, 124, 164, 169, 86, 120, 83)
- **SP9** Foliage: real 3D grass and stylised rounded trees, never block bushes; outdoor videos show tapered, swaying 3D blade grass ~1 shot in 4 (~18 % of frame); sculpted bark, clumped leaf-card canopies. (src 74, 652)
- **SP10** Prop set per video: list props from the script; take from inventory first (D:\AI\prop-lab, used Poly Haven props, earlier builds), build only what's missing before the animatic, add new ones to inventory. Downloads only CC0/public domain, restyled to calm materials, URL+licence logged in ASSETS_LICENSES.md. Aim ~20 distinct prop classes (8-36); per shot wide 6-9, medium 4-6, close 1-2; cluster 3-6 small props in focal zones, keep floor lanes open; no repeated clutter without a story reason. (src 515, 516, 480, 509, 539, 499)
- **SP11** 3D vs 2D: vehicles, furniture, machines, glass/reflective, tools, containers are 3D meshes (~75-80 %); flat paper, loose leaves/VFX, flat consumables and close-up fruit may be 2D cards; hero food stays 3D. Hero gadgets: detailed stylised PBR, real emissive LEDs, screws. (src 510, 490, 511)
- **SP12** Materials: glass roughness 0.02-0.04, transmission 0.92-0.95, IOR 1.5; chrome metallic 1.0, roughness 0.03-0.06 (UV sphere 48x24 + subsurf). Every PBR/dark build has one reflective hero surface (roughness 0.04-0.12, card ghost <=20 %, no flicker), named in the shot list. Props occlude and pass behind cards via Z-buffer; vehicles hollow with driver card inside, seated in 3D seats, arms before the wheel. (src 512, 420, 484)
- **SP13** **[C]** Nothing floats: every sign, prop and person rests on something with a contact shadow, no visible gap and no intersection; propcheck FLOAT=0 (gap <=2 cm, 2.5 cm on grass) and restcheck.py <5 mm on tabletops, unless a hand holds it every frame. Props stand inside their support's footprint (check x/z, cups on saucers); foreground props stand on the real floor, never camera-pinned cards. Every post, leg and stake meets the ground and sits behind/beside what it carries (contactcheck blocks render). (src 13, 445, 537, 79, 89, 67, 376)
- **SP14** **[C]** No intersections: no prop passes through another prop, a character or furniture at any frame, incl. while set down (blcollide.py reads 0). Cargo rests on deck/cradles lashed with visible ropes; every vehicle set piece has a nameable purpose. (src 499, 94, 448)
- **SP15** **[C]** Held props: attached at the computed hand centre, fist/mitten over the handle, counter-rotated every frame; a raised sign board fully above the head, hands holding it, no card outline round the body; empty hand = plain mitt. Prop sheet: each held prop at in-shot size named correctly by a fresh verifier, else redesign/enlarge/remove. Held props fully in frame, read in <1 s against a clear background (nothing crosses their silhouette), carried never dragged. (src 270, 30, 375, 2, 14, 19, 59, 538)
- **SP16** **[C]** Attachments: every hung object hangs from a visible line/hook anchored at both ends (>=3 px at 2K); wall props on a wall/nail/hook; sign boards meet their posts every frame incl. pop-in; handles, straps and strings join their object; easel legs behind/beside the board, measuring lines outside the object. (src 380, 27, 50, 58, 28)
- **SP17** **[C]** Card props face camera within 60 deg or have content on both faces (back-facing <=12 frames); turnable cards have a printed back, stick between faces never over lettering, never read as a bare pole edge-on; flags/banners/sails double-sided; nothing shows a blank back or placeholder >12 f before its reveal. Moving or blurred prints carry no legible fake text. (src 316, 195, 99, 219, 220)
- **SP18** **[C]** Prop continuity: set props exist from the first frame of a cut (check cut and dissolve frames); every loose moving object has a visible source and ends resting, held, contained or leaving frame, never appearing/vanishing mid-air. Shot list has PROP_STATE and ORIGIN_PROPS columns; each change happens once on a cut/beat, never flickers back. When narration runs through years/dates, the in-world marker changes within 2 f of the word and stays in frame. (src 46, 382, 423, 327)
- **SP19** Story-object accuracy: prop totals equal the sum of their lines; printed dates match the source; map tokens move only over their feature (ships on water) with token and goal in shot; page turns use a multi-page book turning in sequence. (src 198, 95, 538)
- **SP20** Decor sanity: no head-like shapes in decor (headless dress forms, no faced dolls/posters); furniture reads as seat + legs in a believable place; small table props read as named things; no lid/rail/rod across a moving object; food is 3D lying flat, framed 30-40 deg from above; extras never stack head-over-head. (src 209, 34, 71, 113)
- **SP21** Foreground layer: every shot >60 f has a near object in the nearest 15 % of depth crossing >=4 % of a frame edge (each insert set-up its own, fixed in a corner, on the real surface; corners.py/fgcheck.py). It stays in its corner all shot, never sweeps across or enters mid-shot, never covers a face, poster or caption band, and shows no lettering to camera. Soft foreground occluder (blur sigma 6-14 px @1080) on 1-25 % of shots, close-up/OTS only; drape/curtain cards only at the edge, <=~12 % of width. (src 311, 279, 223, 213, 401, 81)
- **SP22** FX: dust, smoke, sparks, debris, blasts are small 3D FX on ones (fx3d.py), 1-3 per 10 s; 2D flat FX only for face emotion marks (sweat, tears, stress dashes, steam, spiral eyes), pop in 1 f, hold ~1 s, named in shot list; at most one limb smear per video (default none). Impacts leave 2D crack decals spreading in ~3 f; ~1 shot in 5 shows hand-made marks (paper signs, sticky notes, tallies). (src 593, 402, 596)
- **SP23** Crowds: place extras with crowdopt.py, then re-check with occprobe (props and arms too); same-role extras may be copies with varied faces, featured characters all distinct. (src 227)

## Render & PC

- **RP1** **[C]** The PC is always on: render every master there at 1440x2560, 30 fps. Cloud 1080x1920 and the Remotion path are fallbacks only, used when the PC truly cannot render. (src S4, 52, D18)
- **RP2** Master encode: x264 crf 16, GOP <= 15 f (`-g 15 -keyint_min 1`) or VP9 all-intra, AAC 320k; upload the full-quality file, never a re-compressed copy. (src S4, 52, 434c)
- **RP3** Encode chain order: grade, then vignette, then one unsharp mask (sigma 0.8 px x W/1080, amount 0.6, halo clamp +-0.03), then captions. Skip the sharpen if the edge-density band fails or captions get a halo. Red emissive panels: HSV sat <= 0.88 with 2-5 px dark trim; Cr p90 <= 6.0. (src 439, 434c)
- **RP4** **[C]** The PC reads and writes only absolute D: paths, never C:. Keep D: above 200 GB free; clear old packs and renders before dispatch if it is not. (src 352, owner)
- **RP5** **[C]** Cap the GPU at 170 W for every render. (src owner)
- **RP6** **[C]** Dispatch each job as one detached, hidden chain (WMI-started process plus Task Scheduler entry), so no window opens and the job survives the session. The chain writes a GPU_FREE marker when it ends; dispatch the next job only after it appears. (src owner)
- **RP7** Run as many parallel workers (cloud post passes, probes, PC jobs) as the work needs; there is no worker cap. Cloud post passes run as tracked background tasks with a 2 h timeout. (src 352, D19)
- **RP8** **[C]** Five minutes after every dispatch, check remote_control_status and confirm new frames on D:. If nothing renders, fix it yourself (re-dispatch, logs, package, D: paths, GPU/RAM, disk) and log each try; alert the owner only if it is truly unfixable. (src 368, 368a, owner)
- **RP9** **[C]** Never ask the owner to type commands on the PC; you run everything. A "parked" PC is idle, not offline; never say it is asleep/offline, and report the real queue state. (src 368, owner)
- **RP10** **[C]** Every pose, prop, camera value and particle is a pure seeded function of frame number, so re-renders and collision checks match exactly. (src 718)
- **RP11** **[C]** No negative-scale objects (mirror the texture instead). Before any GPU render, render first/middle/last frame of every shot and every alpha card type on GPU and compare to CPU stills. (src 272, 203)
- **RP12** One full render per video unless verifiers find render-level criticals. Approvals that arrive mid-render go to the fix round or the next video; fix the smallest unit first. (src 365)
- **RP13** Master content: cold open already in motion, no outro, warm light in night shots, facts shown as in-world documents; run QA after render (see QA2). (src 52)
- **RP14** Remotion fallback only: preload textures (delayRender), Chromium "swangle", ffmpeg blackdetect and replace black frames. (src 722)

## QA gates

- **QA1** **[C]** The owner approves the finished video (Gate 2) before anything is scheduled; script approval never covers posting. Gate 2 compares the video side by side with Rick references, not just a passed checklist. (src S1, 140)
- **QA2** **[C]** Zero corrections: review every full-size still against all rules before render, with a written mistake list (glitches, floating items, half bodies, props over faces or the caption band at 65-75 % H). After render run frame QA (black/frozen/pop frames, loudness) plus one still per shot, and fix everything. (src 54, 70)
- **QA3** **[C]** Calibrate before you gate: run any new automatic check on >= 7 Rick videos (35 when the PC is free) and set thresholds at Rick percentiles. A check Rick fails, or a tool that fails its known answers, is guidance only and is reported, not used. (src 698, 301, 432)
- **QA4** **[C]** Numbers aim at Rick's newest-five median; a gate FAILs only outside Rick min..max +10 %; p10-p90 misses are warnings checked by eye. Before Gate 2 run rickcheck.py (24-video band) and rickcam.py on the final (shakes, zooms, moves, still %, dead rest, low-change windows, L50, chroma p90, shadow/highlight area, per rickcal.json). Aim for 151-214 visual changes per minute. (src 559, 190, 706, 237(5))
- **QA5** **[C]** Hook 0-8.1 s passes hookgate.py: first-3 s change mean >= 8.3, camera still <= 54 %, longest fully still run <= 15 f; protagonist acts from frame 0; >= 3 eased camera beats. (src 696, 707)
- **QA6** **[C]** Fix failing numbers at their cause, never with effects that only move the metric; confirm each numeric PASS with a 0.5 s strip beside Rick's. After two tweak rounds without PASS, put our frame beside Rick's at the same size and measure the difference first. (src 697, 710)
- **QA7** **[C]** Sheets before build: every new cast member, asset and set gets a side-by-side sheet (front and 3/4, whole body) beside >= 2 Rick source frames with PASS/FAIL rows (hair, outfit hex +-10 %, build, brows, limbs, limbcheck/armcheck 0). Any missing part = no render, no preview. (src 329, 330, 554)
- **QA8** **[C]** Style-frame sheet: one line per look-matrix row (rickcheck bands), our frame beside 2+ Rick frames, PASS/FAIL with the value; zero FAIL to hand off. Thumbnail gate: lap120/lap1080 >= 1.5, faces out of top 14 % and right 16 %. Colour-blind shifts are print-only. (src 436, 434g, D13)
- **QA9** **[C]** Nothing passes through anything: blcollide.py on every frame of the evaluated blend after the post-pass (movers vs sets and bodies, body vs body), intended contacts in --ignore with a reason, 0 unlisted hits, carry clearance >= 0. Each fault found becomes a test case. Blocks render. (src 708, 76, 372, 440, 536)
- **QA10** **[C]** Nothing floats and feet stand on surfaces: only fly=1 objects leave the ground (birds >= ~25 px long at 1440 W); check_float.py on first/middle/last frame of every shot prints CHECK_FLOAT PASS. Swung props arc on the camera side; check_clip.py on every swing frame prints CHECK_CLIP PASS, then watch at full rate. (src 142, 143, 372)
- **QA11** **[C]** No z-fighting or flicker (grass, ground, water, floors, far buildings, boards): coplanar.py before every render, no overlapping boxes sharing a face plane (fix by removing or offsetting >= 3 mm). Same-height surfaces and ground layers >= 2-2.5 cm apart plus polygonOffset; check large surfaces in a moving 2K test clip; scrub every pan, pull-out and grass shot frame by frame with the ink-diff. (src 25, 43, 85, 123, 228)
- **QA12** **[C]** Faces stay clear: occprobe.py (MIN 0.08; MINW 0.06 for tiny heads) reports no face covered > 8 % by any object, prop, arm or character; hidden extras leave at a hard cut. No face disc touches a caption box in any frame (capboxes.py + capprobe.py print CAPPROBE 0). (src 218, 276, 288)
- **QA13** **[C]** Arms and hands: run L.armcheck over every frame before style frames, animatic, 2K or PC pack (0 faults; arm-code changes rerun fuzz.py 0/5; Gate 2 prints the ARMCHECK line). Arm cards sit behind the face disc; armprobe.py every 2 frames vs every head disc reports 0. At furniture only forearms and hands rest on top. (src 552, 268, 383)
- **QA14** **[C]** Rig cards: >= 1 mm apart in fixed depth order, drawings >= 20 px inside their canvas, feet 0-6 mm above ground, rigcheck 0 faults. Card swaps never show a wrong/missing garment (> 15 % colour-area jump blocks); a retime re-keys every exclusive card group so exactly one face/arm/stride card shows per frame. Measure bodies on the rendered rig; torso changes re-place shoulder pivots; arm cards cast no body shadow line. (src 354b, 381, 340, 349)
- **QA15** **[C]** Contact shadows: overlapping shadows stay one continuous shape, no hole, flicker or pop. In blob mode blobs sit 1.3 mm apart (rigcheck SHADOW_OVERLAP) and cast no sun shadow; shadowcheck on the shadows-only pass, limit 10 %, jumps < 10 points, tested only where a camera ray reaches the overlap. (src 367, 367a, 367b, 354b)
- **QA16** **[C]** Placement/framing helpers solve once per shot at the style-still frame and stay fixed; the camera moves only by keys (propcheck MOVER=0, CAMJUMP=0). (src 443)
- **QA17** **[C]** No 2-14 frame colour jump away from both neighbours; floods/bursts last >= 20 f eased, or cut; flashcheck.py PASS on the finished video. Black voids (luma < 0.07 outside ink/intended shadow) <= 3 % per frame. (src 446, 229)
- **QA18** Before the verifiers, run joincheck, ink sampler, black-share, camlanding, poster brightness and camstill on every render; the lettering probe (signprobe rects) covers ledgers and every on-screen figure, not only signs. (src 321, 221)
- **QA19** **[C]** Run apicheck.py (key MVP_CLAUDE_KEY) on 2K style frames and the 2K master before Gate 2; fix or explain blocking FAILs; REPORT.md in the build folder; budget $100/month. (src 488)
- **QA20** **[C]** Before Gate 2 a non-builder verifier does the eye pass (2 fps sheets + contact crops, questions 1-12, pose changes frame by frame) and lists every "no". Verifier prompts carry only the render/stills, matching Rick frames and rule text, never builder notes, expected verdicts or earlier scores. (src 378, 699)
- **QA21** **[C]** Every probe line is 0 or explained in FINDINGS before pushing; a line repeated in two rounds blocks. Probe hygiene: name every metric, never read a log older than the mix, bedcheck excludes the end hold, the last-10-frames probe reads the true last frames. (src 370, 343, 322)
- **QA22** Audio checks average stereo channels (never ffmpeg -ac 1); measure our quiet bed from our own bed stem, never from a vocal-removed stem (+-4 dB leakage). (src 322, 299)
- **QA23** At stills each shot reads with sound off: within 1 s you can say what happens and what is at stake; one focus per stretch. (src 712)
- **QA24** Every crowd extra has a unique name base; no ".001" duplicates. (src 275)

## Process & docs

- **PD1** **[C]** Rick's measured look, sound and motion beat earlier owner taste. Ours stays: story/script, poster payoff, no copied footage/music/voice; fault fixes and the owner's newest explicit overrides stand. (src 604, 572a)
- **PD2** Read older rules through the retire/amend list (OLD_RULES_AUDIT.md); retired rules are not applied. (src 572, 572a)
- **PD3** Before planning, read rick-master-guide.md and the rules; before scripting, VO, rigging or limb animation read new-analysis-10 README_FOR_CLAUDE.md and its named files (INFERRED items print, not block). Model every shot on a named Rick reference shot; the pre-render checklist is all YES before a 2K render; watch the full 2K in motion and redesign mismatches. (src 172, 141, 449)
- **PD4** **[C]** Build every approved look and finish each gate before render; fix and re-run failures, never ship the old look; mark unused looks "not needed". (src 431)
- **PD5** **[C]** Approved shots, sets and cast are saved LOCKED with sha in STATE.md. A fix lists the objects it may touch, diffs that everything else is unchanged, and re-renders only the changed frames/segments. Fix only what the owner names. (src 701, 91)
- **PD6** **[C]** Each video keeps NOTES.md with every dated owner note, each checked against stills/render before showing; measurable notes become Rick-calibrated coded checks. (src 709, 91)
- **PD7** After every render or review that teaches something, update the rules (with backup), gap report, guide addendum, change report and memory in the same work. (src 469, 91, 330)
- **PD8** Motion library only grows: each run adds missing moves with >= 2 Rick frames, a preview and a PASS/INFERRED label; never remove or rewrite entries. (src 363)
- **PD9** **[C]** New, inferred or changed moves get a 2D sheet plus low-sample clip beside Rick frames, posted early; never hold the render for it. Rejected moves are reworked; unanswered = render with the move marked NEW at Gate 2. (src 366a, 366b)
- **PD10** **[C]** Script-edit safety: never put code after '#' or add a comment by replacing a line prefix; lint scripted edits and assert matching list lengths; after any shot edit re-count features (lipsync, combos, faces, props, captions); an unexplained drop blocks the pack. (src 348, 371)
- **PD11** Name the needed faces per character (not "all") to keep texture counts low; expressions.py imports nothing Blender lacks; face holds 1-2.5 s. (src 351)
- **PD12** Never trust raw .en-orig.json3 end times: clamp the speech span to the WAV duration and verify the last tokens; TTS scripts spell numbers out. (src 459)
- **PD13** Every measured timing states its window (e.g. start +-3 f, end +-4 f). If per-item agreement < 75 % but measurers' medians agree, publish the median labelled population-level. (src 298, 300)

---

## Conflicts resolved while condensing (INFERRED from the precedence order; the owner can overrule any line)
D1 Ending: poster payoff is inside the scene, whole poster incl. border visible; the payoff shot is on screen >= 4 s (546) while the last VO line plays over it; the video ends 0.3-0.9 s after the last word (694 H4). Both hold.
D2 SFX density: two different measures, keep both: >= 4-5.5 clear contact SFX per 10 s (586) and full-mix strong onsets 6.5-8 per 10 s (571 audscore).
D3 Surface gaps: props/feet sit with no visible gap and no intersection; floating-gap limits 2 cm general, 2.5 cm grass (keep simplest wording).
D4 Camera clearance: lens never inside or within 0.3 m of geometry; aim >= 1 m from walls where the set allows.
D5 Music: rule 702 EL recipe wins (minor key, 110-125 BPM prompt, pizzicato/upright bass/marimba family, key check each take); 571/622 ranges are the measured acceptance band (86-138 BPM). 396b instrument-matching only as colour within 702.
D6 Static camera: no blanket "never static" rule; camera moving 16-41 % of time, fast 1-12 % (565); hook <= 15 still frames and hookgate first-3 s change mean >= 8.3 (696/707).
D7 Crowds: same-role extras may be copies with varied faces (713); featured characters are all distinct.
D8 Depth/haze: Rick-measured wins: ~90 % of shots no visible DOF (651), no haze in ~55 % (653); aerial haze only on deep exteriors; foreground bokeh optional, never required.
D9 VO tempo: rickvo.sh chain (690) incl. its compression; time-stretch 1.0-1.08 allowed only after pause tightening (597); never speed up past that.
D10 Ink colour: warm dark brown ~(36,25,30) (603); no plum.
D11 Holds: characters hold still between actions (608); limb-repeat audits must allow holds; expressive free arm motion happens during action/talk beats, not constantly.
D12 Smears: at most one limb smear per video (593), default none.
D13 Colour-blind limits are print-only (698), not a gate.
D14 Door height: character ~0.70-0.75 of door (654).
D15 Character turns: 715/716 clarified (2D card turn, 1-frame face swaps) wins over 605/616/673 drawing details, which stay as drawing guides inside it.
D16 Lighting: lamp/window light shades faces and bodies from its real direction (723, owner Dec 19); overrides 714 and the fixed screen-left rule in 670.
D17 Sets: one hub set for about 30-60 % of runtime (Rick 35 videos p10/median/p90 30/44.5/60 %; old 40-60 % fit only 19/35), ~5 places (3-9), ~3 places at >= 10 % runtime, shot from many angles (611/657); "every scene looks new" (503) = new angle/composition, not new set.
D18 Rendering: the PC is always on (owner Dec 19): render there at 1440x2560; cloud 1080x1920 and Remotion (722) are fallbacks only.
D19 Workers: no cap on parallel workers (owner Dec 19); ignore "max 3".
D20 Characters are traced from Rick (547); 330(b) "never traced" is dead.
D21 Payoff dissolves: general dissolves ~8 f (564), 4-8 f (630); payoff 9 f (655).
D22 Smaller unresolved numeric differences: pick the newer rule and list it under "Open questions" at the end of your section only if it matters for a build.

## Open questions (small, technical; builders pick the stated default until answered)
- True peak: 248/8-188(R) say -1.9 to -2.2 dBTP; 508 says about -1.7 to -3.6. AU1 uses the tighter, newer band. Confirm.
- Doubter length: 450 says 6-12 words, H2 says ≤ 12 with no floor. ST6 keeps 6-12.
- STORY_GATE needs the owner's OK for logged-in, read-only platform searches on the PC browser (assumed yes). Pinterest and Facebook "no hit" may be soft evidence only.
- Humour rows H1-H12 and STORY_GATE are still DRAFT in the research folder, not merged into BUILD_ORDER yet.
- Vignette: 201's "interiors 0.33-0.42" conflicts with 415's "daylight interiors 0.70-0.90". LC13 uses 415 (newer); does 0.33-0.42 still apply to dark/night interiors?
- 653 says "no vignette", but 201 has post.py calibrate vignette per shot. LC13 assumes no lens/post vignette, with the corner ratio coming from the lighting. Confirm that post.py is not used.
- Face cover limit: crowdopt 15 % (214) vs occprobe 8 % (204/276). Both are kept, and 8 % is treated as binding.
- Hat ink colour (38,22,30) in 672 vs character ink (36,25,30) per D10. CF16 leaves the colour unstated; pick one value for hatink_layer.
- Crash-push length: 183 (amended) says 9-25 f, 183(R)/303 say 8-13 f; used 8-13 f (newer, measured).
- Float gap: 445 says <=3 cm; D3 sets 2 cm (2.5 cm grass); used D3. Confirm propcheck threshold is changed to match.
- RP4-RP6 (D: > 200 GB, 170 W cap, WMI/Task Scheduler chain with GPU_FREE marker, "never ask owner to type commands") come from the project instructions (rule 9 there); no numbered rule existed. Settled.
- QA3: "35 Rick videos when PC on" vs D18 "PC always on" means 35 is now the effective default; confirm.

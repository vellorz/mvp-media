# Readiness audit: can the production builder render Rick-like video today? (motion, actions, faces, camera, sound)
Stamp 2026-12-08 01:30Z (`date -u`). Agent readiness-audit. One reader. Sets and costumes are out of scope and appear only as dependencies.
Inputs: MOTION_PLAYBOOK.md; G docs in motion/, faces/, camera/, sound/ (titles and verdicts); RULES_CONSOLIDATED.md 600-674; RESUME.md tail; Reykjavik branch `origin/claude/project-thread-tegld4` (head c535060 rvk6w, Dec 7 22:34Z; RVK6I_STATUS.txt; build_rvk6.sh; scene_rvk4.py; verbs609.py); kits on tkrtgf b743b01. Handoff folder: no newer folder than 2026-12-04, so no Reykjavik handoff exists. Project memory was not readable.
Eight clips were viewed by eye, 6 ffmpeg frames each (/tmp/ra/*_sheet.jpg), plus the rvk6w stills sheet and faces633_test.jpg.

## 1. What the production build has today
rvk6w is built with `HAT70 VERB609 RULE608 FACES573`, plus hatdrag71, nomb574 (no blur on cards), 3D hats with a hat ink layer, CAP567 captions and campatch4/4c camera patches. verbs609 applies RULE623 (holds), 629 (no stamping in the wide), 631 (fx116 head FX), 632 (no talk lean) and REACT147.
None of these are referenced in the Reykjavik sources: plan92 (verbplan, classpick, listen, group), face158, face161, music73, cam148/G162, sfx149, sit71, startle78/G150, the fall v7 kit, insert105, tint117, roll139 or pair140.
Rule 633 drawings: the regen tools are committed (regen_heads.py), and the faces633 test sheet looks right, but the next build (rvk6x) has not run.
Important: VERB609 is hand-keyed per shot for this one video (S04, S20, S27 and so on). It is not a general planner. A new script would need the same hand work.

Key for the tables: (a) measured n / grade; (b) test clip, judged by eye; (c) **W** = wired in the production build, **P** = partly wired or hand-patched, **K** = standalone kit only, **-** = nothing built.

## 2. Playbook items
| item | (a) Rick evidence | (b) clip beside Rick | (c) |
|---|---|---|---|
| hold still, move big | G61/G74, 12 holds, MEASURED (charmotion) | rvk animatics | W (RULE608) |
| verb timing planner (plan92) | G87-G102, blind tests 2/1/3, 1/1/4, 2/3/1, 1/3/2 hit/near/miss | none (dry run G111) | K |
| point / throw / take / press / put-down | n=3/3/3+/2/1, INFERRED | none | K (plan92), P (hand keys) |
| hit / slam, tool hit (619) | G71/G88, n=2 | g71_smash_v3 | K |
| effort (626) | G85 n=4 | g85_strain_hold_v1 | K |
| rotary tool | G159, 13 rows | **g159_tool_v1: near.** The camera push matches. The body is wrong: ours stands upright and stiff, while Rick hunches with knees bent and the head over the work. | K |
| offer / prop show | G93/G153/G156 | **g156_prop_show_v1: near.** R5: our push is too small and ends in a medium, where Rick ends on an ECU of the watch. R6: ours stands where Rick sits. | K |
| startle (624) | G78 n=6 + G150 | **g150_startle_v4: near/match.** Pose, freeze and hat flight match. No sweat drop shows in our frames. | K; prod startle_recoil gets a 632 lean accent, which contradicts the 624 freeze |
| cheer (625) | G78 n=2 + G150 n=1 | **g150_cheer_v2: match** (one-arm pump, squeezed grin) | K (prod maps victory_up to a react only) |
| reaction to event, deflate | G112/G94, INFERRED | none | K |
| head FX, sweat, spikes (631) | G116, n small | g116 sheet | W (fx116 via 631) |
| head tint, blush | G117, n=1 rage, n=4 blush | g161: match | K (tint117, face161) |
| face frames, no blur (574) | G118 | g118 ghost sheet | W (nomb574) |
| self-touch, head tilt | G119 n=4, G121 n=8 | g120 / g139 stills | K |
| entrance/exit, falling props | G123 (17 rows), G124 n=1-2 | g125_prop_drop_v1 | - / K |
| two-char contact | G126 n=4 | g140 stills | K |
| sleep/wake, accessory pop | G114, INFERRED | g115_sleep_wake_v2 | K |
| gesture/shrug (623) | G75 n=6 | g75_shrug_v2: match | W (RULE623) |
| turn 3/4, head to back (616) | G71 n=2 | g71_headturn_v2 | K (sphere.py) |
| sit/stand (618) | G71 n=4 + G155 | **g155_sit_stand_v1: miss.** Our "seated" pose reads as a man standing in front of a chair. Rick sits cross-legged on the bench, then stands and walks. | K; prod S27 has a sit card (hand-placed) |
| lean (632) | G132 n=8 | none | W |
| lying, kneel | G133 n=6, G134 | g133 still | - (lie-flat is blocked by the lib billboard) |
| turn-word shot change | G136, G143 OOS n=16 | none | K (plan92 turn_join) |
| pre-pose default | G128 n=22, 59 % (CI 39-77) | none | P (S04 by hand) |
| insert for prop contact (629) | G104, 11/18 | g105_insert_v2 | K (prod only drops the stamping) |
| walk, hats, far arm (620) | G66-G70, MEASURED head/hat | g70_walk_arms_hat_v6 | W (hatdrag71, far arm, 3D hats) |
| toward/away, run, carry | G96 n=2, G83, G86 n=1-3 | g83 run | K / - |
| fall | G82/G147/G160 | **g160_fall_v7: near/match.** Buckle, pitch, hat hang, low camera and dust all match. | K |
| sneak, catch, airborne | G159/G160, G156 | g160_sneak_v2, g160_catch_v1, g156_airborne_v1 | K |
| listeners, groups | G94 n=5, G95 | none | K (listenplan, groupplan) |
| eyelines | G110, ~35 frames, INFERRED | none | - (ours ~90 % to the lens, Rick 55 %) |
| mouths (575) | G108 n=1 | face clips: match | W (FACES573) |
| joins/cuts (630) | G109/G143 | btn_ours on the animatic | K (gate only) |
| SFX sync, no beat (628) | G107 n=8, G97/G98 n=11 | none | - |

## 3. Rules 600-674 in these areas
Rules 635-649 and 658-669 are not in RULES_CONSOLIDATED.md. Rules 600, 601, 603-607, 611, 617, 621, 650-654, 656, 657 and 670-674 are set, colour or costume rules (dependencies only).
| rule | (a) | (b) | (c) |
|---|---|---|---|
| 602 expression mix | T016 8 videos, MEASURED | none | K (mix_report is not run in the build) |
| 608 hold still | MEASURED | animatic | W |
| 609/610 act verb, pose library | G61 | posetest | P (hand-keyed per shot; poses are weak, see the sit and tool clips) |
| 612/613/614 modes, timing, recipes | G64, 32 traces | g64 blind | P/K |
| 615/634 action camera | G64; G162 per-class n=2-5 | g156, g159, g160 | K. campatch4 is per-shot. No class table and no easing shapes in the builder. |
| 616 head to back | n=2 | g71 | K |
| 618 sit/stand | n=4 | g155: miss | K |
| 619 tool hit | n=2 | g71_smash | K |
| 620 walker arms, hats | MEASURED | g70 v6 | W |
| 622 music cues | T017 8 videos, 38 cues | g73 demo mp3 (no picture) | K (prod is one 92 BPM loop) |
| 623 gesture | n=6 | g75 | W |
| 624 startle | n=6 | g150 v4: near | K (prod contradicts it, see above) |
| 625 cheer | n=2 | g150 v2: match | K |
| 626/627 effort, word timing | n=8 / n=13 | g85 | K (plan92) |
| 628 no readable beat | n=11 | none | - (rvk3 kick 0.473 vs Rick 0.054; v4c 0.161) |
| 629 insert / pre-pose | 11/18 | g105 v2 | P (stamping dropped, no insert shots) |
| 630 join timing | G109, OOS n=16 | btn gate | K/P |
| 631 head FX | G115-G117 | sheet | W (sweat, spikes); K (tint, Zs) |
| 632 no talk lean | n=8 | none | W |
| 633 faces + face life | G152 405 crops; G151 1,057 frames, GUIDANCE | g158/g161: match | (a) drawings P (regen pending); (b) face life K. patch_finish has never run in a lib scene, and the 3/4 half-lid cards are dirty. |
| 655 transitions | 41 place joins | none | K (transitions.py) |

## 4. How close a render would be today, and with every kit wired
These are by-eye estimates, judged only on these five areas, with sets and costumes held equal.
| area | today (rvk6x-level builder) | all kits wired | why |
|---|---|---|---|
| Character movement | **50 %** | 65 % | Holds, walk, hats and far arm are in. Per-shot head and body drift on holds, listener and group life, eyelines and head tilt are not. The rvk6w stills still show stiff, evenly spaced standing figures. |
| Actions | **35 %** | 55 % | Only Reykjavik's hand-keyed verbs exist, so a new script starts from zero. The startle, cheer, fall, sit, insert and sneak kits are not ported. Even the kits miss on body acting (tool, sit), and blind prediction of what Rick does is only ~1-2 hits in 6. |
| Facial expressions | **45 %** | 70 % | Blinks (573), no blur and talk mouths are in, and the 633 drawings are one regen away. Missing: face life (half-lids, staggered swaps, brow dip, drift), accents, eyelines. The kit clips match Rick well. |
| Camera | **40 %** | 60 % | Camera is patched per shot. There is no G148 easing (rvk4c had 21 % constant-speed motion vs Rick 12 %) and no 634 class table. The G156 push is weaker than Rick's even in the kit. |
| Sound | **35 %** | 60 % | One loop with a readable kick (3-9x Rick's). The 4-5 cue structure and stingers are missing. SFX sit 3-6 dB too quiet against the VO, with too many swishes and too few clicks. SFX count and sync are fine. The quality of music73's synthesized cues has not been judged by ear. |
| **Blended (5 areas)** | **~40 %** | **~60 %** | |

All "match" verdicts in section 2 come from isolated clips: a flat blue void, one teacher card, one action. None of the new kits has been seen in a full set with costumes, several characters, captions and a moving camera. That integration risk is why "all kits wired" stays at ~60 %. The visible outline in rvk6w is still thick and violet-tinted (603, costume thread), which alone makes characters read "not Rick" at a glance.

## 5. Top 10 remaining gaps, ranked by visible impact
| # | gap | work to close |
|---|---|---|
| 1 | Face life is not in the build: half-lid blinks, mouth-led staggered swaps, brow dip, hold drift and accents (face158/161). The 633 drawings are not yet regenerated (rvk6x). | ~1.5 days: regen rvk6x, port patch_finish into lib finish, clean the 3/4 lid masks, then a 4 s in-scene check against Rick |
| 2 | No general verb planner in the builder. VERB609 is hand keys for one script, and plan92/classpick do not feed the combos or the beat table (VERB/MODE columns). | ~2-3 days to wire it, plus a per-video planning pass |
| 3 | Action camera and easing: the 634/G162 class table (phone, reach, airborne, creep, fall, prop show, tool push) and G148's three ease shapes are not a builder module | ~1.5-2 days (cam module keyed from the beat table; reuse cam148 as the gate) |
| 4 | Body acting is weak inside actions: work/tool poses stand upright, sit reads as standing, Rick-style knee bend and hunch are missing (610/614) | ~2-3 days of pose cards and rig (crouch-work, seated cross-leg, reach-bend), each beside Rick |
| 5 | Music structure: one steady loop with a readable kick vs Rick's 4-5 cues, instant swaps and stingers (622/628) | ~1 day to wire music73 plus period/low gates; owner listening review needed (quality risk) |
| 6 | Startle, cheer and fall retunes (624/625, G150 v4, fall v7) are not ported. Production adds a lean accent to startle_recoil, against 624. | ~1 day |
| 7 | Eyelines: ours ~90 % to the lens vs Rick ~55 %. No partner-look pupil variants. | ~1 day (cards + side-of-screen picker) |
| 8 | Prop contact through inserts and pre-pose (629, 59 % pre-posed): production only removes the bad stamping. Inserts need prop close-up shots (sets dependency). | ~1-2 days per video of planning and shot building |
| 9 | SFX mix: 3-6 dB too quiet against the VO and too swish-heavy (G149) | ~0.5 day (mix targets + sfx149 gate, more click/pop samples) |
| 10 | Listener, group, head-tilt and self-touch planners (G94/G95/G119/G121) are standalone, so two-shots look dead | ~1-2 days |

## 6. Should we start rendering?
Not as "looks like Rick" yet. A render with today's builder would read as a capable Reykjavik-style cartoon that holds still and acts a few verbs by hand. Faces, camera and music would visibly differ from Rick: ~40 % on these five areas.
Gaps 1, 3, 5, 6 and 9 are porting work for kits that already exist (~5 days). After them, one 20 s pilot in a real set, cut beside Rick, will show whether the ~60 % estimate holds. Gaps 2 and 4 decide whether a second script can be made without hand-keying every shot.

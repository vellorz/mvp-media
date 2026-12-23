# PLAYBOOK: one video from idea to delivery (DRAFT 2, Dec 23 2026)
Read this page only. Open a linked file when its step comes. Newer lines here win over every older guide. Owner's words win over this page.
Setup, once per machine: `playbook/getkit.sh` must end with **KIT READY**. Then `PB=/home/user/pb P=$PB/bpyenv/bin/python R="python3 $PB/release.py"`. Work in one folder per video, start with `$R init NAME`; `$R --help` lists the ledger commands.

**Four roles, four different people:** LEAD (runs this page), BUILDER (makes scenes), CHECKER (first review, knows the plan and the owner's notes), VIEWER (second review, a fresh session that gets only the frames, the spoken words and [VIEWER.md](VIEWER.md)).
**Hard stops:** no voice take, building, sample to the owner, full-size render, delivery or post without `GO` from `$R gate voice|build|sample|render|deliver|post`. NOT RUN is not a pass. REFUSED = fix or tell the owner; never edit the ledger, a log or a limit to get through.

**Rick's numbers, the only standard for pace, samples included:** 3.4-4.1 words a second. 10-21 scenes a minute, the middle one 3.0 s, 8 in 10 between 1.3 and 9.0 s, the first place left within 10 s. One framing 7 s at most, 7 or more in the first 15 s. 11 camera travels a minute (6-16), 9 of them in or out, 27 frames each; a third of the joins at most have no link. Mouths, faces and arms: [ACTING.md](ACTING.md).
**Never save effort on looks.** A prop, set, costume, joke or ending is reused only when this story needs it, never because it is easier, quicker or cheaper.

## A. Before the voice
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 1 | Place never posted, poster exists | `$PB/searchproof/POSTED_PLACES.md` + our channel | `$R doc place FILE` | LEAD |
| 2 | 4 or more ideas, each from dated news; for each one proof that people search for it (YouTube and Google suggestions, views, Wikipedia trend) | [gate](../engine/searchproof/SEARCH_EVIDENCE_GATE.md), `$P $PB/searchproof/searchproof.py ideas.json OUT` | `$R doc evidence FILE` | LEAD |
| 3 | Nobody told it: same kind of hero + act + reveal in 90 s or less, or Rick at all = reject. Search YouTube, Rick's titles and the web from the cloud, also limited to tiktok.com and instagram.com. No sign-in to either app (owner, Dec 23) | [gate](../engine/searchproof/SEARCH_EVIDENCE_GATE.md), "already told" | `$R doc unique FILE`. The evidence says "TikTok and Instagram: not searched in the apps" and what the web showed; the run doesn't stop for it | LEAD |
| 4 | Show the owner every idea with its evidence, go on working | message | `$R doc shown FILE` (the text sent) | LEAD |
| 5 | Script: strange act in line 1, doubter, one person with a goal, 2-3 escalations, reveal at 70-90 %, last line lands on the poster | model `$PB/lead/SCRIPT_GATE.md`, `$PB/story/SCRIPT_HUMOUR_RULES.md`, `$P $PB/lead/tools/readgate.py script.txt` | every row PASS: `$R doc script FILE` | CHECKER |
| 6 | One voice take, finished in one pass | narrator Aq10mIsYczmkxnkgtcvX, eleven_v4; `cd $PB/rickaudio/voice && PYTHONPATH=. $P $PB/videokit/finish.py RAW48.wav TEMPO OUT.wav` | first `$R gate voice`; then `$R file voice OUT.wav`, `$R run pace -- $P $PB/pace.py words.json`, `$R run words -- $P $PB/lead/vo/wordsnap.py OUT.wav words.json`, `$R run voicecheck -- $P $PB/rickaudio/voicecheck.py OUT.wav`, `$R run narrator -- $P $PB/own/pipeline/narratorcheck.py OUT.wav words.json`. A raw take is never used, not even in a sample | LEAD |

**Character voices (owner, Dec 23): every quoted line is spoken by its character, the narrator says the rest.** Bar: at least as good as the approved Lisbon monk and shop man; fits the scene; stereotypical, you know who it is with eyes closed; dry, no echo. Start at 6; V4 needs the finished scene and its sound. Tools in `$PB/own/voices`; the voices never go on a public branch.
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| V1 | Per quoted line: place, light, face, gesture, mood, then the stereotype | script + scene plan | no blank | LEAD |
| V2 | 3 takes per character | `creative_design_voice`: the real line 5 times in different moods; "natural human comedy actor, bright, close microphone, dry, no echo" | | LEAD |
| V3 | Fit into the narrator's slots, so mouths and captions stay right | `$P fitvoices.py CAST.json`, `$P castvo.py lines.json CAST.wav`; CAST.wav goes into the mix | FIT, CASTVO PASS | LEAD |
| V4 | Listening test, each line in its scene with picture, music and effects, results in LISTEN.md | `listen_test.md`; rows: top of `castgate.py` | known bad voice rejected; every line 8+ on two separate listens, a line of one or two words on three | CHECKER |
| V5 | Still failing after 3 rounds | NARRATOR row in LISTEN.md | the narrator speaks that line | LEAD |

## B. Plan and settings, before anything is built
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 7 | A picture idea per line, 3 options each; **one idea of its own in every scene**; one running object, one loose object with a consequence | `$PB/lead/IDEA_PASS.md` | in step 9 | LEAD |
| 8 | Ending on the poster: 5 ideas of 3 kinds, one picked, none like an earlier video. The poster hangs in the story's own place, whole and readable while the last line is spoken; the joke lands on the last word in front of it, the camera still travels in the last 2 s, then the film is over | kinds of endings: [FACES.md](kit/gapkit/faces/FACES.md); used ones: `$PB/own/pipeline/PAYOFFS.tsv` | `$R run payoff -- python3 $PB/own/pipeline/payoffcheck.py NAME IDEAS.tsv` | LEAD |
| 9 | Scene plan, a row per shot, no blank cell: who wants what; why each person moves (background too); Rick moment it copies, or INFERRED; every action as its real steps in order; what each action needs (clothes, props, marks) and one small detail; hands, grip, seat; **each lead's own face, written in the cast list, that is the joke:** worn at least half the time with small changes (brow, look, blink) every 25-35 frames, left only on the story's big words ([FACES.md](kit/gapkit/faces/FACES.md)); look, camera, first and last frame | [ACTING.md](ACTING.md), its LINES.json, with the `pace` block (format: top of `$PB/acting/rickpace.py`); model `$PB/lead/plans_v3/FINAL_PLAN.md` | `$R run lines -- python3 $PB/acting/actline.py check LINES.json` and `$R doc plan FILE` | CHECKER |
| 10 | Numbers of the plan against Rick | `$R run plan_checks -- python3 $PB/checks/plan_checks.py plan.json --media MVP_MEDIA --bridge $PB/.bridge --looks looks.json --ideas ideas.json` (formats: top of each script in `$PB/plan`) | all six PASS | LEAD |
| 11 | Camera: scenes of one place share **one built set and the camera flies between them, no cut**; every other join gets its link; every movement in the words is followed. **Per scene a view like Rick's:** far distance in 3 of 4 scenes, lens turned 20-45 degrees to the wall, the person standing in or behind something, one big thing | `$PB/gapkit/camera/CAMERA_TRAVEL.md`; `$PB/camfollow/plan/camera_plan.json` | `$R run links -- python3 -I $PB/gapkit/camera/linkcheck.py PLAN.json`, `$R run view -- python3 -I $PB/gapkit/sets/viewcheck.py PLAN.json`, `$R run camplan -- python3 -I $PB/camfollow/camplan_check.py camera_plan.json` | LEAD |
| 12 | Scenes into the ledger | `$R init NAME LAST_FRAME S01:0-112 S02:113-271 ...` | no gap between scenes | LEAD |
| 13 | Costumes: Rick-traced people in role-right clothes, no noses. **One calm colour, a second for collar, belt or trim, 4 or more kinds of real sewing that tell the job** (pocket, buttons, buckle, seam, patch); no dots, a pattern on 1 person in 4 at most; robes and coats change the outline; hats get the same care | `$PB/gapkit/clothes/CLOTHES.md`, `tailor.py` (finished scene: `redress.py`), **every hat from `hatter.py`**, never the kit's old cap, nightcap or matelot; long skirts in stories before 1920; one sheet: each person at full size beside 2 Rick people | `$R run outfits -- $P -I $PB/gapkit/clothes/outfitcheck.py CARDS` and `$R doc costumes FILE` (a line per person); the owner sees new faces and costumes | CHECKER |
| 14 | Props: every piece named with what makes it funny or right here. Look in the catalogue first, to be different. **Like Rick's:** 4 clearly different colours on one prop with a hard contrast, visible bolts, straps or bands, calm surfaces, the working part clearest, small loose things round it; at least one prop is a joke in itself | `$PB/gapkit/props/PROPS.md` (`fittings.py`, `food.py` are pieces, never finished props); `propbook.py list WORD`; a close crop of each through `$P -I $PB/gapkit/props/propcheck.py CROPS`; write PROPS.tsv (`$PB/own/pipeline/propbook.py`) | in steps 20 and 22 | BUILDER |
| 15 | Each setting EMPTY, before anyone acts in it: ground, walls, wood, plants, far background, food and main props as rich as Rick's | `$PB/gapkit/sets/SETS.md` first (sky, land, mud, road, shadows: `rickland.py`), then `$PB/setlook/RICK_SET_LOOK_SPEC.md`: `rickify.py`, `rick_paving.py`, `rick_tree.py`, `rick_props.py`; `$PB/sets/foliage_pass.py`. 3 stills at 1080x1920, then a sheet: still beside 2-3 newest Rick frames of the same kind of place | `$R place NAME SHEET.png S01,S02`, `$R run setmatch NAME -- $P $PB/setlook/setmatch.py setcheck $PB/setlook/band_new.json A.png B.png C.png` (night: `band_night.json`), `$R look NAME first`, `$R look NAME second`: poorer than Rick in one of them = FAIL | BUILDER, then CHECKER, VIEWER |

`$R gate build` must say GO before scenes are animated.

## C. Build, scene by scene
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 16 | Copy `$PB/videokit`, replace `script.txt`, `words.json`, `parts.json`, `places.py`, `scenes/` | once: `$P mkcards.py`, `$P mkpics.py`; then `$P run.py PART save`. Between views of one set use `flight.py` (`$PB/gapkit/camera`), flown before the people are baked. **Arms:** `poses.py` deals every person a different pair of Rick's poses; last body step `armfix.py IN.blend OUT.blend` (`$PB/gapkit/arms/ARMS.md`), then `skirt.py` (`$PB/gapkit/clothes`, must end SKIRT OK) for skirts on people who stand or walk | no FLOATING PROP, no BAD IMAGE | BUILDER |
| 17 | Checks on the scene file | `$R blend S01 out/PART/PART.blend --builder NAME`, then `$R run ID S01 -- $P ID.py ...` for `check`, `armface` (take PART), `hopcheck`, `popcheck`, `socketcheck` (take the blend); then `$R run limbchecks S01 -- $PB/own/limb.sh out/PART/PART.blend needs.json steps.json`: 25 checks, 1 to 3 min (arms, legs, steps, clipping through chairs, tables and windows, loose parts, grips, face time, lettering, frames, glasses); the scene sets `gate_answers` and `gate_touch` (who holds, presses, wears what; which part the hand takes: `$PB/gapkit/arms/GRIPS.md`) from LINES.json. An exception the builder writes into the scene (`..._ok`) is printed as a fault until somebody else signs it ([ACTING.md](ACTING.md) section 4); `$R run setscan S01 -- $PB/own/pipeline/setscan.sh out/PART/PART.blend`, `$R run arms S01 -- $P -I $PB/gapkit/arms/armcheck.py out/PART/PART.blend`; `$R run sceneview S01 -- $P -I $PB/gapkit/sets/viewscene.py out/PART/PART.blend FRAME...` (`--indoor` only for a room; straight on only with the reason written in the plan, signed with `waive`) | each PASS, or each line signed: `$R waive` | BUILDER |
| 18 | Moving preview, every frame, with the voice; close crops of hands, feet and small props at 1440 | `$P prev.py PART 1`; `PCT=133 $P run.py PART still F F` | | BUILDER |
| 19 | First review: plan, owner's notes, real steps in order, reasons; then a second one with fresh eyes. Each saves its own crops | [VIEWER.md](VIEWER.md), all three looks | `$R look S01 first ...` and `$R look S01 second ...` with `--proof CROPS.png --idea "..."` | CHECKER, VIEWER |
| 20 | Nothing looks like an earlier video; faces over the whole film | `$R run facefilm -- $P $PB/motion/facehold.py --film logs/limb_*/facehold.json`, `$R run ownface -- $P -I $PB/gapkit/faces/ownface.py FOLDER_OF_BLENDS`; `$R run propbook -- $P $PB/own/pipeline/propbook.py check NAME PROPS.tsv ALL.blend...` | no reuse without a reason from the story | LEAD |

A changed scene file cancels its checks and both reviews. The owner sees no preview before both reviews say PASS.
`needs.json` and `steps.json` are this video's own tables, written with the scene plan (step 9): what each action needs, and its real steps in order (models `$PB/motion/needs_lisbon.json`, `steps_lisbon.json`). No rows for a scene = NOT RUN.
Scenes built with the older Lisbon people: `$R blend ... --oldrig`, then only `limb.sh` with a contacts file as its fourth word.

## D. Sample of the whole video, then the owner's yes
**Always sample first (owner, Dec 23).** The full-size render starts only after the owner approved the sample in words.
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 21 | Low-cost sample: every scene, every frame, 1080x1920 at few samples, with finished voice, sound and captions | cloud farm and join: steps 25-27 | `$R file sample SAMPLE.mp4` | LEAD |
| 22 | All film checks on the sample | step 28 with `$R run ID sample -- ...` | each PASS | LEAD |
| 23 | Whole sample, three looks | [VIEWER.md](VIEWER.md) | `$R look sample first`, `$R look sample second` | CHECKER, VIEWER |
| 24 | `$R gate sample`, then send it with the evidence, what our checks caught and every fault we know. Repair what the owner names, show those scenes again | the owner's yes: `$R owner sample "words" --at TIME` (`--fix S03,S07` = scenes they want changed) | GO | LEAD |

## E. Full-size render, sound, film
**Split rule (owner, Dec 23): use PC and cloud at the same time, whichever split finishes everything soonest; when one side is idle or backed up, move waiting scenes over at once, without asking.** Hours left = frames x seconds / helpers / 3600; give the next scene to the side that would finish it first; look again after every finished scene; a scene is never rendered twice. One video = one size and one sample count on both sides (PC reachable: 1440x2560, else 1080x1920); compare one frame from each side before mixing.
Measured seconds a frame: PC 7.4-7.5 (1440x2560, 32 samples, + 3 min start per job). One cloud helper, 4 samples: 6-10 at 1080x1920, 11.5 at 1440x2560; 8 helpers together about 1.5 at 1080x1920. Cloud at 32 samples is far slower: 2 frames were not done in 115 s, so scenes at 32 samples stay on the PC unless it is off.

| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 25 | Full-size render, only scenes of the approved sample, split between PC and cloud (rule below) | first `$R gate render S01 ...`. PC: `$PB/pcjobs/README.md`. Cloud: copy `farm.py` to a shared FOLDER and each passed scene to `FOLDER/blends/NAME/PART.blend`, `FARM=FOLDER $P mkqueue.py NAME`, `SIZE=1440x2560 python3 FOLDER/farm.py HELPER` until ALL DONE (every helper the same SIZE; default 1080x1920) | GO; frames within 10 minutes | LEAD |
| 26 | Sound: hits on the frame, music minor, voice on top | `$PB/sound/sndkit.py` (model `balloon.py`; its music and special sounds are per video), rules `$PB/rickaudio/RICK_AUDIO_BLUEPRINT.md` | in step 28 | LEAD |
| 27 | Join | in videokit: `PYTHONPATH=$PB/join $P joinv.py . FRAMES MIX.wav FILM.mp4`, then `$R file film FILM.mp4` | refuses missing frames and words that differ from the script; writes `FILM.captions.txt` | LEAD |
| 28 | Film checks, each as `$R run ID -- ...` | `$P $PB/film/hookgate.py FILM`, `$P $PB/film/rickcam.py FILM`, `$P -I $PB/camfollow/viewcheck.py FILM`, `$P $PB/camfollow/cutrate.py FILM`, `camgate`: `$P -I $PB/camfollow/camgate.py check FILM`, `rickpace`: `python3 $PB/acting/rickpace.py PACE.json` (frames and scenes of THIS file), `ending`: `$P -I $PB/gapkit/faces/endcheck.py FILM`, `props`: `$P -I $PB/gapkit/props/propcheck.py CROPS` (one close crop per prop, cut from this file), `setfilm`: `$P -I $PB/gapkit/sets/setfilm.py FILM`, `travel`: `$P -I $PB/gapkit/camera/travelcheck.py FILM --plan PLAN.json`, `captions`: `python3 $PB/own/pipeline/capcheck.py script.txt FILM.captions.txt` (quotation marks on every spoken line); in `$PB/rickaudio`: `audiogate.py MIXDIR`, `premium.py x MIX.wav`, `knockcheck.py MIXDIR`; `$P $PB/own/voices/castgate.py script.txt lines.json CAST.wav LISTEN.md` (script alone when nobody speaks) | each PASS | LEAD |
| 29 | Whole film, every join, poster whole with its border for 4 s or more, captions clear of faces | [VIEWER.md](VIEWER.md) | `$R look film first`, `$R look film second` | CHECKER, VIEWER |

## F. Owner
| # | Do | Must pass | Who |
|---|---|---|---|
| 30 | `$R gate deliver`, then send the film, the post text, the evidence and every fault we know | GO | LEAD |
| 31 | Post or schedule | the owner's yes to this file in words: `$R owner film "words" --at TIME`, then `$R gate post` | LEAD |
| 32 | After the yes, put the pieces and the ending in the catalogue: `$P $PB/own/pipeline/propbook.py add NAME ALL.blend...`, a line in `PAYOFFS.tsv` and `POSTED_PLACES.md`, commit | catalogue lists NAME | LEAD |
| 33 | Each new owner note: fix it, add a check that fails on what they saw, change the line on this page | same day | LEAD |

Which rule is caught by a script and which only by eyes: [VIEWER.md](VIEWER.md), last table. What this kit still lacks, by eye until then: [OPEN.md](OPEN.md).

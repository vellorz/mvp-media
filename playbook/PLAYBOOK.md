# PLAYBOOK: one video from idea to delivery (DRAFT 1, Dec 23 2026)
Read this page only. Open a linked file when its step comes. Newer lines here win over every older guide. Owner's words win over this page.
Setup, once per machine: `playbook/getkit.sh` must end with **KIT READY**. Then `PB=/home/user/pb P=$PB/bpyenv/bin/python R="python3 $PB/release.py"`. Work in one folder per video, start with `$R init NAME`; `$R --help` lists the ledger commands.

**Four roles, four different people:** LEAD (runs this page), BUILDER (makes scenes), CHECKER (first review, knows the plan and the owner's notes), VIEWER (second review, a fresh session that gets only the frames, the spoken words and [VIEWER.md](VIEWER.md)).
**Hard stops:** no voice take, full-size render, delivery or post without `GO` from `$R gate ...`. NOT RUN is not a pass. REFUSED = fix or tell the owner; never edit the ledger, a log or a limit to get through.

## A. Before the voice
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 1 | Place never posted, poster exists | `$PB/searchproof/POSTED_PLACES.md` + our channel | `$R doc place FILE` | LEAD |
| 2 | 4 or more ideas, each from dated news; evidence for each | [gate](../engine/searchproof/SEARCH_EVIDENCE_GATE.md), `$P $PB/searchproof/searchproof.py ideas.json OUT` | `$R doc evidence FILE` | LEAD |
| 3 | Nobody told it: same kind of hero + act + reveal in 90 s or less, or Rick at all = reject | `$PB/story/STORY_UNIQUENESS_GATE.md` | `$R doc unique FILE`; TikTok/Instagram unread = the owner waives it: `$R owner unseen "words" --at TIME` | LEAD |
| 4 | Show the owner every idea with its evidence, go on working | message | `$R doc shown FILE` (the text sent) | LEAD |
| 5 | Script: strange act in line 1, doubter, one person with a goal, 2-3 escalations, reveal at 70-90 %, last line lands on the poster | model `$PB/lead/SCRIPT_GATE.md`, `$PB/story/SCRIPT_HUMOUR_RULES.md`, `$P $PB/lead/tools/readgate.py script.txt` | every row PASS: `$R doc script FILE` | CHECKER |
| 6 | One voice take, finished in one pass | narrator Aq10mIsYczmkxnkgtcvX, eleven_v4; `cd $PB/rickaudio/voice && PYTHONPATH=. $P $PB/videokit/finish.py RAW48.wav TEMPO OUT.wav` | first `$R gate voice`; then `$R file voice OUT.wav`, `$R run pace -- $P $PB/pace.py words.json`, `$R run words -- $P $PB/lead/vo/wordsnap.py OUT.wav words.json`, `$R run voicecheck -- $P $PB/rickaudio/voicecheck.py OUT.wav` | LEAD |

**Character voices (owner, Dec 23): every quoted line is spoken by its character, the narrator says the rest.** Bar: at least as good as the approved Lisbon monk and shop man; fits the scene; stereotypical, you know who it is with eyes closed; dry, no echo. Start at 6; V4 needs the finished scene and its sound. Tools in `$PB/own/voices`; the voices never go on a public branch.
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| V1 | Per quoted line: place, light, face, gesture, mood, then the stereotype | script + scene plan | no blank | LEAD |
| V2 | 3 takes per character | `creative_design_voice`: the real line 5 times in different moods; "natural human comedy actor, bright, close microphone, dry, no echo" | | LEAD |
| V3 | Fit into the narrator's slots, so mouths and captions stay right | `$P fitvoices.py CAST.json`, `$P castvo.py lines.json CAST.wav`; CAST.wav goes into the mix | FIT, CASTVO PASS | LEAD |
| V4 | Listening test, each line in its scene with picture, music and effects, results in LISTEN.md | `listen_test.md`; rows: top of `castgate.py` | known bad voice rejected; every line 8+ on two separate listens, a line of one or two words on three | CHECKER |
| V5 | Still failing after 3 rounds | NARRATOR row in LISTEN.md | the narrator speaks that line | LEAD |

## B. Plan, before anything is built
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 7 | A picture idea per line, 3 options each; one running object, one loose object with a consequence | `$PB/lead/IDEA_PASS.md` | in step 9 | LEAD |
| 8 | Scene plan, a row per shot, no blank cell: who wants what; why each person moves (background too); Rick moment it copies, or INFERRED; every action as its real steps in order; what each action needs (clothes, props, marks) and one small detail; hands, face, look, camera, first and last frame | [ACTING.md](ACTING.md), its LINES.json; model `$PB/lead/plans_v3/FINAL_PLAN.md` | `$R run lines -- python3 $PB/acting/actline.py check LINES.json` and `$R doc plan FILE` | CHECKER |
| 9 | Numbers of the plan against Rick | `$R run plan_checks -- python3 $PB/checks/plan_checks.py plan.json --media MVP_MEDIA --bridge $PB/.bridge --looks looks.json --ideas ideas.json` (formats: top of each script in `$PB/plan`; example `$PB/camfollow/plan/camera_plan.json`) | all six PASS | LEAD |
| 9b | Cast and sets: only Rick-traced people in role-right clothes, no noses, no sets repeated from the last video | a new face, costume or set: sheet beside 2 Rick frames, line by line | sheet PASS; the owner sees only new faces and costumes | CHECKER |
| 10 | Scenes into the ledger | `$R init NAME LAST_FRAME S01:0-112 S02:113-271 ...` | no gap between scenes | LEAD |

## C. Build, scene by scene
| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 11 | Copy `$PB/videokit`, replace `script.txt`, `words.json`, `parts.json`, `places.py`, `scenes/` | once: `$P mkcards.py`, `$P mkpics.py`; then `$P run.py PART save` | no FLOATING PROP, no BAD IMAGE | BUILDER |
| 12 | Checks on the scene file | `$R blend S01 out/PART/PART.blend --builder NAME`, then `$R run ID S01 -- $P ID.py ...` for `check`, `armface` (take PART), `hopcheck`, `popcheck`, `socketcheck` (take the blend); then `$R run limbchecks S01 -- $PB/own/limb.sh out/PART/PART.blend needs.json steps.json`: 18 checks, 40 s to 2 min; the scene sets `gate_answers` from LINES.json ([ACTING.md](ACTING.md) section 4) | each PASS, or each line signed: `$R waive` | BUILDER |
| 13 | Moving preview, every frame, with the voice; close crops of hands, feet and small props at 1440 | `$P prev.py PART 1`; `PCT=133 $P run.py PART still F F` | | BUILDER |
| 14 | First review: plan, owner's notes, real steps in order, reasons | [VIEWER.md](VIEWER.md) | `$R look S01 first --verdict PASS ...` | CHECKER |
| 15 | Second review, fresh eyes | [VIEWER.md](VIEWER.md) | `$R look S01 second --verdict PASS ...` | VIEWER |

A changed scene file cancels its checks and both reviews. The owner sees no preview before 14 and 15 say PASS.
`needs.json` and `steps.json` are this video's own tables, written with the scene plan (step 8): what each action needs, and its real steps in order (models `$PB/motion/needs_lisbon.json`, `steps_lisbon.json`). No rows for a scene = NOT RUN.
Scenes built with the older Lisbon people: `$R blend ... --oldrig`, then only `limb.sh` with a contacts file as its fourth word.

## D. Render, sound, film
**Split rule (owner, Dec 23): use PC and cloud at the same time, whichever split finishes everything soonest; when one side is idle or backed up, move waiting scenes over at once, without asking.** Hours left = frames x seconds / helpers / 3600; give the next scene to the side that would finish it first; look again after every finished scene; a scene is never rendered twice. One video = one size and one sample count on both sides (PC reachable: 1440x2560, else 1080x1920); compare one frame from each side before mixing.
Measured seconds a frame: PC 7.4-7.5 (1440x2560, 32 samples, + 3 min start per job). One cloud helper, 4 samples: 6-10 at 1080x1920, 11.5 at 1440x2560; 8 helpers together about 1.5 at 1080x1920. Cloud at 32 samples is far slower: 2 frames were not done in 115 s, so scenes at 32 samples stay on the PC unless it is off.

| # | Do | Command or file | Must pass | Who |
|---|---|---|---|---|
| 16 | Full-size render, only passed scenes, split between PC and cloud (rule below) | first `$R gate render S01 ...`. PC: `$PB/pcjobs/README.md`. Cloud: copy `farm.py` to a shared FOLDER and each passed scene to `FOLDER/blends/NAME/PART.blend`, `FARM=FOLDER $P mkqueue.py NAME`, `SIZE=1440x2560 python3 FOLDER/farm.py HELPER` until ALL DONE (every helper the same SIZE; default 1080x1920) | GO; frames within 10 minutes | LEAD |
| 17 | Sound: hits on the frame, music minor, voice on top | `$PB/sound/sndkit.py` (model `balloon.py`; its music and special sounds are per video), rules `$PB/rickaudio/RICK_AUDIO_BLUEPRINT.md` | in step 19 | LEAD |
| 18 | Join | in videokit: `PYTHONPATH=$PB/join $P joinv.py . FRAMES MIX.wav FILM.mp4`, then `$R file film FILM.mp4` | refuses missing frames | LEAD |
| 19 | Film checks, each as `$R run ID -- ...` | `$P $PB/film/hookgate.py FILM`, `$P $PB/film/rickcam.py FILM`, `$P -I $PB/camfollow/viewcheck.py FILM`, `$P $PB/camfollow/cutrate.py FILM`; in `$PB/rickaudio`: `audiogate.py MIXDIR`, `premium.py x MIX.wav`, `knockcheck.py MIXDIR`; `$P $PB/own/voices/castgate.py script.txt lines.json CAST.wav LISTEN.md` (script alone when nobody speaks) | each PASS | LEAD |
| 20 | Whole film, every join, poster whole with its border for 4 s or more, captions clear of faces | [VIEWER.md](VIEWER.md) | `$R look film first`, `$R look film second` | CHECKER, VIEWER |

## E. Owner
| # | Do | Must pass | Who |
|---|---|---|---|
| 21 | `$R gate deliver`, then send the film, the post text, the evidence and every fault we know | GO | LEAD |
| 22 | Post or schedule | the owner's yes to this file in words: `$R owner film "words" --at TIME`, then `$R gate post` | LEAD |
| 23 | Each new owner note: fix it, add a check that fails on what they saw, change the line on this page | same day | LEAD |

Which rule is caught by a script and which only by eyes: [VIEWER.md](VIEWER.md), last table. What this kit still lacks: [OPEN.md](OPEN.md).

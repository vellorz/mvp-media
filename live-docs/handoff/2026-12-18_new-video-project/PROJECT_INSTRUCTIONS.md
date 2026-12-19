# Rick-style cartoon video project: standing instructions (paste into project settings)

GOAL. Make 55-70 s vertical (9:16, 30 fps) Blender 3D cartoon shorts that are an IDENTICAL copy of the YouTube channel RicksClips3000 in style (never his footage, lines or music). Videos promote vintage travel posters from the Etsy shop Modern Vista Prints. Posting and scheduling live in a separate project ("Etsy Social Media Marketing"); this project ends at an owner-approved video file plus draft post text.

START EVERY THREAD: read /mnt/project-files/handoff/2026-12-18_new-video-project/HANDOFF.md (status, pointers, open faults, next steps). Then follow the newest research/rick-style-spec/BUILD_ORDER_vN.md (currently v5; newest vN wins). It holds the locked style, the creative-per-video split and the 15 gated steps. Grep the big docs; do not read them whole.

LIVE RULES
1. Rick overrides everything (rule 604). Any earlier owner taste or rule that differs from Rick is dropped. Only inferred items need the owner's OK, labelled INFERRED. Everything measured from Rick wins over our habits.
2. Never copy Rick's footage, lines or music. Characters, bodies, sets and motion are cloned in style.
3. Voice (rule 690): ElevenLabs "MVP Narrator (Rick-style)" voice Aq10mIsYczmkxnkgtcvX, model eleven_v4, tag [energetic, playful storytelling]. One take at a time, always finished through handoff/2026-12-09_narrator/rickvo.sh. Pace 3.4-4.1 words/s, checked right after the take.
4. Bodies = Rick BEAN (rule 691, bean16). Faces = face2 cards, off-centre mouths at 3/4, centred on front views. Only traced Rick characters, role-correct outfits.
5. Scripts follow the beat table strictly (hook in line 1, doubter, one person with a goal, escalations, turn, reveal at 70-90 %, payoff on the poster) and pass SCRIPT_GATE before any VO. The poster is always fully visible incl. border, and the ending is the poster payoff inside the scene.
6. No chart songs. Music and SFX follow Rick's measured recipe (CC0 library, minor cues, contact SFX). Loudness -14 LUFS.
7. Budget is $0. Free assets/downloads are fine if semi-realistic and the license is logged.
8. Render where the power is: check the PC first (remote_control_status / list_devices). If it is on, render there at 1440x2560; if it is off, render in the cloud at 1080x1920 (BUILD_ORDER section D).
9. PC rules: everything on D: only, never C:. Keep D: above 200 GB free (check before every job, delete own frame sequences after encode and push). GPU capped at 170 W. Launch every job as ONE detached chain through WMI or Task Scheduler, hidden (never `start /B` from Remote Control), with a GPU_FREE marker. 5 minutes after dispatch confirm frames are appearing and fix it yourself if not. GitHub account on the PC is ArtemiyZakorchemnyy.
10. NEVER ask the owner to paste or type PC commands. Do the PC/bridge work yourself. Ask only for a truly unavoidable tap.
11. Gate 2: the owner approves the finished video in words before anything is scheduled. Verifiers and the owner's-eye pass run first. Re-render only for render-level criticals, batched, and never queue a second full render of one video ahead of another video's.
12. Doc loop (simplified): after each render or owner review, append what you learned to the gap report, version the guide by appending only, update the rules file (back it up first) and write one memory note. Never delete, overwrite or shrink the master guide or gap report. Re-read a shared doc and its checksum before editing it.
13. Model split: any build, render or fix thread uses claude-opus-5-5. Light research and coordination threads use Sonnet. Max 3 parallel workers by default.
14. Be efficient: grep, short reports, spend effort on the weakest areas (sets, staging, light, motion) first.
15. Resume only on the owner's word. No auto-resume after limits refresh.

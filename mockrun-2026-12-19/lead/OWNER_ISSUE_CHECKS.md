# A check for every issue the owner raised (Dec 21)
Owner, 22:37Z: "For all of the issues I mentioned above, relative verifiers and gap checkers should be made if they don't exist already so future scene renders don't have similar issues."
Kept by the lead. Builders: edit only your own row's last three columns.

A check is DONE only when all three are true:
1. CATCHES: it fails on the version the owner watched (J1/J2 v1 blends and clips; R keeps these as the permanent known-bad set).
2. RICK: it passes on at least 7 Rick videos, or on Rick's measured band where the tool can't read a video (say which). Videos used to set the limit do not count as independent proof.
3. WIRED: it is in the standard run (B: rungates list; R: the PC gate step before every render), so a blend can't be queued without its result.
Status words: NONE / SCRIPT EXISTS, NOT PROVEN / PROVEN / DONE. "Script exists" was read from file names in the branches at 22:41Z, not from a run.

| # | What the owner saw | Check | Builder | Runs on | State 22:41Z | Catches v1? | Rick passes? | Wired? |
|---|---|---|---|---|---|---|---|---|
| 1 | First 15 s on one set, bland | bgdwell.py: longest time on one view, views in first 15 s | Q | shot plan, then clip | SCRIPT EXISTS, NOT PROVEN (22:43Z) | yes: J1 v1 fails, 12.2 s on one view | 7/7 on the videos that set the limit (no proof); 28 other videos queued | no |
| 2 | Zoomed in on the same set of actions | framefill.py + new "same framing and same action repeated" measure | Q | plan + clip | SCRIPT EXISTS, NOT PROVEN (22:43Z): tools/repeatcheck.py on mvp-bridge c24n6t | measured, no limit yet: J1 v1 shows the monk standing with the spoon for 10.4 s, 69 % of the first 15 s | queued: odd videos set the limits, even ones test them | no |
| 3 | Gate closers never show their faces after closing | exitface: after an action ends, face front or 3/4 for a minimum time before a side-view exit | C | blend | NONE | ? | ? | no |
| 4 | Arm glitches (gate closers; monk in front; arm hanging by the open door) | armjitter: sudden jumps or wobble of hand, elbow and arm angle, also while standing still (start from handjitter.py, armsettle.py) | M | blend + clip | script exists, not proven | ? | ? | no |
| 5 | Arms curve inward/outward wrongly, or don't match the other arm | armbow: bend side and amount per arm, left vs right, against Rick (54 of 55 arms bend outward, down or straight) | M, numbers from Q | blend | armpose.py exists, bend side not proven | ? | ? | no |
| 6 | Leg badly joined to the torso while walking to the door | hipjoin.py / legjoin.py on EVERY frame of a walk, not samples | M | blend | script exists, missed or not run on this fault | ? | ? | no |
| 7 | Belly laugh has no movement | reactmove: a big reaction named in the script must move the whole torso visibly ON SCREEN (Rick laugh: peaks 4-6 f apart) | M | plan + blend | NONE | ? | ? | no |
| 8 | No zoom on the laugh | reactpush: each big reaction has a push-in or a close framing | K | camera plan | NONE | ? | ? | no |
| 9 | Key not inside the lock | insertcheck: props that go into something overlap the hole, line up with it and stay there while turning | M | blend | NONE (contactcheck tests touch only) | ? | ? | no |
| 10 | Owner had to supply the creative ideas (thought bubble) | ideacheck: every script beat has a visual idea of its own in the plan, no idea type repeated back to back, abstract or missing things get a picture | Q | shot plan | SCRIPT EXISTS, NOT PROVEN (22:43Z): tools/ideacheck.py on mvp-bridge c24n6t | weak: fails J1 v1, but v1 had no idea list, so this only shows it demands one | queued with the ideas study, odd/even as above | no |
| 11 | Narrator sounded like a bad microphone | voicecheck: finished voice against Rick's tone and clarity bands | A | audio | rebuilt and matched to 7 Rick videos; as a standing check: A to confirm | ? | ? | ? |
| 12 | Knock barely audible | knocklevel.py: -6..+4 dB against the voice | A | mix | exists | ? | 10/10 | ? |
| 13 | Quoted character doesn't speak | talkcheck.py: mouth moves on the quoted words, closed on "he said" | M | blend | script exists, not proven | ? | ? | ? |
| 14 | Clip arrived without sound | join tool refuses to write a clip without audio | R | final file | PROVEN 22:47Z: refuses no audio, audio shorter than the picture, and silent audio; writes the good mix (mvp-bridge mockrun-r-queue join/ 60689f9) | yes (3 bad cases; v3e itself predates the tool) | n/a | yes, in every join; the PC auto-join is being added |

Two standing rules from today:
- An arm or join fault may not be waived from stills. Watch the clip in motion first.
- A new owner complaint gets a row here the same day.
- Proof route (22:44Z): builders send Q the check's output on the J1/J2 v1 blends with frame numbers. Q compares it with the frames, and only Q writes PROVEN.
- Until a check is PROVEN it runs as a warning, not a hard stop. A warning still goes on the draft's fault list.

## Known-bad set (kept by R, do not delete)
/mnt/project-files/mock-run-2026-12-19/render/known_bad_2026-12-21/
- Clips the owner watched: S01.mp4 to S05.mp4 (J1 v1), S06.mp4 to S09.mp4 (J2 v1), 720x1280, no sound.
- Blends: J1_draft_v1_KNOWNBAD.blend (vellorz/mvp-media d2f2af59, mockrun-assembly/journeys/J1/J1_out.blend) and J2_draft_v1_KNOWNBAD.blend (92934931, journeys/J2/J2_draft.blend). The job files are beside them.
- J2 v1 also has its sun switched off by mistake, so don't use it to set light limits.

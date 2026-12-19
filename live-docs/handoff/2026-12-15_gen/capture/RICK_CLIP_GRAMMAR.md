# Rick clip grammar for generated clips (capture thread, Dec 15)
Code: mvp-media claude/project-thread-f0d9k3 5d4547e, motion-capture/rickcap/ (copies here).

## What Rick's motion looks like per clip (MEASURED unless marked)
- Bodies HOLD most of the time; the camera does most of the moving.
- Limb moves are snaps between holds. Codex T104: reach 4 f, lift 6 f, lower 5 f (30 fps), NO anticipation (0/9).
  Our 17 captured spans (changes.py, uncalibrated beyond #34 f462): snap median 2 f (IQR 1-3), inner hold median 4 f (IQR 2-7, cut short by span edges; catalogue agents saw 5-15+ f).
- Facing changes are ONE-frame drawing swaps, no in-between (T137 #04 f349/f393, T138 #22 f622/f630). Expressions also swap on single frames.
- Head leads the arm by 1-2 f in reacts; reaches lead with the hand; ducks are whole-card drops.
- Walk: legs scissor, torso upright and rigid, body drops ~0.45 head-widths at the widest stride (#24 f743), step ~10-12 f. Carried props stay locked to the torso.
- Fast moves on ones; no global "twos" rule (T138).

## How to use it with Wan/LTX
1. `python3 rickprompt.py kf_pose.json S11 --model wan|ltx --names names.json --out p.json` -> per keyframe pair: prompt, negative, gen frames, action, retime plan, facing_swaps, no_gen.
   - Wan prompts: subject -> motion -> camera -> scene, concrete verbs, ~50-110 words. LTX: present-progressive, changes only.
   - Camera is LOCKED in generation; add camera moves in post (cleaner, and Rick's camera moves are separate bursts).
   - names.json maps ids to visual descriptions ("the postman in the blue cap"); without it prompts say "the w0".
2. no_gen=true pairs (only a facing swap or tiny lean): skip the generator. Hold key A, hard-cut to key B at the snap frame. Rick does exactly this.
3. facing_swaps on a pair with other motion: don't let the model rotate the card. Best: render an extra key A' (A's pose, B's facing), generate A'->B, and cut A->A' at frame 1-5.
4. After generation: `python3 rickretime.py CLIP.mp4 OUT.mp4 --frames N --plan <retime_plan> --camera post [--push 1.05 --pan 0.02,0]`. It measures the clip's A->B progress and remaps frames (no blending) to Rick's hold -> cubic-out snap -> hold, so a floaty AI ease becomes a Rick snap. Walk pairs use even timing.
5. Several characters in one clip share one retime curve. If two characters must snap at different frames, generate them as separate pairs or accept the shared beat.

- Mouths: every prompt ends "Mouths stay closed, nobody talks or lip-syncs" and the negative adds "talking, lip sync, mouth moving" (rule 635). Quoted speakers via TALK env or --talk "S04:customs" (same as keypose.py) get "<name> talks; everyone else keeps the mouth closed".

## Pending (will update this file)
Codex T166 (AI seam/line-boil fingerprint), T167 (per-3.5 s camera/character burst timing), Antigravity T168/T169 (per-clip motion grammar + plain-English prompts from Rick #04 #10 #12 #22 #24 #34 #35). Also: per-context hold lengths (talking lead vs listener) for the motion thread.

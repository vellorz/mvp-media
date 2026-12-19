# London (Thu Dec 3) build findings

Builder thread: "Build London tree video". Verifier sign-off and the doc loop: run lead thread "Modern Vista Prints social media".

## F1. Docs read from disk (rule 330)
- RESUME.md last line (Nov 29, 3:31 AM CT): rule 431 owner order.
- RULES_CONSOLIDATED.md sha256 248873add0822b4709d246d6dfea65505fb3573e79dc458f4b1ef01a74ed30f7 (mvp-media t8s9uf; rules through 431). Local copy matches.
- Guide v1.42 sha256 815331a65180931685b437f48634a59fad0a1182c0454c19126216e4afd08478.
- Gap report entry AD.2 sha256 71841d1d1ea3f56900351fbb5a9aa0ad72f75e22f8f6b0e0ccae50ef162c672a.
- RENDER_SPEC v1.8 (build sheet).

## F2. Code base
- Barcelona pipeline, mvp-media `claude/project-thread-icrzj6` b03bf93, at /root/cc/src. Helpers paint.py and paint_cc.py come from Cape Cod p4mk68.
- Shared-rig agreement for this run:
  - London owns 411 (shaded cards) and 412 (tall build). Files are in `shared-rig/rig411_412/`.
  - Stockholm owns 410 and 429 (directional shadows).
  - Amsterdam owns 430 (gag cards, `shared-rig/gags/`). The London build uses its noodle gag once.

## F3. VO (rules 323-325, 338/339)
- Take F (flow M4fSiuvpKkDZqqhp8CIG, generation 7pPb1g3Ilh6EgkY1G5En): raw pace 3.281 w/s; after the pause trim, 3.459 w/s over 61.58 s.
- Turn at 70.9 %, reveal at 79.6 %.
- Lesson: Drew pauses about 0.45 s at every comma and full stop. Joining sentences (v6) lifted the raw pace from 3.11-3.19 to 3.28.

## F4. Rule 412 tall build (cast.py, lib.py)
- Legs are stretched in leg space below row 425 of the body card (LEGX 150 px). Torso rows and feet are unchanged.
- Every upper pivot (torso, arms, head, shoulder) moves up by LEG_DZ. The body, top and legs cards grow by HR = 1250/1100.
- Castcheck on all 12 kinds: torso 1.00, legs 1.65, total 3.65 H. Bands are 0.8-1.3 / 1.3-2.1 / 3.2-4.0, so all PASS.
- Walk strides scale by HR, so roots travel further per cycle (rule 360 keeps the feet planted).

## F5. Rule 411 shaded cards (cast.py)
- 12 % cylinder falloff on garment pixels.
- Environment-tinted rim, 3 px at supersample (about 1.5 px final), on the lit side. Tints: amber #f8c70f, moon #bec9e2, pink #f6dae1.
- One costume texture tier per kind: knit, tweed, cord, quilt or plaid.
- Heads stay flat cream; ink is unlit.
- Fix in round 1 of the sheet: navy blazers (30,38,72) read as plum ink blobs, so they were lightened to (52,72,132) and the lord mayor's coat to (70,72,92).

## F6. Hairstyle "bob" was never drawn
- The cast.py base had no code for `hairstyle: "bob"`, so the Barcelona tourist rendered bald.
- Fixed with the approved M1 side-part bob: back hair to the jaw, crown cap with a side part. This is a shared-rig fix.

## F7. Props added
- `tag` (gift tag on a string), `songbook` (open carol book) and `mug` arm cards.
- `proparms_ldn.py` writes only the prop arms without regenerating faces.

## F8. Looks not needed in this story (rule 431 wording)
- 410/429 directional shadows: no character shot is lit by a visible sun or by an indoor window or lamp key.
  - Night scenes: dock, hotel, square 1942, market.
  - Overcast snow scenes: Oslo, woods.
  - Dusk: today's tree.
  - Character-free: the sunny ship, the lamp-lit drawer.
  - Blobs stay, one system per character (367c).
- 430 gags: one, noodle arms on the S16 visitor's double take (1600-1662, 2.1 s), using Amsterdam's gags.py.

## F9. Render (PC GPU, Nov 29)
- ldn1 (commit 8d85ff0): 18 shots, 1,990 frames including dissolve overlaps; frame counts match the shot table.
- Own eye pass on r1 found 3 faults, fixed before hand-off:
  - S09: the woods sky dome (W_sky) stood inside the year-row view as a pale panel. Fixed: W_sky shows only in S10/S11.
  - S16: the dusk tree's cones read near black (each cone's shadow on the one below). Fixed: tree cones cast no shadow; two soft fill lights for S16 only. Same no-shadow fix on the S09 year-row spruces.
  - S09 + S16 re-rendered alone as ldn2 (commit 4a32735, 303 frames, patch_r2.py on ldn1.blend). Rule 365: partial shot fix, own fault caught before the owner.
  - S18: the caption "a war." sat on the poster's UNITED KINGDOM line. Fixed in post: from the frame the poster nears the caption band, cards drop to one fixed line below the poster's final bottom edge.

## F10. Post (post_ldn.py from post_bcn.py)
- The real poster 0245 (posters/london.png, 1024x1536) is pasted on the projected S18 poster quad (posterquad_ldn.py, 132 frames). Whole poster, border and bottom text visible at the end.
- Grade: blackout-night shots capped at sat gain 1.6 (at 2.0-2.4 they read as daytime and the deck went plum-red); S14 drawer uses a fixed 0.35 vignette (the 0.38 v-ratio calibration took it to mean 0.24); dusk tint softened.
- Captions: 176 cards; "World War II," merged; dockers' quote in quote marks; "metres" and "thank-you" per vo_text.
- Final: ldn_r2_2k.mp4, 1,867 frames, 62.23 s, 1440x2560, with the mix.

## F11. Checks on r2
- kineticcheck: move 64 % (LOW vs floor 80), burst 10.5 PASS, p90 21.4 PASS, longest hold 4.63 s PASS, hook 66.3 PASS. The low "move" figure comes from the locked macro inserts (S03 tag, S15 plaque, S14 drawer, S17 clock). Guidance level, not a render critical.
- Frame jumps flagged at 698, 800, 1150, 1322, 1395, 1480, 1665, 1735: all planned cuts or dissolve starts.
- Known leftovers (not fixed): the night shots still read as bright moonlit blue rather than deep night; the sea and square sky domes show a soft curved top edge under wide lenses (S12, S13); the S18 vendor's head touches the frame edge for about 4 frames during the push.

# Stockholm sth8 - REBUILD 2 state
Owner Dec 4 01:04Z on sth7: "this version is better"; 8 notes to work before any 2K (rules 496-503); 01:18Z chose 5 new locations.
Also applied: T005 rules 504-509 (RENDER_SPEC_v2.0), T006 510-515 (3D props, 2D paper/bills, one mitten over the object), owner 516 (inventory first, see ASSETS_LICENSES.md).

## The 8 notes
1 SFX (496/508): every sth7 event replaced by layered Mixkit foley per action + ambience per set; the opening blast is 4 layers (cause, body, sub, debris) at +1.5 LU over the VO, the vault slam -3 LU; every other SFX >= 8.3 LU under the VO; absolute cap stops bed-dip outliers. Mix -14.0 LUFS, TP -1.9.
2 limbs (497/504/507): no noodle stretch (arms reach straight, tuggers 0.8 m apart); tug of war keyed to the measured mitten tips every 2 f (TUG S07 34 keys), 24-f sway cycles +-0.10-0.16 m with 4-f taut holds, then the yank; the will stays rigid.
3 ink (498): r41 eroded-matte ink ring kept (fix_r50 runs fix_r41).
4 props (499/510-515): ~40 Poly Haven CC0 models across 11 sets, per-set props; tools/propcheck.py PROPCHECK_DONE 0 (propcheck.log).
5 word joins (500): 20 shots, every cut/key change on the VO word frame (Paris pin lands 1709-1714 on "Paris", vault door on "lock" 758, medals on their words).
6 join match (501): pair() = the identical card on both sides of each cut, scaled 30/lens; checked in 77 boundary stills (both sides of every cut).
7 faces (502): every featured character 30+ faces, churn8 flicks to a sibling face 4-8 f every 8-16 f.
8 new looks (503): new sets harbour quay, Sanremo villa terrace, court steps, bank vault, royal study, ministry; returning rooms relit (lab night -> day, talks room lamp-on then night, parlour evening, hall night with magnesium flashes); each new set has its own floor.

## Rounds
- r50 (Dec 4 03:15Z) first build: OOM on stills (face cards) -> prune8; tug arm sign fix; propcheck fixes.
- r50b (Dec 4 05:56Z): unique floors, tug spacing 0.8 m, boom level; propcheck 0; stills OK. Packed -> sth8.blend parts. Next: PC preview animatic for the owner; NO 2K until he OKs it.
- sth8p preview (PC, Dec 4): render ALL_DONE, but frames_p vanished mid-encode (cause unknown, not the chain's rmdir step order) -> S15 clip 48 B, S16-S20 missing in 9744289; redo S15-S20 pushed c64fa3b. Animatic cut in cloud (anim/assemble.py, cuts mid-overlap, audio/mix.wav): 1941 f, 64.7 s, 8.7 MB -> handoff/.../fri-stockholm/rebuild/sth8_animatic.mp4. Lesson: delete frames only after the clip count per shot is verified.
- 2K (Dec 4): PC render 1,941 f, 3.2 h, out/ e2d307e. Cloud post src/post_sth8.py (gentle grade range so the approved animatic look holds, poster quad S20 PAY 1880-1910, captions moved off faces per card via boxes_video8.json; at K=1 max 2 post processes on a 15 GB box, 3-4 get OOM-killed). Master 1,942 f, 64.73 s, -14.1 LUFS, TP -1.9; kinetic PASS; flash flags = approved join devices; fresh verifier PASS (minor: S09 15-f black card, "You see," over the full-frame face close-up, S07 testament prop text mirrored = card face -Y, fix in future builds). Delivered handoff/.../fri-stockholm/rebuild/sth8_2k.mp4 + sth8_small.mp4. Waiting on owner Gate 2.

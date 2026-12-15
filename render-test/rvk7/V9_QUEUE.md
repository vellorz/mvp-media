# v9 drop-in queue (Reykjavik pilot, after v8 = chain_rvk7l2 + fix_rvk7l_night run 2)
Order = slot in the chain. Each item has an env off-switch unless noted.
| item | source sha | slot | notes |
|---|---|---|---|
| seatlegs v3b | 7vfm7p d9311c7 | after sitfix (already in 5kt6vs 28f99926) | ASYM=0 FOOTOVAL=0 |
| actpass read v3 + lap pose | 7vfm7p 80f4e98 | after camrick (in 5kt6vs c91b375c) | ACTS=S12_dad:read:771-834:N_journal READWITH=S12_circ0,S12_circ1 (shim) |
| walkbob footfall phase | 7vfm7p 748b727 | after eyeline | BOBPHASE=old |
| camkick whip cap newest-five | 7vfm7p 5e5929a | camkick slot | KICKBASIS=shots = old cap |
| throwfix | 7vfm7p dabe17a | after camrick/actpass, before handsmooth | THROWFIX=0 |
| propkeep | 7vfm7p 837476b | after gesthold, before walkarms | PROPKEEP=0; same ACTS env |
| camrick v13 | alpiq3 fd9712a (sha 5930ea4b; v12 + bigger pull-backs) | camrick6.py slot | same KICKS |
| inkshadow v4 | ygfz4h 492b3ee5 (fc2fcbdb + protect 3) | nofs (comp), sign = -inkside | tubes pass_index 9 in TUBENOMB |
| skinpass | ygfz4h b5a7b42c (E .93 default) | late, before gate | SIDES from key lamp (+1 = shade screen-right; S12 +1), TINTS S12:1.0,.93,.85; round-2 A/B E .93/.95 |
| bodypass | ygfz4h 0e680d3c | with skinpass | BP_E/BP_B (A/B 1.1 vs .9) |
| HATFLAT + bowler v4 | ygfz4h 873b427e / 14dfd730 | hat3d_rick.post (rvk7faces) | |
| mitt16 | ygfz4h 25764414 | after chars built, before gate | idempotent |
| story prop (auto) | sets thread (pending) | after rickfinish_post | STORYPROP_OK n |
| set ink / colour hierarchy / depth | sets thread (pending, Codex T095 #1/#3/#6/#7) | | |
| limb readability gate | motion thread (pending, T095 #8) | clipgate | |
| bodycards16b bean v3 (rule 691a, owner approved Dec 14) | ygfz4h 08e5362b | BODYDIR (c16k extraction) | BEAN16V=2 = old; check standing/seated on first still |
| insertfix f/16 floor + render motion blur OFF | 7vfm7p 5f38f2c | insertfix slot | FMIN=5.6 / MBLUR=1 restore; Rick sets ~sharp, no motion blur (27 frames, 8 videos); check pcrender does not re-enable MB |
| gestphrase (speech-locked lead gestures) | 7vfm7p 8f0af35 | after gesthold, before propkeep | GESTPHRASE=0; ACTS + LEADS; needs sound/vo_v2_narrator690.words.json |
| framecheck (FRAME_PAIR / FRAME_EDGE) | alpiq3 c320d1d cam2/framecheck.py (sha cb29cc61) | clipgate after shot loop | PAIR_LO .42 PAIR_HI .54 EDGE .05/.95 |
| clipgate review diffs | Codex T097 (pending) | clipgate | |

## v10 candidates
- asset library v1 (ajqd7l 8008f04b asset-lib/): alib.place / place_class, 75 Rick-calibrated props; swap raw Poly Haven set props by id (needs system python numpy + opencv-python-headless for rebuilds). Gap AZ.1, guide v2.76.
- sets: S12 floor lamp hides grandma book f797-817 (limbread PROPHID) -> sets thread fix.
- motion 7vfm7p bd6c691: reactpass (after pairturn, +8 deg lean), idlefloor HOLDSWAY, turnpass MINHOLD 3; S10 page off the printer mouth f652 (propkeep, motion thread).
- faces d44c9533 black eyes + guestM mouths: v9 gets them via nofs FACERELINK; v10 should set FACEDIR/look to d44c9533+ directly.
- camera camrick v15 alpiq3 9705bcd (sha 048756a1; supersedes v14 dccf83f; per-frame guard T101): crash push 30 f / punch 22 f, lens-block guard; KICKS same.
- motion propkeep 73e9e03 FACECLEAR (S10 page off printer mouth f652; pass ACTS to propkeep on all blends in v10; check S10 f652 still).
- clipgate T097 (Codex, bridge outbox T097_R1): render-test/rvk7/clipgate_t097.py = clipgate + CROSS (stationary prop vs moving mechanism triangle crossing), support-penetration CLIP for resting props, SHADOWCARD every frame. Cloud nf.blend S12: 20 records vs 53 (same faults, shadow runs merged, +1 CLIP), 60 s. v10: run as GATE=warn beside clipgate, then promote.
- faces inkhead ygfz4h 00118cd8 (uniform head ring .030 HW, INKH_KEYS per shot) replaces inkshadow at the nofs slot in v10.
- motion armclear 7vfm7p 9fddc55 (after elbowpass, before handsmooth; ~10 min/blend; FIX=0 probe).
- faces skinpass SK_AUTO ygfz4h d30ed9d9 (lamp/world tint per side; drop S12 TINTS when on); A/B S06/S11/S12 SK_AUTO 0/1 on PC.
- face-state variety pass (T113 s6): cap half-lidded keys (deadpan/annoyed/neutral/smug) <=1 in 3 states per char per shot; >=1 round-eye or teeth state per reaction beat (keys mapped by faces thread 01:38Z).
- Codex T113 ranked gaps routed: sets s1 harbour light + s3 foreground; motion s2 poses + s7 props; faces s4/s6/s8; camera s5.
- motion 7vfm7p 7e4bd9b: posebeat.py (after posepass/actpass, before listenpass; ACTS), reactpass needs ACTS (shared read); add ACTS S10_printer:read:652-700:G_journal (page obj per pressinsert).
- faces outline REVERSAL (AU.27): inkshadow v4.1 ON again (ygfz4h 954e2048, INKSH_AUTO side from lamp via lightside.py), NO inkhead; run lightside.py per blend and feed its signs to skinpass SIDES. Remove inkshadow_off.txt on PC.
- faces headpass 6491bab3 headroll (pass WORDS + ACTS to headpass); BODYDIR >= e6a51077 (stance cards blegsW1/W2/K1/K2).
- sets harbourlift yzrarr 6a71f892 (HLSETSAT 1.6 on W+D, HLQUAY flags, S11 wall recol, rerun-safe) after rickfinish on day.
- agent specs 2026-12-15_swarm: WALK_SPEC, BODY_SPEC, SHOT_AUDIT (captions missing, sat .24-.30 vs .51-.63, heads 13% vs 22% W, transitions mixed).
- sets propclear faed9935 (lamp group, support check) replaces fc5352b; drop proprevert. faces brows 009efe75 (FACEDIR/look16).
- captions567.py at assembly (rule 567).
- sets fgdress yzrarr 99341523: day order rickfinish_post day -> harbourlift -> storyprop -> fgdress -> propclear.
- sets rickfinish_post a3acceee (interior EXPOADJ +0.3, FINVIG .25): REMOVE expoadd.txt sidecar on PC for v10 (else double lift).

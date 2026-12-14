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
| camrick v12 | alpiq3 e073ee5 (sha 543d8e62) | camrick6.py slot | same KICKS |
| inkshadow v4 | ygfz4h 492b3ee5 (fc2fcbdb + protect 3) | nofs (comp), sign = -inkside | tubes pass_index 9 in TUBENOMB |
| skinpass | ygfz4h 7525d7d4 | late, before gate | SK_E/SK_B/SK_G, SIDES=-inkside, TINTS S12 (values after A/B) |
| bodypass | ygfz4h 0e680d3c | with skinpass | BP_E/BP_B (A/B 1.1 vs .9) |
| HATFLAT + bowler v4 | ygfz4h 873b427e / 14dfd730 | hat3d_rick.post (rvk7faces) | |
| mitt16 | ygfz4h 25764414 | after chars built, before gate | idempotent |
| story prop (auto) | sets thread (pending) | after rickfinish_post | STORYPROP_OK n |
| set ink / colour hierarchy / depth | sets thread (pending, Codex T095 #1/#3/#6/#7) | | |
| limb readability gate | motion thread (pending, T095 #8) | clipgate | |
| bodycards16b bean v3 (rule 691a, owner approved Dec 14) | ygfz4h 08e5362b | BODYDIR (c16k extraction) | BEAN16V=2 = old; check standing/seated on first still |
| clipgate review diffs | Codex T097 (pending) | clipgate | |

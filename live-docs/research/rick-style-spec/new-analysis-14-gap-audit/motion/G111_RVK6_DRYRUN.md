# G111 Dry run of rules 627/629/630 on the rvk6 shot plan
Dec 7 2026 13:54Z. Input: wed-reykjavik/rvk6_shotplan.json (rvk6q sha 870123a4, from the Reykjavik thread). Script: gap-audit/kit/plan92/rvk6_dryrun.py. Research only: nothing changes in the build until the owner approves.

## Prop verbs (classpick + verbplan offsets; facts from VERB_TABLE_RVK + shot plan)
| shot | verb | class -> anchor | key frame | cut_gap | staging (629) |
|---|---|---|---|---|---|
| S04 | kept | gesture -> gifts | f275 | - | INSERT: tight on the prop 25-45 f, contact on the word, 6-16 f crane/pull-out landing on the next phrase |
| S06 | held | prepose -> books, | f349 | 18 | no hand move on the word: pose at the cut / camera + face +1..+5 f |
| S10 | came | reveal -> Journal | f649 | - | no hand move on the word: pose at the cut / camera + face +1..+5 f |
| S11 | went | throw -> home | f711 | 4 | main shot, hand on the word (629 exception) |
| S12 | picked | glint -> books | f847 | 64 | no hand move on the word: pose at the cut / camera + face +1..+5 f |
| S15 | tore | shed -> wrap | f966 | - | no hand move on the word: pose at the cut / camera + face +1..+5 f |
| S15 | found | take -> books. | f991 | - | main shot, hand on the word (629 exception) |
| S17 | got | glint -> one. | f1152 | 78 | no hand move on the word: pose at the cut / camera + face +1..+5 f |
| S20 | held | hit -> back, | f1324 | - | main shot, hand on the word (629 exception) |
| S23 | took | prepose -> Christmas. | f1480 | 14 | no hand move on the word: pose at the cut / camera + face +1..+5 f |
| S27 | homework. | prepose -> homework. | f1682 | 16 | no hand move on the word: pose at the cut / camera + face +1..+5 f |

| join | first VO word after the join | join - word onset (f) |
|---|---|---|
| S03 f125 | but f126 (sentence start) | -1 |
| S04 f177 | You f182 (sentence start) | -5 |
| S06 f309 | So f311 (sentence start) | -2 |
| S07 f363 | and f362 | +1 |
| S08 f492 | But f495 (sentence start) | -3 |
| S09 f537 | Then, f540 (sentence start) | -3 |
| S10 f585 | a f588 (sentence start) | -3 |
| S11 f693 | it f692 | +1 |
| S12 f774 | Families f771 | +3 |
| S15 f894 | That f898 (sentence start) | -4 |
| S16 f1012 | It f1009 | +3 |
| S17 f1070 | books f1067 | +3 |
| S19 f1174 | But f1171 | +3 |
| S20 f1264 | Back f1261 | +3 |
| S21 f1343 | but f1340 | +3 |
| S23 f1451 | so f1448 | +3 |
| S24 f1510 | Today, f1507 (sentence start) | +3 |
| S25 f1558 | is f1552 | +6 |
| S26 f1603 | and f1601 | +2 |
| S27 f1669 | Not f1666 | +3 |

## Reading
- **629 staging.** 7 of 11 prop verbs need NO hand move on the word. They are pre-posed at the cut (held up, took over, homework), glint/accent (got one), reveal (Journal came out) or a paper stream (tore off). Three stay in the main shot: the toss (went), found (take on 'books') and the barrier slam (hit). One becomes an INSERT: the customs stamp on 'gifts'.
- **Known picker limit.** S12 'picked out' with the pen is classed glint, because the pen is held and the cut is 64 f earlier. Rick would circle with the pen, landing -3 f before 'books' (point class). The picker needs a "tool in use" fact.
- **630 joins.** rvk6 is already much closer than rvk4c. Its joins land -5..+3 f of the first word after the join, and most are +3 because the overlap is 6 f. S04 is -5 and S15 is -4, both a little early. S25 (+6) sits mid-sentence on 'is'. The G109 rvk4c numbers (median -3.5, often 8-20 f early) are from the older cut and overstate the current gap. Note: the plan's word frames carry the Reykjavik +0.1 s shift.
- 14:00Z: classpick gained a tool_in_use fact (tkrtgf 6046cca); S12 now = point -> books f844, main shot.

# Rick-style facial expression library (Nov 22 2026)

Code: mvp-media branch claude/project-thread-v7vnb2, commit 91d1fe0, engine/cartoon-3d/render/blender/det/expressions.py (built on Detroit det7 tip b54a72c, shoulder fix included).
Source: 868 labelled face changes in 7 Rick videos (#03 #04 #10 #12 #14 #22 #24, new-analysis-2/*/merged.json), 2 reference crops per face (ref-crops/), checked by eye. Style only; no Rick pixels in the rig or the repo.

## How builders use it
- cast.json, per character: `"library": "all"` (or a list of names). Faces the character already has keep their recipe.
- Scene code: `faces(ch,[(f,"smug"),(f+20,"panic"),...])` as before. A missing name falls back to the same family (lib.face).
- Sheet: `python3 exprsheet.py picks.json <out>` (rule 329/330 side-by-side).
- Characters without "library" render exactly as before, so renders in flight are unaffected.

## Catalogue and rule-330 check (PASS = drawn components match the Rick refs by eye; INFERRED = under 3 Rick labels)

| face | eyes | brows | mouth | extras | Rick evidence | check |
|---|---|---|---|---|---|---|
| neutral | dot | none | line |  | Rick: 8 labels in videos #03, #12, #14, #22, #24 | PASS |
| deadpan | lid | none | line |  | Rick: 61 labels in videos #03, #04, #10, #12, #14, #22, #24 | PASS |
| sleepy | lidlow | none | line |  | Rick: 2 labels in videos #03 | INFERRED: tired half-lid, 2 labels |
| smug | lid | none | smirk |  | Rick: 26 labels in videos #03, #04, #12, #14, #22, #24 | PASS |
| smug_grin | lid | none | toothy |  | Rick: 9 labels in videos #03, #04, #24 | PASS |
| skeptical | lid | Lraise | line |  | Rick: 28 labels in videos #03, #04, #10, #12, #14, #22, #24 | PASS |
| side_eye | sideR | none | smirkR |  | Rick: 23 labels in videos #03, #04, #10, #12, #14, #22, #24 | PASS |
| look_up | ringup | Lup | o |  | Rick: 4 labels in videos #04, #10, #22, #24 | PASS |
| look_down | lookdown | none | line |  | Rick: 6 labels in videos #03, #10, #12, #22, #24 | PASS |
| determined | lidstern | none | smirk |  | Rick: 2 labels in videos #04, #24 | INFERRED: 2 labels |
| smile | dot | none | smile |  | Rick: 11 labels in videos #10, #12 | PASS |
| happy | happy | none | smile |  | Rick: 18 labels in videos #03, #10, #12, #22, #24 | PASS |
| content | closed | none | smile |  | Rick: 6 labels in videos #04, #12, #14, #24 | PASS |
| laugh | happy | Lup | laugh |  | Rick: 14 labels in videos #04, #12, #14, #24 | PASS |
| cry_laugh | happy | Lworry | toothy | tears+blushR | Rick: 6 labels in videos #14 | PASS |
| grin | dot | none | toothy |  | Rick: 20 labels in videos #03, #04, #10, #14, #22, #24 | PASS |
| open_smile | dot | Lup | dsmile |  | Rick: 4 labels in videos #03, #12, #14, #22 | PASS |
| manic_grin | ring | Lup | toothy |  | Rick: 7 labels in videos #03, #10, #12 | PASS |
| wink | wink | none | smirk |  | Rick: 4 labels in videos #04, #14, #24 | PASS |
| wink_grin | wink | none | toothy |  | Rick: 5 labels in videos #03, #04, #22 | PASS |
| proud | happy | none | smile | blushR | Rick: 8 labels in videos #04, #10, #12, #14 | PASS |
| cool_shades | dot | none | toothy | shades | Rick: 3 labels in videos #24 | PASS |
| tongue | lid | none | tongue |  | Rick: 1 labels in videos #22 | INFERRED: 1 label (#22) |
| surprise | ring | Lup | o |  | Rick: 15 labels in videos #04, #10, #14, #22 | PASS |
| shock | pin | Lup | O |  | Rick: 13 labels in videos #03, #04, #22, #24 | PASS |
| startle | tinyw | none | o |  | Rick: 4 labels in videos #03, #10, #24 | PASS |
| worried | ring | Lworry | wavy |  | Rick: 13 labels in videos #03, #04, #10, #12, #22 | PASS |
| nervous | dot | Lworry | grit | sweat | Rick: 10 labels in videos #03, #10, #12, #14, #24 | PASS |
| panic | ring | Lup | grit | sweat | Rick: 8 labels in videos #10, #12, #14, #22, #24 | PASS |
| stunned | pin | none | wavy |  | Rick: 6 labels in videos #12, #14 | PASS |
| dazed | spiral | none | wavy |  | Rick: 8 labels in videos #03, #04, #10, #14, #22, #24 | PASS |
| hypnotized | hypno | none | line |  | Rick: 3 labels in videos #24 | PASS |
| hypnotized_lids | hypnolid | none | line |  | Rick: #24 f1622 (lids lower over the hypnotized eyes) | PASS |
| sad | dot | Lworry | frown |  | Rick: 8 labels in videos #12, #14, #22 | PASS |
| sad_tears | lidsad | Lworry | frown | tear1 | Rick: 7 labels in videos #14 | INFERRED: Rick shows tears only on cry-laugh; sad version inferred |
| sigh | closed | Lworry | sigh |  | Rick: 2 labels in videos #12, #24 | PASS |
| frown | lid | Lflat | frown |  | Rick: 9 labels in videos #03, #04, #10, #12, #14 | PASS |
| annoyed | lid | Langry | frown |  | Rick: 8 labels in videos #03, #12, #14, #24 | PASS |
| closed_annoyed | closed | Langry | line |  | Rick: 2 labels in videos #03, #12 | PASS |
| stern | lidstern | Langry | line |  | Rick: 17 labels in videos #12, #14, #22, #24 | PASS |
| angry | dot | Langry | frown |  | Rick: 8 labels in videos #03, #04, #14, #22 | PASS |
| angry_squint | squint | Langryhv | grit |  | Rick: 7 labels in videos #03, #04, #22 | PASS |
| shout | squeeze | Langryhv | shout |  | Rick: 12 labels in videos #04, #10, #14, #22 | PASS |
| rage | lidstern | Langryhv | grit | vein+gloom | Rick: 6 labels in videos #03, #22, #24 | PASS |
| rage_red | rage | Langryhv | frown | redglow | Rick: 1 labels in videos #24 | INFERRED: 1 label (#24) |
| squeeze | squeeze | none | grit |  | Rick: 7 labels in videos #03, #04, #10, #14 | PASS |
| wince | onesquint | Lworry | grit |  | Rick: 10 labels in videos #03, #10, #12, #14, #24 | PASS |
| squint | squint | Lflat | line |  | Rick: 15 labels in videos #03, #04, #12, #14, #22 | PASS |
| asleep | sleep | none | o | zzz | Rick: 9 labels in videos #10, #14, #22, #24 | PASS |
| whistle | closed | none | whistleo |  | Rick: 3 labels in videos #03 | PASS |
| blink | closed | Lflat | line |  | Rick: 53 labels in videos #03, #04, #10, #12, #14, #22, #24 | PASS |

## Known gaps
- Brows: library faces use new "L" brows 40 px lower than the rig brows, because the rig brows land on the hairline and disappear (visible in Detroit/DC heads). Older faces keep the old brows.
- Rick eyes read a little larger relative to the head than the Detroit rig; DC already uses 1.6x eyes. Not changed here.
- Talk visemes stay per character (talkA-D); mouths change on narration too (guide v1.3).
- Label noise: about 1 in 3 labelled frames show a different character; refs were hand-picked from crops.

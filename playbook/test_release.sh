#!/bin/bash
# test_release.sh: the gate must refuse every gap and say GO only when nothing is missing
R="python3 $(cd "$(dirname "$0")" && pwd)/release.py"; cd "$(mktemp -d)"; n=0; f=0
ok() { n=$((n+1)); "$@" > o.txt 2>&1 || { f=$((f+1)); echo "SHOULD PASS: $*"; cat o.txt; }; }; no() { n=$((n+1)); "$@" > o.txt 2>&1 && { f=$((f+1)); echo "SHOULD REFUSE: $*"; cat o.txt; }; }
no $R gate render; no $R init v 9 S01:0-4 S02:6-9; ok $R init v
echo "VERDICT: PASS" > d.md; echo "VERDICT: FAIL" > x.md; echo v > v.wav; echo a > a.blend; echo b > b.blend; echo film > f.mp4
no $R doc place x.md; no $R gate voice; for i in place unique evidence shown script plan; do ok $R doc $i d.md; done; ok $R gate voice; printf 'VERDICT: PASS\nTikTok: NOT RUN, login wall\n' > e.md; ok $R doc evidence e.md; no $R gate voice; ok $R owner unseen 'go ahead for this one' --at 2026-12-24T10:00Z; ok $R gate voice
no $R run pace -- echo PACE PASS; ok $R file voice v.wav; ok $R run pace -- echo PACE PASS; ok $R run words -- true; ok $R run voicecheck -- echo PASS v
no $R gate render; no $R init other; ok $R init v 9 S01:0-4 S02:5-9; ok $R gate voice; no $R run plan_checks -- printf '== plan check a: PASS\n== plan check b: NOT RUN\n'; no $R waive plan_checks --line NOT --who Q --frames 0-9 --why "because I looked"; no $R run lines -- echo 'ACTLINE FAIL, 3 lines'; ok $R run plan_checks -- echo '== plan check a: PASS'; ok $R run lines -- echo 'ACTLINE OK, 3 lines'
look() { $R look $1 $2 --who $3 --frames $4 --verdict PASS --why "he wants the tart, so he reaches" --rick "video 10 frames 1178-1205"; }
no look S01 first Q 0-4; ok $R blend S01 a.blend --builder B; ok $R blend S02 b.blend --builder B --oldrig
no look S01 first B 0-4; no look S01 first Q 1-4; ok look S01 first Q 0-4; no look S01 second Q 0-4; ok look S01 second V 0-4
no $R run hopcheck S01 -- echo 'HOP a OK 0 people'; for c in "check:== p01" "hopcheck:HOP a OK 2 people" "armface:done" "popcheck:POPS a 0" "socketcheck:SOCKET a OK 2 people"; do ok $R run ${c%%:*} S01 -- echo "${c#*:}"; done; no $R gate render S01; ok $R run limbchecks S01 -- printf 'LIMBCHECKS OK\n'; ok $R gate render S01; no $R gate render
no $R run popcheck S01 -- printf 'POPS a 1\n'; no $R gate render S01; no $R waive popcheck S01 --line 'POPS a 1' --who B --frames 1-2 --why "a lamp comes on here"; ok $R waive popcheck S01 --line 'POPS a 1' --who V --frames 1-2 --why "a lamp comes on here"; ok $R gate render S01
no $R run limbchecks S02 -- printf 'STEPCHECK NOT RUN no table\nLIMBCHECKS OK\n'; no $R run limbchecks S02 -- printf 'ARMJUMP FAIL 2\nLIMBCHECKS FAIL\n'; no $R gate render S02; ok $R run limbchecks S02 -- printf 'INSERTCHECK NOT RUN 0 pairs tested\nLIMBCHECKS OK\n'; ok look S02 first Q 5-9; ok look S02 second V 5-9; ok $R gate render; no $R gate deliver
ok $R file film f.mp4; for c in "hookgate:ok" 'viewcheck:"verdict": "PASS"' "cutrate:ok" "rickcam:ok" "audiogate:AUDIOGATE PASS" "premium:PREMIUM PASS" "knockcheck:PASS" "castgate:CASTGATE PASS no quoted lines"; do ok $R run ${c%%:*} -- echo "${c#*:}"; done
no $R gate deliver; ok look film first Q 0-9; ok look film second V 0-9; ok $R gate deliver; no $R gate post; ok $R owner film "yes, post it" --at 2026-12-24T18:00Z; ok $R gate post
echo c >> a.blend; no $R gate render S01; no $R gate deliver; printf a'\n' > a.blend; ok $R gate deliver; echo >> logs/hopcheck_S01.txt; no $R gate deliver; echo g >> f.mp4; no $R gate post
echo "$n cases, $f wrong"; [ $f = 0 ]

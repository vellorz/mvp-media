#!/bin/bash
# gates_j1.sh BLEND CONTACTS OUTDIR: every check from the chain's end block + gates.sh, 4 at a time (one CPU each), one summary line each.
B=$1; CT=$2; O=$3; H=${H:-/home/user}; W=$H/w; mkdir -p $O
PY=$H/bpyenv/bin/python; MO=$W/8no9kp/mockrun/motion; RP=$W/40i0lc/rick-pop; CF=$W/8lsacm/charfix; A=$W/9j1jvm/mockrun-assembly; L=$W/rnzi6r/mockrun-2026-12-19/lead
CUES=$L/plan/lisbon_cues_lead.json; WORDS=$L/vo/take2_final.words.json; IGN='^win_hole|^fx_|FX|haze|dust|_src$'
# walkrig names the legs of a character's 2nd/3rd walk window wleg+1.001...; the stock limbcheck does not know them and reports "legs x0".
# Same check, name pattern widened, plus a hard FAIL when more than two leg curves are on screen at once.
sed -e "s/re.fullmatch(r'wleg\[+-\]1',n)/re.fullmatch(r'wleg[+-]1(\\\\.\\\\d+)?',n)/" -e "s/^\( *\)if len(legsrc)!=1: .*/&\n\1if sum(n.startswith('wleg') for n in legs)>2: bad.append('walk legs x%d'%len(legs))/" $RP/limbcheck.py > $O/limbcheck_multi.py
cp $A/journeys/J1/camfollow_size.py $O/
cat > $O/list <<EOL
coplanar $RP/coplanar.py --min-area 0.002 --ignore '$IGN'
limbcheck_stock $RP/limbcheck.py --step 1
limbcheck_multi $O/limbcheck_multi.py --step 1
contactcheck $RP/contactcheck.py --step 1
attachcheck $RP/attachcheck.py
limbcount $MO/limbcount.py $O/limbs.json
legjoin $MO/legjoin.py $O/legjoin.json
limbroot $MO/limbroot.py $O/limbroot.json --contacts $CT
shouldergap $MO/shouldergap.py $O/shoulder.json
armpose $MO/armpose.py $O/armpose.json --contacts $CT
propground $MO/propground.py $O/propground.json
hipjoin $MO/hipjoin.py $O/hipjoin.json
footlock $MO/footlock.py $O/footlock.json
lipflap $CF/checks/lipflap.py $CF/talk/quotes_lisbon.json $O/lipflap.json
talkcheck $MO/talkcheck.py $CUES $WORDS $O/talkcheck.json
handjitter $MO/handjitter.py $O/handjitter.json --contacts $CT --cues ${HJCUES:-600-655}
blcollide $MO/blcollide.py --contacts --out $O/blcollide.json
camprobe $A/camprobe.py $A/journeys/J1/camplan_J1.json
screencheck $A/screencheck.py $A/journeys/J1/camplan_J1.json $CT $O/screen.json
camfollow $O/camfollow_size.py $A/journeys/J1/camplan_J1.json $O/camfollow.json
linkfix $A/linkfix.py
armcap $MO/armcap.py $O/armcap.json
EOL
export PY MO B O
xargs -P 4 -a $O/list -d '\n' -I{} bash -c 'set -- {}; n=$1; shift; $PY $MO/bpyrun.py -- $B "$@" > $O/$n.log 2>&1' 2>/dev/null
while read n _; do echo "$n: $(grep -aE 'PASS|FAIL|OK|faults|pairs|found|flags|SCREENCHECK|LINKCHECK|Error' $O/$n.log | tail -1 | cut -c1-200)"; done < $O/list | tee $O/SUMMARY.txt

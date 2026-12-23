#!/bin/bash
# finish2_j4.sh PART : version 2 last steps (owner notes Dec 22 02:31Z). chain_PART/out.blend -> chain_PART/final.blend. env OUT LPASS EMBED STANCEPLAN(optional json) HANDS(optional limbfix --hand list)
# order: side heads keep a three-quarter face (C) > standing cards (C) > legs (M legfix) > limbs + far arm (M limbfix) > light pass > last frame > see-through limit > camera reframe (K) > contacts + plan embedded
cd /home/user; p=$1; J=/home/user/mvp-media/mockrun-assembly/journeys/J4; D=$OUT/chain_$p; T=$D/fin; mkdir -p $T
M=${MO2:-/home/user/w/8no9kp_m3/mockrun/motion}; C=${CF2:-/home/user/w/8lsacm_c2/charfix}; PY=/home/user/bpyenv/bin/python; RUN="$PY $M/bpyrun.py --"
export BODYDIRS=${BODYDIRS:-$C/kit_cast2/bodycards:$C/kit_draft/bodycards:/home/user/kit_j4/bodycards}
CT=$OUT/j4$p.contacts.json; s(){ n=$1; shift; { "$@"; } > $T/$n.log 2>&1; echo "$n $(date +%T) $(grep -aE '^[A-Z_]+ ?(OK|PASS|FAIL)|_OK|Error|broke' $T/$n.log | tail -1 | cut -c1-170)"; }
export FACEDIRS=$C/kit_cast2/face2cards:$C/kit_lisbon/face2cards:$C/kit_draft/face2cards:/home/user/kit_j4/face2cards
if [ -z "${TAIL:-}" ]; then      # TAIL=1: only the steps after K's reframe again (start = fin/r.blend or fin/pre.blend)
if [ -z "${FROM2:-}" ]; then      # FROM2=1: start at the limb step with fin/2.blend as it is (only hands or props changed)
s facedir $RUN $D/out.blend $C/bl_facedir.py $T/fd.blend; [ -s $T/fd.blend ] || cp $D/out.blend $T/fd.blend      # face, coat front and toes point the same way (C)
s sideface $RUN $T/fd.blend $C/bl_sideface.py $T/0.blend all; [ -s $T/0.blend ] || cp $T/fd.blend $T/0.blend
[ $p = b ] && { export KITS=$C/kit_lisbon:$C/kit_cast2:$C/kit_draft; s bite $RUN $T/0.blend $C/bl_act.py $T/0b.blend $C/plans/boy_bite.json; [ -s $T/0b.blend ] && cp $T/0b.blend $T/0.blend; s family $RUN $T/0.blend $C/bl_act.py $T/0f.blend $C/plans/family_run.json; [ -s $T/0f.blend ] && cp $T/0f.blend $T/0.blend; }      # chew, surprise, best ever with crumbs (C)
s headseat $RUN $T/0.blend $C/bl_headseat.py $T/0h.blend; [ -s $T/0h.blend ] && cp $T/0h.blend $T/0.blend
s stance $RUN $T/0.blend $C/bl_stance.py $T/1.blend ${STANCEPLAN:-$J/stanceplan.json}; [ -s $T/1.blend ] || cp $T/0.blend $T/1.blend
cp $T/1.blend $T/2.blend      # M's legfix.sh steps; its re-checks run in gates_j4.sh, side by side, on the final file
for g in walkstance legjoin hipjoin armcap legmatch kneefix; do SWMIN=122 s $g $RUN $T/2.blend $M/$g.py $T/$g.json --fix $T/2.blend; done
s hipover $RUN $T/2.blend $J/hipover.py $T/2.blend      # hips over the feet (owner 0:32, 0:34)
fi
if [ -z "${FROM3:-}" ]; then      # FROM3=1 (with FROM2=1): limbs are done, start at fin/3.blend (hands-on props, sleeves, details, light)
i=0; LST=; for g in ${GROUPS_:?}; do i=$((i+1)); LST=$LST,$T/L$i.blend      # GROUPS_ = "CHAR,CHAR,.. CHAR,.." people who touch each other stay in one group
{ $RUN $T/2.blend $J/limbshard.py cut $T/c$i.blend $g; bash $M/limbfix.sh $T/c$i.blend $CT $T/L$i.blend ${HANDS:+--hand $HANDS}; SWMIN=116 $RUN $T/L$i.blend $M/kneefix.py $T/kn$i.json --fix $T/L$i.blend; $RUN $T/L$i.blend $J/limbshard.py note $T/L$i.blend.scene.json; } > $T/limb$i.log 2>&1 & done; wait
grep -haE "BROKE|^CHECK .*FAIL" $T/limb*.log | cut -c1-170
s limbmerge $RUN $T/2.blend $J/limbshard.py merge $T/3.blend ${LST#,}
$PY - $CT $T/3.blend.contacts.json $T/L*.blend.contacts.json <<'P'
import json, sys, re       # each group's own contacts win over the original list
base, out, *ps = sys.argv[1:]; ev = json.load(open(base)); 
for i, p in enumerate(ps):
    sh = json.load(open(p)); sh = sh.get('events', sh) if isinstance(sh, dict) else sh
    ev += [e for e in sh if e not in ev]
json.dump(ev, open(out, 'w'), indent=1); print('contacts', len(ev))
P
fi
CT=$T/3.blend.contacts.json
F=$D/final.blend; cp $T/3.blend $F
s hipsocket $RUN $F $J/hipsocket.py $T/hs.blend; [ -s $T/hs.blend ] && cp $T/hs.blend $F      # leg tops always behind the coat (owner 20:47Z)
[ $p = b ] && { s palm $RUN $F $J/palm.py $T/pm.blend J4_tart_boy=S12_boy:h3-1 J4_tart_boy_bitten=S12_boy:h3-1 J4_tart_S15=S13_boy:h31 J4_ladle_mum=S12_family1:h3-1:grip; [ -s $T/pm.blend ] && cp $T/pm.blend $F; }      # the tart lies in the painted hand
[ $p = a ] && { s taketart13 $RUN $F $J/taketart13.py $T/t13.blend $CT; [ -s $T/t13.blend ] && cp $T/t13.blend $F      # one arm takes, tastes and puts back; same dress; legs on the first frame (verifier)
s palm $RUN $F $J/palm.py $T/pm.blend J4_tart_shopman=S13_shopman:h3-1 J4_basket_S12=S12_extra1:h31:hang=.215; [ -s $T/pm.blend ] && cp $T/pm.blend $F; s tiltin $RUN $F $J/tiltin.py $T/ti.blend J4_tart_shopman:J4_tray_S13_tart1:1046:1071; [ -s $T/ti.blend ] && cp $T/ti.blend $F; }
s sleeves $RUN $F ${SLV:-$C/sleeves.py} $T/slv.blend --roll 1; [ -s $T/slv.blend ] && cp $T/slv.blend $F; s sleevecheck $RUN $F ${SLV:-$C/sleeves.py} x --check --roll 1      # rolled band above the elbow (C, owner 0:25, plan A1)
s details $RUN $F $J/details.py $F $p      # crumbs, sugar, custard, napkin
FO=${FOL:-/home/user/w/foliage}; s foliage $RUN $F $FO/foliage_pass.py $T/fol.blend; [ -s $T/fol.blend ] && cp $T/fol.blend $F      # real leaves instead of green balls (owner, row 54)
s lightpass $RUN $F $J/lightpass.py ${LPASS:?} $F
[ $p = a ] && s lastframe $RUN $F $J/lastframe.py $F 1001 S12_extra
[ $p = b ] && s lastframe $RUN $F $J/lastframe.py $F 1210 S12_family
[ $p = a ] && s reframe $PY -I ${KF:-/tmp/cam/camfollow}/reframe.py $F ${KF:-/tmp/cam/camfollow}/plan/camera_plan.json $T/r.blend --shots S12 && [ -s $T/r.blend ] && cp $T/r.blend $F
cp $F $T/pre.blend; fi
CT=$T/3.blend.contacts.json; F=$D/final.blend; [ -n "${TAIL:-}" ] && cp $T/pre.blend $F
[ $p = a ] && KIT=$C/kit_lisbon/face2cards LIPDIR=$C QUOTES=$M/talk/quotes_lisbon_v2.json s shopface $RUN $F $J/shopface.py $T/sf.blend && [ -s $T/sf.blend ] && cp $T/sf.blend $F      # same shop man's face as in S18/S19/S25, and he says "burnt" with his mouth
[ $p = a ] && cp $J/reframe_pan.py ${KF:-/tmp/cam/camfollow}/ && s keepall $PY -I ${KF:-/tmp/cam/camfollow}/reframe_pan.py $F $J/reframe_j4_S12.json $T/rp.blend --shots S12 && [ -s $T/rp.blend ] && cp $T/rp.blend $F      # the follower stays in the picture behind the woman (K, owner 0:32)
s tartspots $RUN $F $J/tartspots.py $F      # burnt patches, not three dots (a skull in S15)
[ $p = b ] && cp $J/reframe_pan.py ${KF:-/tmp/cam/camfollow}/ && s keepall $PY -I ${KF:-/tmp/cam/camfollow}/reframe_pan.py $F $J/reframe_j4_S16.json $T/rp.blend --shots S16 && [ -s $T/rp.blend ] && cp $T/rp.blend $F      # grandmother's face stays in the picture at the end
[ $p = b ] && s join $PY -I ${KJ:-/home/user/w/k_new/camfollow}/shots/j4join.py $F $T/jj.blend && [ -s $T/jj.blend ] && cp $T/jj.blend $F      # S15 > S16 one calm move, no jump back (K)
[ $p = a ] && COATS=$C/kit_lisbon/bodycards s shopcoat $RUN $F $J/shopcoat.py $T/sc.blend && [ -s $T/sc.blend ] && cp $T/sc.blend $F      # same coat drawings as S18/S19/S25 (C)
[ $p = a ] && s keepall13 $PY -I ${KF:-/tmp/cam/camfollow}/reframe_pan.py $F $J/reframe_j4_S13.json $T/rp13.blend --shots S13 && [ -s $T/rp13.blend ] && cp $T/rp13.blend $F      # both men and the tray stay in the picture while the tart goes back
SH=${SHADOW:-/home/user/w/shadow/shadowfix.py}; s shadow $RUN $F $SH $F $T/sh.blend; [ -s $T/sh.blend ] && cp $T/sh.blend $F      # track S @40c203107: the floor shadow has the same feet and leg gap as the person
s shadowcheck $RUN $F $SH $F check
[ $p = b ] && s boychew $RUN $F $J/boychew.py $T/bc.blend && [ -s $T/bc.blend ] && cp $T/bc.blend $F      # chewing mouth moves, no nose-like cheek line
[ $p = a ] && s soot $RUN $F $J/soot.py $F      # smudge from the oven stays on his cheek
[ $p = b ] && s custard $RUN $F $J/details.py $F c      # custard on both cheeks after the bite, stays in S16
s worn $RUN $F $M/worn.py $T/worn.json --contacts $CT --fix $T/w.blend ${POPS:+--pop $POPS}; [ -s $T/w.blend ] && cp $T/w.blend $F      # heads bounce on steps, hats and hanging things spring back (M)
s orphan $RUN $F $J/orphancheck.py --fix $T/or.blend; [ -s $T/or.blend ] && cp $T/or.blend $F      # rims of a hidden tray stayed in the picture (M)
s laststep $RUN $F $J/laststep.py $T/ls.blend; [ -s $T/ls.blend ] && cp $T/ls.blend $F      # knee snapped straight in one frame at the end of a walk
[ $p = b ] && s taketart $RUN $F $J/taketart.py $T/tt.blend $CT && { $RUN $T/tt.blend $J/palm.py $T/tt2.blend J4_tart_boy=S12_boy:h31 J4_tart_boy_bitten=S12_boy:h31; $RUN $T/tt2.blend $J/tiltin.py $F J4_tart_boy:J4_tray_S12_tart1:1110; } > $T/palm2.log 2>&1      # the boy really takes the tart off the tray
[ $p = b ] && { s verifierfix $RUN $F $J/verifierfix_b.py $T/vf.blend; [ -s $T/vf.blend ] && cp $T/vf.blend $F; s hipsocket2 $RUN $F $J/hipsocket.py $T/hs2.blend; [ -s $T/hs2.blend ] && cp $T/hs2.blend $F; }      # push-off before the run; coin, ladle, cut-off arm out (verifier)
[ $p = b ] && s overfeet $RUN $F $J/overfeet.py $T/of.blend 1203 1209 S12_boy,S12_family2 && [ -s $T/of.blend ] && cp $T/of.blend $F      # boy and father come to rest over their own feet
[ $p = a ] && s checkfix $RUN $F $J/checkfix_a.py $T/cf.blend && [ -s $T/cf.blend ] && cp $T/cf.blend $F      # moustache mouth on the basket woman, knee snap, reach-out arm (checks thread)
s standsocket $RUN $F $J/standsocket.py $T/ss.blend; [ -s $T/ss.blend ] && cp $T/ss.blend $F      # tops of STANDING legs behind the coat (black dots in the shirt that came and went)
s fxclean $RUN $F $J/fxclean.py $F
s hemclean $PY $J/hem_clean.py $F $T/hc.blend; [ -s $T/hc.blend ] && cp $T/hc.blend $F      # leg stubs painted into the coats (Q)
s passlimit $RUN $F $J/passlimit.py $F
s embed $RUN $F ${EMBED:?} $CT $J/camplan_j4$p.json
[ $p = a ] && { s sleeves2 $RUN $F ${SLV:-$C/sleeves.py} $T/sl2.blend --roll 1; [ -s $T/sl2.blend ] && cp $T/sl2.blend $F; s hipsocket3 $RUN $F $J/hipsocket.py $T/hs3.blend; [ -s $T/hs3.blend ] && cp $T/hs3.blend $F; s firstlegs $RUN $F $J/firstlegs.py $T/fl.blend 931 S12_extra1 S12_extra2 S12_extra3; [ -s $T/fl.blend ] && cp $T/fl.blend $F; }      # sleeves slipped off when he shrugs f1049-1074; loose legs on f931 (only visible at full size)
s blisterdown $PY $J/blisterdown.py $F $T/bd.blend; [ -s $T/bd.blend ] && cp $T/bd.blend $F      # burn marks sit on the custard (Q, only visible at 1440)
echo FINISH2_DONE

#!/bin/bash
# CLOUD port of chain_rvk7r.bat (owner Dec 16 03:43Z: when the PC is off the cloud takes over at once; PC again if it comes back).
# Same passes, same order, same env as chain_rvk7r.bat; CPU render at 1080x1920 (PCT=75), FAST off.
# Usage: cloud_rest.sh WORKDIR [prep|gate|render SHOTLIST|all]
#   WORKDIR must hold rvk7n_day.blend rvk7n_interior.blend rvk7n_night.blend (unpacked from render-test/rvk7/pack_7n parts).
#   prep   = build rvk7r_day/interior + rvk7n_nightx and run every rest pass (once; marker rest_prep.ok)
#   gate   = per-shot headseat + clipgate -> WORKDIR/gate_ok.txt ("blend shot" per passing shot)
#   render = pcrender_cloud.py on the listed shots (or RANGES env) -> WORKDIR/frames_7r, resume-safe; run in <=2 h background chunks
set -u
W=$(readlink -f "$1"); STEP=${2:-all}; shift 2 2>/dev/null || shift 1
B=${B:-/tmp/bl/blender-4.2.23-linux-x64/blender}
S=$(dirname "$(readlink -f "$0")")
REPO=$(git -C "$S" rev-parse --show-toplevel)
R=$W/rvk3; LOG=$W/chain_7r_cloud.log
FACESHA=${FACESHA:-56393cfc}; INKSHA=${INKSHA:-bbe12c42}; T=${T:-4}
export FAST=0 PCT=${PCT:-75} SPP=${SPP:-16}
# cloud takeover: the pilot shots render here too (PC freed before the v10 render): S04 S08 day, S09 interior, S12 night (rvk7n_night)
DAYSH="S02 S04 S06 S07 S08 S11 S17"; INTSH="S03 S09 S10 S15 S16 S19 S21 S23 S24"; NXSH="S20 S25 S26 S27"; NSH="S12"
D=$W/rvk7r_day.blend; I=$W/rvk7r_interior.blend; N=$W/rvk7n_night.blend; X=$W/rvk7n_nightx.blend
log(){ echo "$(date -u +%FT%TZ) $*" >> "$LOG"; }
bl(){ "$B" -b "$1" -t $T -P "${@:2}" >> "$LOG" 2>&1; }
mkdir -p "$R"
for f in pcrender.py pcencode.py; do [ -s "$R/$f" ] || git -C "$REPO" show origin/claude/project-thread-tegld4:render-test/rvk3/$f > "$R/$f"; done
arch(){ # $1 sha $2 dir $3.. paths  (faces branch ygfz4h)
  [ -f "$2/.ok_$1" ] && return; mkdir -p "$2"; git -C "$REPO" fetch -q origin claude/project-thread-ygfz4h
  git -C "$REPO" archive --format=tar "$1" "${@:3}" | tar -x -C "$2" && echo ok > "$2/.ok_$1"; }
arch $FACESHA "$W/c16r" costumes16 render-test/rvk3/bodycards16b render-test/rvk3/face2cards render-test/rvk3/look16 gap-audit/kit/face2
arch $INKSHA "$W/c16n" gap-audit/kit/face2/ink
HS=$W/c16r/gap-audit/kit/face2/headseat.py
restmotion(){ bash "$S/restmotion.sh" "$B" "$1" "$S/assets" >> "$LOG" 2>&1; } # 7vfm7p ebc80f39 v2 vendored
prep(){
  [ -f "$W/rest_prep.ok" ] && { log PREP_SKIP; return; }
  log PREP_START; cp -f "$W/rvk7n_day.blend" "$D"; cp -f "$W/rvk7n_interior.blend" "$I"
  bl "$N" "$S/rickfinish_post.py" -- MODE=night GLOWMIX=-0.35 SAVE="$X"
  bl "$X" "$S/nightext.py" -- SAVE="$X"
  bl "$D" "$S/nightext.py" -- NXSHOTS=S02,S17 NXMATTE=0 NXQC1=.46,.43,.39 NXQC2=.36,.34,.31 NXFLOOROBJ= SAVE="$D"
  export FACEDIR=$W/c16r/render-test/rvk3/face2cards LOOKDIR=$W/c16r/render-test/rvk3/look16 BODYDIR=$W/c16r/render-test/rvk3/bodycards16b C16=$W/c16r CASTJSON=$S/cast.json
  for f in "$D" "$I" "$X"; do bl "$f" "$W/c16r/gap-audit/kit/face2/restcards.py" -- "$f"; done
  for f in "$D" "$I" "$X"; do restmotion "$f"; done
  HS_SHOTS=S02,S06,S07,S11,S17 bl "$D" "$HS" -- "$D" FIX
  HS_SHOTS=S03,S10,S15,S16,S19,S21,S23,S24 bl "$I" "$HS" -- "$I" FIX
  HS_SHOTS=S20,S25,S26,S27 bl "$X" "$HS" -- "$X" FIX
  bl "$D" "$S/restage.py" -- SAVE="$D"
  export DIVEHOLD=0 KEEP= KICKS=S11:746
  SHOTS=S02,S17 bl "$D" "$S/camrick163.py" -- "$D"
  SHOTS=S03,S15,S16,S19,S21,S23,S24 bl "$I" "$S/camrick163.py" -- "$I"
  SHOTS=S20,S25,S26,S27 bl "$X" "$S/camrick163.py" -- "$X"
  unset DIVEHOLD
  for f in "$D" "$I" "$X"; do bl "$f" "$S/cam2/divehold.py" -- "$f"; done
  bl "$D" "$S/cam2/pairfix.py" -- "$D" S02; bl "$I" "$S/cam2/pairfix.py" -- "$I" S15; bl "$X" "$S/cam2/pairfix.py" -- "$X" S26
  bl "$I" "$S/cam2/keepwin.py" -- "$I" "S03:140-156:bookseller+shopkeeper"
  INKSHDIR=$W/c16n/gap-audit/kit/face2/ink INKSH_AUTO=1 bl "$X" "$S/nofs.py"
  SHOTS=S02,S06,S07,S11,S17 bl "$D" "$S/armclear.py" -- "$D"; SHOTS=S03,S10,S15,S16,S19,S21,S23,S24 bl "$I" "$S/armclear.py" -- "$I"; SHOTS=S20,S25,S26,S27 bl "$X" "$S/armclear.py" -- "$X"
  for f in "$D" "$I" "$X"; do bl "$f" "$S/csoff.py" -- "$f"; done
  echo ok > "$W/rest_prep.ok"; log PREP_DONE
}
gate(){
  export MECH='platen|lever|crane|clock|hourhand|minutehand|pendulum|door|wheel|gear|crank|jdrop|barw'
  : > "$W/gate_ok.txt"
  for pair in "$D:$DAYSH" "$I:$INTSH" "$X:$NXSH" "$N:$NSH"; do f=${pair%%:*}
    for s in ${pair#*:}; do
      if HS_SHOTS=$s bl "$f" "$HS" && bl "$f" "$S/clipgate.py" -- "$W/gate_7r_$s.json" $s; then echo "$f $s" >> "$W/gate_ok.txt"; else log GATE_BLOCKED_SHOT $s; fi
    done; done
  for f in day:"$D" interior:"$I" nightx:"$X"; do GATE=warn bl "${f#*:}" "$S/limbread.py" -- "$W/limb_7r_${f%%:*}.json"; done
  log GATE_PASS_SHOTS $(awk '{print $2}' "$W/gate_ok.txt" | tr '\n' ' ')
}
render(){ # render BLEND SHOT...  (or RANGES env)
  f=$1; shift; log RENDER_START $f $* ${RANGES:-}
  "$B" -b "$f" -t $T --python "$S/pcrender_cloud.py" -- "$W/frames_7r" "$@" >> "$W/render_7r.log" 2>&1; log RENDER_END $f $*
}
pack(){ # prepped blends -> render-test/rvk7/pack_7r parts for cloud_worker.sh (compressed, 95 MB parts, sha256)
  for f in "$D" "$I" "$X" "$N"; do n=$(basename "$f" .blend); "$B" -b "$f" -t $T -P "$S/pack7.py" -- "$S/pack_7r" "$n" >> "$LOG" 2>&1; done
  cp "$W/gate_ok.txt" "$S/pack_7r/"; log PACK_DONE; }
case $STEP in
  pack) pack;;
  prep) prep;; gate) gate;; render) render "$@";;
  all) prep; gate; for f in "$D" "$I" "$X" "$N"; do sh=$(awk -v f="$f" '$1==f{printf "%s ",$2}' "$W/gate_ok.txt"); [ -n "$sh" ] && render "$f" $sh; done;;
esac

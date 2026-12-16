#!/bin/bash
# CLOUD finish of chain_rvk7n.bat (v10) prep after the PC was freed mid-chain (owner Dec 16 05:17Z). Same scripts, same env, same order
# as chain_rvk7n.bat lines from storyprop on; each step is recorded in WORKDIR/v10_done.txt so a rerun resumes.
# Usage: cloud_v10.sh WORKDIR FIRST_STEP   (FIRST_STEP = first step NOT finished on the PC, e.g. storyprop_D; steps before it are marked done)
# WORKDIR holds rvk7n_day/interior/night.blend (pack7 parts joined). Then run cloud_rest.sh WORKDIR all.
set -u
W=$(readlink -f "$1"); FIRST=${2:-}
B=${B:-/tmp/bl/blender-4.2.23-linux-x64/blender}; T=${T:-4}
S=$(dirname "$(readlink -f "$0")"); REPO=$(git -C "$S" rev-parse --show-toplevel); LOG=$W/chain_7n_cloud.log
D=$W/rvk7n_day.blend; I=$W/rvk7n_interior.blend; N=$W/rvk7n_night.blend
arch(){ [ -f "$2/.ok_$1" ] && return; mkdir -p "$2"; git -C "$REPO" fetch -q origin claude/project-thread-ygfz4h
  git -C "$REPO" archive --format=tar "$1" "${@:3}" | tar -x -C "$2" && echo ok > "$2/.ok_$1"; }
arch bbe12c42 "$W/c16n" costumes16 render-test/rvk3/bodycards16b render-test/rvk3/face2cards render-test/rvk3/look16 gap-audit/kit/face2
arch f1c390e8 "$W/c16h" render-test/rvk3/face2cards render-test/rvk3/look16 gap-audit/kit/face2
export FACEDIR=$W/c16n/render-test/rvk3/face2cards LOOKDIR=$W/c16n/render-test/rvk3/look16 BODYDIR=$W/c16n/render-test/rvk3/bodycards16b
export BEAN16=1 KIDS=S11_boy C16=$W/c16n C16HATS=$W/c16n/costumes16/hats CASTJSON=$S/cast.json WORDS=$S/sound/vo_v2_narrator690.words.json
export SK_E=.88 SK_B=.06 SK_G=.22 BP_E=1.1
# v10 flat-hair relink (PC restcards.txt sidecar, read by nofs.py next to the blend): Rick flat hair cards f1c390e8, cards only
printf 'FACEDIR=%s\nLOOKDIR=%s\nBODYDIR=\nRC_KIDS=0\nRCPY=%s\n' "$W/c16h/render-test/rvk3/face2cards" "$W/c16h/render-test/rvk3/look16" "$W/c16h/gap-audit/kit/face2/restcards.py" > "$W/restcards.txt"
touch "$W/v10_done.txt"
STEPS="storyprop_D storyprop_I storyprop_N fgdress_D fgdress_I propclear_D propclear_I propclear_N skinside_D skinside_I skinside_N hat_D hat_I hat_N bodypass_D bodypass_I bodypass_N nofs_D nofs_I nofs_N headfit_D headfit_I headfit_N"
if [ -n "$FIRST" ] && [ ! -s "$W/v10_done.txt" ]; then for s in $STEPS; do [ "$s" = "$FIRST" ] && break; echo "$s" >> "$W/v10_done.txt"; done; fi
bf(){ case ${1##*_} in D) echo "$D";; I) echo "$I";; N) echo "$N";; esac; }
run(){ local id=$1 f; f=$(bf "$id"); [ -n "${ONLY:-}" ] && [ "${id##*_}" != "$ONLY" ] && return 0; grep -qx "$id" "$W/v10_done.txt" && return 0
  echo "$(date -u +%FT%TZ) STEP $id" >> "$LOG"
  case ${id%_*} in
    storyprop) m=day; [ "$f" = "$I" ] && m=interior; [ "$f" = "$N" ] && m=night; "$B" -b "$f" -t $T -P "$S/storyprop.py" -- MODE=$m SAVE="$f";;
    fgdress) "$B" -b "$f" -t $T -P "$S/fgdress.py" -- SAVE="$f";;
    propclear) "$B" -b "$f" -t $T -P "$S/propclear.py" -- SAVE="$f";;
    skinside) "$B" -b "$f" -t $T -P "$S/skinside.py" -- "$f";;
    hat) "$B" -b "$f" -t $T -P "$C16/costumes16/hats/hat3d_rick.py" -- "$f" STREAK;;
    bodypass) "$B" -b "$f" -t $T -P "$C16/costumes16/shade/bodypass.py" -- "$f";;
    nofs) INKSHDIR=$W/c16n/gap-audit/kit/face2/ink INKSH_AUTO=1 "$B" -b "$f" -t $T -P "$S/nofs.py";;
    headfit) HP_MODE=fit "$B" -b "$f" -t $T -P "$S/headpass.py" -- "$f";;
  esac >> "$LOG" 2>&1 && echo "$id" >> "$W/v10_done.txt" || echo "$(date -u +%FT%TZ) STEP_FAIL $id" >> "$LOG"; }
for s in $STEPS; do run $s; done
echo "$(date -u +%FT%TZ) V10_PREP_DONE ${ONLY:-all}" >> "$LOG"

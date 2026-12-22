#!/bin/bash
# limbfix.sh (track M, Dec 22): the last limb step for one finished blend, after legfix.sh and after the standing cards (C's bl_stance) are final.
#   limbfix.sh IN.blend CONTACTS.json OUT.blend [--hand CHAR:h31:F0-F1,...] [--idleout CHAR:SIDE,...] [--act CHAR:SIDE:F0-F1-F2:DEG,...] [--arms-only]
# --arms-only runs shouldergap, armpose twice, farhide (arm layers: far arm hidden, near arm in front) and the checks.
# kneefix (no rubber legs) > legmatch (arms as thick as legs) > walkbody (braced push, arms swing on walks) > actbody (body goes with the arm, nobody frozen; --act for a planned big action) > walkjoin (no snap walk/stand, leg tops behind the torso) > gripfix --follow (hand stays on a handle or lid while it moves) > pushpose (the near hand reaches out onto what is pushed) > knockswing >
# handpath (one smooth reach, only with --hand) > shouldergap > armpose twice > armsmooth twice (no arm that snaps or changes length within a frame) > gripfix --front (mitten in front of what it holds) > handjoin (mitten on the end of its arm) > farhide > checks. IN.blend is never written. The contacts to use from
# now on (a push gets its second hand) are OUT.blend.contacts.json. Exit 1 if a step broke; check results are printed, read them.
{ set -u      # read as one block, so updating this file while it runs is safe
M="$(cd "$(dirname "$0")" && pwd)"; PY="${BPY:-/home/user/bpyenv/bin/python}"; R="$PY $M/bpyrun.py --"
IN="$1"; C="$2"; OUT="$3"; shift 3; HAND=""; ACTS=""; IDLE=(); ARMS=0
while [ $# -gt 0 ]; do case "$1" in --hand) HAND="$2"; shift 2;; --act) ACTS="$2"; shift 2;; --arms-only) ARMS=1; shift;; --idleout) IDLE=(--idleout "$2"); shift 2;; *) echo "unknown $1"; exit 2;; esac; done
[ "$(realpath "$IN")" = "$(realpath -m "$OUT")" ] && { echo "OUT must not be IN"; exit 2; }
T="$(mktemp -d)"; cp "$IN" "$T/0.blend"; cp "$C" "$T/c.json"; n=0
# bpy can crash on exit after a good save, so a step counts as done when its file is there
step() { local nm="$1"; shift; local nx=$((n+1)); $R "$T/$n.blend" "$@" > "$T/$nm.log" 2>&1 || true; if [ -s "$T/$nx.blend" ]; then n=$nx; echo "done  $nm"; elif grep -qE "^[A-Z]+ (OK|NO)" "$T/$nm.log"; then echo "none  $nm (nothing to fix)"; else echo "BROKE $nm"; tail -5 "$T/$nm.log"; exit 1; fi; }
nx() { echo "$T/$((n+1)).blend"; }
$R "$T/0.blend" "$M/contactprep.py" "$T/c.json" "$T/c0.json" 2>&1 | grep CONTACTPREP; [ -s "$T/c0.json" ] && mv "$T/c0.json" "$T/c.json"
if [ $ARMS = 0 ]; then
step kneefix "$M/kneefix.py" "$T/k.json" --fix "$(nx)"
step legmatch "$M/legmatch.py" "$T/lm.json" --fix "$(nx)"
step walkbody "$M/walkbody.py" "$T/c.json" "$T/wb.json" --fix "$(nx)"
step actbody "$M/actbody.py" "$T/c.json" "$T/ab.json" --fix "$(nx)" ${ACTS:+--act "$ACTS"}
step walkjoin "$M/walkjoin.py" "$T/w.json" --fix "$(nx)"
step kneefix2 "$M/kneefix.py" "$T/k2.json" --fix "$(nx)"      # the steps above bend some knees again
step gripfollow "$M/gripfix.py" "$T/c.json" "$T/gf.json" --follow "$(nx)" "$T/c2.json"; [ -s "$T/c2.json" ] && mv "$T/c2.json" "$T/c.json"
if grep -Eq '"kind": *"push"' "$T/c.json"; then step pushpose "$M/pushpose.py" "$T/c.json" "$(nx)" "$T/c2.json"; mv "$T/c2.json" "$T/c.json"; fi
if grep -Eq '"kind": *"knock"' "$T/c.json"; then step knockswing "$M/knockswing.py" "$T/c.json" "$T/kn.json" --fix "$(nx)"; fi
[ -n "$HAND" ] && step handpath "$M/handpath.py" "$(nx)" --move "$HAND"
fi
step shouldergap "$M/shouldergap.py" "$T/sg.json" --fix "$(nx)"
step armpose1 "$M/armpose.py" "$T/a.json" --contacts "$T/c.json" --fix "$(nx)" "${IDLE[@]}"
step armpose2 "$M/armpose.py" "$T/a.json" --contacts "$T/c.json" --fix "$(nx)" "${IDLE[@]}"
for k in 1 2; do $R "$T/$n.blend" "$M/armjump.py" "$T/aj$k.json" --contacts "$T/c.json" > "$T/armjump$k.log" 2>&1; [ -s "$T/aj$k.json" ] && step armsmooth$k "$M/armsmooth.py" "$T/aj$k.json" "$T/c.json" --fix "$(nx)" --pad 5; done
step gripfront "$M/gripfix.py" "$T/c.json" "$T/gr.json" --front "$(nx)"
step handjoin "$M/handjoin.py" "$(nx)"
step farhide "$M/farhide.py" "$T/fh.json" --contacts "$T/c.json" --fix "$(nx)"
cp "$T/$n.blend" "$OUT"; cp "$T/c.json" "$OUT.contacts.json"
chk() { local nm="$1"; shift; $R "$OUT" "$@" > "$T/c_$nm.log" 2>&1; grep -E "^(ARMPOSE|KNEE|HANDJOIN|HANDGAP|WALKJOIN|HIPJOIN|KNOCKSWING|INSERTCHECK|GRIPFIX|ARMLAYER|FARHIDE|WALKBODY|LEGMATCH|SHOULDERGAP|PASSTHROUGH|THROUGH)" "$T/c_$nm.log" | sed 's/^/CHECK /' || true; grep -q . "$T/c_$nm.log" && ! grep -qE "^(ARMPOSE|KNEE|HANDJOIN|HANDGAP|WALKJOIN|HIPJOIN|KNOCKSWING|INSERTCHECK|GRIPFIX|ARMLAYER|FARHIDE|WALKBODY|LEGMATCH|SHOULDERGAP|PASSTHROUGH|THROUGH)" "$T/c_$nm.log" && echo "CHECK $nm gave NO RESULT"; }
chk armpose "$M/armpose.py" "$T/q1.json" --contacts "$T/c.json" & chk knee "$M/kneefix.py" "$T/q2.json" & chk walkjoin "$M/walkjoin.py" "$T/q3.json" & wait
chk farhide "$M/farhide.py" "$T/q8.json" --contacts "$T/c.json" & chk walkbody "$M/walkbody.py" "$T/c.json" "$T/q9.json" & chk legmatch "$M/legmatch.py" "$T/q10.json" & wait
chk hipjoin "$M/hipjoin.py" "$T/q4.json" & chk knock "$M/knockswing.py" "$T/c.json" "$T/q5.json" & chk insert "$M/insertcheck.py" "$T/q6.json" & chk gap "$M/shouldergap.py" "$T/q7.json" & wait
chk grip "$M/gripfix.py" "$T/c.json" "$T/q11.json" & chk handjoin "$M/handjoin.py" x --check & wait
grep -hE "^ +(TOOFAR|NOGRIP|COVERED|OFFHANDLE)" "$T/c_grip.log" 
RUN="$R" bash "$M/limbchecks.sh" "$OUT" "$T/c.json" "$T/lc" 2>/dev/null | grep -v Segm
echo "logs in $T"
exit 0; }

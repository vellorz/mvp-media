#!/bin/bash
# AUTO-GENERATED cloud mirror of chain_rvk7j.bat passes (same order). usage: run_v6_cloud.sh SRCDIR OUTDIR
set -e; SRC=$1; W=$2; B=/root/cc/blender-4.2.23-linux-x64/blender; S=/home/user/mvp-media/render-test/rvk7; mkdir -p $W
export FACEDIR=/root/c16n/render-test/rvk3/face2cards BODYDIR=/root/c16v/render-test/rvk3/bodycards16b C16HATS=/root/c16n/costumes16/hats CASTJSON=$S/cast.json BEAN16=1 C16=/root/c16v
D=$W/rvk7j_day.blend; I=$W/rvk7j_interior.blend; N=$W/rvk7j_night.blend
r(){ echo "== $*" >&2; "$@" 2>&1 | grep -E "_OK|OK |Error|Traceback|BLOCK|CLIPGATE" | head -4; }
for m in day interior night; do r $B -b $SRC/rvk7_$m.blend -P $S/rvk7faces.py -- $W/rvk7j_$m.blend; done
for m in day interior night; do r $B -b $W/rvk7j_$m.blend -P $S/beanpass.py -- $W/rvk7j_$m.blend; done
for m in day interior night; do r $B -b $W/rvk7j_$m.blend -P $S/propsettle.py -- $W/rvk7j_$m.blend; done
r $B -b $N -P $S/sitfix.py -- $N
r $B -b $N -P $S/s12fix.py -- $N
r $B -b $N -P $S/s12calm.py -- $N
export SITDIR=$BODYDIR
r $B -b $N -P $S/seatlegs.py -- $N
for f in $D $I $N; do r $B -b $f -P $S/feetlock.py -- $f; done
r $B -b $D -P $S/tests/pairstage.py -- $D S06 S06_bookseller S06_fishwife 320
r $B -b $I -P $S/leverfix.py -- $I
for f in $D $I $N; do r $B -b $f -P $S/insertfix.py -- $f; done
r $B -b $I -P $S/pressinsert.py -- $I
for f in $D $I $N; do r $B -b $f -P $S/hatsleak.py -- $f; done
for f in $D $I $N; do r $B -b $f -P $S/camkick.py -- $f; done
for f in $D $I $N; do r $B -b $f -P $S/camrick.py -- $f; done
r $B -b $N -P $S/listenpass.py -- $N
for f in $D $I $N; do r $B -b $f -P $S/eyeline.py -- apply $f $S/look; done
for f in $D $I $N; do r $B -b $f -P $S/walkbob.py -- $f; done
r $B -b $D -P $S/gestsnap.py -- $D
r $B -b $D -P $S/gesthold.py -- $D
for f in $D $I $N; do r $B -b $f -P $S/walkarms.py -- $f; done
for f in $D $I $N; do r $B -b $f -P $S/handsmooth.py -- $f; done
for f in $D $I $N; do r $B -b $f -P $S/headpass.py -- $f; done
for f in $D $I $N; do r $B -b $f -P $S/idlefloor.py -- $f; done
r $B -b $D -P $S/rickfinish_post.py -- MODE=day SAVE=$D
export PLANKC1=.20,.10,.04
export PLANKC2=.15,.075,.03
r $B -b $I -P $S/rickfinish_post.py -- MODE=interior SAVE=$I
r $B -b $N -P $S/rickfinish_post.py -- MODE=interior SAVE=$N
r :render
for m in day interior night; do r $B -b $W/rvk7j_$m.blend -P $S/nofs.py; done
r $B -b $D -P $S/clipgate.py -- $W/gate_day.json S04 S06 S07 S08 S11 || true
r $B -b $I -P $S/clipgate.py -- $W/gate_interior.json S09 S10 || true
r $B -b $N -P $S/clipgate.py -- $W/gate_night.json S12 || true

#!/bin/bash
# cloud mirror of the v5 pass order (bean 691 + seatlegs + listenpass). usage: run_v5.sh MODE(day|interior|night) IN OUT
set -e; M=$1; IN=$2; OUT=$3; B=/root/cc/blender-4.2.23-linux-x64/blender; S=/home/user/mvp-media/render-test/rvk7
export FACEDIR=/root/c16n/render-test/rvk3/face2cards BODYDIR=/root/c16v/render-test/rvk3/bodycards16b C16HATS=/root/c16n/costumes16/hats CASTJSON=$S/cast.json BEAN16=1 C16=/root/c16v
run(){ echo "== $1"; $B -b "$CUR" -P $S/$1.py -- "${@:2}" 2>&1 | grep -E "_OK|OK |rror|Traceback|BEAN16_POST|SEATLEGS" | head -5; }
CUR=$IN; run rvk7faces $OUT; CUR=$OUT
run beanpass $OUT
[ $M = night ] && { run sitfix $OUT; run s12fix $OUT; run s12calm $OUT; SITDIR=$BODYDIR run seatlegs $OUT; }
[ $M = interior ] && { run leverfix $OUT; }
run insertfix $OUT
[ $M = interior ] && run pressinsert $OUT
run hatsleak $OUT
run camkick $OUT
[ $M = night ] && run listenpass $OUT
echo "== eyeline"; $B -b $OUT -P $S/eyeline.py -- apply $OUT $S/look 2>&1 | grep -E "OK|rror|Traceback" | head -3
run walkbob $OUT
[ $M = day ] && run gestsnap $OUT
FM=$M; [ $M = night ] && FM=interior
echo "== rkfin"; $B -b $OUT -P $S/rickfinish_post.py -- MODE=$FM SAVE=$OUT 2>&1 | grep -E "RKFIN|rror" | head -3
echo "== nofs"; $B -b $OUT -P $S/nofs.py 2>&1 | grep -E "NOFS|rror" | head -3

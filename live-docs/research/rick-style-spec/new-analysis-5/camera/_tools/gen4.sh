cd /root/work/scratch_camera6/known
gen(){ nice -n 19 python3 /root/work/tools6/cam6_synth.py $1 $2 $3 $4 > $1.log 2>&1; }
( gen s61 61 1100 8; gen s63 63 2000 8; gen s65 65 1500 8; gen s67 67 1100 8 ) &
( while [ ! -f GO2 ]; do sleep 15; done; gen s62 62 1500 8; gen s64 64 1100 8; gen s66 66 2000 8; gen s68 68 1500 8 ) &
wait; echo GEN DONE

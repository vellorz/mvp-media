# post.sh J cam frames probe : gates, stills, seamcheck, camprobe on a finished chain, 3 lanes at once
cd /home/user/j/$1; until tail -n1 chain_out.log | grep -q CHAIN_EXIT; do sleep 1; done; PY=/home/user/bpyenv/bin/python; SC=/home/user/w/occupu/mockrun-sets/seamcheck.py
rm -rf st3 seam gates; ( bash /home/user/w/9j1jvm/mockrun-assembly/gates.sh chain/out.blend $1_build.contacts.json gates > gates.txt 2>&1 ) &
( $PY ../stills.py chain/out.blend st3 $3 20 5 >/dev/null 2>&1; python3 ../sheet.py st3 s3.jpg ) &
( $PY /home/user/w/8no9kp/mockrun/motion/bpyrun.py -- chain/out.blend ../camprobe.py probeplan.json > camprobe.txt 2>&1
  for f in $4; do $PY $SC render chain/out.blend $2 $f seam 25 > seam_r.log 2>&1; done; for p in seam/*_f*.exr seam/*_f*.png; do echo ${p%%.*}; done | sed 's/\(_f[0-9]*\).*/\1/' | sort -u | while read p; do $PY $SC check $p; done > seam.txt 2>&1 ) &
wait; echo DONE > gs_done

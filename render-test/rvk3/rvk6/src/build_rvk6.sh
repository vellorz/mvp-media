cd /root/cc
HAT70=1 VERB609=1 RULE608=1 FACES573=1 INK_RGB=${INK_RGB:-50,40,45} RULE674=${RULE674:-1} FACES152=${FACES152:-1} ARM16=${ARM16:-1} OUTBLEND=/root/cc/blend/rvk6f.blend timeout 5400 blender -b -P src/scene_rvk4.py > /root/cc/l607/build_v6f.log 2>&1
grep -iE "error|Traceback|ARMCHECK|saved|VERB609" /root/cc/l607/build_v6f.log | tail -8
B="timeout 1800 blender -b"
$B blend/rvk6f.blend -P src/tools/campatch4.py -- /root/cc/blend/rvk6e.blend 2>&1 | grep -E "CAMPATCH_OK|rror"
$B blend/rvk6e.blend -P r3/pack4.py -- /root/cc/blend/rvk6p.blend 2>&1 | grep -iE "ok|rror" | tail -2
$B blend/rvk6p.blend -P src/tools/hide16.py -- /root/cc/blend/rvk6pq.blend 2>&1 | grep -iE "ok|hid|rror" | tail -2
$B blend/rvk6pq.blend -P src/tools/campatch4c.py -- /root/cc/blend/rvk6q.blend 2>&1 | grep -E "MOVED|CAMPATCH4C|FLOOD|rror"
ls -la blend/rvk6q.blend && sha256sum blend/rvk6q.blend
$B blend/rvk6q.blend -P src/rbr/hat3d_rvk.py -- /root/cc/blend/rvk6q3.blend 2>&1 | grep -E "HAT3D_OK|rror"   # G147 real 3D hats replace the hat cards (owner 17:23Z)
[ "${HATDRAG:-1}" = 1 ] && $B blend/rvk6q3.blend -P src/rbr/hatdrag71.py -- /root/cc/blend/rvk6r.blend 2>&1 | grep -E "HATDRAG|rror"   # G70 hat v2 post-pass (drag + walk dip); probes/stills use rvk6r
$B blend/rvk6r.blend -P src/rbr/nomb574.py -- /root/cc/blend/rvk6s.blend 2>&1 | grep -E "NOMB574|rror"   # rule 574: character cards never motion-blur (G118 ghost faces); rvk6s = final blend
timeout 3600 blender -b blend/rvk6q.blend -P src/tools/probe4.py -- blend/probe4_rvk6q.json 8 2>&1 | grep PROBE4 | cut -c1-170 | tail -25
timeout 3000 blender -b blend/rvk6q.blend -P src/gapkit/probe4_handlow.py -- /root/cc/blend/handlow_rvk6q.json 8 2>&1 | grep PROBE4 | cut -c1-200 | tail -5
timeout 1800 blender -b blend/rvk6q.blend -P src/gapkit/backhead.py 2>&1 | grep -E "BACKHEAD"
echo RVK6_DONE

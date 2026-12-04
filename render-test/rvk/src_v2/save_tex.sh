#!/bin/bash
while ! grep -q CASTX_DONE /root/cc/castx_done.txt; do sleep 30; done
B=/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik
cp /root/cc/castx_*.log /root/cc/legs.log /root/cc/castx_done.txt $B/src_v2_paused/
tar czf $B/src_v2_paused/tex_cast_v2.tgz -C /root/cc tex && echo TEX_SAVED $(date -u +%H:%M) >> $B/src_v2_paused/castx_done.txt

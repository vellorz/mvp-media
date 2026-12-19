#!/bin/bash
cd /root/cc/src
run(){ for k in "$@"; do ONLY=$k python3 cast.py > /root/cc/castx_$k.log 2>&1; echo "$k $(tail -1 /root/cc/castx_$k.log) $(date -u +%H:%M)" >> /root/cc/castx_done.txt; done; }
legs(){ ONLY=$1 python3 regen_legs.py >> /root/cc/legs.log 2>&1; }
run fishwife postman &
run grandma sailor &
run girl teen &
( for k in teacher choirman gent organbuilder kidS womanS guestM singerW singerM archivist; do legs $k; done ) &
wait
echo CASTX_DONE $(date -u +%H:%M) >> /root/cc/castx_done.txt

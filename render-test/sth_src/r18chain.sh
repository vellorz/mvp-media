#!/bin/bash
cd /root/cc/src
CH="helper,inventor,aunt,nephew niece,lawyer,stateman,witA witB,laureate,presenter,guestW guestM,kidS,womanS"
i=0; for g in $CH; do (SKIPEXIST=1 ONLY=$g python3 cast.py > /root/cc/cx$i.log 2>&1; echo DONE >> /root/cc/cx$i.log) & i=$((i+1)); done; wait
echo CAST $(cat /root/cc/cx*.log | grep -c DONE) $(date -u +%H:%M)
bash /root/cc/r18body.sh

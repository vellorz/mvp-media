export OUT=/home/user/mt/v5 PAR=4; J=/home/user/mvp-media/mockrun-assembly/journeys/J4
bash $J/chain_j4.sh c S12 S17,S18 "S12_monk" 1330-1345 "S12_crowd1,S12_crowd2,S12_crowd3,S12_crowd4,S12_crowd5,S12_crowd6 S12_crowd7,S12_crowd8,S12_crowd9,S12_crowd10,S12_family1,S12_family2 S12_monk,S12_shopman,S12_boy,S12_family3,S12_family4,S12_family5" &
bash $J/chain_j4.sh b S12,S13 S14,S15,S16 "S12_boy" "" "S12_boy,S12_family1,S12_monk,S13_boy S12_family2,S12_family3,S12_family4,S12_family5"
bash $J/gates_j4.sh b S12,S13 "" "S12_boy,S12_family1,S12_monk,S13_boy S12_family2,S12_family3,S12_family4,S12_family5" > $OUT/gates_b.txt 2>&1
wait
bash $J/gates_j4.sh c S12 1330-1345 "S12_crowd1,S12_crowd2,S12_crowd3,S12_crowd4,S12_crowd5,S12_crowd6 S12_crowd7,S12_crowd8,S12_crowd9,S12_crowd10,S12_family1,S12_family2 S12_monk,S12_shopman,S12_boy,S12_family3,S12_family4,S12_family5" > $OUT/gates_c.txt 2>&1

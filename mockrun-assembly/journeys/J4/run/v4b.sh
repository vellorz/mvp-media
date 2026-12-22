export OUT=/home/user/mt/v4
until [ -s $OUT/j4c.blend ] && [ -s $OUT/j4b.blend ] && [ -s $OUT/j4a.blend ] && grep -q BUILT $OUT/build.log; do sleep 2; done
bash /home/user/mvp-media/mockrun-assembly/journeys/J4/chain_j4.sh a S12,S13 S12,S13 "S12_monk" "" "S12_extra1,S12_extra2,S12_monk S12_extra3,S13_monk,S13_shopman" &
bash /home/user/mvp-media/mockrun-assembly/journeys/J4/chain_j4.sh b S12,S13 S14,S15,S16 "S12_boy" "" "S12_boy,S12_family1,S12_monk,S13_boy S12_family2,S12_family3,S12_family4,S12_family5" &
bash /home/user/mvp-media/mockrun-assembly/journeys/J4/chain_j4.sh c S12 S17,S18 "S12_monk" 1330-1345 "S12_crowd1,S12_crowd2,S12_crowd3,S12_crowd4,S12_crowd5,S12_crowd6 S12_crowd7,S12_crowd8,S12_crowd9,S12_crowd10,S12_family1,S12_family2 S12_monk,S12_shopman,S12_boy,S12_family3,S12_family4,S12_family5" &
wait

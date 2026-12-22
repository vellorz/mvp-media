# usage: V2=S01,S19 DOOR=550 SD=1722 bash v8.sh NAME [extra json]
G=/home/user/mvp-media/mockrun-2026-12-19/audio/rickaudio
python3 mkc5.py && python3 $G/sfxplan.py ../lisbon/pkv3 ../lisbon/contacts_v3.json ../lisbon/whips_v2.json >/dev/null 2>&1
python3 run5.py "$1={\"hero\":-3,\"det\":-5.5,\"space\":1.5,\"crack\":1.5,\"vo_over_bed_db\":15.2,\"sfx_peak_db\":-14.5,\"hero_boost_db\":8.5${2:-}}" 2>&1 | grep OWNER
python3 $G/audiogate.py $1 --contacts ../lisbon/contacts_v3.json --json $1/gate.json | grep -E "S1|S2|S6|K2|B2|FAIL|AUDIOG"

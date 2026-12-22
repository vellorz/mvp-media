# one command, mix to gates: bash final.sh NAME            (narrator only)
#                            VO=/abs/vo_cast.wav bash final.sh NAME   (with character voices, made by castvo.py)
G=${RICKAUDIO:-/home/user/mvp-media/mockrun-2026-12-19/audio/rickaudio}; N=$1
DOOR=550 SD=1722 bash v9.sh ${N}_raw ',"space":2.4,"hero":-4.4,"det":-6,"bed_range_max_db":10' | tail -1
python3 premium_master.py ${N}_raw $N && python3 premium.py x $N/mix.wav | tail -1
python3 $G/audiogate.py $N --contacts ../lisbon/contacts_v3.json --json $N/gate.json | grep -E "FAIL|V1|AUDIOG"

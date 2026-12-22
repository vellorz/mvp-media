# prev.sh BLEND PREFIX PCT FRAMES.. : stills on 2 processes, one sheet
cd /home/user/j78; . code/env.sh; B=$1; P=$2; Z=$3; shift 3; A=(); C=(); i=0; L=""; for f in "$@"; do [ $((i%2)) = 0 ] && A+=($f) || C+=($f); i=$((i+1)); L="$L ${P}_$f.jpg"; done
$PY code/still.py $B $P $Z ${A[@]} >/dev/null 2>&1 & [ ${#C[@]} -gt 0 ] && $PY code/still.py $B $P $Z ${C[@]} > /dev/null 2>&1; wait; $PY code/sheet.py $P.jpg $L

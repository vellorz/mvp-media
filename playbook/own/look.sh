#!/bin/bash
# look.sh PART FRAME [samples=4] [hour=..] [focus=..] [sun=..] : the realistic settings look on a scene whose checks have passed (owner's yes, Dec 23 22:35Z). Run it in the video's folder.
# Makes out/PART/PART_look.blend, the file for sample and render, and a still of FRAME: out/PART/PART_look.png (1080x1920). Always starts from the plain scene, so run it again after every change.
# samples = the samples a frame gets in the farm: 4 looked the same as 16 (Dec 23) and takes a quarter of the time. Last line SZLOOK OK / FAIL / NOT RUN.
set -u; PB=$(cd "$(dirname "$0")/.." && pwd); n=${1:-}; f=${2:-}; b=out/$n/$n.blend; o=out/$n/${n}_look
[ -s "$b" ] && [ -n "$f" ] || { echo "SZLOOK NOT RUN: look.sh PART FRAME, and out/PART/PART.blend must be there"; exit 1; }
shift 2; case "$*" in *samples=*) ;; *) set -- "$@" samples=4;; esac
rm -f "$o.blend" "$o.png"; t=$("$PB/bpyenv/bin/python" -I "$PB/szlook/szlook.py" "$b" "$f" 100 "$o.png" save="$o.blend" "$@" 2>&1); echo "$t" | grep -E "^(WORN|LEAD|BUILD|RENDER)|Error|Traceback"
[ -s "$o.blend" ] && [ -s "$o.png" ] && echo "$t" | grep -q "^WORN [1-9]" && ! echo "$t" | grep -q Traceback && { echo "SZLOOK OK $n $o.blend"; exit 0; }
echo "SZLOOK FAIL $n: no finished scene"; exit 1

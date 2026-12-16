#!/bin/bash
# Post-restage re-key (motion, Dec 16): sets restage + camera move characters AFTER restmotion, so world-keyed beat hands
# (beatpose) drift off their props (S21 stamp GRIP 1.03 m, S19 JUMP 1182). Re-run the prop/pointing beats on the final placement.
# Run AFTER sets restage + camera + headseat FIX, BEFORE headseat check / clipgate:   restpost.sh BLENDER X.blend
B=$1; X=$2; D=$(dirname "$0")
BEATS="S21_customs:1385-1444:hip:grab=O_stamp,S19_bookseller:1176-1200:-:point,S19_bookseller:1225-1255:clasp:clasp" \
SNAP=3 "$B" -b "$X" -P "$D/beatpose.py" -- "$X"

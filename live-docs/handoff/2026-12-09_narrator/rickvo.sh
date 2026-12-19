#!/bin/sh
# Rick-style narrator finish (owner approved Dec 9 2026). Usage: rickvo.sh take.mp3 out.wav
# take = ElevenLabs voice Aq10mIsYczmkxnkgtcvX "MVP Narrator (Rick-style)", model eleven_v4.
set -e; T=$(mktemp -d); H=$(dirname "$0")
ffmpeg -loglevel error -y -i "$1" -ar 44100 $T/a.wav
python3 "$H/rickify.py" $T/a.wav $T/b.wav
ffmpeg -loglevel error -y -i $T/b.wav -af "asetrate=44100*0.94,aresample=44100,atempo=1.0638" "$2"
rm -rf $T

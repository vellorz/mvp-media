#!/bin/bash
# setscan.sh X.blend : plants that are plain balls, flat lawns (foliagecheck) and two surfaces in one plane, which flicker black (coplanar). Last line SETSCAN OK or FAIL.
set -u; PB=$(cd "$(dirname "$0")/../.." && pwd); P=$PB/bpyenv/bin/python; [ -s "${1:-}" ] || { echo "SETSCAN NOT RUN no scene file"; exit 1; }; bad=0
a=$("$P" "$PB/sets/foliagecheck.py" "$1" 2>&1 | grep -v '^Read'); echo "$a"; grep -q '^FOLIAGECHECK PASS' <<< "$a" || bad=1
b=$("$P" -c "import bpy,sys; f=sys.argv[1]; p=sys.argv[2]; bpy.ops.wm.open_mainfile(filepath=f); sys.argv=['b','--','--nosave']; exec(open(p).read(),{'__name__':'x'})" "$1" "$PB/sets/coplanar.py" 2>&1 | grep -v '^Read'); echo "$b" | tail -25; grep -q '^COPLANAR PASS' <<< "$b" || bad=1
[ $bad = 0 ] && echo "SETSCAN OK" || { echo "SETSCAN FAIL"; exit 1; }

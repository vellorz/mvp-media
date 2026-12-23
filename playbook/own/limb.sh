#!/bin/bash
# limb.sh X.blend NEEDS.json STEPS.json [CONTACTS.json] : the 17 arm, leg, hand and action checks on one scene file. Run it from the video's folder.
# NEEDS and STEPS = this video's own tables. CONTACTS (who holds what) is read from the blend, where run.py PART save writes it; give a file for the Lisbon people or to add a hold it missed.
set -u; PB=$(cd "$(dirname "$0")/.." && pwd); P=$PB/bpyenv/bin/python; [ $# -ge 3 ] && [ -s "$1" ] && [ -s "$2" ] && [ -s "$3" ] || { echo "LIMBCHECKS NOT RUN: needs a scene file and this video's NEEDS and STEPS tables"; exit 1; }
O=logs/limb_$(basename "$1" .blend); mkdir -p "$O"; C=${4:-$O/contacts.json}
[ $# -ge 4 ] || "$P" -c "import bpy,sys; bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); t=bpy.context.scene.get('gate_contacts'); open(sys.argv[2],'w').write(t) if t else sys.exit(1)" "$1" "$C" >/dev/null 2>&1 || { echo "LIMBCHECKS NOT RUN: no gate_contacts in the scene file, save it again with run.py PART save"; exit 1; }
NEEDS=$(realpath "$2") STEPS=$(realpath "$3") RUN="$P $PB/motion/bpyrun.py --" bash "$PB/motion/limbchecks.sh" "$1" "$C" "$O"

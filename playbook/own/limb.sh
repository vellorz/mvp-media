#!/bin/bash
# limb.sh X.blend NEEDS.json STEPS.json [CONTACTS.json] : the 31 arm, leg, hand, face, contact, clipping, ground, set edge, lettering, writing and action checks on one scene file. Run it from the video's folder.
# The scene itself must say who answers whom: scene['gate_answers'] = json.dumps(actline.answers(P)), '[]' when nobody has to.
# scene['gate_touch'] = who holds, presses or wears what (format: top of motion/touchcheck.py); a hold nobody listed fails.
# NEEDS and STEPS = this video's own tables. CONTACTS (who holds what) is read from the blend, where run.py PART save writes it; give a file for the Lisbon people or to add a hold it missed.
set -u; PB=$(cd "$(dirname "$0")/.." && pwd); P=$PB/bpyenv/bin/python; [ $# -ge 3 ] && [ -s "$1" ] && [ -s "$2" ] && [ -s "$3" ] || { echo "LIMBCHECKS NOT RUN: needs a scene file and this video's NEEDS and STEPS tables"; exit 1; }
O=logs/limb_$(basename "$1" .blend); mkdir -p "$O"; C=${4:-$O/contacts.json}
[ $# -ge 4 ] || "$P" -c "import bpy,sys; bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); t=bpy.context.scene.get('gate_contacts'); g=bpy.context.scene.get('gate_answers'); open(sys.argv[2],'w').write(t) if t and g else sys.exit(1)" "$1" "$C" >/dev/null 2>&1 || { echo "LIMBCHECKS NOT RUN: gate_contacts or gate_answers missing in the scene file: set gate_answers in the scene, save it again with run.py PART save"; exit 1; }
# exceptions written into the scene by its builder count only when somebody else signs them: each one is printed as a FAIL line for release.py waive
"$P" -c "
import bpy, sys, json
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); s = bpy.context.scene; T = [(k, json.loads(s[k]) if isinstance(s[k], str) else [str(s[k])]) for k in s.keys() if k.endswith(('_ok', '_ok2'))]
T += [('see_ok', [r for r in json.load(open(p)).get('see_ok', []) if r['frames'][0] <= s.frame_end and r['frames'][-1] >= s.frame_start]) for p in sys.argv[2:4] if isinstance(json.load(open(p)), dict)]
for k, L in T:
    for r in (L if isinstance(L, list) else [L]): print('EXCEPTION FAIL', k, json.dumps(r, sort_keys=True))
" "$1" "$2" "$3" 2>/dev/null | grep "^EXCEPTION" | sort -u
NEEDS=$(realpath "$2") STEPS=$(realpath "$3") RUN="$P $PB/motion/bpyrun.py --" bash "$PB/motion/limbchecks.sh" "$1" "$C" "$O"

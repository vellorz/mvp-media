# push.sh J : pack out.blend, commit J folder to 9j1jvm
set -e; J=$1; cd /home/user/w/9j1jvm; git fetch -q origin +claude/project-thread-9j1jvm:refs/remotes/origin/9j1jvm; git checkout -q --detach origin/9j1jvm
D=mockrun-assembly/journeys/$J; mkdir -p $D; cp /home/user/j/$J/chain/out.blend /tmp/$J.blend
/home/user/bpyenv/bin/python - /tmp/$J.blend /home/user/w/9j1jvm/$D/${J}_draft.blend <<'PY' | grep -E "PACK|Error" || true
import bpy,sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
bpy.data.orphans_purge(do_recursive=True)
bpy.ops.file.pack_all(); un=[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file]
print('PACK unpacked',un[:5]); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2],compress=True)
PY
cp /home/user/j/$J/${J}_build.turnplan.json /home/user/j/$J/${J}_build.contacts.json /home/user/j/$J/camplan_$J.json /home/user/j/$J/gates.txt /home/user/j/$J/camprobe.txt /home/user/j/$J/s3.jpg /home/user/j/build_$J.py /home/user/j/jlib.py $D/
cp /home/user/j/setfix.py $D/; cp /home/user/j/post_$J*.py $D/ ; cp /home/user/j/$J/seam.txt $D/seam.txt; [ -s $D/${J}_draft.blend ]; ls -la $D
git add $D; git commit -q -m "Interiors $J: draft blend, builder, camplan, gate results

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Jme2WLEn9Sn4X3B8SUeYzQ"
git push -q origin HEAD:claude/project-thread-9j1jvm; echo PUSHED $(git log -1 --format=%h)

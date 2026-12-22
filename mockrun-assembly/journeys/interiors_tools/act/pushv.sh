# pushv.sh J MSG : pack /tmp/lf/J.c.blend and push it with its contacts and code to 9j1jvm
set -e; J=$1; cd /home/user/w/9j1jvm; git fetch -q origin +claude/project-thread-9j1jvm:refs/remotes/origin/9j1jvm; git checkout -q --detach origin/9j1jvm; D=mockrun-assembly/journeys/$J; T=mockrun-assembly/journeys/interiors_tools/act; mkdir -p $T
/home/user/bpyenv/bin/python - /tmp/lf/$J.c.blend $PWD/$D/${J}_draft.blend <<'PY' | grep -E "PACK|Error" || true
import bpy,sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); bpy.data.orphans_purge(do_recursive=True); bpy.ops.file.pack_all()
print('PACK unpacked',[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file][:5]); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2],compress=True)
PY
cp /home/user/j/$J/${J}_act.contacts.json $D/${J}_build.contacts.json; cp /home/user/j/act/*.py /home/user/j/act/*.sh $T/; ls -la $D/${J}_draft.blend; git add $D $T
git commit -q -m "$2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Jme2WLEn9Sn4X3B8SUeYzQ"
git push -q origin HEAD:claude/project-thread-9j1jvm; echo PUSHED $(git log -1 --format=%h)

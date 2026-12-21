# jobset.sh JOBNAME NEWCOMMIT : points a still-pending job at a new commit (finds it by job name, whatever the file is called now)
cd /home/user/w/br; git fetch -q origin mockrun-r-queue && git reset -q --hard FETCH_HEAD; f=$(grep -l "\"job\": \"$1\"" jobs/*.json); [ -z "$f" ] && { echo "NOT PENDING $1"; exit 1; }
python3 - $f $2 <<'P'
import json,sys
f,c=sys.argv[1:]; s=open(f).read(); o=json.loads(s)['blend_source']['commit']; open(f,'w').write(s.replace(o,c).replace(o[:8],c[:8])); print(f,o,'->',c)
P
git commit -qam "$1: point to $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Jme2WLEn9Sn4X3B8SUeYzQ"; git push -q origin HEAD:mockrun-r-queue 2>/dev/null; git fetch -q origin mockrun-r-queue; git show FETCH_HEAD:$f | grep '"commit"\|b_pass"'

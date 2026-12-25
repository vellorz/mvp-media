#!/bin/bash
# getkit.sh [WORKDIR]   one folder with every tool of the playbook, ready to run. Default /home/user/pb. Safe to run again.
# Needs: this branch checked out, read access to artemiyzakorchemnyy/mvp-bridge. Ends with KIT READY, or KIT NOT READY and one MISSING line per gap.
set -u; H=$(cd "$(dirname "$0")" && pwd); PB=${1:-/home/user/pb}; M=$(cd "$H/.." && pwd); B=$PB/.bridge; mkdir -p "$PB"; bad=0
miss() { echo "MISSING $*"; bad=1; }
cp -r "$H"/kit/. "$PB"/; cp -r "$H"/own "$PB"/; cp -r "$M/engine/searchproof" "$PB"/; cp "$H"/release.py "$H"/pace.py "$H"/PLAYBOOK.md "$H"/VIEWER.md "$H"/ACTING.md "$PB"/
mkdir -p "$PB/videokit/cards/hats" "$PB/videokit/cards/pics" "$PB/videokit/cards/face2cards" "$PB/videokit/cards/bodycards"
# private tools
url=$(git -C "$M" remote get-url origin | sed -E 's#[^/:]+/mvp-media(\.git)?/?$#artemiyzakorchemnyy/mvp-bridge#')
[ -d "$B/.git" ] || git clone -q --depth 1 --filter=blob:none --no-checkout "$url" "$B" || miss "private tools: no access to mvp-bridge (add it to this project)"
[ -d "$B/.git" ] && { "$H/sync.sh" bridge "$B" "$PB" | grep MISSING && bad=1; }
git -C "$B" fetch -q --depth 1 origin claude/project-thread-fsb6xs && mkdir -p "$PB/sfx/full" && git -C "$B" archive FETCH_HEAD sfx-catalog/richfx_layers 2>/dev/null | tar -x --strip-components=1 -C "$PB/sfx/full" || miss "sound takes richfx_layers"
mkdir -p "$PB/own/pipeline"; git -C "$B" show FETCH_HEAD:pipeline/narrator.json > "$PB/own/pipeline/narrator.json" 2>/dev/null; [ -s "$PB/own/pipeline/narrator.json" ] || miss "voice print of the approved narrator"
# repeatcheck and ideacheck with the limits measured on Rick's 7 full films (Dec 25; where each number comes from: research/mockrun-2026-12-19/out/Q18/LIMITS.md at this commit of mvp-bridge)
L=691c7d6404da4d51da46febcb690f38163df1d17; sed -i -E "/'(repeatcheck|ideacheck)\.py'/s/'bridge', '[0-9a-f]{40}'/'bridge', '$L'/" "$PB/checks/plan_checks.py"; [ "$(grep -c "$L" "$PB/checks/plan_checks.py")" = 2 ] || miss "Rick limits for repeatcheck and ideacheck"
# commits that checks/plan_checks.py reads
for c in $(grep -ohE "'media', '[0-9a-f]{40}" "$PB"/checks/plan_checks.py 2>/dev/null | cut -d"'" -f4 | sort -u); do git -C "$M" fetch -q --depth 1 --filter=blob:none origin $c || miss "plan check commit $c"; done
for c in $(grep -ohE "'bridge', '[0-9a-f]{40}" "$PB"/checks/plan_checks.py 2>/dev/null | cut -d"'" -f4 | sort -u); do git -C "$B" fetch -q --depth 1 --filter=blob:none origin $c || miss "plan check commit $c"; done
git -C "$B" archive $L research/mockrun-2026-12-19/tools/repeatcheck.py research/mockrun-2026-12-19/tools/ideacheck.py 2>/dev/null | tar -x --strip-components=3 -C "$PB/plan" || miss "repeatcheck and ideacheck in plan/"
git -C "$B" archive $L research/mockrun-2026-12-19/out/Q18 2>/dev/null | tar -x --strip-components=2 -C "$PB"; [ -s "$PB/out/Q18/looks/35.json" ] || miss "Rick's 7 films as read for repeatcheck (out/Q18)"
# cast cards, sets and Blender side by side (about 2 minutes the first time)
MD=$PB/models; U=https://github.com/k2-fsa/sherpa-onnx/releases/download; mkdir -p "$MD"
[ -s "$MD/sherpa-onnx-whisper-small.en/small.en-tokens.txt" ] || { curl -fsSL "$U/asr-models/sherpa-onnx-whisper-small.en.tar.bz2" | tar -xj -C "$MD" --wildcards '*int8.onnx' '*tokens.txt'; } &
[ -s "$MD/wespeaker_en_voxceleb_resnet34_LM.onnx" ] || curl -fsSL -o "$MD/wespeaker_en_voxceleb_resnet34_LM.onnx" "$U/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx" &
P=$PB/bpyenv/bin/python; [ -x "$P" ] || { python3.11 -m venv "$PB/bpyenv" && "$PB/bpyenv/bin/pip" -q install --disable-pip-version-check bpy==4.2.0 "numpy<2" pillow opencv-python-headless==4.11.0.86 scipy soundfile soxr pyloudnorm librosa yt-dlp sherpa-onnx shapely; } &
while IFS=$'\t' read -r dir _ branch path _; do (
  A=$PB/.asset_$dir; [ -d "$A/.git" ] || git clone -q --depth 1 --filter=blob:none --sparse -b "$branch" "$(git -C "$M" remote get-url origin)" "$A"
  git -C "$A" sparse-checkout set "$path" && git -C "$A" pull -q --ff-only; [ -d "$A/$path" ] && { rm -rf "${PB:?}/$dir"; ln -s "$A/$path" "$PB/$dir"; } ) & done < <(grep -P '\tasset\t' "$H/SOURCES.tsv")
wait
for d in charfix sets; do [ -d "$PB/$d/" ] || miss "assets $d"; done
"$P" -c "import sherpa_onnx, shapely" 2>/dev/null || "$PB/bpyenv/bin/pip" -q install --disable-pip-version-check sherpa-onnx shapely
[ -s "$MD/sherpa-onnx-whisper-small.en/small.en-tokens.txt" ] && [ -s "$MD/wespeaker_en_voxceleb_resnet34_LM.onnx" ] || miss "speech models"
"$P" -c "import bpy,cv2,scipy,soundfile,soxr,pyloudnorm,librosa,sherpa_onnx,shapely" 2>/dev/null || miss "python packages in $PB/bpyenv"
for x in ffmpeg bc rubberband tesseract; do command -v $x >/dev/null || { x2=$x; [ $x = rubberband ] && x2=rubberband-cli; [ $x = tesseract ] && x2=tesseract-ocr; (apt-get update -q; apt-get install -y -q $x2) >/dev/null 2>&1; }; command -v $x >/dev/null || miss "program $x"; done
# the tools were written with their builders' own folders: point them at this one
grep -rlE "/home/user/(vk|bpyenv|w/cf/charfix|w/oc/mockrun-sets|tools/mockrun|mvp-media/mockrun-2026)|/mnt/project-files/sfx-catalog" "$PB" --include=*.py --include=*.sh --exclude-dir=bpyenv --exclude-dir='.*' 2>/dev/null | xargs -r sed -i -E "s#/home/user/vk#$PB/videokit#g; s#/home/user/bpyenv#$PB/bpyenv#g; s#/home/user/w/cf/charfix#$PB/charfix#g; s#/home/user/w/oc/mockrun-sets#$PB/sets#g; s#/home/user/(tools|mvp-media)/mockrun-2026-12-19/audio/rickaudio#$PB/rickaudio#g; s#/mnt/project-files/sfx-catalog#$PB/sfx/full#g"
sed -i "s#^F = '/mnt/project-files/[^']*'#F = os.environ['FARM'].rstrip('/') + '/'#" "$PB/videokit/mkqueue.py"
V=/mnt/project-files/mock-run-2026-12-22/; sed -i -E "s#f'${V}rebuild/blends/#os.environ['BLENDS'].rstrip('/')+f'/#g; s#'${V}farm/#os.environ['FARM'].rstrip('/')+'/#g; s#'${V}'#os.environ['FARM'].rstrip('/')+'/../'#g; s#'/home/user/join/f%s'%k#F+'joined_%s'%k#; s#/home/user/farm'#$PB/farm_work'#" "$PB"/videokit/farmtools/*.py; for x in $(grep -l "os\.environ" "$PB"/videokit/farmtools/*.py); do grep -qE "^ *import .*\bos\b|^from .*; *import os" "$x" || sed -i "1i import os" "$x"; done; ! grep -q "$V" "$PB"/videokit/farmtools/*.py || miss "farm tools still point at an old video's folder"
sed -i "s#= 1080, 1920, 100\$#= *map(int, os.environ.get('SIZE', '1080x1920').split('x')), 100#" "$PB/videokit/farm.py"; grep -q "'SIZE'" "$PB/videokit/farm.py" || miss "render size switch in farm.py"
mkdir -p "$PB/videokit/fonts"; cp "$PB"/join/fonts/* "$PB/videokit/fonts/" 2>/dev/null
(cd "$PB/videokit" && PYTHONPATH="$PB/join" "$P" -c "import captions_rick as c, xfade; from PIL import Image; c.draw(Image.new('RGB', (270, 480)), 'test')") >/dev/null 2>&1 || miss "join tool (captions or their font)"
# draw the kit's own people, clothes, hats and signs once (about 45 s), so the first scene builds
[ -s "$PB/videokit/cards/bodycards/pruss_btop_y+045.png" ] || (cd "$PB/videokit" && "$P" mkcards.py && "$P" mkpics.py && "$P" costume.py && "$P" draincards.py) >/dev/null 2>&1; [ -s "$PB/videokit/cards/bodycards/pruss_btop_y+045.png" ] || miss "drawn people and clothes (mkcards.py, costume.py in videokit)"
# videokit_b shares everything it doesn't have itself; its drawn pictures and people lie in the same cards folder. Its own old nightcaps must not replace the newer ones
for x in "$PB"/videokit/*; do n=$(basename "$x"); case $n in out|logs|scenes|__pycache__) ;; *) [ -e "$PB/videokit_b/$n" ] || ln -s "../videokit/$n" "$PB/videokit_b/$n";; esac; done
grep -q "posters/Vienna" "$PB/videokit_b/mkcards_b.py" && sed -i -E "s#^im = I_\.open\('[^']*posters/Vienna[^']*'\).*pics/poster_vienna\.png'\); #\#&\n#" "$PB/videokit_b/mkcards_b.py"
[ -s "$PB/videokit/cards/pics/portrait.png" ] && [ -s "$PB/videokit/cards/bodycards/statue_hand.png" ] || (cd "$PB/videokit_b" && "$P" mkcards_b.py) > "$PB/.mkcards_b.txt" 2>&1; cp "$H"/kit/videokit/cards/hats/*.png "$PB/videokit/cards/hats/"
grep -q gate_contacts "$PB/videokit/run.py" || patch -s -p1 -d "$PB/videokit" < "$PB/motion/videokit_contacts.patch"; grep -q gate_contacts "$PB/videokit/run.py" && grep -q "def contacts" "$PB/videokit/rig.py" || miss "who-holds-what patch for videokit"
cp "$PB"/hands/{use.py,irisjoin.py,dancing-script.woff} "$PB/videokit/" 2>/dev/null; (cd "$PB/videokit" && "$P" -c "import use; use.rifle, use.two_hands, use.Pov, use.audit") >/dev/null 2>&1 || miss "ready moves for holding things (hands/use.py)"
# whole actions (climb, run, bite, speak, drag, carry) and their check: right scenes must pass, planted faults must be named (about a minute)
[ -s "$PB/moves/moves.py" ] && cp "$PB/moves/moves.py" "$PB/videokit/" && bash "$PB/moves/test_moves.sh" > "$PB/.test_moves.txt" 2>&1; grep -q "^MOVESTEST OK" "$PB/.test_moves.txt" 2>/dev/null || miss "ready whole actions (moves/test_moves.sh, output in .test_moves.txt)"
"$P" "$PB/own/pipeline/onecaptionheight.py" "$PB/videokit/joinv.py" || miss "one height per caption in joinv.py"
for x in "surface/test_surface.py:SURFACETEST OK" "sets/test_sets.py:SETSTEST OK" "clothes/test_clothes.py:CLOTHESTEST OK"; do "$P" -I "$PB/gapkit/${x%%:*}" 2>/dev/null | grep -q "^${x#*:}" || miss "wall, coin, sign, street and clothes parts (gapkit/${x%%:*})"; done
"$P" "$PB/own/test_floating.py" 2>/dev/null | grep -q "^FLOATINGTEST OK" || miss "check for things that hang in the air (own/test_floating.py)"
# ground colours of a film with the realistic look: haze and soft distance calm them. Segment Zero's 8 films: 11.3 to 16.3 (Dec 24), Rick's 13.6 to 17.5
sed -i 's/"film_floor_std_min": 13.0/"film_floor_std_min": 11.0/' "$PB/gapkit/sets/limits_sets.json"
"$P" -m pip install -q "anthropic>=2.25,<3" 2>/dev/null; "$P" "$PB/own/test_framecheck.py" 2>/dev/null | grep -q "^FRAMECHECKTEST OK" || miss "frame reader for the API credits (own/framecheck.py)"
"$P" -I "$PB/szlook/test_szlook.py" 2>/dev/null | grep -q "^SZLOOKTEST OK" || miss "realistic look of the settings (szlook/test_szlook.py)"
python3 "$PB/own/pipeline/kitscenes.py" "$PB" | grep -vE "^KITSCENES (OK|FAIL [0-9]+$)" | sed "s/^KITSCENES FAIL /MISSING /"; [ "${PIPESTATUS[0]}" = 0 ] || bad=1
rm -f "$PB/story/STORY_UNIQUENESS_GATE.md"   # replaced by searchproof/SEARCH_EVIDENCE_GATE.md (it asked for signed-in searches)
[ $bad = 0 ] && echo "KIT READY in $PB" || { echo "KIT NOT READY"; exit 1; }

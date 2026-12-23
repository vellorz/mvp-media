#!/bin/bash
# sync.sh media [CLONE]        refresh kit/ from the newest builder branches (for whoever keeps the playbook; then test, commit, push)
# sync.sh bridge CLONE OUTDIR  fetch the private tools into OUTDIR (getkit.sh calls this)
# Every folder is replaced as a whole, or left alone when its branch can't be read. Exit 1 if one is missing. Commits used: PINS_<what>.tsv beside the folders.
set -u; what=$1; HERE=$(cd "$(dirname "$0")" && pwd); C=${2:-$(cd "$HERE/.." && pwd)}; OUT=${3:-$HERE/kit}; mkdir -p "$OUT"; bad=0; : > "$OUT/PINS_$what.tsv"
while IFS=$'\t' read -r dir repo branch path take skip; do
  [ "$repo" = "$what" ] || continue
  r=refs/playbook/$branch
  git -C "$C" fetch -q --depth 1 --filter=blob:none origin "+refs/heads/$branch:$r" || { echo "MISSING $dir: can't read $repo $branch"; bad=1; continue; }
  L=$(git -C "$C" ls-tree -r "$r" "$path/" | grep -E "	.*" | awk -F'\t' -v t="$take" -v s="$skip" '$2 ~ t && $2 !~ s'); [ -n "$L" ] || { echo "MISSING $dir: no files at $branch $path"; bad=1; continue; }
  echo "$L" | awk '{print $3}' | sort -u | git -C "$C" -c fetch.negotiationAlgorithm=noop fetch -q --no-tags --no-write-fetch-head --filter=blob:none --stdin origin || { echo "MISSING $dir: files not served"; bad=1; continue; }
  T=$(mktemp -d); while IFS=$'\t' read -r meta f; do d="$T/${f#"$path"/}"; mkdir -p "$(dirname "$d")"; git -C "$C" cat-file blob "$(echo "$meta" | awk '{print $3}')" > "$d" || bad=1; done <<< "$L"
  rm -rf "${OUT:?}/$dir"; mv "$T" "$OUT/$dir"; chmod -R u+rwX,go+rX "$OUT/$dir"
  printf '%s\t%s\t%s\t%s\n' "$dir" "$repo" "$(git -C "$C" rev-parse "$r")" "$path" >> "$OUT/PINS_$what.tsv"; echo "ok $dir $(echo "$L" | wc -l) files"
done < "$HERE/SOURCES.tsv"
exit $bad

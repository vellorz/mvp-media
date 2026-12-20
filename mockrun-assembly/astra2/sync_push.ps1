# Copy Astra job files into the push worktree, commit, push to claude/project-thread-9j1jvm (fetch+merge, never force)
param([string]$Msg='Track B: Astra A1/A2 checkpoint')
$W='D:\AI\MVP-render\rvk7\wt'; $P='D:\AI\MVP-render\mockrun\pushwt'; $S='D:\AI\MVP-render\mockrun\assembly\astra2'
if (-not (Test-Path $P)) { git -C $W fetch origin claude/project-thread-9j1jvm; git -C $W worktree add -B b9j1jvm $P FETCH_HEAD }
git -C $P config user.name ArtemiyZakorchemnyy; git -C $P config user.email '62729534+vellorz@users.noreply.github.com'
foreach ($j in 'A1','A2','A3') {
  $dst="$P\mockrun-assembly\astra2\$j"; New-Item -ItemType Directory -Force $dst | Out-Null
  Get-ChildItem "$S\$j" -File | Where-Object { $_.Name -notmatch '^astra_events\.jsonl$|\.(jpg|png|mp4)$' } | Copy-Item -Destination $dst -Force
  foreach ($sub in 'inputs','src','ours') { if (Test-Path "$S\$j\$sub") { Copy-Item "$S\$j\$sub" $dst -Recurse -Force } }
}
Copy-Item "$S\run_astra.ps1","$S\sync_push.ps1" "$P\mockrun-assembly\astra2\" -Force
if (Test-Path "$S\RESUME_A.md") { Copy-Item "$S\RESUME_A.md" "$P\mockrun-assembly\astra2\" -Force }
git -C $P add mockrun-assembly/astra2
git -C $P diff --cached --quiet; if ($LASTEXITCODE -ne 0) { git -C $P commit -q -m "$Msg`n`nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" }
git -C $P fetch origin claude/project-thread-9j1jvm
git -C $P merge --no-edit FETCH_HEAD
git -C $P push origin b9j1jvm:claude/project-thread-9j1jvm
git -C $P log -1 --format='PUSHED %h %s'

# Runs on the laptop every 15 min (Task Scheduler). Spends NO Antigravity quota unless a task is waiting.
$repo = "D:\AI\mvp-bridge"
Set-Location $repo
git pull --rebase --quiet
$inbox  = Get-ChildItem "$repo\inbox\*.md" | Where-Object { $_.Name -match '_T(\d+)_' }
$pending = @()
foreach ($f in $inbox) {
  $id = ([regex]::Match($f.Name,'_(T\d+)_')).Groups[1].Value
  if ($f.Name -match '_R\d') { continue }                 # follow-ups handled with their parent
  $done = Get-ChildItem "$repo\outbox\*_${id}_*" -ErrorAction SilentlyContinue | Select-String -Pattern 'status: (done|blocked)' -List
  if (-not $done) { $pending += $f.Name }
}
if ($pending.Count -eq 0) { exit 0 }
if (Test-Path "$repo\.lock") { exit 0 }
if (Get-Process blender -ErrorAction SilentlyContinue) { exit 0 }   # never compete with a render
$fails = "$repo\.fails-$($pending[0])"; if ((Test-Path $fails) -and ((Get-Content $fails).Count -ge 3)) { exit 0 }  # 3 tries then stop (write blocked note)                   # a run is already going
New-Item "$repo\.lock" -ItemType File | Out-Null
try {
  $p = "Read D:\AI\mvp-bridge\BRIDGE.md, then handle ONLY this waiting inbox file: $($pending[0]). Follow the protocol exactly, commit and push your outbox files."
  agy -p $p
} finally { Remove-Item "$repo\.lock" -Force }

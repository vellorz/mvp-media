# Runs on the laptop every 15 min (Task Scheduler). Spends NO Antigravity quota unless a task is waiting.
$repo = "C:\mvp-bridge"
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
if (Test-Path "$repo\.lock") { exit 0 }                   # a run is already going
New-Item "$repo\.lock" -ItemType File | Out-Null
try {
  $p = "Read C:\mvp-bridge\BRIDGE.md, then handle ONLY this waiting inbox file: $($pending[0]). Follow the protocol exactly, commit and push your outbox files."
  agy -p $p
} finally { Remove-Item "$repo\.lock" -Force }

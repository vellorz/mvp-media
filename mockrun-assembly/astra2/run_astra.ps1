param([string]$Job)
$env:CODEX_HOME='D:\AI\codex\home'
$d="D:\AI\MVP-render\mockrun\assembly\astra2\$Job"
Set-Location $d
"START $(Get-Date -Format o)" | Out-File -Append -Encoding utf8 astra_status.txt
$prompt = Get-Content -Raw -Encoding utf8 TASK.md
& D:\AI\codex\codex.cmd exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C $d --json $prompt *> astra_events.jsonl
"END rc=$LASTEXITCODE $(Get-Date -Format o)" | Out-File -Append -Encoding utf8 astra_status.txt

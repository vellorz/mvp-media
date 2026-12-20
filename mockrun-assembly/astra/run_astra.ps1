$env:CODEX_HOME='D:\AI\codex\home'
Set-Location 'D:\AI\MVP-render\mockrun\assembly\astra'
"START $(Get-Date -Format o)" | Out-File -Append -Encoding utf8 astra_status.txt
$prompt = Get-Content -Raw -Encoding utf8 TASK.md
& D:\AI\codex\codex.cmd exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C 'D:\AI\MVP-render\mockrun\assembly\astra' --json $prompt *> astra_events.jsonl
"END rc=$LASTEXITCODE $(Get-Date -Format o)" | Out-File -Append -Encoding utf8 astra_status.txt

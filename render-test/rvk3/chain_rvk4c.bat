@echo off

rem rvk4c PREVIEW animatic chain, v4 after the owner rejection Dec 6 (21 scenes cut on VO clauses, cards face the lens, arms fixed) (50 % res, 6 spp) (PC_JOB_CHAIN.md). Launch ONLY via WMI (wmic process call create), never start /B (dies when the Claude app updates).

rem Expects in D:\AI\MVP-render\rvk3: rvk4c.blend (joined from render-test/rvk3/rvk4c.blend.part*, SHA in rvk4c.blend.sha256), pcrender.py, pcencode.py; wt = worktree of D:\AI\shared\mvp-media on claude/project-thread-tegld4.

set JOB=rvk4c

set PREV=

set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe

set G=D:\AI\tools\PortableGit\cmd\git.exe

set W=D:\AI\MVP-render\rvk3

set LOG=%W%\chain_4c.log

set FAST=1

set PCT=50

set SPP=6

cd /d %W%

echo %date% %time% CHAIN_START %JOB% >> %LOG%

:waitprev

if "%PREV%"=="" goto gpu

if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu

timeout /t 60 /nobreak > nul

goto waitprev

:gpu

tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)

echo %date% %time% GPU_FREE_SEEN >> %LOG%

nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1

:diskguard

rem owner rule Dec 4: D: must keep >= 200 GB free; stop before writing frames if it would drop below (preview ~6 GB)

for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g

echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%

if %FREEGB% lss 210 (echo %date% %time% DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)

set N=0

:render

set /a N+=1

echo %date% %time% RENDER_TRY %N% >> %LOG%

"%B%" -b %W%\rvk4c.blend --threads 8 --python %W%\pcrender.py -- %W%\frames_4c S16 S20 S26 >> %W%\render_4c.log 2>&1

find "ALL_DONE" %W%\render_4c.log > nul || (if %N% lss 3 goto render)

echo %date% %time% RENDER_END try %N% >> %LOG%

"%B%" -b --python %W%\pcencode.py -- %W%\frames_4c %W%\clips_4c >> %LOG% 2>&1

echo %date% %time% ENCODE_END >> %LOG%

set O=%W%\wt\render-test\rvk3\prev_4c

if not exist %O% mkdir %O%

copy /y %W%\clips_4c\*.mp4 %O%\ >> %LOG% 2>&1

powershell -NoProfile -Command "Get-Content %W%\render_4c.log -Tail 300 | Set-Content %O%\render_4c_tail.log" >> %LOG% 2>&1

echo %date% %time% GPU released >> %LOG%

rem frames are encoded and copied: delete them (D: 200 GB rule)

rmdir /s /q %W%\frames_4c

echo %date% %time% FRAMES_DELETED >> %LOG%

echo %date% %time% %JOB% render+encode done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt

cd /d %W%\wt

"%G%" add render-test/rvk3/prev_4c >> %LOG% 2>&1

"%G%" commit -m "rvk4c: v4c fix shots (S16 bookseller over the counter, S20 officer+sailor together, S26 trio closer, flood behind them)" >> %LOG% 2>&1

for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-tegld4 >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-tegld4 >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul

:pushed

for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c

echo %date% %time% CHAIN_DONE %C% >> %LOG%

echo %C% > %W%\PUSHED_rvk4c.txt


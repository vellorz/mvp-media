@echo off
rem gapkit1: Rick environment tests (thread "Close every gap to Rick's style", Dec 6 2026).
rem  (a) rickify before/after stills of the existing rvk3d.blend (opened read-only, never saved)
rem  (b) kit look tests (street + interior) at full 1440x2560 for the owner's approval package
rem Waits for GPU_FREE_rvk4 (Reykjavik first). Launch ONLY via WMI/Task Scheduler (PC_JOB_CHAIN.md), never start /B.
set JOB=gapkit1
set PREV=rvk4
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set W=D:\AI\MVP-render\gapkit
set LOG=%W%\chain_gapkit1.log
set PH_CACHE=D:/AI/MVP-render/phcache
if not exist %W% mkdir %W%
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
rem worktree of my branch (scripts in, results out)
"%G%" -C D:\AI\shared\mvp-media fetch origin claude/project-thread-tkrtgf >> %LOG% 2>&1
if not exist %W%\wt "%G%" -C D:\AI\shared\mvp-media worktree add --detach %W%\wt FETCH_HEAD >> %LOG% 2>&1
cd /d %W%\wt
"%G%" checkout -B claude/project-thread-tkrtgf FETCH_HEAD >> %LOG% 2>&1
cd /d %W%
:waitprev
if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu
timeout /t 60 /nobreak > nul
goto waitprev
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo %date% %time% DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
set K=%W%\wt\gap-audit\kit
if not exist %W%\out mkdir %W%\out
"%B%" -b D:\AI\MVP-render\rvk3\rvk3d.blend --threads 8 --python %K%\rickify.py -- %W%\out 241,361,721,1081,1141,1621,541,781,1381 50 48 both >> %W%\render.log 2>&1
echo %date% %time% RICKIFY_END >> %LOG%
"%B%" -b --threads 8 --python %K%\test_street.py -- %W%\out\kit_street_2k.png 128 1440 2560 >> %W%\render.log 2>&1
"%B%" -b --threads 8 --python %K%\test_room.py -- %W%\out\kit_room_2k.png 128 1440 2560 >> %W%\render.log 2>&1
echo %date% %time% KIT_END >> %LOG%
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
rem push results (our own renders only; public repo: never Rick frames)
cd /d %W%\wt
if not exist gap-audit\results\gapkit1 mkdir gap-audit\results\gapkit1
copy /y %W%\out\*.png gap-audit\results\gapkit1\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render.log -Tail 200 | Set-Content %W%\wt\gap-audit\results\gapkit1\render_tail.log" >> %LOG% 2>&1
"%G%" add gap-audit/results/gapkit1 >> %LOG% 2>&1
"%G%" commit -m "gapkit1: Rick environment retrofit before/after + kit 2K tests" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-tkrtgf >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-tkrtgf >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
echo %date% %time% CHAIN_DONE >> %LOG%

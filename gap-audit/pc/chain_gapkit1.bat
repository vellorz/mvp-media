@echo off
rem gapkit1: Rick environment retrofit test (thread "Close every gap to Rick's style", Dec 6 2026). Before/after stills of rvk3d.blend day + interior shots.
rem Waits for GPU_FREE_rvk4 (Reykjavik first). Launch ONLY via WMI/Task Scheduler (PC_JOB_CHAIN.md), never start /B.
rem Expects D:\AI\MVP-render\gapkit\rickify.py (from mvp-media claude/project-thread-tkrtgf gap-audit/kit/) and D:\AI\MVP-render\rvk3\rvk3d.blend.
set JOB=gapkit1
set PREV=rvk4
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set W=D:\AI\MVP-render\gapkit
set LOG=%W%\chain_gapkit1.log
set PH_CACHE=D:/AI/MVP-render/phcache
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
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
"%B%" -b D:\AI\MVP-render\rvk3\rvk3d.blend --threads 8 --python %W%\rickify.py -- %W%\out 241,361,721,1081,1141,1621,541,781,1381 50 48 both >> %W%\render.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
powershell -NoProfile -Command "Compress-Archive -Force -Path %W%\out\*.png -DestinationPath %W%\gapkit1_out.zip" >> %LOG% 2>&1
echo %date% %time% CHAIN_DONE >> %LOG%
rem push results (our own renders only; public repo: never Rick frames)
set G=D:\AI\tools\PortableGit\cmd\git.exe
if not exist %W%\wt ("%G%" -C D:\AI\shared\mvp-media fetch origin claude/project-thread-tkrtgf >> %LOG% 2>&1 & "%G%" -C D:\AI\shared\mvp-media worktree add %W%\wt FETCH_HEAD >> %LOG% 2>&1)
cd /d %W%\wt
"%G%" checkout -B claude/project-thread-tkrtgf FETCH_HEAD >> %LOG% 2>&1
if not exist gap-audit\results\gapkit1 mkdir gap-audit\results\gapkit1
copy /y %W%\out\*.png gap-audit\results\gapkit1\ >> %LOG% 2>&1
copy /y %W%\render.log gap-audit\results\gapkit1\render.log >> %LOG% 2>&1
"%G%" add gap-audit/results/gapkit1 >> %LOG% 2>&1
"%G%" commit -m "gapkit1: Rick environment retrofit before/after stills (rvk3d)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-tkrtgf >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-tkrtgf >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
echo %date% %time% PUSHED >> %LOG%
